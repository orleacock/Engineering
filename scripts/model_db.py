#!/usr/bin/env python3
"""
Cold_Storage Local AI Model Database CLI (model_db.py)

Manages the detachable Cold_Storage model library (/run/media/orin/Cold_Storage/mod_lib):
  - Canonical zero-symlink store: store/<format>/<runtime-compat>/<publisher>/<model-repo>/
  - Machine-readable catalog: CATALOG.json
  - Auto-generated human index: MANIFEST.md
  - Auto-generated relative-symlink browse trees: views/{by-tier,by-gpu,by-status}/
  - Fail-closed LM Studio Bionic staging & eviction bridge (~/.lmstudio/models/)
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

DEFAULT_DB_ROOT = Path(os.environ.get("MODEL_DB_ROOT", "/run/media/orin/Cold_Storage/mod_lib"))
DEFAULT_LMSTUDIO_DIR = Path(
    os.environ.get("LMSTUDIO_MODELS_DIR", str(Path.home() / ".lmstudio" / "models"))
)

COMPANION_NAMES = ("config.json", "README.md", "LICENSE", "tokenizer.json", "tokenizer_config.json")
SPLIT_GGUF_RE = re.compile(r"^(?P<base>.+)-(?P<part>\d{5})-of-(?P<total>\d{5})\.gguf$")


def parse_split_gguf(filename: str) -> tuple[str, int, int] | None:
    """Return (base, part_idx, total_parts) if filename is a split GGUF shard, else None."""
    m = SPLIT_GGUF_RE.match(filename)
    if not m:
        return None
    return m.group("base"), int(m.group("part")), int(m.group("total"))


def is_secondary_split_shard(filename: str) -> bool:
    parsed = parse_split_gguf(filename)
    return parsed is not None and parsed[1] > 1


def resolve_split_shards(primary_path: Path) -> list[Path]:
    """Return all shards for a split GGUF primary file (or [primary_path] if unsplit)."""
    parsed = parse_split_gguf(primary_path.name)
    if not parsed:
        return [primary_path]
    base, _part, total = parsed
    return [primary_path.parent / f"{base}-{i:05d}-of-{total:05d}.gguf" for i in range(1, total + 1)]


def sha256_file(path: Path, chunk_size: int = 8 * 1024 * 1024) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            buf = f.read(chunk_size)
            if not buf:
                break
            h.update(buf)
    return h.hexdigest()


def human_gib(num_bytes: int) -> str:
    return f"{num_bytes / (1024 ** 3):.2f} GiB"


def ensure_mounted(db_root: Path) -> None:
    if not db_root.exists() or not (db_root / "store").exists():
        print(
            f"[DETACHED] Cold_Storage model database is not mounted at: {db_root}\n"
            "Mount Cold_Storage (e.g. /run/media/orin/Cold_Storage) or pass --root <path>.",
            file=sys.stderr,
        )
        sys.exit(2)


def load_catalog(db_root: Path) -> dict[str, Any]:
    cat_path = db_root / "CATALOG.json"
    if not cat_path.exists():
        return {"schema_version": 1, "updated_at": "", "models": []}
    return json.loads(cat_path.read_text(encoding="utf-8"))


def save_catalog(db_root: Path, catalog: dict[str, Any]) -> None:
    catalog["updated_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    cat_path = db_root / "CATALOG.json"
    tmp_path = cat_path.with_suffix(".json.tmp")
    tmp_path.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    tmp_path.replace(cat_path)


def parse_sha256sums(folder: Path) -> dict[str, str]:
    sumfile = folder / "SHA256SUMS"
    result: dict[str, str] = {}
    if not sumfile.exists():
        return result
    for line in sumfile.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) == 2:
            digest, fname = parts[0], parts[1].lstrip("*").strip()
            result[fname] = digest
    return result


def staged_state(
    lmstudio_dir: Path, publisher: str, repo: str, filename: str, split_files: list[str] | None = None
) -> str:
    """Return HOT-NVME, LINK, PARTIAL, BROKEN-LINK, or COLD for a given model file (or split set)."""
    pub_dir = lmstudio_dir / publisher
    if not pub_dir.exists():
        return "COLD"
    expected_files = split_files if split_files else [filename]

    def _check_dir(folder: Path) -> str | None:
        states: list[str] = []
        for fname in expected_files:
            candidate = folder / fname
            if candidate.is_symlink():
                states.append("LINK" if candidate.exists() else "BROKEN-LINK")
            elif candidate.exists():
                states.append("HOT-NVME")
            else:
                states.append("MISSING")
        if all(s == "MISSING" for s in states):
            return None
        if any(s == "BROKEN-LINK" for s in states):
            return "BROKEN-LINK"
        if any(s == "MISSING" for s in states):
            return "PARTIAL"
        if all(s == "LINK" for s in states):
            return "LINK"
        return "HOT-NVME"

    # Direct canonical path
    res = _check_dir(pub_dir / repo)
    if res is not None:
        return res
    # Also check legacy single-quant folders (e.g., gemma-4-26B-A4B-it-UD-Q4_K_XL-GGUF)
    for child in pub_dir.iterdir():
        if not child.is_dir():
            continue
        res = _check_dir(child)
        if res is not None:
            return res
    return "COLD"


def find_staged_path(lmstudio_dir: Path, publisher: str, repo: str, filename: str) -> Path | None:
    pub_dir = lmstudio_dir / publisher
    if not pub_dir.exists():
        return None
    direct = pub_dir / repo / filename
    if direct.exists() or direct.is_symlink():
        return direct
    for child in pub_dir.iterdir():
        if not child.is_dir():
            continue
        candidate = child / filename
        if candidate.exists() or candidate.is_symlink():
            return candidate
    return None


def match_entries(
    catalog: dict[str, Any],
    query: str | None = None,
    quant: str | None = None,
    tier: str | None = None,
    gpu: str | None = None,
    status: str | None = None,
    runtime: str | None = None,
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    q_low = query.lower() if query else None
    qt_low = quant.lower() if quant else None
    for entry in catalog.get("models", []):
        if tier and entry.get("tier", "").lower() != tier.lower():
            continue
        if gpu and gpu.lower() not in [g.lower() for g in entry.get("gpu_fit", [])]:
            continue
        if status and entry.get("status", "").lower() != status.lower():
            continue
        if runtime and entry.get("runtime_compat", "").lower() != runtime.lower():
            continue
        if q_low:
            hay = " ".join(
                [
                    entry.get("id", ""),
                    entry.get("publisher", ""),
                    entry.get("repo", ""),
                    entry.get("file", ""),
                ]
            ).lower()
            if q_low not in hay:
                continue
        if qt_low:
            if qt_low not in entry.get("quant", "").lower() and qt_low not in entry.get("file", "").lower():
                continue
        out.append(entry)
    return out


def cmd_list(args: argparse.Namespace) -> int:
    ensure_mounted(args.root)
    catalog = load_catalog(args.root)
    entries = match_entries(
        catalog,
        query=args.query,
        quant=args.quant,
        tier=args.tier,
        gpu=args.gpu,
        status=args.status,
        runtime=args.runtime,
    )
    rows = []
    for e in entries:
        state = staged_state(args.lmstudio_dir, e["publisher"], e["repo"], e["file"], e.get("split_files"))
        if args.staged and state == "COLD":
            continue
        rows.append({**e, "nvme_state": state})

    if args.json:
        print(json.dumps(rows, indent=2))
        return 0

    if not rows:
        print("No matching models in Cold_Storage catalog.")
        return 0

    header = f"{'ID':<34} {'TIER':<5} {'STATUS':<12} {'SIZE':>10} {'GPU FIT':<20} {'NVME':<9} {'RUNTIME':<14}"
    print(header)
    print("-" * len(header))
    for r in rows:
        size_s = human_gib(r["size_bytes"]) if r.get("size_bytes") else "n/a"
        gpus = ",".join(r.get("gpu_fit", []))
        print(
            f"{r['id']:<34} {r.get('tier', '?'):<5} {r.get('status', '?'):<12} "
            f"{size_s:>10} {gpus:<20} {r['nvme_state']:<9} {r.get('runtime_compat', '?'):<14}"
        )
    print(f"\nTotal: {len(rows)} model variant(s)")
    return 0


def cmd_info(args: argparse.Namespace) -> int:
    ensure_mounted(args.root)
    catalog = load_catalog(args.root)
    entries = match_entries(catalog, query=args.query, quant=args.quant)
    if not entries:
        print(f"No catalog entry matching '{args.query}'.", file=sys.stderr)
        return 1
    for e in entries:
        state = staged_state(args.lmstudio_dir, e["publisher"], e["repo"], e["file"], e.get("split_files"))
        full_path = args.root / "store" / e["rel_path"]
        print(f"=== {e['id']} ===")
        print(f"  Repo:           {e['publisher']}/{e['repo']}")
        print(f"  File:           {e['file']} ({human_gib(e.get('size_bytes', 0))})")
        if e.get("split_files"):
            print(f"  Split Shards:   {len(e['split_files'])} files ({', '.join(e['split_files'])})")
        print(f"  Quant:          {e.get('quant', 'unknown')}")
        print(f"  Apprentice Tier:{e.get('tier', 'unknown')}")
        print(f"  Status:         {e.get('status', 'unknown')}")
        print(f"  Runtime Compat: {e.get('runtime_compat', 'unknown')}")
        print(f"  GPU Fit:        {', '.join(e.get('gpu_fit', [])) or 'unspecified'}")
        print(f"  NVMe State:     {state}")
        print(f"  Store Path:     {full_path}")
        print(f"  SHA-256:        {e.get('sha256', 'unverified')}")
        if e.get("notes"):
            print(f"  Notes:          {e['notes']}")
        print()
    return 0


def _collect_companions(repo_dir: Path) -> list[Path]:
    companions: list[Path] = []
    for p in sorted(repo_dir.iterdir()):
        if not p.is_file():
            continue
        if p.name in COMPANION_NAMES or p.name.startswith("mmproj"):
            companions.append(p)
    return companions


def cmd_stage(args: argparse.Namespace) -> int:
    ensure_mounted(args.root)
    catalog = load_catalog(args.root)
    entries = match_entries(catalog, query=args.query, quant=args.quant)
    if not entries:
        print(f"No model matching '{args.query}'.", file=sys.stderr)
        return 1
    if len(entries) > 1:
        print(f"Ambiguous query '{args.query}' matched {len(entries)} variants:", file=sys.stderr)
        for e in entries:
            print(f"  - {e['id']} ({e['file']})", file=sys.stderr)
        print("Specify an exact id or pass --quant <quant>.", file=sys.stderr)
        return 1

    entry = entries[0]
    src_file = args.root / "store" / entry["rel_path"]
    shards = resolve_split_shards(src_file)
    missing_shards = [p for p in shards if not p.exists()]
    if missing_shards:
        for mp in missing_shards:
            print(f"[MISSING] Source file not found in store: {mp}", file=sys.stderr)
        return 1

    if entry.get("runtime_compat") == "custom-runtime":
        print(
            f"[WARN] {entry['id']} is marked 'custom-runtime' — "
            "requires custom llama.cpp / Unsloth runtime (may not load in stock LM Studio)."
        )

    dst_dir = args.lmstudio_dir / entry["publisher"] / entry["repo"]
    to_stage = shards + _collect_companions(src_file.parent)

    mode = "SYMLINK" if args.link else "COPY"
    print(f"Staging [{mode}] {entry['id']} -> {dst_dir}")
    if args.link:
        print("  Note: Symlinked models require Cold_Storage to remain mounted while loaded.")

    if args.dry_run:
        for f in to_stage:
            print(f"  [DRY-RUN] {mode} {f.name} ({human_gib(f.stat().st_size)}) -> {dst_dir / f.name}")
        return 0

    dst_dir.mkdir(parents=True, exist_ok=True)
    for f in to_stage:
        dst = dst_dir / f.name
        if dst.exists() or dst.is_symlink():
            if dst.is_symlink() and dst.resolve() == f.resolve():
                print(f"  [SKIP] {f.name} already linked")
                continue
            if not dst.is_symlink() and dst.stat().st_size == f.stat().st_size:
                print(f"  [SKIP] {f.name} already present on NVMe (same size)")
                continue
            dst.unlink()
        if args.link:
            dst.symlink_to(f)
            print(f"  [LINK] {f.name}")
        else:
            print(f"  [COPY] {f.name} ({human_gib(f.stat().st_size)})...")
            shutil.copy2(f, dst)
    print("Stage complete.")
    return 0


def cmd_evict(args: argparse.Namespace) -> int:
    ensure_mounted(args.root)
    catalog = load_catalog(args.root)
    entries = match_entries(catalog, query=args.query, quant=args.quant)
    if not entries:
        print(f"No model matching '{args.query}'.", file=sys.stderr)
        return 1
    if len(entries) > 1:
        print(f"Ambiguous query '{args.query}' matched {len(entries)} variants:", file=sys.stderr)
        for e in entries:
            print(f"  - {e['id']} ({e['file']})", file=sys.stderr)
        return 1

    entry = entries[0]
    nvme_path = find_staged_path(args.lmstudio_dir, entry["publisher"], entry["repo"], entry["file"])
    if nvme_path is None:
        print(f"{entry['id']} is not currently staged on NVMe ({args.lmstudio_dir}).")
        return 0

    # Fail-closed verification: Cold_Storage copy must exist and pass SHA-256 before eviction
    cold_path = args.root / "store" / entry["rel_path"]
    cold_shards = resolve_split_shards(cold_path)
    nvme_shards = [nvme_path.parent / cs.name for cs in cold_shards]
    sums = parse_sha256sums(cold_path.parent)

    for cold_s, nvme_s in zip(cold_shards, nvme_shards):
        if not (nvme_s.exists() or nvme_s.is_symlink()):
            continue
        if not nvme_s.is_symlink():
            if not cold_s.exists():
                print(
                    f"[BLOCKED] Refusing to evict {nvme_s}: Cold_Storage copy missing at {cold_s}",
                    file=sys.stderr,
                )
                return 2
            expected = sums.get(cold_s.name)
            if not expected and not args.force:
                print(
                    f"[BLOCKED] Refusing to evict {nvme_s}: no SHA256SUMS entry for {cold_s.name}",
                    file=sys.stderr,
                )
                return 2
            if expected:
                actual_cold = sha256_file(cold_s)
                if actual_cold != expected:
                    print(
                        f"[BLOCKED] Cold_Storage SHA-256 mismatch for {cold_s.name}! "
                        "Refusing to delete NVMe copy.",
                        file=sys.stderr,
                    )
                    return 2
                actual_nvme = sha256_file(nvme_s)
                if actual_nvme != expected and not args.force:
                    print(
                        f"[BLOCKED] NVMe file differs from Cold_Storage SHA-256 for {nvme_s.name}! "
                        "Pass --force only if you are sure you want to discard the NVMe version.",
                        file=sys.stderr,
                    )
                    return 2

    if args.dry_run:
        for nvme_s in nvme_shards:
            if nvme_s.exists() or nvme_s.is_symlink():
                print(f"[DRY-RUN] Would remove {nvme_s}")
        return 0

    for nvme_s in nvme_shards:
        if nvme_s.exists() or nvme_s.is_symlink():
            nvme_s.unlink()
            print(f"[EVICTED] Removed {nvme_s} (Cold_Storage archive verified SHA-256 OK).")
    # Remove parent dir only if no model weight .gguf files remain (ignoring mmproj companions)
    parent = nvme_path.parent
    remaining_ggufs = [p for p in parent.glob("*.gguf") if not p.name.startswith("mmproj")]
    if not remaining_ggufs:
        shutil.rmtree(parent)
        print(f"[CLEANUP] Removed empty model folder {parent}")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    ensure_mounted(args.root)
    store_dir = args.root / "store"
    sumfiles = sorted(store_dir.rglob("SHA256SUMS"))
    if args.repo:
        sumfiles = [p for p in sumfiles if args.repo.lower() in str(p.parent).lower()]
    if not sumfiles:
        print("No SHA256SUMS files found to verify.", file=sys.stderr)
        return 1

    total = 0
    failures = 0
    for sf in sumfiles:
        folder = sf.parent
        rel_folder = folder.relative_to(store_dir)
        sums = parse_sha256sums(folder)
        for fname, expected in sums.items():
            total += 1
            target = folder / fname
            if not target.exists():
                print(f"[FAIL] MISSING: {rel_folder}/{fname}")
                failures += 1
                continue
            actual = sha256_file(target)
            if actual != expected:
                print(f"[FAIL] MISMATCH: {rel_folder}/{fname}")
                failures += 1
            else:
                print(f"[OK]   {rel_folder}/{fname}")
    print(f"\nVerified {total} file(s): {total - failures} OK, {failures} FAILED.")
    return 0 if failures == 0 else 1


def rebuild_views(db_root: Path, catalog: dict[str, Any]) -> int:
    views_dir = db_root / "views"
    for sub in ("by-tier", "by-gpu", "by-status"):
        sub_dir = views_dir / sub
        if sub_dir.exists():
            shutil.rmtree(sub_dir)
        sub_dir.mkdir(parents=True, exist_ok=True)

    link_count = 0
    for e in catalog.get("models", []):
        target_abs = db_root / "store" / e["rel_path"]
        if not target_abs.exists():
            continue
        link_name = f"{e['id']}.gguf"

        # by-tier
        tier_slug = f"tier-{e.get('tier', 'unknown').lower()}"
        t_dir = views_dir / "by-tier" / tier_slug
        t_dir.mkdir(parents=True, exist_ok=True)
        rel_target = os.path.relpath(target_abs, t_dir)
        (t_dir / link_name).symlink_to(rel_target)
        link_count += 1

        # by-gpu
        for g in e.get("gpu_fit", []):
            g_dir = views_dir / "by-gpu" / g.lower()
            g_dir.mkdir(parents=True, exist_ok=True)
            rel_target = os.path.relpath(target_abs, g_dir)
            (g_dir / link_name).symlink_to(rel_target)
            link_count += 1

        # by-status
        st_slug = e.get("status", "experimental").lower()
        s_dir = views_dir / "by-status" / st_slug
        s_dir.mkdir(parents=True, exist_ok=True)
        rel_target = os.path.relpath(target_abs, s_dir)
        (s_dir / link_name).symlink_to(rel_target)
        link_count += 1

    return link_count


def render_manifest(db_root: Path, catalog: dict[str, Any]) -> str:
    models = catalog.get("models", [])
    total_bytes = sum(m.get("size_bytes", 0) for m in models)
    lines = [
        "# Cold_Storage Local AI Model Library — Master Manifest (`MANIFEST.md`)",
        "",
        f"> **Auto-generated by `model_db.py rebuild-index`** | Updated: `{catalog.get('updated_at', '')}`",
        f"> **Canonical Store**: `{db_root / 'store'}` (`0` symlinks inside `store/`, per-folder `SHA256SUMS`)",
        f"> **Indexed GGUF Variants**: `{len(models)}` | **Total GGUF Payload**: `{human_gib(total_bytes)}`",
        "",
        "---",
        "",
        "## 1. Indexed Models",
        "",
        "| Model ID | Tier | Status | Quant | Size | GPU Fit | Runtime | Store Path |",
        "| :--- | :---: | :---: | :--- | ---: | :--- | :--- | :--- |",
    ]
    for m in sorted(models, key=lambda x: (x.get("tier", "Z"), x.get("status", "z"), x["id"])):
        gpus = ", ".join(m.get("gpu_fit", []))
        lines.append(
            f"| `{m['id']}` | `{m.get('tier', '?')}` | `{m.get('status', '?')}` | "
            f"`{m.get('quant', '?')}` | `{human_gib(m.get('size_bytes', 0))}` | "
            f"`{gpus}` | `{m.get('runtime_compat', '?')}` | `store/{m['rel_path']}` |"
        )
    lines.extend(
        [
            "",
            "---",
            "",
            "## 2. Quick Navigation Views (`views/`)",
            "",
            "- **By Apprentice Tier**: `views/by-tier/{tier-s,tier-m,tier-l}/`",
            "- **By GPU Fit**: `views/by-gpu/{8gb,16gb-rx9070xt,24gb-arc-b60}/`",
            "- **By Benchmark Status**: `views/by-status/{winner,verified,experimental,retired}/`",
            "",
            "## 3. Reserved Expansion Buckets",
            "",
            "- `store/safetensors/` — Full-precision / Hugging Face weights",
            "- `store/exl2/` — ExLlamaV2 quantized weights",
            "- `store/onnx/` — ONNX / DirectML / OpenVINO runtimes",
            "- `store/runtimes/` — Archived LM Studio Bionic AppImages & custom `llama.cpp` builds",
            "",
        ]
    )
    return "\n".join(lines)


def cmd_rebuild_index(args: argparse.Namespace) -> int:
    ensure_mounted(args.root)
    catalog = load_catalog(args.root)
    store_dir = args.root / "store"

    # Sync file sizes and SHA-256 prefixes from disk + SHA256SUMS
    existing_by_rel = {m["rel_path"]: m for m in catalog.get("models", [])}
    discovered_rels: set[str] = set()

    gguf_root = store_dir / "gguf"
    if gguf_root.exists():
        for gguf in sorted(gguf_root.rglob("*.gguf")):
            if gguf.name.startswith("mmproj") or is_secondary_split_shard(gguf.name):
                continue
            rel = str(gguf.relative_to(store_dir))
            discovered_rels.add(rel)
            sums = parse_sha256sums(gguf.parent)
            digest = sums.get(gguf.name, "")
            shards = [p for p in resolve_split_shards(gguf) if p.exists()]
            size_b = sum(p.stat().st_size for p in shards)
            split_names = [p.name for p in shards] if len(shards) > 1 else None
            if rel in existing_by_rel:
                existing_by_rel[rel]["size_bytes"] = size_b
                if digest:
                    existing_by_rel[rel]["sha256"] = digest
                if split_names:
                    existing_by_rel[rel]["split_files"] = split_names
            else:
                parts = Path(rel).parts  # gguf / runtime / publisher / repo / file
                runtime_compat = parts[1] if len(parts) >= 5 else "mainline"
                publisher = parts[2] if len(parts) >= 5 else "unknown"
                repo = parts[3] if len(parts) >= 5 else gguf.parent.name
                parsed_split = parse_split_gguf(gguf.name)
                stem = parsed_split[0] if parsed_split else gguf.stem
                new_entry: dict[str, Any] = {
                    "id": stem.lower(),
                    "publisher": publisher,
                    "repo": repo,
                    "file": gguf.name,
                    "rel_path": rel,
                    "quant": stem.split("-")[-1] if "-" in stem else "unknown",
                    "tier": "M",
                    "status": "experimental",
                    "runtime_compat": runtime_compat,
                    "gpu_fit": [],
                    "size_bytes": size_b,
                    "sha256": digest,
                    "notes": "Auto-discovered; update tier/status/gpu_fit in CATALOG.json.",
                }
                if split_names:
                    new_entry["split_files"] = split_names
                catalog.setdefault("models", []).append(new_entry)
                existing_by_rel[rel] = new_entry

    save_catalog(args.root, catalog)
    link_count = rebuild_views(args.root, catalog)
    manifest_text = render_manifest(args.root, catalog)
    (args.root / "MANIFEST.md").write_text(manifest_text, encoding="utf-8")
    print(
        f"[REBUILD-OK] Indexed {len(catalog.get('models', []))} model(s), "
        f"created {link_count} view symlink(s), wrote MANIFEST.md."
    )
    return 0


def _normalize_upstream_files(
    siblings: list[Any],
) -> tuple[dict[str, dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    """Index HF repo siblings by full rfilename and by basename for flattened Cold_Storage matching."""
    by_rfilename: dict[str, dict[str, Any]] = {}
    by_basename: dict[str, list[dict[str, Any]]] = {}
    for s in siblings:
        if isinstance(s, dict):
            rfn = str(s.get("rfilename", ""))
            size = s.get("size")
            sha = s.get("sha256")
            if not sha and isinstance(s.get("lfs"), dict):
                sha = s["lfs"].get("sha256")
        else:
            rfn = str(getattr(s, "rfilename", ""))
            size = getattr(s, "size", None)
            lfs = getattr(s, "lfs", None)
            sha = getattr(lfs, "sha256", None) if lfs is not None else None
        if not rfn:
            continue
        rec = {"rfilename": rfn, "size": size, "sha256": sha}
        by_rfilename[rfn] = rec
        by_basename.setdefault(Path(rfn).name, []).append(rec)
    return by_rfilename, by_basename


def _match_upstream_file(
    local_name: str,
    by_rfilename: dict[str, dict[str, Any]],
    by_basename: dict[str, list[dict[str, Any]]],
) -> dict[str, Any] | None:
    if local_name in by_rfilename:
        return by_rfilename[local_name]
    cands = by_basename.get(local_name, [])
    if len(cands) == 1:
        return cands[0]
    return None


def _evaluate_entry_update(
    entry: dict[str, Any],
    store_dir: Path,
    siblings: list[Any],
    last_modified: str = "",
) -> dict[str, Any]:
    """Compare local Cold_Storage SHA256SUMS for a catalog entry against upstream HF LFS SHA-256s."""
    by_rfilename, by_basename = _normalize_upstream_files(siblings)
    src_file = store_dir / entry["rel_path"]
    folder = src_file.parent
    sums = parse_sha256sums(folder) if folder.exists() else {}

    tracked_names = list(entry.get("split_files") or [entry["file"]])
    # Also check any local mmproj*.gguf companion present in the same folder
    local_mmprojs = (
        sorted(p.name for p in folder.iterdir() if p.is_file() and p.name.startswith("mmproj") and p.suffix == ".gguf")
        if folder.exists()
        else []
    )
    for mp in local_mmprojs:
        if mp not in tracked_names:
            tracked_names.append(mp)

    changed_files: list[dict[str, Any]] = []
    missing_upstream: list[str] = []
    checked_count = 0
    unverified_local: list[str] = []

    for fname in tracked_names:
        local_sha = sums.get(fname) or (entry.get("sha256", "") if fname == entry["file"] else "")
        local_path = folder / fname
        local_size = local_path.stat().st_size if local_path.exists() else None
        up = _match_upstream_file(fname, by_rfilename, by_basename)
        if up is None:
            missing_upstream.append(fname)
            continue
        up_sha = up.get("sha256")
        if not local_sha:
            unverified_local.append(fname)
            continue
        if not up_sha:
            continue
        checked_count += 1
        if up_sha.lower() != local_sha.lower():
            changed_files.append(
                {
                    "file": fname,
                    "upstream_path": up["rfilename"],
                    "local_sha256": local_sha,
                    "upstream_sha256": up_sha,
                    "local_size": local_size,
                    "upstream_size": up.get("size"),
                }
            )

    # Informational: notice new mmproj or MTP companions upstream not yet stored locally
    new_companions: list[str] = []
    local_names_set = {p.name for p in folder.iterdir() if p.is_file()} if folder.exists() else set()
    has_local_mmproj = any(n.startswith("mmproj") for n in local_names_set)
    has_local_mtp = any("mtp" in n.lower() for n in local_names_set)
    for rfn in sorted(by_rfilename):
        bname = Path(rfn).name
        if not has_local_mmproj and bname.startswith("mmproj") and bname.endswith(".gguf"):
            new_companions.append(rfn)
        elif not has_local_mtp and (rfn.startswith("MTP/") or "-mtp" in bname.lower()) and bname.endswith(".gguf"):
            new_companions.append(rfn)

    if changed_files:
        status = "UPDATE-AVAIL"
    elif missing_upstream:
        status = "MISSING-UPSTREAM"
    elif checked_count == 0 and unverified_local:
        status = "UNVERIFIED-LOCAL"
    else:
        status = "UP-TO-DATE"

    return {
        "id": entry["id"],
        "repo_id": f"{entry['publisher']}/{entry['repo']}",
        "status": status,
        "last_modified": last_modified,
        "checked_files": checked_count,
        "changed_files": changed_files,
        "missing_upstream": missing_upstream,
        "unverified_local": unverified_local,
        "new_companions": new_companions[:5],
    }


def _family_search_seed(repo_name: str) -> str:
    """Derive a concise HF search family prefix from a GGUF repo name."""
    base = re.sub(r"-GGUF$", "", repo_name, flags=re.IGNORECASE)
    tokens = base.split("-")
    if len(tokens) >= 2 and (
        re.match(r"^[0-9]+(\.[0-9]+)?$", tokens[1])
        or re.match(r"^[Cc]oder$|^[Ii]mage$|^[Ee]mbed$|^[Bb]onsai$|^[Oo]ss$", tokens[1])
    ):
        return f"{tokens[0]}-{tokens[1]}"
    return tokens[0]


def _fetch_hf_repo_metadata(repo_id: str) -> dict[str, Any]:
    from huggingface_hub import HfApi

    api = HfApi()
    info = api.model_info(repo_id, files_metadata=True)
    lm = getattr(info, "last_modified", None)
    lm_str = lm.strftime("%Y-%m-%d") if isinstance(lm, dt.datetime) else str(lm or "")[:10]
    return {
        "repo_id": repo_id,
        "last_modified": lm_str,
        "sha": getattr(info, "sha", "") or "",
        "siblings": list(getattr(info, "siblings", []) or []),
    }


def _discover_newer_repos(catalog: dict[str, Any], limit: int = 10) -> list[dict[str, Any]]:
    """Query Hugging Face for newer GGUF repos from tracked publishers in tracked model families."""
    from huggingface_hub import HfApi

    api = HfApi()
    known_repos = {f"{m['publisher']}/{m['repo']}".lower() for m in catalog.get("models", [])}
    seeds: list[tuple[str, str]] = []
    seen_seeds: set[tuple[str, str]] = set()
    for m in catalog.get("models", []):
        seed = (m["publisher"], _family_search_seed(m["repo"]))
        if seed not in seen_seeds:
            seen_seeds.add(seed)
            seeds.append(seed)

    found: dict[str, dict[str, Any]] = {}
    for publisher, query in seeds:
        try:
            models = api.list_models(
                author=publisher,
                search=query,
                sort="last_modified",
                limit=limit,
            )
            for item in models:
                rid = getattr(item, "id", "") or ""
                if not rid or rid.lower() in known_repos:
                    continue
                tags = [str(t).lower() for t in (getattr(item, "tags", None) or [])]
                if "gguf" not in rid.lower() and "gguf" not in tags:
                    continue
                lm = getattr(item, "last_modified", None)
                lm_str = lm.strftime("%Y-%m-%d") if isinstance(lm, dt.datetime) else str(lm or "")[:10]
                if rid not in found:
                    found[rid] = {
                        "repo_id": rid,
                        "family_seed": f"{publisher}/{query}",
                        "last_modified": lm_str,
                        "downloads": getattr(item, "downloads", 0) or 0,
                        "likes": getattr(item, "likes", 0) or 0,
                    }
        except Exception as exc:  # noqa: BLE001
            print(f"[WARN] Discovery query failed for {publisher}/{query}: {exc}", file=sys.stderr)

    return sorted(found.values(), key=lambda x: (x["last_modified"], x["downloads"]), reverse=True)


def cmd_check_updates(args: argparse.Namespace) -> int:
    ensure_mounted(args.root)
    try:
        import huggingface_hub  # noqa: F401
    except ImportError:
        print(
            "[ERROR] huggingface_hub Python package is required for check-updates.",
            file=sys.stderr,
        )
        return 2

    catalog = load_catalog(args.root)
    entries = match_entries(
        catalog,
        query=args.query,
        quant=args.quant,
        tier=args.tier,
        gpu=args.gpu,
        status=args.status,
    )
    if args.repo:
        r_low = args.repo.lower()
        entries = [e for e in entries if r_low in f"{e['publisher']}/{e['repo']}".lower()]
    if not entries:
        print("No matching models in Cold_Storage catalog.")
        return 0

    store_dir = args.root / "store"
    repo_cache: dict[str, dict[str, Any]] = {}
    repo_errors: dict[str, str] = {}
    results: list[dict[str, Any]] = []

    for e in entries:
        repo_id = f"{e['publisher']}/{e['repo']}"
        if repo_id not in repo_cache and repo_id not in repo_errors:
            try:
                repo_cache[repo_id] = _fetch_hf_repo_metadata(repo_id)
            except Exception as exc:  # noqa: BLE001
                repo_errors[repo_id] = str(exc)

        if repo_id in repo_errors:
            results.append(
                {
                    "id": e["id"],
                    "repo_id": repo_id,
                    "status": "ERROR",
                    "last_modified": "",
                    "error": repo_errors[repo_id],
                    "checked_files": 0,
                    "changed_files": [],
                    "missing_upstream": [],
                    "unverified_local": [],
                    "new_companions": [],
                }
            )
            continue

        meta = repo_cache[repo_id]
        results.append(_evaluate_entry_update(e, store_dir, meta["siblings"], meta["last_modified"]))

    discovered: list[dict[str, Any]] = []
    if args.discover:
        discovered = _discover_newer_repos(catalog)

    if args.json:
        payload: dict[str, Any] = {"results": results}
        if args.discover:
            payload["discovered_repos"] = discovered
        print(json.dumps(payload, indent=2))
        return 0

    shown = [r for r in results if not args.only_updates or r["status"] != "UP-TO-DATE"]
    if not shown:
        print(f"All {len(results)} checked model(s) are UP-TO-DATE with upstream Hugging Face.")
    else:
        header = f"{'ID':<34} {'STATUS':<17} {'HF MODIFIED':<12} {'DETAILS'}"
        print(header)
        print("-" * max(len(header), 86))
        for r in shown:
            notes: list[str] = []
            if r["status"] == "ERROR":
                notes.append(r.get("error", "fetch failed")[:60])
            elif r["status"] == "UPDATE-AVAIL":
                for cf in r["changed_files"]:
                    sz_delta = ""
                    if cf["local_size"] is not None and cf["upstream_size"] is not None:
                        sz_delta = f" ({human_gib(cf['local_size'])} -> {human_gib(cf['upstream_size'])})"
                    notes.append(f"{cf['file']}{sz_delta}")
            elif r["status"] == "MISSING-UPSTREAM":
                notes.append("missing: " + ", ".join(r["missing_upstream"]))
            elif r["status"] == "UNVERIFIED-LOCAL":
                notes.append("no local SHA256SUMS")
            else:
                notes.append(f"{r['checked_files']} LFS file(s) match")
            if r.get("new_companions"):
                notes.append(f"new companions: {', '.join(r['new_companions'][:2])}")
            print(f"{r['id']:<34} {r['status']:<17} {r.get('last_modified', ''):<12} {'; '.join(notes)}")

    n_upd = sum(1 for r in results if r["status"] == "UPDATE-AVAIL")
    n_ok = sum(1 for r in results if r["status"] == "UP-TO-DATE")
    n_miss = sum(1 for r in results if r["status"] == "MISSING-UPSTREAM")
    n_err = sum(1 for r in results if r["status"] == "ERROR")
    print(
        f"\nChecked {len(results)} model(s) across {len(repo_cache) + len(repo_errors)} HF repo(s): "
        f"{n_ok} up-to-date, {n_upd} update(s) available, {n_miss} missing upstream, {n_err} error(s)."
    )

    if args.discover:
        print("\n=== Newer Upstream GGUF Repos Discovered (Same Publisher & Family) ===")
        if not discovered:
            print("  (none)")
        else:
            for d in discovered[:20]:
                print(
                    f"  {d['last_modified']:<12} {d['repo_id']:<54} "
                    f"(dl={d['downloads']}, likes={d['likes']}, via {d['family_seed']})"
                )
    return 0 if n_err == 0 else 1


def cmd_self_test(_args: argparse.Namespace) -> int:
    """Isolated temp-directory self-test verifying all subcommands and fail-closed guards."""
    with tempfile.TemporaryDirectory(prefix="model_db_test_") as td:
        tmp = Path(td)
        db_root = tmp / "mod_lib"
        lms_dir = tmp / "lmstudio_models"
        repo_dir = db_root / "store" / "gguf" / "mainline" / "unsloth" / "demo-model-GGUF"
        repo_dir.mkdir(parents=True)
        lms_dir.mkdir(parents=True)

        gguf = repo_dir / "demo-model-UD-Q4_K_XL.gguf"
        gguf.write_bytes(b"GGUF_FAKE_WEIGHTS_1234567890")
        mmproj = repo_dir / "mmproj-F32.gguf"
        mmproj.write_bytes(b"MMPROJ_FAKE")
        digest = sha256_file(gguf)
        (repo_dir / "SHA256SUMS").write_text(f"{digest}  {gguf.name}\n", encoding="utf-8")

        catalog = {
            "schema_version": 1,
            "updated_at": "",
            "models": [
                {
                    "id": "demo-model@q4_k_xl",
                    "publisher": "unsloth",
                    "repo": "demo-model-GGUF",
                    "file": gguf.name,
                    "rel_path": "gguf/mainline/unsloth/demo-model-GGUF/demo-model-UD-Q4_K_XL.gguf",
                    "quant": "UD-Q4_K_XL",
                    "tier": "M",
                    "status": "winner",
                    "runtime_compat": "mainline",
                    "gpu_fit": ["24gb-arc-b60"],
                    "size_bytes": gguf.stat().st_size,
                    "sha256": digest,
                    "notes": "self-test fixture",
                }
            ],
        }
        save_catalog(db_root, catalog)

        # 1. rebuild-index
        ns = argparse.Namespace(root=db_root, lmstudio_dir=lms_dir)
        assert cmd_rebuild_index(ns) == 0
        assert (db_root / "MANIFEST.md").exists()
        assert (db_root / "views" / "by-tier" / "tier-m" / "demo-model@q4_k_xl.gguf").is_symlink()
        assert (db_root / "views" / "by-gpu" / "24gb-arc-b60" / "demo-model@q4_k_xl.gguf").is_symlink()
        assert (db_root / "views" / "by-status" / "winner" / "demo-model@q4_k_xl.gguf").is_symlink()

        # 2. verify
        assert cmd_verify(argparse.Namespace(root=db_root, repo=None)) == 0

        # 3. stage (copy)
        assert (
            cmd_stage(
                argparse.Namespace(
                    root=db_root,
                    lmstudio_dir=lms_dir,
                    query="demo-model",
                    quant=None,
                    link=False,
                    dry_run=False,
                )
            )
            == 0
        )
        staged_gguf = lms_dir / "unsloth" / "demo-model-GGUF" / gguf.name
        assert staged_gguf.exists() and not staged_gguf.is_symlink()
        assert (lms_dir / "unsloth" / "demo-model-GGUF" / "mmproj-F32.gguf").exists()

        # 4. evict fail-closed check: corrupt NVMe file -> must refuse (exit 2)
        staged_gguf.write_bytes(b"MODIFIED_ON_NVME")
        assert (
            cmd_evict(
                argparse.Namespace(
                    root=db_root,
                    lmstudio_dir=lms_dir,
                    query="demo-model",
                    quant=None,
                    dry_run=False,
                    force=False,
                )
            )
            == 2
        )
        assert staged_gguf.exists()

        # 5. restore identical bytes -> evict must succeed (exit 0)
        shutil.copy2(gguf, staged_gguf)
        assert (
            cmd_evict(
                argparse.Namespace(
                    root=db_root,
                    lmstudio_dir=lms_dir,
                    query="demo-model",
                    quant=None,
                    dry_run=False,
                    force=False,
                )
            )
            == 0
        )
        assert not staged_gguf.exists()

        # 6. stage (--link) + evict symlink
        assert (
            cmd_stage(
                argparse.Namespace(
                    root=db_root,
                    lmstudio_dir=lms_dir,
                    query="demo-model",
                    quant=None,
                    link=True,
                    dry_run=False,
                )
            )
            == 0
        )
        assert staged_gguf.is_symlink()
        assert (
            cmd_evict(
                argparse.Namespace(
                    root=db_root,
                    lmstudio_dir=lms_dir,
                    query="demo-model",
                    quant=None,
                    dry_run=False,
                    force=False,
                )
            )
            == 0
        )
        assert not staged_gguf.exists()

        # 7. split-GGUF discovery, combined size, staging, and fail-closed eviction
        split_dir = db_root / "store" / "gguf" / "mainline" / "unsloth" / "split-model-GGUF"
        split_dir.mkdir(parents=True)
        s1 = split_dir / "split-model-UD-IQ4_XS-00001-of-00002.gguf"
        s2 = split_dir / "split-model-UD-IQ4_XS-00002-of-00002.gguf"
        s1.write_bytes(b"SHARD_ONE_BYTES_1234")
        s2.write_bytes(b"SHARD_TWO_ENGRAM_567890")
        d1, d2 = sha256_file(s1), sha256_file(s2)
        (split_dir / "SHA256SUMS").write_text(
            f"{d1}  {s1.name}\n{d2}  {s2.name}\n", encoding="utf-8"
        )
        assert cmd_rebuild_index(argparse.Namespace(root=db_root, lmstudio_dir=lms_dir)) == 0
        cat_after = load_catalog(db_root)
        split_entries = [m for m in cat_after["models"] if m["repo"] == "split-model-GGUF"]
        assert len(split_entries) == 1
        assert split_entries[0]["size_bytes"] == s1.stat().st_size + s2.stat().st_size
        assert split_entries[0]["split_files"] == [s1.name, s2.name]
        assert cmd_verify(argparse.Namespace(root=db_root, repo="split-model")) == 0
        assert (
            cmd_stage(
                argparse.Namespace(
                    root=db_root,
                    lmstudio_dir=lms_dir,
                    query="split-model",
                    quant=None,
                    link=False,
                    dry_run=False,
                )
            )
            == 0
        )
        st_s1 = lms_dir / "unsloth" / "split-model-GGUF" / s1.name
        st_s2 = lms_dir / "unsloth" / "split-model-GGUF" / s2.name
        assert st_s1.exists() and st_s2.exists()
        assert staged_state(lms_dir, "unsloth", "split-model-GGUF", s1.name, [s1.name, s2.name]) == "HOT-NVME"
        assert (
            cmd_evict(
                argparse.Namespace(
                    root=db_root,
                    lmstudio_dir=lms_dir,
                    query="split-model",
                    quant=None,
                    dry_run=False,
                    force=False,
                )
            )
            == 0
        )
        assert not st_s1.exists() and not st_s2.exists()

        # 8. offline check-updates evaluation (exact LFS SHA-256 matching, split shards, mmproj, flattened paths)
        fake_siblings_ok = [
            {"rfilename": f"UD-IQ4_XS/{s1.name}", "size": s1.stat().st_size, "sha256": d1},
            {"rfilename": f"UD-IQ4_XS/{s2.name}", "size": s2.stat().st_size, "sha256": d2},
            {"rfilename": "mmproj-BF16.gguf", "size": 100, "sha256": "aaa"},
        ]
        res_ok = _evaluate_entry_update(split_entries[0], db_root / "store", fake_siblings_ok, "2026-12-05")
        assert res_ok["status"] == "UP-TO-DATE"
        assert res_ok["checked_files"] == 2
        assert "mmproj-BF16.gguf" in res_ok["new_companions"]

        fake_siblings_upd = [
            {"rfilename": f"UD-IQ4_XS/{s1.name}", "size": s1.stat().st_size + 4, "sha256": "f" * 64},
            {"rfilename": f"UD-IQ4_XS/{s2.name}", "size": s2.stat().st_size, "sha256": d2},
        ]
        res_upd = _evaluate_entry_update(split_entries[0], db_root / "store", fake_siblings_upd, "2026-12-06")
        assert res_upd["status"] == "UPDATE-AVAIL"
        assert len(res_upd["changed_files"]) == 1 and res_upd["changed_files"][0]["file"] == s1.name

        res_miss = _evaluate_entry_update(split_entries[0], db_root / "store", [], "2026-12-06")
        assert res_miss["status"] == "MISSING-UPSTREAM"

    print("SELF_TEST_PASS: 8/8 checks passed (rebuild-index, verify, stage-copy, evict-fail-closed, evict-ok, stage-link, split-gguf, check-updates).")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="model_db.py",
        description="Manage detachable Cold_Storage AI model database & LM Studio Bionic staging.",
    )
    p.add_argument("--root", type=Path, default=DEFAULT_DB_ROOT, help="Path to Cold_Storage mod_lib")
    p.add_argument(
        "--lmstudio-dir",
        type=Path,
        default=DEFAULT_LMSTUDIO_DIR,
        help="Path to LM Studio models directory",
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List models in Cold_Storage catalog")
    p_list.add_argument("query", nargs="?", default=None)
    p_list.add_argument("--tier", choices=["S", "M", "L", "XL", "EMB", "IMG"])
    p_list.add_argument("--gpu")
    p_list.add_argument("--status", choices=["winner", "verified", "experimental", "retired"])
    p_list.add_argument("--runtime", choices=["mainline", "custom-runtime", "sd-cpp"])
    p_list.add_argument("--quant")
    p_list.add_argument("--staged", action="store_true", help="Show only models currently on NVMe")
    p_list.add_argument("--json", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_info = sub.add_parser("info", help="Show detailed metadata for a model")
    p_info.add_argument("query")
    p_info.add_argument("--quant")
    p_info.set_defaults(func=cmd_info)

    p_stage = sub.add_parser("stage", help="Stage a model from Cold_Storage into LM Studio")
    p_stage.add_argument("query")
    p_stage.add_argument("--quant")
    p_stage.add_argument("--link", action="store_true", help="Symlink instead of copying to NVMe")
    p_stage.add_argument("--dry-run", action="store_true")
    p_stage.set_defaults(func=cmd_stage)

    p_evict = sub.add_parser("evict", help="Verify Cold_Storage SHA-256 and remove from NVMe")
    p_evict.add_argument("query")
    p_evict.add_argument("--quant")
    p_evict.add_argument("--dry-run", action="store_true")
    p_evict.add_argument("--force", action="store_true")
    p_evict.set_defaults(func=cmd_evict)

    p_verify = sub.add_parser("verify", help="Verify SHA256SUMS across Cold_Storage store/")
    p_verify.add_argument("--repo", default=None)
    p_verify.set_defaults(func=cmd_verify)

    p_rebuild = sub.add_parser("rebuild-index", help="Regenerate MANIFEST.md and views/ symlinks")
    p_rebuild.set_defaults(func=cmd_rebuild_index)

    p_updates = sub.add_parser(
        "check-updates",
        help="Check Hugging Face upstream LFS SHA-256 digests for in-place model updates",
    )
    p_updates.add_argument("query", nargs="?", default=None)
    p_updates.add_argument("--repo", default=None)
    p_updates.add_argument("--tier", choices=["S", "M", "L", "XL", "EMB", "IMG"])
    p_updates.add_argument("--gpu")
    p_updates.add_argument("--status", choices=["winner", "verified", "experimental", "retired"])
    p_updates.add_argument("--quant")
    p_updates.add_argument("--only-updates", action="store_true", help="Hide UP-TO-DATE models")
    p_updates.add_argument(
        "--discover",
        action="store_true",
        help="Also discover newer GGUF repos from tracked publishers in the same model families",
    )
    p_updates.add_argument("--json", action="store_true")
    p_updates.set_defaults(func=cmd_check_updates)

    p_test = sub.add_parser("self-test", help="Run isolated temporary-directory self-test")
    p_test.set_defaults(func=cmd_self_test)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
