#!/usr/bin/env python3
"""Read-only Workstation Hardware Threat, Storage & Disk Hygiene Sentinel.

Pure Python 3.10+ standard library. Designed to run unprivileged as `orin`
(invoked by `daily_workstation_brief.py` or standalone):
  - Collects kernel warning/error deltas (`journalctl -k`), stripping documented
    benign workstation noise and elevating real hardware/storage/GPU/OOM threats.
  - Parses `sensors -j` live thermals & fan speeds (CPU, Arc Pro B60, RX 9070 XT, NVMe).
  - Checks live Btrfs device I/O & corruption counters (`btrfs device stats`).
  - Reads the root-generated SMART + Btrfs scrub snapshot (`/var/lib/orin-hw-health/storage_health.json`).
  - Checks systemd journal retention span (guarding against 50M-style cap exhaustion).
  - (Weekly / `--check-disk`) Performs read-only filesystem & cache bloat hygiene audit.
  - **Anomaly-Only Apprentice Triage:** Invokes `apprentice digest --gpu-policy auto`
    ONLY when hardware/kernel/storage anomalies are detected (0 GPU on healthy days).
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_ERROR = 2

DEFAULT_SMART_SNAPSHOT = Path("/var/lib/orin-hw-health/storage_health.json")
DEFAULT_BTRFS_MOUNT = "/home/orin"
MAX_SNAPSHOT_BYTES = 512 * 1024
MAX_DIGEST_PAYLOAD_BYTES = 48 * 1024  # Safely under apprentice digest's 128 KiB limit

SNAPSHOT_STALE_HOURS = 48.0
SCRUB_STALE_DAYS = 35.0
JOURNAL_MIN_SPAN_HOURS = 36.0

# Thermal & fan thresholds (verified against workstation sensors -j layout)
CPU_TCTL_WARN_C = 88.0
CPU_TCTL_CRIT_C = 95.0
B60_MCTRL_WARN_C = 80.0
B60_MCTRL_CRIT_C = 92.0
B60_VRAM_WARN_C = 90.0
B60_VRAM_CRIT_C = 100.0
B60_FAN_STALL_TEMP_C = 65.0
RX9070_JUNCTION_WARN_C = 95.0
RX9070_JUNCTION_CRIT_C = 105.0
RX9070_MEM_WARN_C = 95.0
RX9070_MEM_CRIT_C = 104.0
NVME_COMP_WARN_C = 70.0
NVME_COMP_CRIT_C = 80.0

# Disk & cache read-only hygiene thresholds
DISK_WARN_PCT = 80.0
DISK_CRIT_PCT = 90.0
PACMAN_CACHE_WARN_GIB = 10.0
USER_CACHE_WARN_GIB = 10.0
GMAIL_ATTACH_WARN_MIB = 50.0
APPRENTICE_STAGING_WARN_MIB = 100.0

# Documented, empirically observed benign kernel log signatures on this workstation.
# Kept explicit and narrow so genuine faults are never masked.
BENIGN_KERNEL_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\[UFW BLOCK\]"),
    re.compile(r"amdgpu [0-9a-fA-F:.]+: \[drm\] \*ERROR\* Unsupported screen format RA24 little-endian"),
    re.compile(r"amdgpu: Overdrive is enabled, please disable it before reporting"),
    re.compile(r"amdgpu [0-9a-fA-F:.]+: VM memory stats for proc .* is non-zero when fini"),
    re.compile(r"virt/tdx: TDX not supported by the host platform"),
    re.compile(r"Bluetooth: hci0: HCI LE Coded PHY feature bit is set"),
    re.compile(r"block nvme\d+n\d+: No UUID available providing old NGUID"),
    re.compile(r"ata5: failed to resume link \(SControl 0\)"),
    re.compile(r"Optimal transfer size \d+ bytes not a multiple of preferred minimum block size"),
    re.compile(r"uses wireless extensions which will stop working for Wi-Fi 7"),
    re.compile(r"ACPI: \\: failed to evaluate _DSM "),
    re.compile(r"usb \d+-\d+: \d+:\d+: cannot get freq at ep 0x"),
)

# High-severity hardware fault signatures that escalate directly to `critical`
CRITICAL_KERNEL_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\bmce:|Machine check events|Hardware Error", re.IGNORECASE),
    re.compile(r"\bEDAC\b.*(?:CE|UE|error|fault)", re.IGNORECASE),
    re.compile(r"PCIe Bus Error|AER:.*(?:Uncorrected|Fatal|severity=Uncorrected)", re.IGNORECASE),
    re.compile(r"\bI/O error\b|blk_update_request|Buffer I/O error|critical medium error", re.IGNORECASE),
    re.compile(r"EXT4-fs error|BTRFS error|BTRFS critical|csum failed|corrupt leaf", re.IGNORECASE),
    re.compile(r"nvme\d+.*(?:I/O .* QID|Controller .* reset|timed out|Device not ready|failed to set APST)", re.IGNORECASE),
    re.compile(r"ata[1-46-9]\.\d+:.*(?:exception Emask|DRDY ERR|failed command|hard resetting link|CRC error)", re.IGNORECASE),
    re.compile(r"(?:amdgpu|xe) [0-9a-fA-F:.]+:.*(?:GPU reset|ring .* timeout|hang|wedged|VRAM .* error|ECC)", re.IGNORECASE),
    re.compile(r"Out of memory: Killed process|invoked oom-killer", re.IGNORECASE),
    re.compile(r"temperature above threshold|cpu clock throttled|thermal shutdown|critical temperature", re.IGNORECASE),
)

_JOURNAL_PREFIX_RE = re.compile(r"^\S+\s+\S+\s+kernel:\s*")
_BTRFS_STAT_RE = re.compile(r"\[[^\]]+\]\.(\w+)\s+(\d+)")
_BOOT_LINE_RE = re.compile(
    r"^\s*(-?\d+)\s+[0-9a-f]{32}\s+"
    r"([A-Z][a-z]{2}\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}\s+\S+)\s+"
    r"([A-Z][a-z]{2}\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2}\s+\S+)\s*$"
)


def _strip_kernel_prefix(line: str) -> str:
    return _JOURNAL_PREFIX_RE.sub("", line).strip()


def classify_kernel_lines(raw_lines: list[str]) -> dict[str, Any]:
    """Filter benign noise, deduplicate, and classify kernel log lines."""
    suppressed = 0
    crit_counts: Counter[str] = Counter()
    warn_counts: Counter[str] = Counter()

    for raw in raw_lines:
        msg = _strip_kernel_prefix(raw)
        if not msg or msg.startswith("-- "):
            continue
        if any(pat.search(msg) for pat in BENIGN_KERNEL_PATTERNS):
            suppressed += 1
            continue
        if any(pat.search(msg) for pat in CRITICAL_KERNEL_PATTERNS):
            crit_counts[msg] += 1
        else:
            warn_counts[msg] += 1

    critical = [{"count": c, "message": m} for m, c in crit_counts.most_common(25)]
    warnings = [{"count": c, "message": m} for m, c in warn_counts.most_common(25)]
    severity = "critical" if critical else ("warn" if warnings else "ok")
    return {
        "severity": severity,
        "suppressed_benign": suppressed,
        "critical_count": sum(crit_counts.values()),
        "warning_count": sum(warn_counts.values()),
        "critical": critical,
        "warnings": warnings,
    }


def collect_kernel_anomalies(since: str = "24 hours ago") -> dict[str, Any]:
    if not shutil.which("journalctl"):
        return {"severity": "warn", "error": "journalctl not found", "critical": [], "warnings": [], "suppressed_benign": 0, "critical_count": 0, "warning_count": 0}
    p = subprocess.run(
        ["journalctl", "-k", "--no-pager", "-p", "warning..emerg", "--since", since, "-o", "short-iso"],
        capture_output=True, text=True, timeout=20, check=False,
    )
    if p.returncode != 0 and not p.stdout.strip():
        # journalctl returns 0 even on empty output, so non-zero without output is an error
        return {"severity": "warn", "error": (p.stderr or "journalctl failed").strip()[:200], "critical": [], "warnings": [], "suppressed_benign": 0, "critical_count": 0, "warning_count": 0}
    res = classify_kernel_lines(p.stdout.splitlines())
    res["since"] = since
    return res


def parse_sensors_json(data: dict[str, Any]) -> dict[str, Any]:
    """Extract key workstation thermals/fans from `sensors -j` and detect faults."""
    readings: list[dict[str, Any]] = []
    findings: list[dict[str, str]] = []

    def _first_val(sub: Any, suffix: str = "_input") -> float | None:
        if not isinstance(sub, dict):
            return None
        for k, v in sub.items():
            if k.endswith(suffix) and isinstance(v, (int, float)):
                return float(v)
        return None

    for chip, body in sorted(data.items()):
        if not isinstance(body, dict):
            continue
        if chip.startswith("k10temp"):
            tctl = _first_val(body.get("Tctl"))
            if tctl is not None:
                readings.append({"component": "CPU (Ryzen Tctl)", "temp_c": round(tctl, 1), "fan_rpm": None})
                if tctl >= CPU_TCTL_CRIT_C:
                    findings.append({"severity": "critical", "message": f"CPU Tctl={tctl:.1f}C >= {CPU_TCTL_CRIT_C:.0f}C"})
                elif tctl >= CPU_TCTL_WARN_C:
                    findings.append({"severity": "warn", "message": f"CPU Tctl={tctl:.1f}C >= {CPU_TCTL_WARN_C:.0f}C"})
        elif chip.startswith("xe-"):
            mctrl = _first_val(body.get("mctrl"))
            vram = _first_val(body.get("vram"))
            fan = _first_val(body.get("fan1"))
            readings.append({
                "component": f"Intel Arc Pro B60 ({chip})",
                "temp_c": round(mctrl, 1) if mctrl is not None else (round(vram, 1) if vram is not None else None),
                "vram_c": round(vram, 1) if vram is not None else None,
                "fan_rpm": int(round(fan)) if fan is not None else None,
            })
            if mctrl is not None:
                if mctrl >= B60_MCTRL_CRIT_C:
                    findings.append({"severity": "critical", "message": f"Arc Pro B60 mctrl={mctrl:.1f}C >= {B60_MCTRL_CRIT_C:.0f}C"})
                elif mctrl >= B60_MCTRL_WARN_C:
                    findings.append({"severity": "warn", "message": f"Arc Pro B60 mctrl={mctrl:.1f}C >= {B60_MCTRL_WARN_C:.0f}C"})
                if fan is not None and fan <= 0 and mctrl >= B60_FAN_STALL_TEMP_C:
                    findings.append({"severity": "critical", "message": f"Arc Pro B60 fan1=0 RPM while mctrl={mctrl:.1f}C (possible fan stall)"})
            if vram is not None:
                if vram >= B60_VRAM_CRIT_C:
                    findings.append({"severity": "critical", "message": f"Arc Pro B60 VRAM={vram:.1f}C >= {B60_VRAM_CRIT_C:.0f}C"})
                elif vram >= B60_VRAM_WARN_C:
                    findings.append({"severity": "warn", "message": f"Arc Pro B60 VRAM={vram:.1f}C >= {B60_VRAM_WARN_C:.0f}C"})
        elif chip.startswith("amdgpu-"):
            junc = _first_val(body.get("junction"))
            mem = _first_val(body.get("mem"))
            edge = _first_val(body.get("edge"))
            fan = _first_val(body.get("fan1"))
            readings.append({
                "component": f"AMD RX 9070 XT ({chip})",
                "temp_c": round(junc, 1) if junc is not None else (round(edge, 1) if edge is not None else None),
                "vram_c": round(mem, 1) if mem is not None else None,
                "fan_rpm": int(round(fan)) if fan is not None else None,
            })
            if junc is not None:
                if junc >= RX9070_JUNCTION_CRIT_C:
                    findings.append({"severity": "critical", "message": f"RX 9070 XT junction={junc:.1f}C >= {RX9070_JUNCTION_CRIT_C:.0f}C"})
                elif junc >= RX9070_JUNCTION_WARN_C:
                    findings.append({"severity": "warn", "message": f"RX 9070 XT junction={junc:.1f}C >= {RX9070_JUNCTION_WARN_C:.0f}C"})
            if mem is not None:
                if mem >= RX9070_MEM_CRIT_C:
                    findings.append({"severity": "critical", "message": f"RX 9070 XT mem={mem:.1f}C >= {RX9070_MEM_CRIT_C:.0f}C"})
                elif mem >= RX9070_MEM_WARN_C:
                    findings.append({"severity": "warn", "message": f"RX 9070 XT mem={mem:.1f}C >= {RX9070_MEM_WARN_C:.0f}C"})
        elif chip.startswith("nvme-"):
            comp = _first_val(body.get("Composite"))
            if comp is not None:
                readings.append({"component": f"NVMe ({chip})", "temp_c": round(comp, 1), "fan_rpm": None})
                if comp >= NVME_COMP_CRIT_C:
                    findings.append({"severity": "critical", "message": f"{chip} Composite={comp:.1f}C >= {NVME_COMP_CRIT_C:.0f}C"})
                elif comp >= NVME_COMP_WARN_C:
                    findings.append({"severity": "warn", "message": f"{chip} Composite={comp:.1f}C >= {NVME_COMP_WARN_C:.0f}C"})

    sev = "critical" if any(f["severity"] == "critical" for f in findings) else ("warn" if findings else "ok")
    return {"severity": sev, "readings": readings, "findings": findings}


def collect_sensors_health() -> dict[str, Any]:
    if not shutil.which("sensors"):
        return {"severity": "warn", "readings": [], "findings": [{"severity": "warn", "message": "lm-sensors (`sensors`) not installed"}]}
    p = subprocess.run(["sensors", "-j"], capture_output=True, text=True, timeout=10, check=False)
    if not p.stdout.strip():
        return {"severity": "warn", "readings": [], "findings": [{"severity": "warn", "message": "sensors -j returned empty output"}]}
    try:
        data = json.loads(p.stdout)
    except json.JSONDecodeError:
        return {"severity": "warn", "readings": [], "findings": [{"severity": "warn", "message": "sensors -j output invalid JSON"}]}
    return parse_sensors_json(data)


def parse_btrfs_device_stats(raw: str, mount: str = DEFAULT_BTRFS_MOUNT) -> dict[str, Any]:
    counters: dict[str, int] = {}
    for key, val in _BTRFS_STAT_RE.findall(raw):
        counters[key] = counters.get(key, 0) + int(val)
    total = sum(counters.values())
    sev = "critical" if total > 0 else ("ok" if counters else "warn")
    return {"mount": mount, "severity": sev, "total_errors": total, "counters": counters}


def collect_btrfs_stats(mount: str = DEFAULT_BTRFS_MOUNT) -> dict[str, Any]:
    if not shutil.which("btrfs"):
        return {"mount": mount, "severity": "warn", "total_errors": 0, "counters": {}, "error": "btrfs CLI not installed"}
    p = subprocess.run(["btrfs", "device", "stats", mount], capture_output=True, text=True, timeout=10, check=False)
    if p.returncode != 0:
        return {"mount": mount, "severity": "warn", "total_errors": 0, "counters": {}, "error": (p.stderr or p.stdout).strip()[:200]}
    return parse_btrfs_device_stats(p.stdout, mount=mount)


def read_storage_snapshot(
    snapshot_path: Path = DEFAULT_SMART_SNAPSHOT,
    *,
    now_utc: dt.datetime | None = None,
) -> dict[str, Any]:
    """Read root-generated SMART + Btrfs scrub JSON snapshot safely."""
    now = now_utc or dt.datetime.now(dt.timezone.utc)
    if not os.path.lexists(snapshot_path):
        return {
            "present": False,
            "severity": "warn",
            "findings": [{"severity": "warn", "message": f"SMART/scrub snapshot missing ({snapshot_path}); run install_workstation_automation.sh"}],
            "drives": [],
            "btrfs_scrub": {},
            "services": {},
        }
    lst = os.lstat(snapshot_path)
    if stat.S_ISLNK(lst.st_mode) or not stat.S_ISREG(lst.st_mode):
        return {
            "present": False,
            "severity": "critical",
            "findings": [{"severity": "critical", "message": f"Refusing symlink/non-regular SMART snapshot: {snapshot_path}"}],
            "drives": [],
            "btrfs_scrub": {},
            "services": {},
        }
    if lst.st_size > MAX_SNAPSHOT_BYTES:
        return {
            "present": False,
            "severity": "warn",
            "findings": [{"severity": "warn", "message": f"SMART snapshot exceeds size cap ({lst.st_size} B)"}],
            "drives": [],
            "btrfs_scrub": {},
            "services": {},
        }
    try:
        data = json.loads(snapshot_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {
            "present": False,
            "severity": "warn",
            "findings": [{"severity": "warn", "message": f"Failed parsing SMART snapshot: {exc}"}],
            "drives": [],
            "btrfs_scrub": {},
            "services": {},
        }

    findings: list[dict[str, str]] = []
    gen_str = str(data.get("generated_at_utc") or "")
    age_hours: float | None = None
    if gen_str:
        try:
            gen_dt = dt.datetime.fromisoformat(gen_str.replace("Z", "+00:00"))
            if gen_dt.tzinfo is None:
                gen_dt = gen_dt.replace(tzinfo=dt.timezone.utc)
            age_hours = max(0.0, (now - gen_dt).total_seconds() / 3600.0)
            if age_hours > SNAPSHOT_STALE_HOURS:
                findings.append({"severity": "warn", "message": f"SMART snapshot stale ({age_hours:.1f}h old > {SNAPSHOT_STALE_HOURS:.0f}h)"})
        except ValueError:
            findings.append({"severity": "warn", "message": f"Unparseable snapshot timestamp: {gen_str}"})

    drives = data.get("drives") if isinstance(data.get("drives"), list) else []
    for d in drives:
        if not isinstance(d, dict):
            continue
        d_sev = str(d.get("severity") or "ok")
        for fmsg in d.get("findings") or []:
            findings.append({"severity": d_sev if d_sev in ("warn", "critical") else "warn", "message": f"{d.get('name', '?')} ({d.get('model', '?')}): {fmsg}"})

    scrub = data.get("btrfs_scrub") if isinstance(data.get("btrfs_scrub"), dict) else {}
    if int(scrub.get("total_errors") or 0) > 0:
        findings.append({"severity": "critical", "message": f"Btrfs scrub reported errors: {scrub.get('error_summary') or scrub.get('total_errors')}"})
    elif scrub.get("never_run"):
        findings.append({"severity": "warn", "message": "Btrfs scrub has never been run on / (monthly timer pending first run)"})
    elif scrub.get("last_scrub_at"):
        # e.g. "Thu Dec 17 11:20:01 2026"
        try:
            scrub_dt = dt.datetime.strptime(str(scrub["last_scrub_at"]), "%a %b %d %H:%M:%S %Y").replace(tzinfo=now.tzinfo)
            scrub_age_days = (now - scrub_dt).total_seconds() / 86400.0
            if scrub_age_days > SCRUB_STALE_DAYS:
                findings.append({"severity": "warn", "message": f"Last Btrfs scrub is {scrub_age_days:.0f} days old (> {SCRUB_STALE_DAYS:.0f}d)"})
        except ValueError:
            pass

    services = data.get("services") if isinstance(data.get("services"), dict) else {}
    if services.get("smartd") not in (None, "active"):
        findings.append({"severity": "warn", "message": f"smartd.service is {services.get('smartd')}"})
    if services.get("btrfs_scrub_timer") not in (None, "active"):
        findings.append({"severity": "warn", "message": f"btrfs-scrub@-.timer is {services.get('btrfs_scrub_timer')}"})
    if services.get("paccache_timer") not in (None, "active"):
        findings.append({"severity": "warn", "message": f"paccache.timer is {services.get('paccache_timer')}"})

    sev = "critical" if any(f["severity"] == "critical" for f in findings) else ("warn" if findings else "ok")
    return {
        "present": True,
        "generated_at_utc": gen_str,
        "age_hours": round(age_hours, 1) if age_hours is not None else None,
        "severity": sev,
        "findings": findings,
        "drives": drives,
        "btrfs_scrub": scrub,
        "services": services,
    }


def collect_journal_retention() -> dict[str, Any]:
    if not shutil.which("journalctl"):
        return {"severity": "warn", "boots": 0, "disk_usage": "unknown", "findings": []}
    p_u = subprocess.run(["journalctl", "--disk-usage"], capture_output=True, text=True, timeout=10, check=False)
    usage = (p_u.stdout or "").strip()
    p_b = subprocess.run(["journalctl", "--list-boots", "--no-pager"], capture_output=True, text=True, timeout=10, check=False)
    boots = [ln for ln in p_b.stdout.splitlines() if _BOOT_LINE_RE.match(ln)]
    findings: list[dict[str, str]] = []
    # Parse oldest & newest entry timestamps if possible
    span_hours: float | None = None
    if boots:
        m_first = _BOOT_LINE_RE.match(boots[0])
        m_last = _BOOT_LINE_RE.match(boots[-1])
        if m_first and m_last:
            # Strip trailing timezone abbreviation for deterministic parsing
            fmt = "%a %Y-%m-%d %H:%M:%S"
            try:
                t0 = dt.datetime.strptime(" ".join(m_first.group(2).split()[:3]), fmt)
                t1 = dt.datetime.strptime(" ".join(m_last.group(3).split()[:3]), fmt)
                span_hours = max(0.0, (t1 - t0).total_seconds() / 3600.0)
                if span_hours < JOURNAL_MIN_SPAN_HOURS:
                    findings.append({"severity": "warn", "message": f"Journal retention span is only {span_hours:.1f}h ({len(boots)} boot(s))"})
            except ValueError:
                pass
    sev = "warn" if findings else "ok"
    return {
        "severity": sev,
        "boots": len(boots),
        "span_hours": round(span_hours, 1) if span_hours is not None else None,
        "disk_usage": usage,
        "findings": findings,
    }


def _dir_size_bytes(path: Path) -> tuple[int, int]:
    """Return (bytes, unreadable_dir_count) safely without following symlinks."""
    total = 0
    unreadable = 0
    if not path.exists() or path.is_symlink():
        return 0, 0
    for root, dirs, files in os.walk(path, followlinks=False, onerror=lambda _e: None):
        # Count unreadable subdirectories cleanly
        kept_dirs: list[str] = []
        for d in dirs:
            dp = os.path.join(root, d)
            if os.path.islink(dp):
                continue
            if os.access(dp, os.R_OK | os.X_OK):
                kept_dirs.append(d)
            else:
                unreadable += 1
        dirs[:] = kept_dirs
        for fname in files:
            fp = os.path.join(root, fname)
            try:
                lst = os.lstat(fp)
                if stat.S_ISREG(lst.st_mode):
                    total += lst.st_size
            except OSError:
                continue
    return total, unreadable


def collect_disk_and_cache_hygiene(
    *,
    home: Path | None = None,
    mounts: tuple[str, ...] = ("/", "/mnt/mydrive"),
) -> dict[str, Any]:
    """Read-only filesystem utilization and cache bloat audit (never deletes files)."""
    home_dir = (home or Path.home()).resolve()
    filesystems: list[dict[str, Any]] = []
    findings: list[dict[str, str]] = []
    seen_devs: set[int] = set()

    for mnt in mounts:
        mp = Path(mnt)
        if not mp.exists():
            continue
        try:
            dev_id = os.stat(mp).st_dev
            if dev_id in seen_devs:
                continue
            seen_devs.add(dev_id)
            du = shutil.disk_usage(mp)
        except OSError:
            continue
        used_pct = (du.used / du.total * 100.0) if du.total > 0 else 0.0
        rec = {
            "mount": mnt,
            "total_gib": round(du.total / (1024 ** 3), 1),
            "used_gib": round(du.used / (1024 ** 3), 1),
            "free_gib": round(du.free / (1024 ** 3), 1),
            "used_pct": round(used_pct, 1),
        }
        filesystems.append(rec)
        if used_pct >= DISK_CRIT_PCT:
            findings.append({"severity": "critical", "message": f"Filesystem {mnt} at {used_pct:.1f}% ({rec['free_gib']} GiB free)"})
        elif used_pct >= DISK_WARN_PCT:
            findings.append({"severity": "warn", "message": f"Filesystem {mnt} at {used_pct:.1f}% ({rec['free_gib']} GiB free)"})

    pacman_pkg = Path("/var/cache/pacman/pkg")
    pac_bytes, _ = _dir_size_bytes(pacman_pkg)
    stale_dl = len(glob.glob(str(pacman_pkg / "download-*"))) if pacman_pkg.is_dir() else 0

    user_cache_bytes, _ = _dir_size_bytes(home_dir / ".cache")
    app_stage_bytes, _ = _dir_size_bytes(home_dir / ".cache" / "apprentice" / "staging")
    gmail_att_bytes, _ = _dir_size_bytes(home_dir / ".cache" / "agy-gmail" / "attachments")
    tmp_hom_bytes = sum(_dir_size_bytes(Path(p))[0] for p in glob.glob("/tmp/homunculus_*"))

    caches = {
        "pacman_pkg_gib": round(pac_bytes / (1024 ** 3), 2),
        "pacman_stale_download_dirs": stale_dl,
        "user_cache_gib": round(user_cache_bytes / (1024 ** 3), 2),
        "apprentice_staging_mib": round(app_stage_bytes / (1024 ** 2), 2),
        "gmail_attachments_mib": round(gmail_att_bytes / (1024 ** 2), 2),
        "tmp_homunculus_mib": round(tmp_hom_bytes / (1024 ** 2), 2),
    }

    if caches["pacman_pkg_gib"] > PACMAN_CACHE_WARN_GIB:
        findings.append({"severity": "warn", "message": f"/var/cache/pacman/pkg is {caches['pacman_pkg_gib']} GiB (> {PACMAN_CACHE_WARN_GIB:.0f} GiB; verify paccache.timer)"})
    if stale_dl > 0:
        findings.append({"severity": "warn", "message": f"{stale_dl} stale /var/cache/pacman/pkg/download-* dir(s) present"})
    if caches["user_cache_gib"] > USER_CACHE_WARN_GIB:
        findings.append({"severity": "warn", "message": f"~/.cache is {caches['user_cache_gib']} GiB (> {USER_CACHE_WARN_GIB:.0f} GiB)"})
    if caches["gmail_attachments_mib"] > GMAIL_ATTACH_WARN_MIB:
        findings.append({"severity": "warn", "message": f"Quarantined Gmail attachments cache is {caches['gmail_attachments_mib']} MiB (> {GMAIL_ATTACH_WARN_MIB:.0f} MiB)"})
    if caches["apprentice_staging_mib"] > APPRENTICE_STAGING_WARN_MIB:
        findings.append({"severity": "warn", "message": f"Apprentice staging cache is {caches['apprentice_staging_mib']} MiB (> {APPRENTICE_STAGING_WARN_MIB:.0f} MiB)"})

    sev = "critical" if any(f["severity"] == "critical" for f in findings) else ("warn" if findings else "ok")
    return {"severity": sev, "filesystems": filesystems, "caches": caches, "findings": findings}


def triage_anomalies_with_apprentice(
    anomalies_text: str,
    apprentice_root: Path | None,
    *,
    gpu_policy: str = "auto",
) -> dict[str, Any]:
    """Invoke `apprentice digest` ONLY when anomalies are present (0-GPU fallback safe)."""
    if not anomalies_text.strip():
        return {"invoked": False, "reason": "no_anomalies"}
    if apprentice_root is None or not (apprentice_root / "apprentice" / "cli_digest.py").is_file():
        return {"invoked": False, "reason": "apprentice_digest_unavailable"}

    bounded = anomalies_text.encode("utf-8")[:MAX_DIGEST_PAYLOAD_BYTES].decode("utf-8", errors="ignore")
    env = dict(os.environ)
    env["PYTHONPATH"] = str(apprentice_root)

    task = (
        "Group these Linux workstation hardware, SMART, Btrfs, sensor, and kernel log anomalies "
        "by root cause and severity (CRITICAL vs WARNING vs BENIGN-NOISE). Provide 1 concise "
        "diagnostic or remediation step per distinct root cause. Stay strictly grounded in the input."
    )
    p = subprocess.run(
        [
            sys.executable, "-B", "-m", "apprentice", "digest",
            "--task", task,
            "--input", "-",
            "--gpu-policy", gpu_policy,
            "--max-tokens", "450",
            "--timeout", "45",
            "--format", "json",
        ],
        input=bounded,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    try:
        parsed = json.loads(p.stdout) if p.stdout.strip() else {}
    except json.JSONDecodeError:
        return {"invoked": True, "ok": False, "reason": f"Non-JSON digest output (rc={p.returncode})"}

    digest_text = str(parsed.get("digest") or parsed.get("summary") or "").strip()
    return {
        "invoked": True,
        "ok": parsed.get("status") in ("ok", "partial") and bool(digest_text),
        "mode": parsed.get("mode") or parsed.get("tier") or "unknown",
        "model_id": parsed.get("model_id"),
        "digest": digest_text,
        "exit_code": p.returncode,
    }


def _severity_rank(sev: str) -> int:
    return {"ok": 0, "warn": 1, "critical": 2}.get(sev, 1)


def run_hardware_sentinel(
    *,
    since: str = "24 hours ago",
    smart_snapshot_path: Path = DEFAULT_SMART_SNAPSHOT,
    btrfs_mount: str = DEFAULT_BTRFS_MOUNT,
    apprentice_root: Path | None = None,
    gpu_policy: str = "auto",
    include_disk_hygiene: bool = False,
) -> dict[str, Any]:
    """Run all read-only hardware/storage collectors + anomaly-only Apprentice triage."""
    kernel = collect_kernel_anomalies(since=since)
    sensors = collect_sensors_health()
    btrfs = collect_btrfs_stats(mount=btrfs_mount)
    storage = read_storage_snapshot(smart_snapshot_path)
    journal = collect_journal_retention()
    disk = collect_disk_and_cache_hygiene() if include_disk_hygiene else None

    # Build bounded anomaly text for Apprentice digest ONLY when real anomalies exist
    anomaly_lines: list[str] = []
    for item in kernel.get("critical") or []:
        anomaly_lines.append(f"[KERNEL CRIT x{item['count']}] {item['message']}")
    for item in kernel.get("warnings") or []:
        anomaly_lines.append(f"[KERNEL WARN x{item['count']}] {item['message']}")
    for f in sensors.get("findings") or []:
        anomaly_lines.append(f"[SENSOR {f['severity'].upper()}] {f['message']}")
    if int(btrfs.get("total_errors") or 0) > 0:
        anomaly_lines.append(f"[BTRFS CRIT] {btrfs['mount']} device stats errors: {btrfs.get('counters')}")
    for f in storage.get("findings") or []:
        anomaly_lines.append(f"[STORAGE {f['severity'].upper()}] {f['message']}")
    for f in journal.get("findings") or []:
        anomaly_lines.append(f"[JOURNAL {f['severity'].upper()}] {f['message']}")

    digest_res = triage_anomalies_with_apprentice(
        "\n".join(anomaly_lines),
        apprentice_root,
        gpu_policy=gpu_policy,
    ) if anomaly_lines else {"invoked": False, "reason": "no_anomalies"}

    sub_sevs = [
        kernel["severity"],
        sensors["severity"],
        btrfs["severity"],
        storage["severity"],
        journal["severity"],
    ]
    if disk is not None:
        sub_sevs.append(disk["severity"])

    max_rank = max(_severity_rank(s) for s in sub_sevs)
    overall_sev = {0: "ok", 1: "warn", 2: "critical"}[max_rank]
    exit_code = {0: EXIT_OK, 1: EXIT_FINDINGS, 2: EXIT_ERROR}[max_rank]

    return {
        "severity": overall_sev,
        "exit_code": exit_code,
        "anomaly_count": len(anomaly_lines),
        "kernel": kernel,
        "sensors": sensors,
        "btrfs": btrfs,
        "storage": storage,
        "journal": journal,
        "disk_hygiene": disk,
        "apprentice_digest": digest_res,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Workstation Hardware Threat & Storage Sentinel (read-only).")
    parser.add_argument("--since", default="24 hours ago")
    parser.add_argument("--smart-snapshot", default=str(DEFAULT_SMART_SNAPSHOT))
    parser.add_argument("--btrfs-mount", default=DEFAULT_BTRFS_MOUNT)
    parser.add_argument("--apprentice-root", default=None)
    parser.add_argument("--gpu-policy", choices=("auto", "off", "require"), default="auto")
    parser.add_argument("--check-disk", action="store_true", help="Include read-only disk & cache hygiene audit.")
    args = parser.parse_args(argv)

    app_root: Path | None = Path(args.apprentice_root).expanduser().resolve() if args.apprentice_root else None
    if app_root is None:
        for cand in (
            Path.home() / "Projects" / "Alchemical3D" / "Apprentice",
            Path.home() / ".gemini" / "config" / "plugins" / "apprentice",
        ):
            if (cand / "apprentice" / "cli_digest.py").is_file():
                app_root = cand.resolve()
                break

    res = run_hardware_sentinel(
        since=args.since,
        smart_snapshot_path=Path(args.smart_snapshot),
        btrfs_mount=args.btrfs_mount,
        apprentice_root=app_root,
        gpu_policy=args.gpu_policy,
        include_disk_hygiene=bool(args.check_disk),
    )
    print(json.dumps(res, indent=2))
    return int(res["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
