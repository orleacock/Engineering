#!/usr/bin/env python3
"""Daily Workstation + Multi-Repo + Memory + Hardware Health Digest (0 Cloud Quota).

Runs strictly read-only checks across:
  1. Multi-repo Git health (Engineering + Alchemical3D/*)
  2. Apprentice Headless CLI (`apprentice batch --gpu-policy off`) CPU AST/JSON/secret checks on dirty repos
  3. Homunculus dynamic memory structural audit (`homunculus memory audit`; `--weekly` adds `weekly_cleanup --dry-run`)
  4. Hardware Threat & Storage Sentinel (kernel log anomalies, sensors thermals/fans, Btrfs stats/scrub,
     root-generated SMART snapshot, journal retention + anomaly-only `apprentice digest --gpu-policy auto`)
  5. (`--weekly` / `--check-disk`) Read-only filesystem & cache bloat hygiene audit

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

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import check_release_parity as release_parity
import hardware_sentinel as hw_sentinel

DEFAULT_MODEL_DB_ROOT = Path("/run/media") / (os.environ.get("USER") or "orin") / "Cold_Storage" / "mod_lib"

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


def run_model_catalog_updates(
    *,
    model_db_script: Path,
    db_root: Path = DEFAULT_MODEL_DB_ROOT,
) -> dict[str, Any]:
    """Weekly read-only HuggingFace metadata update check (skips cleanly if Cold_Storage unmounted)."""
    if not (db_root / "CATALOG.json").is_file():
        return {"status": "skipped", "reason": f"Cold_Storage not mounted ({db_root})", "updates": [], "errors": []}
    if not model_db_script.is_file():
        return {"status": "error", "reason": f"model_db.py missing: {model_db_script}", "updates": [], "errors": []}

    p = subprocess.run(
        [sys.executable, "-B", str(model_db_script), "--root", str(db_root), "check-updates", "--only-updates", "--json"],
        capture_output=True, text=True, timeout=90, check=False,
    )
    try:
        parsed = json.loads(p.stdout) if p.stdout.strip() else {}
    except json.JSONDecodeError:
        return {"status": "error", "reason": (p.stderr or p.stdout).strip()[:240], "updates": [], "errors": []}

    results = parsed.get("results") if isinstance(parsed.get("results"), list) else []
    updates = [r for r in results if isinstance(r, dict) and r.get("status") not in ("UP-TO-DATE", "ERROR")]
    errors = [r for r in results if isinstance(r, dict) and r.get("status") == "ERROR"]
    status = "updates_available" if updates else ("warn" if errors else "up_to_date")
    return {
        "status": status,
        "checked_total": len(results),
        "updates": updates,
        "errors": errors,
    }


def render_brief_markdown(
    *,
    timestamp: str,
    repos: list[dict[str, Any]],
    batch_res: dict[str, Any],
    mem_res: dict[str, Any],
    overall_rc: int,
    include_weekly: bool,
    hw_res: dict[str, Any] | None = None,
    parity_res: dict[str, Any] | None = None,
    model_updates: dict[str, Any] | None = None,
) -> str:
    dirty = [r for r in repos if r["dirty_count"] > 0]
    unpushed = [r for r in repos if r["ahead"] > 0]
    behind = [r for r in repos if r["behind"] > 0]
    status_badge = "CLEAR" if overall_rc == EXIT_OK else ("ATTENTION" if overall_rc == EXIT_FINDINGS else "ERROR")
    digest_used = bool(((hw_res or {}).get("apprentice_digest") or {}).get("invoked"))
    mode_label = "0-GPU + Anomaly-Only Apprentice Digest / 0 Cloud Quota" if digest_used else "0-GPU / 0 Cloud Quota"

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
        f"> Generated `{timestamp}` · Mode: **{mode_label}** · Cadence: `{'weekly' if include_weekly else 'daily'}`",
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

    if isinstance(parity_res, dict):
        p_stat = str(parity_res.get("status") or "unknown").upper()
        pkg_bits = [
            f"{p.get('package')}={p.get('repo_version') or '?'}@{str(p.get('repo_head_sha') or '?')[:7]}"
            for p in (parity_res.get("packages") or [])
            if isinstance(p, dict)
        ]
        lines.append(f"- **Release Parity (Repo ↔ Plugin ↔ Website):** `{p_stat}` ({', '.join(pkg_bits)})")
        for pf in parity_res.get("findings") or []:
            lines.append(f"  - `{pf}`")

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

    if isinstance(hw_res, dict):
        lines.extend(["", "## 4. Hardware Threat & Storage Sentinel", ""])
        hw_sev = str(hw_res.get("severity") or "unknown").upper()
        kern = hw_res.get("kernel") or {}
        btrfs = hw_res.get("btrfs") or {}
        storage = hw_res.get("storage") or {}
        journal = hw_res.get("journal") or {}
        sensors = hw_res.get("sensors") or {}

        lines.append(
            f"- **Sentinel Status:** `{hw_sev}` · Anomalies: `{hw_res.get('anomaly_count', 0)}` · "
            f"Kernel (`{kern.get('since', '24h')}`): crit=`{kern.get('critical_count', 0)}` / "
            f"warn=`{kern.get('warning_count', 0)}` (benign suppressed: `{kern.get('suppressed_benign', 0)}`)"
        )
        lines.append(
            f"- **Btrfs Device Stats (`{btrfs.get('mount', '/')}`):** `{btrfs.get('severity', '?')}` "
            f"(total_errors=`{btrfs.get('total_errors', '?')}`) · "
            f"**Journal Retention:** `{journal.get('boots', '?')}` boot(s), "
            f"span=`{journal.get('span_hours', '?')}h`"
        )

        scrub = storage.get("btrfs_scrub") or {}
        svcs = storage.get("services") or {}
        if storage.get("present"):
            lines.append(
                f"- **SMART/Scrub Snapshot:** age=`{storage.get('age_hours', '?')}h` · "
                f"Btrfs scrub=`{scrub.get('status', '?')}` (last=`{scrub.get('last_scrub_at') or 'never'}`, "
                f"errs=`{scrub.get('total_errors', 0)}`) · "
                f"Units: smartd=`{svcs.get('smartd', '?')}`, "
                f"scrub=`{svcs.get('btrfs_scrub_timer', '?')}`, "
                f"paccache=`{svcs.get('paccache_timer', '?')}`"
            )
            drives = storage.get("drives") or []
            if drives:
                lines.extend([
                    "",
                    "| Drive | Model | Bus | SMART | Temp | Wear / Errors | Status |",
                    "| :--- | :--- | :---: | :---: | :---: | :--- | :---: |",
                ])
                for d in drives:
                    if d.get("standby"):
                        passed = "STANDBY"
                    elif d.get("smart_passed") is True:
                        passed = "PASS"
                    elif d.get("smart_passed") is False:
                        passed = "FAIL"
                    else:
                        passed = "?"
                    temp = f"{d['temperature_c']}°C" if d.get("temperature_c") is not None else "—"
                    metrics_bits: list[str] = []
                    if d.get("percentage_used") is not None:
                        metrics_bits.append(f"wear={d['percentage_used']}%")
                    if d.get("media_errors") is not None:
                        metrics_bits.append(f"media_err={d['media_errors']}")
                    if d.get("reallocated_sectors") is not None:
                        metrics_bits.append(f"realloc={d['reallocated_sectors']}")
                    if d.get("pending_sectors") is not None:
                        metrics_bits.append(f"pend={d['pending_sectors']}")
                    if d.get("udma_crc_errors") is not None and d["udma_crc_errors"] > 0:
                        metrics_bits.append(f"crc={d['udma_crc_errors']}")
                    metric_str = ", ".join(metrics_bits) if metrics_bits else "ok"
                    d_sev = str(d.get("severity") or "ok").upper()
                    lines.append(
                        f"| `{d.get('name', '?')}` | {d.get('model', '?')} | `{d.get('transport', '?')}` | "
                        f"`{passed}` | {temp} | `{metric_str}` | `{d_sev}` |"
                    )
        else:
            for f in storage.get("findings") or []:
                lines.append(f"- **Snapshot Notice:** `{f.get('message', '')}`")

        readings = sensors.get("readings") or []
        if readings:
            therm_bits = []
            for r in readings:
                bit = f"{r['component']}: {r['temp_c']}°C" if r.get("temp_c") is not None else r["component"]
                if r.get("vram_c") is not None:
                    bit += f" (mem {r['vram_c']}°C)"
                if r.get("fan_rpm") is not None:
                    bit += f" [{r['fan_rpm']} RPM]"
                therm_bits.append(bit)
            lines.append(f"- **Live Thermals:** {' · '.join(therm_bits)}")

        # List concrete hardware/storage findings
        all_hw_findings: list[str] = []
        for item in kern.get("critical") or []:
            all_hw_findings.append(f"[CRIT x{item['count']}] `{item['message']}`")
        for item in kern.get("warnings") or []:
            all_hw_findings.append(f"[WARN x{item['count']}] `{item['message']}`")
        for src in (sensors.get("findings") or [], storage.get("findings") or [], journal.get("findings") or []):
            for f in src:
                all_hw_findings.append(f"[{str(f.get('severity', 'warn')).upper()}] `{f.get('message', '')}`")
        if all_hw_findings:
            lines.extend(["", "### Active Hardware / Storage Anomalies", ""])
            for af in all_hw_findings[:20]:
                lines.append(f"- {af}")

        dig = hw_res.get("apprentice_digest") or {}
        if dig.get("invoked") and dig.get("digest"):
            lines.extend([
                "",
                f"### Apprentice Anomaly Triage (`{dig.get('mode', 'auto')}`)",
                "",
                dig["digest"],
            ])

        disk = hw_res.get("disk_hygiene")
        if isinstance(disk, dict):
            lines.extend(["", "## 5. Weekly Disk & Cache Hygiene (Read-Only)", ""])
            fs_list = disk.get("filesystems") or []
            if fs_list:
                lines.extend([
                    "| Mount | Used | Free | Total | Use% |",
                    "| :--- | :---: | :---: | :---: | :---: |",
                ])
                for fs in fs_list:
                    lines.append(
                        f"| `{fs['mount']}` | {fs['used_gib']} GiB | {fs['free_gib']} GiB | "
                        f"{fs['total_gib']} GiB | **{fs['used_pct']}%** |"
                    )
            caches = disk.get("caches") or {}
            lines.append(
                f"- **Caches:** pacman=`{caches.get('pacman_pkg_gib', '?')} GiB` "
                f"(stale `download-*`: `{caches.get('pacman_stale_download_dirs', 0)}`) · "
                f"`~/.cache`=`{caches.get('user_cache_gib', '?')} GiB` · "
                f"apprentice staging=`{caches.get('apprentice_staging_mib', '?')} MiB` · "
                f"gmail attachments=`{caches.get('gmail_attachments_mib', '?')} MiB` · "
                f"`/tmp/homunculus_*`=`{caches.get('tmp_homunculus_mib', '?')} MiB`"
            )
            for df in disk.get("findings") or []:
                lines.append(f"  - [{str(df.get('severity', 'warn')).upper()}] `{df.get('message', '')}`")

    if isinstance(model_updates, dict):
        lines.extend(["", "## 6. Weekly Model Catalog Updates (Read-Only)", ""])
        m_stat = model_updates.get("status", "unknown")
        if m_stat == "skipped":
            lines.append(f"- **Status:** `SKIPPED` — `{model_updates.get('reason', 'Cold_Storage not mounted')}`")
        elif m_stat == "error":
            lines.append(f"- **Status:** `ERROR` — `{model_updates.get('reason', 'check-updates failed')}`")
        else:
            ups = model_updates.get("updates") or []
            errs = model_updates.get("errors") or []
            lines.append(
                f"- **Status:** `{m_stat}` · Checked: `{model_updates.get('checked_total', 0)}` · "
                f"Updates: `{len(ups)}` · Errors: `{len(errs)}`"
            )
            for u in ups[:12]:
                lines.append(
                    f"  - **`{u.get('id', '?')}`** (`{u.get('status', '?')}`, HF modified `{u.get('last_modified', '?')}`)"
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
    parity_res = release_parity.run_parity_check(alchemical_root=alc_root)
    mem_res = run_homunculus_memory_check(mem_root, hom_root, include_weekly=bool(args.weekly))
    hw_res = hw_sentinel.run_hardware_sentinel(
        since="7 days ago" if args.weekly else "24 hours ago",
        smart_snapshot_path=Path(args.smart_snapshot),
        apprentice_root=app_root,
        gpu_policy=args.hw_gpu_policy,
        include_disk_hygiene=bool(args.weekly or args.check_disk),
    )
    model_updates = (
        run_model_catalog_updates(model_db_script=eng_root / "scripts" / "model_db.py")
        if ((args.weekly or args.check_models) and not args.no_model_updates)
        else None
    )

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

    p_rc = parity_res.get("exit_code")
    if isinstance(p_rc, int) and p_rc in {EXIT_OK, EXIT_FINDINGS, EXIT_ERROR}:
        rcs.append(p_rc)

    aud = mem_res.get("audit") or {}
    if aud.get("status") != "ok" or int(aud.get("error_count") or 0) > 0:
        rcs.append(EXIT_ERROR)
    elif int(aud.get("warning_count") or 0) > 0:
        rcs.append(EXIT_FINDINGS)

    hw_rc = hw_res.get("exit_code")
    if isinstance(hw_rc, int) and not isinstance(hw_rc, bool) and hw_rc in {EXIT_OK, EXIT_FINDINGS, EXIT_ERROR}:
        rcs.append(hw_rc)
    else:
        rcs.append(EXIT_ERROR)

    overall_rc = max(rcs)
    ts = dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    md = render_brief_markdown(
        timestamp=ts,
        repos=repos,
        batch_res=batch_res,
        mem_res=mem_res,
        overall_rc=overall_rc,
        include_weekly=bool(args.weekly),
        hw_res=hw_res,
        parity_res=parity_res,
        model_updates=model_updates,
    )

    if args.dry_run:
        print(md)
        return overall_rc

    ok, err = write_brief_atomic(out_path, md)
    if not ok:
        sys.stderr.write(f"daily_workstation_brief: failed writing {out_path}: {err}\n")
        return EXIT_ERROR

    msg = (
        f"{len(dirty_repos)} dirty repo(s), batch={batch_res.get('status')}, "
        f"memory={aud.get('status')}, hw={hw_res.get('severity')} -> {out_path.name}"
    )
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
    p.add_argument("--weekly", action="store_true", help="Include weekly_cleanup --dry-run, disk/cache hygiene, and model updates (Sunday timer).")
    p.add_argument("--check-disk", action="store_true", help="Include read-only disk & cache bloat hygiene audit on daily run.")
    p.add_argument("--check-models", action="store_true", help="Include read-only HuggingFace model catalog update check (if Cold_Storage mounted).")
    p.add_argument("--no-model-updates", action="store_true", help="Skip HuggingFace model catalog update check even on --weekly.")
    p.add_argument("--smart-snapshot", default=str(hw_sentinel.DEFAULT_SMART_SNAPSHOT), help="Path to root-generated SMART/scrub JSON snapshot.")
    p.add_argument("--hw-gpu-policy", choices=("auto", "off"), default="auto", help="Apprentice digest GPU policy when hardware anomalies appear.")
    p.add_argument("--dry-run", action="store_true", help="Print Markdown brief to stdout without writing disk.")
    p.add_argument("--no-notify", action="store_true", help="Disable desktop notify-send.")
    p.add_argument("--quiet", action="store_true", help="Suppress stdout summary line.")
    return p


def main(argv: list[str] | None = None) -> int:
    return run_brief(build_parser().parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
