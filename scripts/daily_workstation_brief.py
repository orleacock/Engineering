#!/usr/bin/env python3
"""Daily Workstation + Multi-Repo + Memory Health Digest (0 Cloud Quota, 0-GPU).

Runs strictly read-only checks across:
  1. Multi-repo Git health (Engineering + Alchemical3D/*)
  2. Apprentice Headless CLI (`apprentice batch --gpu-policy off`) CPU AST/JSON/secret checks on dirty repos
  3. Homunculus dynamic memory structural audit (`homunculus memory audit`; `--weekly` adds `weekly_cleanup --dry-run`)

Writes an atomic, secret-redacted Markdown briefing for Obsidian (`memory/Briefings/Daily_Brief.md`)
and optionally sends a desktop notification (`notify-send`) ONLY when findings/errors occur (`rc != 0`).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_ERROR = 2

DEFAULT_PROJECTS_ROOT = Path.home() / "Projects"
DEFAULT_ENGINEERING_ROOT = DEFAULT_PROJECTS_ROOT / "Engineering"
DEFAULT_ALCHEMICAL_ROOT = DEFAULT_PROJECTS_ROOT / "Alchemical3D"
DEFAULT_MEMORY_ROOT = DEFAULT_ENGINEERING_ROOT / "memory"
DEFAULT_OUTPUT_PATH = DEFAULT_MEMORY_ROOT / "Briefings" / "Daily_Brief.md"
DEFAULT_HOMUNCULUS_ROOT = Path.home() / ".gemini" / "config" / "plugins" / "homunculus"


def resolve_apprentice_root(explicit: str | None = None) -> Path | None:
    """Resolve Apprentice root safely without mutating the live installed plugin."""
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit).expanduser())
    env_root = (os.environ.get("APPRENTICE_CLI_ROOT") or "").strip()
    if env_root:
        candidates.append(Path(env_root).expanduser())
    # Prefer repo checkout when headless CLI module is present; fallback to installed plugin.
    candidates.extend([
        DEFAULT_ALCHEMICAL_ROOT / "Apprentice",
        Path.home() / ".gemini" / "config" / "plugins" / "apprentice",
    ])
    for cand in candidates:
        if (cand / "apprentice" / "cli_batch.py").is_file():
            return cand.resolve()
    for cand in candidates:
        if (cand / "apprentice" / "__main__.py").is_file():
            return cand.resolve()
    return None


def discover_git_repos(engineering_root: Path, alchemical_root: Path) -> list[Path]:
    repos: list[Path] = []
    if (engineering_root / ".git").exists():
        repos.append(engineering_root)
    if alchemical_root.is_dir():
        for child in sorted(alchemical_root.iterdir(), key=lambda p: p.name.lower()):
            if child.is_dir() and not child.is_symlink() and (child / ".git").exists():
                repos.append(child)
    return repos


def inspect_git_repo(repo: Path) -> dict[str, Any]:
    """Read-only git branch, dirty count, and ahead/behind inspection."""
    def _git(*args: str) -> tuple[int, str]:
        p = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True, text=True, timeout=15, check=False,
        )
        return p.returncode, p.stdout.strip()

    rc_b, branch = _git("branch", "--show-current")
    if rc_b != 0 or not branch:
        _, branch = _git("rev-parse", "--short", "HEAD")
        branch = f"detached@{branch}" if branch else "unknown"

    rc_s, st_out = _git("status", "--short")
    dirty_lines = [ln for ln in st_out.splitlines() if ln.strip()] if rc_s == 0 else []

    ahead, behind = 0, 0
    rc_ab, ab_out = _git("rev-list", "--left-right", "--count", "@{u}...HEAD")
    if rc_ab == 0 and ab_out:
        parts = ab_out.split()
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            behind, ahead = int(parts[0]), int(parts[1])

    return {
        "name": repo.name,
        "path": str(repo),
        "branch": branch,
        "dirty_count": len(dirty_lines),
        "dirty_sample": dirty_lines[:8],
        "ahead": ahead,
        "behind": behind,
        "ok": rc_s == 0,
    }


def run_apprentice_batch_checks(
    apprentice_root: Path | None,
    dirty_repos: list[dict[str, Any]],
) -> dict[str, Any]:
    """Invoke `apprentice batch --gpu-policy off` (0 cloud quota, 0 GPU) for runtime + dirty repo CPU checks."""
    if apprentice_root is None or not (apprentice_root / "apprentice" / "cli_batch.py").is_file():
        return {
            "status": "error",
            "exit_code": EXIT_ERROR,
            "reason": "Apprentice headless CLI (`cli_batch.py`) not found.",
        }

    jobs: list[dict[str, Any]] = [
        {"id": "apprentice_status", "cmd": "status", "check": True, "require_gpu": False},
    ]
    for r in dirty_repos:
        jobs.append({
            "id": f"review_{r['name']}",
            "cmd": "review",
            "repo": r["path"],
            "include_git_diff": True,
            "focus": "",
        })

    manifest = json.dumps({"jobs": jobs})
    env = dict(os.environ)
    env["PYTHONPATH"] = str(apprentice_root)
    env["APPRENTICE_CLI_STRICT_EXIT"] = "1"

    p = subprocess.run(
        [
            sys.executable, "-B", "-m", "apprentice", "batch",
            "--manifest", "-", "--gpu-policy", "off",
            "--max-workers", "4", "--format", "json",
        ],
        input=manifest,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    try:
        parsed = json.loads(p.stdout) if p.stdout.strip() else {}
    except json.JSONDecodeError:
        parsed = {"status": "error", "reason": f"Non-JSON batch output (rc={p.returncode}): {p.stderr.strip()[:240]}"}
    parsed.setdefault("exit_code", p.returncode)
    return parsed


def run_homunculus_memory_check(
    memory_root: Path,
    homunculus_root: Path,
    *,
    include_weekly: bool = False,
) -> dict[str, Any]:
    """Run read-only Homunculus memory audit (and optional weekly_cleanup --dry-run on weekly cadence)."""
    if not (homunculus_root / "homunculus").is_dir():
        return {"status": "error", "reason": f"Homunculus runtime not found at {homunculus_root}"}

    env = dict(os.environ)
    env["PYTHONPATH"] = str(homunculus_root)

    def _run_mem(*args: str) -> dict[str, Any]:
        p = subprocess.run(
            [sys.executable, "-B", "-m", "homunculus", "memory", "--memory-root", str(memory_root), *args],
            env=env, capture_output=True, text=True, timeout=45, check=False,
        )
        try:
            data = json.loads(p.stdout) if p.stdout.strip() else {}
        except json.JSONDecodeError:
            data = {"status": "error", "reason": (p.stderr or p.stdout).strip()[:240]}
        data.setdefault("_rc", p.returncode)
        return data

    audit_res = _run_mem("audit")
    out: dict[str, Any] = {"audit": audit_res}
    if include_weekly:
        out["weekly_cleanup"] = _run_mem("weekly-cleanup", "--dry-run")
    return out


def render_brief_markdown(
    *,
    timestamp: str,
    repos: list[dict[str, Any]],
    batch_res: dict[str, Any],
    mem_res: dict[str, Any],
    overall_rc: int,
    include_weekly: bool,
) -> str:
    dirty = [r for r in repos if r["dirty_count"] > 0]
    unpushed = [r for r in repos if r["ahead"] > 0]
    behind = [r for r in repos if r["behind"] > 0]
    status_badge = "CLEAR" if overall_rc == EXIT_OK else ("ATTENTION" if overall_rc == EXIT_FINDINGS else "ERROR")

    lines = [
        "---",
        'title: "Daily Workstation Health Brief"',
        'type: "workstation-brief"',
        'compartment: "private"',
        f'generated_at: "{timestamp}"',
        f'status: "{status_badge}"',
        "---",
        "",
        f"# Workstation Health Brief — `{status_badge}` (`rc={overall_rc}`)",
        "",
        f"> Generated `{timestamp}` · Mode: **0-GPU / 0 Cloud Quota** · Cadence: `{'weekly' if include_weekly else 'daily'}`",
        "",
        "## 1. Multi-Repo Git Health",
        "",
        f"- **Scanned:** `{len(repos)}` repos · **Dirty:** `{len(dirty)}` · **Ahead (unpushed):** `{len(unpushed)}` · **Behind:** `{len(behind)}`",
        "",
        "| Repository | Branch | Dirty | Ahead | Behind |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    for r in repos:
        d_flag = f"**{r['dirty_count']}**" if r["dirty_count"] > 0 else "0"
        a_flag = f"**{r['ahead']}**" if r["ahead"] > 0 else "0"
        b_flag = f"**{r['behind']}**" if r["behind"] > 0 else "0"
        lines.append(f"| `{r['name']}` | `{r['branch']}` | {d_flag} | {a_flag} | {b_flag} |")

    if dirty:
        lines.extend(["", "### Dirty Worktree Summary", ""])
        for r in dirty:
            lines.append(f"- **`{r['name']}`** (`{r['dirty_count']}` item(s)):")
            for item in r["dirty_sample"]:
                lines.append(f"  - `{item}`")

    lines.extend(["", "## 2. Apprentice Headless CPU Checks (`--gpu-policy off`)", ""])
    b_status = batch_res.get("status", "unknown")
    b_counts = batch_res.get("counts") or {}
    lines.append(
        f"- **Batch Status:** `{b_status}` (exit `{batch_res.get('exit_code', '?')}`) · "
        f"Jobs: `{batch_res.get('jobs_total', 0)}` "
        f"(ok `{b_counts.get('ok', 0)}` · findings `{b_counts.get('findings', 0)}` · err `{b_counts.get('error', 0)}`)"
    )
    if batch_res.get("reason"):
        lines.append(f"- **Detail:** `{batch_res['reason']}`")
    for jr in batch_res.get("results") or []:
        if isinstance(jr, dict) and jr.get("exit_code", 0) != EXIT_OK:
            j_res = jr.get("result") if isinstance(jr.get("result"), dict) else {}
            cpu = j_res.get("cpu_checks") if isinstance(j_res.get("cpu_checks"), dict) else {}
            sec_hits = cpu.get("secret_hits") or []
            syn_errs = cpu.get("py_syntax_errors") or []
            detail = (
                f"syntax={len(syn_errs)}, secrets={len(sec_hits)}"
                if (syn_errs or sec_hits)
                else str(j_res.get("reason") or j_res.get("error") or jr.get("status"))
            )
            lines.append(f"  - **`{jr.get('id', '?')}`** (`rc={jr.get('exit_code')}`): `{detail}`")

    lines.extend(["", "## 3. Homunculus Memory Vault Health", ""])
    aud = mem_res.get("audit") or {}
    idx = aud.get("index") or {}
    lines.append(
        f"- **Audit:** `{aud.get('status', 'unknown')}` · "
        f"Errors: `{aud.get('error_count', '?')}` · Warnings: `{aud.get('warning_count', '?')}` · "
        f"Indexed: `{idx.get('files_indexed', '?')}` files / `{idx.get('chunks_indexed', '?')}` chunks"
    )
    if include_weekly and "weekly_cleanup" in mem_res:
        wk = mem_res["weekly_cleanup"] or {}
        lines.append(
            f"- **Weekly Cleanup (`--dry-run`):** week `{wk.get('current_week', '?')}` · "
            f"pending=`{wk.get('pending', '?')}` · changed=`{wk.get('changed_total', '?')}`"
        )

    lines.append("")
    return "\n".join(lines)


def write_brief_atomic(output_path: Path, content: str) -> tuple[bool, str | None]:
    """Atomically write brief with symlink and non-regular file guards (`0600` on POSIX)."""
    if os.path.lexists(output_path):
        lst = os.lstat(output_path)
        if stat.S_ISLNK(lst.st_mode) or not stat.S_ISREG(lst.st_mode):
            return False, f"Refusing symlink or non-regular output target: {output_path}"
    parent = output_path.parent
    if os.path.lexists(parent) and parent.is_symlink():
        return False, f"Refusing symlink output parent directory: {parent}"
    parent.mkdir(parents=True, exist_ok=True)

    fd: int | None = None
    tmp_path: Path | None = None
    try:
        fd, tmp_name = tempfile.mkstemp(prefix=".daily_brief_", suffix=".tmp", dir=str(parent))
        tmp_path = Path(tmp_name)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fd = None
            fh.write(content)
            fh.flush()
            os.fsync(fh.fileno())
        if os.path.lexists(output_path):
            lst2 = os.lstat(output_path)
            if stat.S_ISLNK(lst2.st_mode) or not stat.S_ISREG(lst2.st_mode):
                raise OSError(f"Refusing symlink/non-regular target: {output_path}")
        os.replace(str(tmp_path), str(output_path))
        tmp_path = None
        return True, None
    except OSError as exc:
        return False, str(exc)
    finally:
        if fd is not None:
            try:
                os.close(fd)
            except OSError:
                pass
        if tmp_path is not None:
            try:
                tmp_path.unlink(missing_ok=True)
            except OSError:
                pass


def maybe_notify(overall_rc: int, summary_msg: str, *, enabled: bool) -> None:
    """Send desktop notification only on findings/errors when a GUI session & notify-send exist."""
    if not enabled or overall_rc == EXIT_OK:
        return
    if not shutil.which("notify-send"):
        return
    if not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY") or os.environ.get("DBUS_SESSION_BUS_ADDRESS")):
        return
    urgency = "critical" if overall_rc == EXIT_ERROR else "normal"
    title = "Workstation Health: ERROR" if overall_rc == EXIT_ERROR else "Workstation Health: Attention Needed"
    subprocess.run(
        ["notify-send", "-u", urgency, title, summary_msg],
        capture_output=True, timeout=5, check=False,
    )


def run_brief(args: argparse.Namespace) -> int:
    eng_root = Path(args.engineering_root).expanduser().resolve()
    alc_root = Path(args.alchemical_root).expanduser().resolve()
    mem_root = Path(args.memory_root).expanduser().resolve()
    hom_root = Path(args.homunculus_root).expanduser().resolve()
    out_path = Path(args.output).expanduser()
    app_root = resolve_apprentice_root(args.apprentice_root)

    repos = [inspect_git_repo(r) for r in discover_git_repos(eng_root, alc_root)]
    dirty_repos = [r for r in repos if r["dirty_count"] > 0]
    batch_res = run_apprentice_batch_checks(app_root, dirty_repos)
    mem_res = run_homunculus_memory_check(mem_root, hom_root, include_weekly=bool(args.weekly))

    rcs = [EXIT_OK]
    if any(not r["ok"] for r in repos):
        rcs.append(EXIT_ERROR)
    elif dirty_repos or any(r["ahead"] > 0 or r["behind"] > 0 for r in repos):
        rcs.append(EXIT_FINDINGS)

    b_rc = batch_res.get("exit_code")
    if isinstance(b_rc, int) and not isinstance(b_rc, bool) and b_rc in {EXIT_OK, EXIT_FINDINGS, EXIT_ERROR}:
        rcs.append(b_rc)
    else:
        rcs.append(EXIT_ERROR)

    aud = mem_res.get("audit") or {}
    if aud.get("status") != "ok" or int(aud.get("error_count") or 0) > 0:
        rcs.append(EXIT_ERROR)
    elif int(aud.get("warning_count") or 0) > 0:
        rcs.append(EXIT_FINDINGS)

    overall_rc = max(rcs)
    ts = dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    md = render_brief_markdown(
        timestamp=ts,
        repos=repos,
        batch_res=batch_res,
        mem_res=mem_res,
        overall_rc=overall_rc,
        include_weekly=bool(args.weekly),
    )

    if args.dry_run:
        print(md)
        return overall_rc

    ok, err = write_brief_atomic(out_path, md)
    if not ok:
        sys.stderr.write(f"daily_workstation_brief: failed writing {out_path}: {err}\n")
        return EXIT_ERROR

    msg = f"{len(dirty_repos)} dirty repo(s), batch={batch_res.get('status')}, memory={aud.get('status')} -> {out_path.name}"
    maybe_notify(overall_rc, msg, enabled=not args.no_notify)
    if not args.quiet:
        print(f"[daily_workstation_brief] rc={overall_rc} | {msg}")
    return overall_rc


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Daily Workstation + Multi-Repo + Memory Health Brief (0-GPU / 0 Cloud Quota)")
    p.add_argument("--engineering-root", default=str(DEFAULT_ENGINEERING_ROOT))
    p.add_argument("--alchemical-root", default=str(DEFAULT_ALCHEMICAL_ROOT))
    p.add_argument("--memory-root", default=str(DEFAULT_MEMORY_ROOT))
    p.add_argument("--homunculus-root", default=str(DEFAULT_HOMUNCULUS_ROOT))
    p.add_argument("--apprentice-root", default=None)
    p.add_argument("--output", default=str(DEFAULT_OUTPUT_PATH))
    p.add_argument("--weekly", action="store_true", help="Include weekly_cleanup --dry-run (intended for Sunday timer).")
    p.add_argument("--dry-run", action="store_true", help="Print Markdown brief to stdout without writing disk.")
    p.add_argument("--no-notify", action="store_true", help="Disable desktop notify-send.")
    p.add_argument("--quiet", action="store_true", help="Suppress stdout summary line.")
    return p


def main(argv: list[str] | None = None) -> int:
    return run_brief(build_parser().parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
