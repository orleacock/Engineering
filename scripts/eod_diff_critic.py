#!/usr/bin/env python3
"""End-of-Day / On-Demand Local GPU Dirty-Diff Critic (0 Cloud Quota).

Scans workstation Git repositories (`Engineering` + `Alchemical3D/*`).
- If all repos are clean: exits 0 immediately with 0 GPU work.
- If any repo has dirty changes: runs `apprentice batch` (`review --focus gpu+validators`
  or `--focus gpu+tests+validators`) on the local Arc Pro B60 and writes an atomic,
  secret-redacted Markdown review report to `memory/Briefings/Nightly_Review.md`.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import daily_workstation_brief as dwb

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_ERROR = 2

DEFAULT_OUTPUT_PATH = dwb.DEFAULT_MEMORY_ROOT / "Briefings" / "Nightly_Review.md"
CODE_EXTS = {
    ".py", ".sh", ".bash", ".json", ".toml", ".yaml", ".yml",
    ".js", ".ts", ".css", ".html", ".md", ".cfg", ".ini", ".service", ".timer", ".rules",
}


def has_reviewable_changes(repo_info: dict[str, Any]) -> bool:
    """Return True if a dirty repo has at least one text/code/doc change worth reviewing."""
    if int(repo_info.get("dirty_count") or 0) <= 0:
        return False
    sample = repo_info.get("dirty_sample") or []
    if not sample:
        return True
    for line in sample:
        rel = str(line).strip()
        if " " in rel:
            rel = rel.split(None, 1)[-1].strip()
        if rel.endswith("/") or Path(rel).suffix.lower() in CODE_EXTS:
            return True
    return False


def run_eod_batch(
    apprentice_root: Path | None,
    dirty_repos: list[dict[str, Any]],
    *,
    focus: str = "gpu+validators",
    gpu_policy: str = "auto",
    timeout_s: int = 240,
) -> dict[str, Any]:
    if not dirty_repos:
        return {"status": "clean", "exit_code": EXIT_OK, "jobs_total": 0, "results": []}
    if apprentice_root is None or not (apprentice_root / "apprentice" / "cli_batch.py").is_file():
        return {"status": "error", "exit_code": EXIT_ERROR, "reason": "Apprentice headless CLI not found."}

    jobs: list[dict[str, Any]] = [
        {"id": "gpu_status", "cmd": "status", "check": True, "require_gpu": gpu_policy == "require"},
    ]
    for r in dirty_repos:
        jobs.append({
            "id": f"critic_{r['name']}",
            "cmd": "review",
            "repo": r["path"],
            "include_git_diff": True,
            "focus": focus,
        })

    manifest = json.dumps({"jobs": jobs})
    env = dict(os.environ)
    env["PYTHONPATH"] = str(apprentice_root)
    env["APPRENTICE_CLI_STRICT_EXIT"] = "1"

    p = subprocess.run(
        [
            sys.executable, "-B", "-m", "apprentice", "batch",
            "--manifest", "-", "--gpu-policy", gpu_policy,
            "--max-workers", "2", "--format", "json",
        ],
        input=manifest,
        env=env,
        capture_output=True,
        text=True,
        timeout=timeout_s,
        check=False,
    )
    try:
        parsed = json.loads(p.stdout) if p.stdout.strip() else {}
    except json.JSONDecodeError:
        parsed = {"status": "error", "reason": f"Non-JSON batch output (rc={p.returncode}): {p.stderr.strip()[:240]}"}
    parsed.setdefault("exit_code", p.returncode)
    return parsed


def render_nightly_markdown(
    *,
    timestamp: str,
    dirty_repos: list[dict[str, Any]],
    batch_res: dict[str, Any],
    focus: str,
    gpu_policy: str,
    overall_rc: int,
) -> str:
    badge = "CLEAR" if overall_rc == EXIT_OK else ("FINDINGS" if overall_rc == EXIT_FINDINGS else "ERROR")
    lines = [
        "---",
        'title: "Nightly / On-Demand Local Diff Critic"',
        'type: "workstation-review"',
        'compartment: "private"',
        f'generated_at: "{timestamp}"',
        f'status: "{badge}"',
        "---",
        "",
        f"# Local Diff Critic — `{badge}` (`rc={overall_rc}`)",
        "",
        f"> Generated `{timestamp}` · Focus: `{focus}` · GPU Policy: `{gpu_policy}` · **0 Cloud Quota**",
        "",
    ]
    if not dirty_repos:
        lines.append("- **All repositories clean.** Skipped local GPU diff review (`0` GPU work).")
        lines.append("")
        return "\n".join(lines)

    counts = batch_res.get("counts") or {}
    repo_names = ", ".join(f"`{r.get('name', '?')}`" for r in dirty_repos)
    lines.append(
        f"- **Dirty Repos Reviewed:** `{len(dirty_repos)}` ({repo_names}) · "
        f"Batch: `{batch_res.get('status', '?')}` "
        f"(ok `{counts.get('ok', 0)}` · findings `{counts.get('findings', 0)}` · err `{counts.get('error', 0)}`)"
    )
    if batch_res.get("reason"):
        lines.append(f"- **Error Detail:** `{batch_res['reason']}`")

    for jr in batch_res.get("results") or []:
        if not isinstance(jr, dict) or jr.get("id") == "gpu_status":
            continue
        j_id = jr.get("id", "?")
        j_rc = jr.get("exit_code", "?")
        j_res = jr.get("result") if isinstance(jr.get("result"), dict) else {}
        lines.extend(["", f"## `{j_id}` (`rc={j_rc}`)", ""])

        cpu = j_res.get("cpu_checks") if isinstance(j_res.get("cpu_checks"), dict) else {}
        if cpu:
            lines.append(
                f"- **CPU Checks:** ok=`{cpu.get('ok', '?')}` · "
                f"syntax_errs=`{len(cpu.get('py_syntax_errors') or [])}` · "
                f"json_errs=`{len(cpu.get('json_errors') or [])}` · "
                f"secrets=`{len(cpu.get('secret_hits') or [])}`"
            )

        val = j_res.get("validators") if isinstance(j_res.get("validators"), dict) else {}
        if val.get("results"):
            lines.append(f"- **Validators:** ok=`{val.get('ok', '?')}`")
            for vr in val["results"]:
                if isinstance(vr, dict):
                    v_stat = "PASS" if vr.get("ok") else "FAIL"
                    out_snip = str(vr.get("output") or vr.get("summary") or "").strip().splitlines()
                    first_line = out_snip[0][:140] if out_snip else ""
                    lines.append(f"  - `{vr.get('name', '?')}`: **{v_stat}** {f'— `{first_line}`' if first_line else ''}")

        gpu = j_res.get("gpu_review") if isinstance(j_res.get("gpu_review"), dict) else {}
        if gpu:
            lines.append(f"- **GPU Diff Critic:** `{gpu.get('status', '?')}` — {gpu.get('summary') or gpu.get('reason') or ''}")
            for f in gpu.get("findings") or []:
                if isinstance(f, dict):
                    lines.append(
                        f"  - **[{str(f.get('severity', 'warn')).upper()}]** "
                        f"`{f.get('file', '?')}:{f.get('start_line', '?')}` — {f.get('finding', '')}"
                    )

    lines.append("")
    return "\n".join(lines)


def run_eod(args: argparse.Namespace) -> int:
    eng_root = Path(args.engineering_root).expanduser().resolve()
    alc_root = Path(args.alchemical_root).expanduser().resolve()
    out_path = Path(args.output).expanduser()
    app_root = dwb.resolve_apprentice_root(args.apprentice_root)

    repos = [dwb.inspect_git_repo(r) for r in dwb.discover_git_repos(eng_root, alc_root)]
    dirty = [r for r in repos if has_reviewable_changes(r)]
    if not dirty and args.skip_if_clean:
        if not args.quiet:
            print("[eod_diff_critic] All repos clean; skipped.")
        return EXIT_OK

    gpu_policy = "require" if args.require_gpu else args.gpu_policy
    batch_res = run_eod_batch(
        app_root,
        dirty,
        focus=args.focus,
        gpu_policy=gpu_policy,
    )
    b_rc = batch_res.get("exit_code")
    overall_rc = b_rc if isinstance(b_rc, int) and not isinstance(b_rc, bool) and b_rc in {0, 1, 2} else EXIT_ERROR

    ts = dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    md = render_nightly_markdown(
        timestamp=ts,
        dirty_repos=dirty,
        batch_res=batch_res,
        focus=args.focus,
        gpu_policy=gpu_policy,
        overall_rc=overall_rc,
    )
    if args.dry_run:
        print(md)
        return overall_rc

    ok, err = dwb.write_brief_atomic(out_path, md)
    if not ok:
        sys.stderr.write(f"eod_diff_critic: failed writing {out_path}: {err}\n")
        return EXIT_ERROR

    msg = f"{len(dirty)} dirty repo(s), status={batch_res.get('status')} -> {out_path.name}"
    dwb.maybe_notify(overall_rc, msg, enabled=not args.no_notify)
    if not args.quiet:
        print(f"[eod_diff_critic] rc={overall_rc} | {msg}")
    return overall_rc


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="End-of-Day / On-Demand Local GPU Dirty-Diff Critic (0 Cloud Quota).")
    p.add_argument("--engineering-root", default=str(dwb.DEFAULT_ENGINEERING_ROOT))
    p.add_argument("--alchemical-root", default=str(dwb.DEFAULT_ALCHEMICAL_ROOT))
    p.add_argument("--apprentice-root", default=None)
    p.add_argument("--output", default=str(DEFAULT_OUTPUT_PATH))
    p.add_argument("--focus", default="gpu+validators", help="Apprentice review focus (e.g. gpu+validators, gpu+tests+validators).")
    p.add_argument("--gpu-policy", choices=("auto", "off", "require"), default="auto")
    p.add_argument("--require-gpu", action="store_true", help="Shorthand for --gpu-policy require.")
    p.add_argument("--skip-if-clean", action="store_true", help="Do not rewrite Nightly_Review.md when all repos are clean.")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--no-notify", action="store_true")
    p.add_argument("--quiet", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    return run_eod(build_parser().parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
