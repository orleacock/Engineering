#!/usr/bin/env python3
"""Cross-Surface Release Parity Checker for Apprentice & Homunculus (0-GPU, read-only).

Verifies version and commit parity across:
  1. Source repo manifests (`plugin/plugin.json`, `server.json`, `pyproject.toml`)
  2. Installed Antigravity plugin manifests (`~/.gemini/config/plugins/<pkg>/`)
  3. Public website (`Alchemical3D/alchemical-3d.github.io/docs/`)

Exit codes:
  0 = all checked surfaces in sync
  1 = drift detected
  2 = hard error (missing repo or malformed manifest)
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

EXIT_OK = 0
EXIT_DRIFT = 1
EXIT_ERROR = 2

DEFAULT_ALCHEMICAL_ROOT = Path.home() / "Projects" / "Alchemical3D"
DEFAULT_PLUGINS_ROOT = Path.home() / ".gemini" / "config" / "plugins"

_PYPROJECT_VER_RE = re.compile(r'^\s*version\s*=\s*"([^"]+)"', re.MULTILINE)


def _read_json(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except (OSError, json.JSONDecodeError):
        return None


def _read_pyproject_version(path: Path) -> str | None:
    if not path.is_file():
        return None
    try:
        m = _PYPROJECT_VER_RE.search(path.read_text(encoding="utf-8"))
        return m.group(1).strip() if m else None
    except OSError:
        return None


def _git_head_sha(repo: Path) -> str | None:
    if not (repo / ".git").exists():
        return None
    p = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "--short=12", "HEAD"],
        capture_output=True, text=True, timeout=10, check=False,
    )
    return p.stdout.strip() if p.returncode == 0 and p.stdout.strip() else None


def check_package_parity(
    *,
    name: str,
    repo: Path,
    installed_plugin_dir: Path,
    manifest_filename: str,
    site_docs: list[Path],
) -> dict[str, Any]:
    findings: list[str] = []
    if not repo.is_dir():
        return {"package": name, "status": "error", "findings": [f"Missing source repo: {repo}"]}

    plugin_json = _read_json(repo / "plugin" / "plugin.json") or {}
    server_json = _read_json(repo / "server.json") or {}
    repo_ver = str(plugin_json.get("version") or "").strip()
    server_ver = str(server_json.get("version") or "").strip()
    pyproj_ver = _read_pyproject_version(repo / "pyproject.toml") or ""
    head_sha = _git_head_sha(repo)

    if not repo_ver:
        findings.append(f"{name}: missing version in plugin/plugin.json")
    if server_ver and repo_ver and server_ver != repo_ver:
        findings.append(f"{name}: server.json version ({server_ver}) != plugin.json ({repo_ver})")
    if pyproj_ver and repo_ver and pyproj_ver != repo_ver:
        findings.append(f"{name}: pyproject.toml version ({pyproj_ver}) != plugin.json ({repo_ver})")

    inst_manifest = _read_json(installed_plugin_dir / manifest_filename)
    inst_ver = str((inst_manifest or {}).get("version") or "").strip()
    inst_sha = str((inst_manifest or {}).get("git_sha") or "").strip()
    if inst_manifest is None:
        findings.append(f"{name}: installed plugin manifest missing ({installed_plugin_dir / manifest_filename})")
    else:
        if repo_ver and inst_ver != repo_ver:
            findings.append(f"{name}: installed plugin version ({inst_ver or '?'}) != repo ({repo_ver})")
        if head_sha and inst_sha:
            # Match prefix cleanly (short sha lengths can vary between 7 and 12)
            min_len = min(len(head_sha), len(inst_sha))
            if head_sha[:min_len] != inst_sha[:min_len]:
                findings.append(f"{name}: installed plugin git_sha ({inst_sha}) != repo HEAD ({head_sha})")

    expected_tag = f"r{repo_ver}" if repo_ver else ""
    site_checked: list[str] = []
    for doc in site_docs:
        if not doc.is_file():
            findings.append(f"{name}: website doc missing ({doc.name})")
            continue
        site_checked.append(doc.name)
        if expected_tag:
            text = doc.read_text(encoding="utf-8", errors="ignore")
            if expected_tag not in text:
                findings.append(f"{name}: website {doc.name} missing expected release tag '{expected_tag}'")

    return {
        "package": name,
        "status": "drift" if findings else "ok",
        "repo_version": repo_ver or None,
        "repo_head_sha": head_sha,
        "installed_version": inst_ver or None,
        "installed_sha": inst_sha or None,
        "site_docs_checked": site_checked,
        "findings": findings,
    }


def run_parity_check(
    *,
    alchemical_root: Path = DEFAULT_ALCHEMICAL_ROOT,
    plugins_root: Path = DEFAULT_PLUGINS_ROOT,
) -> dict[str, Any]:
    site_docs_root = alchemical_root / "alchemical-3d.github.io" / "docs"
    checks = [
        check_package_parity(
            name="Apprentice",
            repo=alchemical_root / "Apprentice",
            installed_plugin_dir=plugins_root / "apprentice",
            manifest_filename=".apprentice-manifest.json",
            site_docs=[
                site_docs_root / "index.md",
                site_docs_root / "ai" / "index.md",
                site_docs_root / "ai" / "apprentice.md",
            ],
        ),
        check_package_parity(
            name="Homunculus",
            repo=alchemical_root / "Homunculus",
            installed_plugin_dir=plugins_root / "homunculus",
            manifest_filename=".homunculus-manifest.json",
            site_docs=[
                site_docs_root / "index.md",
                site_docs_root / "ai" / "index.md",
                site_docs_root / "ai" / "homunculus.md",
            ],
        ),
    ]
    all_findings = [f for c in checks for f in c.get("findings") or []]
    has_err = any(c.get("status") == "error" for c in checks)
    rc = EXIT_ERROR if has_err else (EXIT_DRIFT if all_findings else EXIT_OK)
    return {
        "status": "error" if has_err else ("drift" if all_findings else "ok"),
        "exit_code": rc,
        "finding_count": len(all_findings),
        "findings": all_findings,
        "packages": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check Apprentice & Homunculus release parity across repo, plugin, and website.")
    parser.add_argument("--alchemical-root", default=str(DEFAULT_ALCHEMICAL_ROOT))
    parser.add_argument("--plugins-root", default=str(DEFAULT_PLUGINS_ROOT))
    parser.add_argument("--format", choices=("summary", "json"), default="summary")
    args = parser.parse_args(argv)

    res = run_parity_check(
        alchemical_root=Path(args.alchemical_root).expanduser().resolve(),
        plugins_root=Path(args.plugins_root).expanduser().resolve(),
    )
    if args.format == "json":
        print(json.dumps(res, indent=2))
    else:
        if res["exit_code"] == EXIT_OK:
            vers = ", ".join(f"{p['package']}={p['repo_version']}@{str(p['repo_head_sha'])[:7]}" for p in res["packages"])
            print(f"[PARITY OK] {vers} (repo == plugin == website)")
        else:
            print(f"[PARITY {res['status'].upper()}] {res['finding_count']} finding(s):")
            for item in res["findings"]:
                print(f"  - {item}")
    return int(res["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
