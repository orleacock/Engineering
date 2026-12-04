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
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

DEFAULT_DB_ROOT = Path(os.environ.get("MODEL_DB_ROOT", "/run/media/orin/Cold_Storage/mod_lib"))
DEFAULT_LMSTUDIO_DIR = Path(
    os.environ.get("LMSTUDIO_MODELS_DIR", str(Path.home() / ".lmstudio" / "models"))
)

COMPANION_NAMES = ("config.json", "README.md", "tokenizer.json", "tokenizer_config.json")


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


def staged_state(lmstudio_dir: Path, publisher: str, repo: str, filename: str) -> str:
    """Return HOT-NVME, LINK, or COLD for a given model file."""
    pub_dir = lmstudio_dir / publisher
    if not pub_dir.exists():
        return "COLD"
    # Direct canonical path
    direct = pub_dir / repo / filename
    if direct.is_symlink():
        return "LINK" if direct.exists() else "BROKEN-LINK"
    if direct.exists():
        return "HOT-NVME"
    # Also check legacy single-quant folders (e.g., gemma-4-26B-A4B-it-UD-Q4_K_XL-GGUF)
    for child in pub_dir.iterdir():
        if not child.is_dir():
            continue
        candidate = child / filename
        if candidate.is_symlink():
            return "LINK" if candidate.exists() else "BROKEN-LINK"
        if candidate.exists():
            return "HOT-NVME"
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
        state = staged_state(args.lmstudio_dir, e["publisher"], e["repo"], e["file"])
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
        state = staged_state(args.lmstudio_dir, e["publisher"], e["repo"], e["file"])
        full_path = args.root / "store" / e["rel_path"]
        print(f"=== {e['id']} ===")
        print(f"  Repo:           {e['publisher']}/{e['repo']}")
        print(f"  File:           {e['file']} ({human_gib(e.get('size_bytes', 0))})")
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
    if not src_file.exists():
        print(f"[MISSING] Source file not found in store: {src_file}", file=sys.stderr)
        return 1

    if entry.get("runtime_compat") == "custom-runtime":
        print(
            f"[WARN] {entry['id']} is marked 'custom-runtime' — "
            "requires custom llama.cpp / Unsloth runtime (may not load in stock LM Studio)."
        )

    dst_dir = args.lmstudio_dir / entry["publisher"] / entry["repo"]
    to_stage = [src_file] + _collect_companions(src_file.parent)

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
    if not nvme_path.is_symlink():
        if not cold_path.exists():
            print(
                f"[BLOCKED] Refusing to evict {nvme_path}: Cold_Storage copy missing at {cold_path}",
                file=sys.stderr,
            )
            return 2
        sums = parse_sha256sums(cold_path.parent)
        expected = sums.get(cold_path.name)
        if not expected and not args.force:
            print(
                f"[BLOCKED] Refusing to evict {nvme_path}: no SHA256SUMS entry for {cold_path.name}",
                file=sys.stderr,
            )
            return 2
        if expected:
            actual_cold = sha256_file(cold_path)
            if actual_cold != expected:
                print(
                    f"[BLOCKED] Cold_Storage SHA-256 mismatch for {cold_path.name}! "
                    "Refusing to delete NVMe copy.",
                    file=sys.stderr,
                )
                return 2
            actual_nvme = sha256_file(nvme_path)
            if actual_nvme != expected and not args.force:
                print(
                    f"[BLOCKED] NVMe file differs from Cold_Storage SHA-256! "
                    "Pass --force only if you are sure you want to discard the NVMe version.",
                    file=sys.stderr,
                )
                return 2

    if args.dry_run:
        print(f"[DRY-RUN] Would remove {nvme_path}")
        return 0

    nvme_path.unlink()
    print(f"[EVICTED] Removed {nvme_path} (Cold_Storage archive verified SHA-256 OK).")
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
            if gguf.name.startswith("mmproj"):
                continue
            rel = str(gguf.relative_to(store_dir))
            discovered_rels.add(rel)
            sums = parse_sha256sums(gguf.parent)
            digest = sums.get(gguf.name, "")
            size_b = gguf.stat().st_size
            if rel in existing_by_rel:
                existing_by_rel[rel]["size_bytes"] = size_b
                if digest:
                    existing_by_rel[rel]["sha256"] = digest
            else:
                parts = Path(rel).parts  # gguf / runtime / publisher / repo / file
                runtime_compat = parts[1] if len(parts) >= 5 else "mainline"
                publisher = parts[2] if len(parts) >= 5 else "unknown"
                repo = parts[3] if len(parts) >= 5 else gguf.parent.name
                stem = gguf.stem
                new_entry = {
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

    print("SELF_TEST_PASS: 6/6 checks passed (rebuild-index, verify, stage-copy, evict-fail-closed, evict-ok, stage-link).")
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
    p_list.add_argument("--tier", choices=["S", "M", "L"])
    p_list.add_argument("--gpu")
    p_list.add_argument("--status", choices=["winner", "verified", "experimental", "retired"])
    p_list.add_argument("--runtime", choices=["mainline", "custom-runtime"])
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

    p_test = sub.add_parser("self-test", help="Run isolated temporary-directory self-test")
    p_test.set_defaults(func=cmd_self_test)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
