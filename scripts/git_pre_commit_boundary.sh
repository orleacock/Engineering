#!/usr/bin/env bash
# Homunculus Universal Git Pre-Commit Boundary & Memory Integrity Gate
# Governed by: 1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed
# Dynamically resolves Homunculus root via .homunculus.json or relative Homunculus/ folder (zero hardcoded paths).
# === DEVELOPER & AI NAVIGATION MAP ===
#   Owning Module : Parent Workstation Pre-Commit Boundary, Memory & Matrix Parity Gate (`scripts/git_pre_commit_boundary.sh`)
#   Callees       : `homunculus_paths.py`, `audit_data_boundary.py --staged`, `verified_fastpath.py`, `sync_memory.py`, `audit_memory_hygiene.py --check-commit`, AST Matrix Parity Gate against `Homunculus_Script_Skill_Interaction_Matrix.md`
#   Section Index : Repo Root (#L12-L19) | Python Discovery (#L21-L29) | Single-Process Gate & AST Matrix Parity (#L32-L357)
# === END NAVIGATION MAP ===
set -euo pipefail

CALLER_DIR="$(cd "$(dirname "$0")" && pwd)"
if [[ "$(basename "$CALLER_DIR")" == "hooks" && "$(basename "$(dirname "$CALLER_DIR")")" == ".git" ]]; then
    REPO_ROOT="$(cd "${CALLER_DIR}/../.." && pwd)"
elif REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)"; then
    :
else
    REPO_ROOT="$(git -C "$CALLER_DIR" rev-parse --show-toplevel)"
fi

PYTHON_BIN=""
if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
else
    echo "[BLOCKED] Python 3.10+ is required to run Homunculus pre-commit boundary verification." >&2
    exit 1
fi

# Run boundary, kernel seal, memory audit, and AST Matrix parity inside one Python process
exec "$PYTHON_BIN" - "$REPO_ROOT" "$PYTHON_BIN" << 'PY'
import ast
import contextlib
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
python_bin = sys.argv[2]

# Homunculus v2 Fast-Path (preferred whenever ~/.gemini/config/plugins/homunculus is installed)
v2_plugin = Path(os.environ.get("HOMUNCULUS_INSTALLED_ROOT", "") or (Path.home() / ".gemini" / "config" / "plugins" / "homunculus")).expanduser().resolve()
if (v2_plugin / "homunculus" / "__init__.py").is_file():
    if str(v2_plugin) not in sys.path:
        sys.path.insert(0, str(v2_plugin))
    safety_cfg = os.environ.get("HOMUNCULUS_BOUNDARY_CONFIG", "").strip()
    if not safety_cfg:
        for cand in (
            repo / "homunculus_safety.json",
            repo.parent / "homunculus_safety.json",
            Path.home() / "Projects" / "Engineering" / "homunculus_safety.json",
        ):
            if cand.is_file():
                safety_cfg = str(cand.resolve())
                break
    from homunculus.safety import scan_staged
    bnd = scan_staged(repo, safety_config=safety_cfg or None)
    if bnd.get("exit_code", 0) != 0:
        print(f"[BLOCKED] Homunculus v2 pre-commit boundary violation in {repo.name}:", file=sys.stderr)
        for item in bnd.get("findings", []):
            print(f"  {item}", file=sys.stderr)
        sys.exit(int(bnd.get("exit_code", 1)))

    # If staged files touch <memory_root>, run fast v2 dynamic memory hygiene check (fail on errors only).
    staged_v2 = subprocess.check_output(
        ["git", "-C", str(repo), "-c", "core.quotePath=false", "diff", "--cached", "--name-only"],
        text=True,
        errors="replace",
    ).splitlines()
    from homunculus.config import resolve_memory_root
    mem_v2 = resolve_memory_root(repo)
    if mem_v2 is not None and mem_v2.is_dir():
        try:
            rel_raw = mem_v2.resolve().relative_to(repo).as_posix().rstrip("/")
            mem_rel_v2 = "" if rel_raw == "." else rel_raw
            in_repo_v2 = True
        except ValueError:
            mem_rel_v2 = ""
            in_repo_v2 = False
        if in_repo_v2 and any((not mem_rel_v2 or p == mem_rel_v2 or p.startswith(f"{mem_rel_v2}/")) for p in staged_v2):
            from homunculus.memory import audit_vault
            aud = audit_vault(mem_v2)
            if int(aud.get("error_count", 0)) > 0:
                print(f"[BLOCKED] Homunculus v2 memory hygiene error(s) in {mem_v2}:", file=sys.stderr)
                for f in aud.get("findings", []):
                    if f.get("severity") == "error":
                        print(f"  [{f.get('code')}] {f.get('file')}: {f.get('detail')}", file=sys.stderr)
                sys.exit(1)
    sys.exit(0)

