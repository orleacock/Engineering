#!/usr/bin/env python3
"""Repo-aware validator dispatcher invoked by ~/.config/apprentice/validators.json.

Each named suite checks whether `{repo}` matches its target repository and cleanly
skips (`rc=0`) on unrelated repositories so both `focus="validators"` and
`focus="validators:<name>"` execute cleanly across all 12 workstation repos.
"""
from __future__ import annotations

import argparse
import os
import py_compile
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ENGINEERING_ROOT = SCRIPT_DIR.parent
HOMUNCULUS_PLUGIN = Path.home() / ".gemini" / "config" / "plugins" / "homunculus"


def _run_cmd(cmd: list[str], *, cwd: Path, env: dict[str, str] | None = None, timeout: int = 90) -> tuple[int, str]:
    p = subprocess.run(cmd, cwd=str(cwd), env=env, capture_output=True, text=True, timeout=timeout, check=False)
    combined = (p.stdout or "").strip()
    if p.stderr and p.stderr.strip():
        combined = f"{combined}\n{p.stderr.strip()}".strip()
    return p.returncode, combined


def suite_apprentice_metrics(repo: Path) -> tuple[int, str]:
    if repo.name != "Apprentice" or not (repo / "scripts" / "check_metrics_drift.py").is_file():
        return 0, f"[SKIP] apprentice_metrics not applicable to {repo.name}"
    for label, cmd in (
        ("check_metrics_drift", [sys.executable, "-B", "scripts/check_metrics_drift.py"]),
        ("verify-seal", [sys.executable, "-B", "benchmarks/benchmark_suite.py", "verify-seal"]),
    ):
        rc, out = _run_cmd(cmd, cwd=repo, timeout=60)
        if rc != 0:
            return rc, f"[FAIL] {label}: {out[-600:]}"
    return 0, "[OK] Apprentice check_metrics_drift + BASELINE_SEAL verified"


def suite_homunculus_docs(repo: Path) -> tuple[int, str]:
    if repo.name != "Homunculus" or not (repo / "scripts" / "check_docs_drift.py").is_file():
        return 0, f"[SKIP] homunculus_docs not applicable to {repo.name}"
    rc1, out1 = _run_cmd([sys.executable, "-B", "scripts/check_docs_drift.py"], cwd=repo, timeout=45)
    if rc1 != 0:
        return rc1, f"[FAIL] check_docs_drift: {out1[-600:]}"

    env = dict(os.environ)
    env["PYTHONPATH"] = str(repo)
    rc2, out2 = _run_cmd(
        [sys.executable, "-B", "-m", "homunculus", "audit", "--repo", str(repo), "portability"],
        cwd=repo, env=env, timeout=45,
    )
    if rc2 != 0:
        return rc2, f"[FAIL] homunculus portability audit: {out2[-600:]}"
    return 0, "[OK] Homunculus check_docs_drift + portability audit passed"


def suite_engineering_ops(repo: Path) -> tuple[int, str]:
    if repo.name != "Engineering" or not (repo / "scripts" / "daily_workstation_brief.py").is_file():
        return 0, f"[SKIP] engineering_ops not applicable to {repo.name}"
    env = dict(os.environ)
    env["PYTHONPATH"] = str(repo / "scripts")
    checks = [
        ("brief+sentinel tests", [sys.executable, "-B", "-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"]),
        ("gmail_mcp tests", [sys.executable, "-B", "-m", "unittest", "discover", "-s", "scripts/gmail_mcp", "-p", "test_*.py"]),
        ("model_db self-test", [sys.executable, "-B", "scripts/model_db.py", "self-test"]),
        ("bootstrap --check", ["bash", "scripts/bootstrap_workstation.sh", "--check"]),
    ]
    for label, cmd in checks:
        rc, out = _run_cmd(cmd, cwd=repo, env=env, timeout=60)
        if rc != 0:
            return rc, f"[FAIL] {label}: {out[-600:]}"
    return 0, "[OK] Engineering unit tests, gmail_mcp tests, model_db self-test & bootstrap --check passed"


def suite_nea_workbooks(repo: Path) -> tuple[int, str]:
    nea_scripts = repo / "NEA_v2.2.3" / "Scripts"
    if repo.name != "Engineering" or not nea_scripts.is_dir():
        return 0, f"[SKIP] nea_workbooks not applicable to {repo.name}"
    py_files = sorted(nea_scripts.glob("*.py"))
    for pf in py_files:
        try:
            py_compile.compile(str(pf), doraise=True)
        except py_compile.PyCompileError as exc:
            return 1, f"[FAIL] NEA syntax error in {pf.name}: {exc}"
    inspector = nea_scripts / "inspect_nea_workbooks.py"
    if inspector.is_file():
        rc, out = _run_cmd([sys.executable, "-B", str(inspector), "--help"], cwd=repo, timeout=20)
        if rc != 0:
            return rc, f"[FAIL] inspect_nea_workbooks --help: {out[-400:]}"
    return 0, f"[OK] NEA_v2.2.3 ({len(py_files)} scripts syntax + inspector CLI smoke passed)"


def suite_release_parity(repo: Path) -> tuple[int, str]:
    if repo.name not in ("Apprentice", "Homunculus", "alchemical-3d.github.io", "Engineering"):
        return 0, f"[SKIP] release_parity not applicable to {repo.name}"
    rc, out = _run_cmd(
        [sys.executable, "-B", str(SCRIPT_DIR / "check_release_parity.py"), "--format", "summary"],
        cwd=ENGINEERING_ROOT, timeout=30,
    )
    return rc, out or ("[OK] release parity" if rc == 0 else "[FAIL] release parity drift")


SUITES = {
    "apprentice_metrics": suite_apprentice_metrics,
    "homunculus_docs": suite_homunculus_docs,
    "engineering_ops": suite_engineering_ops,
    "nea_workbooks": suite_nea_workbooks,
    "release_parity": suite_release_parity,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Repo-scoped custom validator dispatcher for Apprentice.")
    parser.add_argument("suite", choices=sorted(SUITES))
    parser.add_argument("--repo", required=True)
    args = parser.parse_args(argv)

    repo = Path(args.repo).expanduser().resolve()
    rc, msg = SUITES[args.suite](repo)
    print(msg)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