def resolve_homunculus_root() -> Path | None:
    env_root = os.environ.get("HOMUNCULUS_ROOT", "").strip()
    if env_root and Path(env_root).is_dir():
        return Path(env_root).resolve()
    for d in (repo, *repo.parents):
        cfg = d / ".homunculus.json"
        if cfg.is_file():
            try:
                rel = json.loads(cfg.read_text(encoding="utf-8")).get("homunculus_rel_path", "")
                if rel:
                    cand = (d / rel).resolve()
                    if (cand / "HOMUNCULUS_START_HERE.md").is_file():
                        return cand
            except Exception:
                pass
        for cand in (
            d,
            d / "Homunculus",
            d / "Alchemical3D" / "Homunculus",
        ):
            if (cand / "HOMUNCULUS_START_HERE.md").is_file():
                return cand.resolve()
    return None

hom_root = resolve_homunculus_root()
if hom_root is None or not (hom_root / "scripts" / "audit_data_boundary.py").is_file():
    print(f"[BLOCKED] Could not resolve Homunculus root from {repo}. Set HOMUNCULUS_ROOT or run install.sh.", file=sys.stderr)
    sys.exit(1)

lease_file = hom_root / ".cache" / "sudo_lease.json"
if lease_file.is_file():
    print(
        f"[OPEN_SUDO_LEASE_COMMIT_BLOCKED] Active Ring-0 sudo lease detected ({lease_file}). "
        "Seal Ring-0 via 'h-sudo seal' before committing.",
        file=sys.stderr,
    )
    sys.exit(1)

scripts_dir = str(hom_root / "scripts")
if scripts_dir not in sys.path:
    sys.path.insert(0, scripts_dir)

if (hom_root / "scripts" / "kernel_seal.json").is_file():
    import homunculus_paths
    rc = homunculus_paths.main(["--homunculus-root", str(hom_root), "--verify-seal", "--quiet"])
    if rc:
        sys.exit(int(rc))

if not os.environ.get("HOMUNCULUS_BOUNDARY_CONFIG", "").strip():
    for cand in (
        repo / "homunculus_safety.json",
        hom_root.parent / "homunculus_safety.json",
        hom_root.parent.parent / "Engineering" / "homunculus_safety.json",
    ):
        if cand.is_file():
            os.environ["HOMUNCULUS_BOUNDARY_CONFIG"] = str(cand.resolve())
            break

import audit_data_boundary
rc = audit_data_boundary.main(["--repo", str(repo), "--staged"])
if rc:
    sys.exit(int(rc))

staged = subprocess.check_output(
    ["git", "-C", str(repo), "-c", "core.quotePath=false", "diff", "--cached", "--name-only"],
    text=True,
    errors="replace",
).splitlines()

# Memory Integrity Gate
mem_script = hom_root / "skills" / "project-memory" / "scripts" / "sync_memory.py"
hyg_script = hom_root / "skills" / "memory-hygiene" / "scripts" / "audit_memory_hygiene.py"
mem_dir: Path | None = None
env_mem = os.environ.get("HOMUNCULUS_MEMORY_ROOT", "").strip()
if env_mem and Path(env_mem).is_dir():
    mem_dir = Path(env_mem).resolve()
if mem_dir is None:
    for d in (repo, *repo.parents):
        cfg_file = d / ".homunculus.json"
        if cfg_file.is_file():
            try:
                rel_mem = json.loads(cfg_file.read_text(encoding="utf-8")).get("memory_dir", "")
                if rel_mem:
                    cand_m = (d / str(rel_mem)).resolve()
                    if cand_m.is_dir():
                        mem_dir = cand_m
                        break
            except Exception:
                pass
if mem_dir is None and (repo / "memory").is_dir():
    mem_dir = (repo / "memory").resolve()

mem_in_repo = False
mem_rel = ""
if mem_dir is not None and mem_dir.is_dir():
    try:
        rel_raw = mem_dir.resolve().relative_to(repo).as_posix().rstrip("/")
        mem_rel = "" if rel_raw == "." else rel_raw
        mem_in_repo = True
    except ValueError:
        mem_in_repo = False

if mem_script.is_file() and mem_dir is not None and mem_dir.is_dir() and mem_in_repo:
    if any((not mem_rel or p == mem_rel or p.startswith(f"{mem_rel}/")) for p in staged):
        vf_mod = None
        for vf_cand in (
            repo / "scripts" / "verified_fastpath.py",
            hom_root.parent.parent / "Engineering" / "scripts" / "verified_fastpath.py",
        ):
            if vf_cand.is_file():
                vf_dir = str(vf_cand.parent)
                if vf_dir not in sys.path:
                    sys.path.insert(0, vf_dir)
                import verified_fastpath as _vf_mod
                vf_mod = _vf_mod
                break

        fp_hit = False
        if vf_mod is not None:
            try:
                fp_hit = bool(vf_mod.check_memory_audit_fastpath(mem_dir, hom_root, repo_root=repo).get("hit"))
            except OSError:
                fp_hit = False

        if not fp_hit:
            mem_scripts_dir = str(mem_script.parent)
            if mem_scripts_dir not in sys.path:
                sys.path.insert(0, mem_scripts_dir)
            import sync_memory
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                mem_rc = sync_memory.main(["--memory-root", str(mem_dir), "--audit"])
            if mem_rc:
                print(
                    f"[BLOCKED] Homunculus pre-commit memory gate failed (run: {python_bin} {mem_script} --memory-root {mem_dir} --audit):",
                    file=sys.stderr,
                )
                out = buf.getvalue().rstrip()
                if out:
                    print(out, file=sys.stderr)
                sys.exit(1)
            if vf_mod is not None:
                try:
                    vf_mod.record_memory_audit_fastpath(mem_dir, hom_root, repo_root=repo)
                except OSError:
                    pass

# Z5 Live Memory Hygiene Gate (never bypassed by verified_fastpath)
if hyg_script.is_file() and mem_dir is not None and mem_dir.is_dir() and staged:
    hyg_calls: list[list[str]] = []
    if mem_in_repo:
        proj_prefix = f"{mem_rel}/Projects/" if mem_rel else "Projects/"
        staged_projects: set[str] = set()
        global_mem_touched = False
        for sp in staged:
            if sp.startswith(proj_prefix):
                parts = sp[len(proj_prefix):].split("/", 1)
                if parts and parts[0]:
                    staged_projects.add(parts[0])
            elif not mem_rel or sp == mem_rel or sp.startswith(f"{mem_rel}/"):
                global_mem_touched = True
            elif sp.startswith("scripts/") and (mem_dir / "Projects" / "Workstation_Operations" / "Workstation_Operations.md").is_file():
                staged_projects.add("Workstation_Operations")
        if global_mem_touched:
            hyg_calls = [["--memory-root", str(mem_dir), "--check-commit"]]
        elif staged_projects:
            hyg_calls = [["--memory-root", str(mem_dir), "--project", proj, "--check-commit"] for proj in sorted(staged_projects)]
    elif (mem_dir / "Projects").is_dir():
        ext_projects: set[str] = set()
        for hub in sorted((mem_dir / "Projects").glob("*/*.md")):
            if hub.stem != hub.parent.name:
                continue
            try:
                head_txt = "\n".join(hub.read_text(encoding="utf-8", errors="ignore").splitlines()[:25])
            except OSError:
                continue
            m_lp = re.search(r'^local_path:\s*["\']?([^"\'\r\n]+)["\']?\s*$', head_txt, re.M)
            if not m_lp:
                continue
            lp_raw = m_lp.group(1).strip().replace("\\", "/")
            cand_lp = (
                Path(lp_raw)
                if Path(lp_raw).is_absolute()
                else Path(os.path.normpath(os.path.join(os.fspath(mem_dir), lp_raw)))
            )
            try:
                if cand_lp.resolve() == repo:
                    ext_projects.add(hub.stem)
            except OSError:
                pass
        for proj in sorted(ext_projects):
            hyg_calls.append(["--memory-root", str(mem_dir), "--project", proj, "--check-commit"])

    if hyg_calls:
        hyg_scripts_dir = str(hyg_script.parent)
        if hyg_scripts_dir not in sys.path:
            sys.path.insert(0, hyg_scripts_dir)
        import audit_memory_hygiene
        for h_argv in hyg_calls:
            h_buf = io.StringIO()
            with contextlib.redirect_stdout(h_buf), contextlib.redirect_stderr(h_buf):
                h_rc = audit_memory_hygiene.main(h_argv)
            if h_rc:
                cmd_hint = " ".join([python_bin, str(hyg_script), *h_argv])
                print(
                    f"[BLOCKED] Homunculus pre-commit memory hygiene gate failed (run: {cmd_hint}):",
                    file=sys.stderr,
                )
                h_out = h_buf.getvalue().rstrip()
                if h_out:
                    print(h_out, file=sys.stderr)
                sys.exit(1)

# Maintainer Script-Skill Interaction Matrix Parity Gate (active when Engineering maintainer matrix exists)
matrix_path: Path | None = None
env_mx = os.environ.get("HOMUNCULUS_MATRIX_PATH", "").strip()
cand_repo_mx = repo / "memory" / "Projects" / "Homunculus" / "Homunculus_Script_Skill_Interaction_Matrix.md"
cand_eng_mx = hom_root.parent.parent / "Engineering" / "memory" / "Projects" / "Homunculus" / "Homunculus_Script_Skill_Interaction_Matrix.md"
if env_mx and Path(env_mx).is_file():
    matrix_path = Path(env_mx).resolve()
elif cand_repo_mx.is_file():
    matrix_path = cand_repo_mx.resolve()
elif repo == hom_root and cand_eng_mx.is_file():
    matrix_path = cand_eng_mx.resolve()

if matrix_path is not None and hom_root.is_dir():
    run_matrix = False
    if os.environ.get("HOMUNCULUS_FORCE_MATRIX_AUDIT", "0") == "1":
        run_matrix = True
    elif repo == hom_root and any(p.endswith((".py", ".sh", ".ps1")) for p in staged):
        run_matrix = True
    elif "memory/Projects/Homunculus/Homunculus_Script_Skill_Interaction_Matrix.md" in staged:
        run_matrix = True

    if run_matrix:
        text = matrix_path.read_text(encoding="utf-8")
        errors: list[str] = []
        sec1_match = re.search(r"## 1\. Master Script-to-Skill Cross-Reference Summary(.*?)(?:\n---\n|\n## 2\.)", text, re.S)
        master_rows: dict[str, dict[str, str]] = {}
        if not sec1_match:
            errors.append("MISSING_MASTER_TABLE: Section 1 Master Script-to-Skill table not found")
        else:
            for line in sec1_match.group(1).splitlines():
                s_ln = line.strip()
                row_p6 = re.match(
                    r"^\|\s*`([^`]+)`\s*\(\[`Homunculus(?:_Software|_Hardware)?\.md`\]\(Homunculus(?:_Software|_Hardware)?\.md\)\)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|",
                    s_ln,
                )
                if row_p6 and ("#L" in row_p6.group(4) or "N/A" in row_p6.group(4)):
                    rel_p = row_p6.group(1).strip()
                    if not (hom_root / rel_p).exists():
                        errors.append(f"DEAD_MATRIX_SCRIPT_PATH: {rel_p} does not exist inside {hom_root}")
                    master_rows[rel_p] = {
                        "role": row_p6.group(2).strip(),
                        "owner": row_p6.group(3).strip().strip("`"),
                        "map_header": row_p6.group(4).strip(),
                        "callers": row_p6.group(5).strip(),
                    }

        for path in sorted(hom_root.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts or ".git" in path.parts:
                continue
            if path.suffix not in {".py", ".sh", ".ps1"}:
                continue
            rel_p = path.relative_to(hom_root).as_posix()
            if rel_p not in master_rows:
                errors.append(f"UNLISTED_HOMUNCULUS_SCRIPT: '{rel_p}' is missing from Section 1 of {matrix_path.name}")

        module_to_rel: dict[str, tuple[str, str, str]] = {}
        for rel_p, info in master_rows.items():
            p = Path(rel_p)
            if p.suffix == ".py" and not rel_p.startswith("tests/"):
                module_to_rel[p.stem] = (rel_p, p.name, info["owner"])

        for rel_p, info in master_rows.items():
            p = hom_root / rel_p
            if p.suffix != ".py" or rel_p.startswith("tests/") or not p.is_file():
                continue
            try:
                tree = ast.parse(p.read_text(encoding="utf-8"), filename=str(p))
            except SyntaxError as exc:
                errors.append(f"SYNTAX_ERROR: {rel_p}: {exc}")
                continue
            imported_stems: set[str] = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imported_stems.add(alias.name.split(".")[0])
                elif isinstance(node, ast.ImportFrom) and node.module:
                    imported_stems.add(node.module.split(".")[0])
            for stem in sorted(imported_stems):
                if stem not in module_to_rel or module_to_rel[stem][0] == rel_p:
                    continue
                tgt_rel, tgt_base, tgt_owner = module_to_rel[stem]
                src_base = p.name
                src_owner = info["owner"]
                if tgt_base not in info["callers"] and tgt_owner not in info["callers"]:
                    errors.append(
                        f"MISSING_IMPORT_EDGE: '{rel_p}' imports '{tgt_base}', but '{rel_p}' Master Table row does not list '{tgt_base}' or '{tgt_owner}'"
                    )
                tgt_callers = master_rows[tgt_rel]["callers"]
                if src_base not in tgt_callers and src_owner not in tgt_callers:
                    errors.append(
                        f"MISSING_REVERSE_EDGE: '{rel_p}' imports '{tgt_base}', but '{tgt_rel}' Master Table row does not list '{src_base}' or '{src_owner}'"
                    )

        if errors:
            print(f"[BLOCKED] Homunculus Maintainer Script-Skill Matrix is out of sync ({matrix_path}):", file=sys.stderr)
            for e in errors:
                print(f"  - {e}", file=sys.stderr)
            sys.exit(1)
PY
