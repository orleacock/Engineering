#!/usr/bin/env python3
"""Read-only SMART + Btrfs Scrub + smartd Snapshot Collector (root oneshot).

Designed to run via systemd (`orin-smart-snapshot.timer` + udev on USB enclosure
attach) as root, writing a sanitized, zero-secret JSON snapshot (`0644`) to
`/var/lib/orin-hw-health/storage_health.json` so unprivileged user briefs never
require `sudo`.

Zero serial numbers or filesystem paths beyond mountpoints/device names are
emitted. Pure Python 3.10+ standard library.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

DEFAULT_OUTPUT_PATH = Path("/var/lib/orin-hw-health/storage_health.json")
DEFAULT_BTRFS_MOUNT = "/"

NVME_TEMP_WARN_C = 70
NVME_TEMP_CRIT_C = 80
SATA_TEMP_WARN_C = 55
SATA_TEMP_CRIT_C = 65
NVME_WEAR_WARN_PCT = 80
NVME_WEAR_CRIT_PCT = 95
NVME_SPARE_WARN_PCT = 20

_SCRUB_STARTED_RE = re.compile(r"Scrub started:\s*(.+)")
_SCRUB_STATUS_RE = re.compile(r"Status:\s*(.+)")
_SCRUB_ERRORS_RE = re.compile(r"Error summary:\s*(.+)")
_SCRUB_COUNT_RE = re.compile(r"(\w+)=(\d+)")


def discover_physical_disks() -> list[dict[str, Any]]:
    """Discover physical block disks (excluding virtual/zram/loop/dm devices)."""
    if not shutil.which("lsblk"):
        return []
    p = subprocess.run(
        ["lsblk", "-J", "-d", "-o", "NAME,MODEL,TRAN,SIZE,ROTA,TYPE"],
        capture_output=True, text=True, timeout=15, check=False,
    )
    if p.returncode != 0 or not p.stdout.strip():
        return []
    try:
        data = json.loads(p.stdout)
    except json.JSONDecodeError:
        return []
    disks: list[dict[str, Any]] = []
    for dev in data.get("blockdevices") or []:
        if not isinstance(dev, dict):
            continue
        name = str(dev.get("name") or "").strip()
        if not name or dev.get("type") != "disk":
            continue
        if name.startswith(("zram", "loop", "dm-", "ram", "sr")):
            continue
        disks.append({
            "name": name,
            "device": f"/dev/{name}",
            "model": str(dev.get("model") or "unknown").strip(),
            "transport": str(dev.get("tran") or "unknown").strip().lower(),
            "size": str(dev.get("size") or "?").strip(),
            "rotational": bool(dev.get("rota")),
        })
    return disks


def _run_smartctl_json(device: str, transport: str, *, rotational: bool = False) -> dict[str, Any] | None:
    """Invoke smartctl -j safely without waking spun-down ATA/USB HDDs."""
    if not shutil.which("smartctl"):
        return None
    base_flags = ["-j"]
    # Pass `-n standby` for ATA/SATA/USB drives so daily snapshots never spin up sleeping HDDs.
    if rotational or transport in ("sata", "usb"):
        base_flags.extend(["-n", "standby"])
    attempts = [["smartctl", *base_flags, "-H", "-A", "-l", "error", device]]
    if transport == "usb":
        attempts.append(["smartctl", *base_flags, "-d", "sat", "-H", "-A", "-l", "error", device])
    last_parsed: dict[str, Any] | None = None
    for cmd in attempts:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=25, check=False)
        if not p.stdout.strip():
            continue
        try:
            parsed = json.loads(p.stdout)
        except json.JSONDecodeError:
            continue
        last_parsed = parsed
        # Exit bit 1 (status 2) with `-n standby` means drive is sleeping — stop cleanly without waking it.
        sc_meta = parsed.get("smartctl") if isinstance(parsed.get("smartctl"), dict) else {}
        if sc_meta.get("exit_status") == 2 and any(
            "standby" in str(m.get("string", "")).lower() or "sleep" in str(m.get("string", "")).lower()
            for m in (sc_meta.get("messages") or [])
            if isinstance(m, dict)
        ):
            return parsed
        if "smart_status" in parsed or "nvme_smart_health_information_log" in parsed or "ata_smart_attributes" in parsed:
            return parsed
    return last_parsed


def parse_smartctl_payload(disk: dict[str, Any], payload: dict[str, Any] | None) -> dict[str, Any]:
    """Parse smartctl JSON into sanitized health metrics and severity classification."""
    record: dict[str, Any] = {
        "device": disk["device"],
        "name": disk["name"],
        "model": disk["model"],
        "transport": disk["transport"],
        "size": disk["size"],
        "rotational": disk["rotational"],
        "standby": False,
        "smart_passed": None,
        "temperature_c": None,
        "power_on_hours": None,
        "percentage_used": None,
        "available_spare": None,
        "media_errors": None,
        "num_err_log_entries": None,
        "unsafe_shutdowns": None,
        "reallocated_sectors": None,
        "pending_sectors": None,
        "offline_uncorrectable": None,
        "udma_crc_errors": None,
        "severity": "ok",
        "findings": [],
    }
    if not isinstance(payload, dict):
        record["severity"] = "warn"
        record["findings"].append("smartctl returned no data (permission or unsupported bridge)")
        return record

    sc_meta = payload.get("smartctl") if isinstance(payload.get("smartctl"), dict) else {}
    if sc_meta.get("exit_status") == 2 and any(
        "standby" in str(m.get("string", "")).lower() or "sleep" in str(m.get("string", "")).lower()
        for m in (sc_meta.get("messages") or [])
        if isinstance(m, dict)
    ):
        record["standby"] = True
        record["severity"] = "ok"
        return record

    smart_st = payload.get("smart_status")
    if isinstance(smart_st, dict) and "passed" in smart_st:
        record["smart_passed"] = bool(smart_st["passed"])

    temp_obj = payload.get("temperature")
    if isinstance(temp_obj, dict) and isinstance(temp_obj.get("current"), (int, float)):
        record["temperature_c"] = int(round(temp_obj["current"]))

    poh = payload.get("power_on_time")
    if isinstance(poh, dict) and isinstance(poh.get("hours"), (int, float)):
        record["power_on_hours"] = int(poh["hours"])

    nvme_log = payload.get("nvme_smart_health_information_log")
    if isinstance(nvme_log, dict):
        if record["temperature_c"] is None and isinstance(nvme_log.get("temperature"), (int, float)):
            record["temperature_c"] = int(round(nvme_log["temperature"]))
        if record["power_on_hours"] is None and isinstance(nvme_log.get("power_on_hours"), (int, float)):
            record["power_on_hours"] = int(nvme_log["power_on_hours"])
        for src, dst in (
            ("percentage_used", "percentage_used"),
            ("available_spare", "available_spare"),
            ("media_errors", "media_errors"),
            ("num_err_log_entries", "num_err_log_entries"),
            ("unsafe_shutdowns", "unsafe_shutdowns"),
        ):
            val = nvme_log.get(src)
            if isinstance(val, (int, float)):
                record[dst] = int(val)
        crit_warn = nvme_log.get("critical_warning")
        if isinstance(crit_warn, int) and crit_warn != 0:
            record["findings"].append(f"NVMe critical_warning bitmask=0x{crit_warn:x}")

    ata_attrs = (payload.get("ata_smart_attributes") or {}).get("table")
    if isinstance(ata_attrs, list):
        attr_map = {
            5: "reallocated_sectors",
            197: "pending_sectors",
            198: "offline_uncorrectable",
            199: "udma_crc_errors",
        }
        for row in ata_attrs:
            if not isinstance(row, dict):
                continue
            aid = row.get("id")
            raw_val = (row.get("raw") or {}).get("value")
            if aid in attr_map and isinstance(raw_val, (int, float)):
                record[attr_map[aid]] = int(raw_val)
            elif aid == 9 and record["power_on_hours"] is None and isinstance(raw_val, (int, float)):
                record["power_on_hours"] = int(raw_val)
            elif aid in (190, 194) and record["temperature_c"] is None and isinstance(raw_val, (int, float)):
                # Low byte holds current temperature in Celsius on many ATA drives
                cand = int(raw_val) & 0xFF
                if 5 <= cand <= 100:
                    record["temperature_c"] = cand

    # Evaluate severity deterministically
    sev = "ok"

    def _bump(level: str, msg: str) -> None:
        nonlocal sev
        record["findings"].append(msg)
        if level == "critical":
            sev = "critical"
        elif sev == "ok":
            sev = level

    if record["smart_passed"] is False:
        _bump("critical", "SMART overall-health FAILED")
    elif record["smart_passed"] is None:
        _bump("warn", "SMART health status unavailable")

    if (record["media_errors"] or 0) > 0:
        _bump("critical", f"NVMe media_errors={record['media_errors']}")
    if (record["reallocated_sectors"] or 0) > 0:
        _bump("critical", f"Reallocated_Sector_Ct={record['reallocated_sectors']}")
    if (record["pending_sectors"] or 0) > 0:
        _bump("critical", f"Current_Pending_Sector={record['pending_sectors']}")
    if (record["offline_uncorrectable"] or 0) > 0:
        _bump("critical", f"Offline_Uncorrectable={record['offline_uncorrectable']}")
    if (record["udma_crc_errors"] or 0) > 0:
        _bump("warn", f"UDMA_CRC_Error_Count={record['udma_crc_errors']} (check cable/bridge)")

    pct = record["percentage_used"]
    if isinstance(pct, int):
        if pct >= NVME_WEAR_CRIT_PCT:
            _bump("critical", f"NVMe wear percentage_used={pct}%")
        elif pct >= NVME_WEAR_WARN_PCT:
            _bump("warn", f"NVMe wear percentage_used={pct}%")

    spare = record["available_spare"]
    if isinstance(spare, int) and spare <= NVME_SPARE_WARN_PCT:
        _bump("critical" if spare <= 10 else "warn", f"NVMe available_spare={spare}%")

    temp = record["temperature_c"]
    if isinstance(temp, int):
        is_nvme = disk["transport"] == "nvme" or disk["name"].startswith("nvme")
        warn_t = NVME_TEMP_WARN_C if is_nvme else SATA_TEMP_WARN_C
        crit_t = NVME_TEMP_CRIT_C if is_nvme else SATA_TEMP_CRIT_C
        if temp >= crit_t:
            _bump("critical", f"Temperature {temp}C >= {crit_t}C")
        elif temp >= warn_t:
            _bump("warn", f"Temperature {temp}C >= {warn_t}C")

    if any("critical_warning" in f for f in record["findings"]):
        sev = "critical"

    record["severity"] = sev
    return record


def parse_btrfs_scrub_output(raw: str) -> dict[str, Any]:
    """Parse `btrfs scrub status <mount>` output into structured fields."""
    out: dict[str, Any] = {
        "mount": DEFAULT_BTRFS_MOUNT,
        "status": "unknown",
        "last_scrub_at": None,
        "error_summary": None,
        "total_errors": 0,
        "never_run": False,
    }
    if not raw.strip():
        return out
    if "no stats available" in raw.lower():
        out["status"] = "never_run"
        out["never_run"] = True
        return out

    m_start = _SCRUB_STARTED_RE.search(raw)
    if m_start:
        out["last_scrub_at"] = m_start.group(1).strip()
    m_stat = _SCRUB_STATUS_RE.search(raw)
    if m_stat:
        out["status"] = m_stat.group(1).strip().lower()
    m_err = _SCRUB_ERRORS_RE.search(raw)
    if m_err:
        err_str = m_err.group(1).strip()
        out["error_summary"] = err_str
        if "no errors found" in err_str.lower():
            out["total_errors"] = 0
        else:
            counts = [int(val) for _, val in _SCRUB_COUNT_RE.findall(err_str)]
            out["total_errors"] = sum(counts) if counts else 1
    return out


def collect_btrfs_scrub_status(mount: str = DEFAULT_BTRFS_MOUNT) -> dict[str, Any]:
    if not shutil.which("btrfs"):
        return {"mount": mount, "status": "unavailable", "total_errors": 0, "never_run": False}
    p = subprocess.run(
        ["btrfs", "scrub", "status", mount],
        capture_output=True, text=True, timeout=15, check=False,
    )
    parsed = parse_btrfs_scrub_output(p.stdout)
    parsed["mount"] = mount
    if p.returncode != 0 and parsed["status"] == "unknown":
        parsed["status"] = "error"
        parsed["error_summary"] = (p.stderr or p.stdout).strip()[:200]
    return parsed


def collect_unit_state(unit: str) -> str:
    if not shutil.which("systemctl"):
        return "unknown"
    p = subprocess.run(
        ["systemctl", "is-active", unit],
        capture_output=True, text=True, timeout=10, check=False,
    )
    text = (p.stdout or "").strip() or (p.stderr or "").strip()
    return text.splitlines()[0] if text else "unknown"


def write_json_atomic(output_path: Path, payload: dict[str, Any], *, mode: int = 0o644) -> tuple[bool, str | None]:
    """Atomically write JSON with symlink and non-regular target guards."""
    if os.path.lexists(output_path):
        lst = os.lstat(output_path)
        if stat.S_ISLNK(lst.st_mode) or not stat.S_ISREG(lst.st_mode):
            return False, f"Refusing symlink or non-regular output target: {output_path}"
    parent = output_path.parent
    if os.path.lexists(parent) and parent.is_symlink():
        return False, f"Refusing symlink parent directory: {parent}"
    parent.mkdir(parents=True, exist_ok=True)
    os.chmod(parent, 0o755)

    fd: int | None = None
    tmp_path: Path | None = None
    try:
        fd, tmp_name = tempfile.mkstemp(prefix=".smart_snap_", suffix=".tmp", dir=str(parent))
        tmp_path = Path(tmp_name)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fd = None
            json.dump(payload, fh, indent=2, sort_keys=True)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, mode)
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


def build_snapshot(btrfs_mount: str = DEFAULT_BTRFS_MOUNT) -> dict[str, Any]:
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    disks = discover_physical_disks()
    drive_records = [
        parse_smartctl_payload(d, _run_smartctl_json(d["device"], d["transport"], rotational=d["rotational"]))
        for d in disks
    ]
    scrub = collect_btrfs_scrub_status(btrfs_mount)
    services = {
        "smartd": collect_unit_state("smartd.service"),
        "btrfs_scrub_timer": collect_unit_state("btrfs-scrub@-.timer"),
        "paccache_timer": collect_unit_state("paccache.timer"),
    }
    return {
        "schema_version": 1,
        "generated_at_utc": now,
        "drives": drive_records,
        "btrfs_scrub": scrub,
        "services": services,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Collect sanitized SMART + Btrfs scrub health JSON snapshot.")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT_PATH))
    parser.add_argument("--btrfs-mount", default=DEFAULT_BTRFS_MOUNT)
    parser.add_argument("--dry-run", action="store_true", help="Print JSON to stdout without writing disk.")
    args = parser.parse_args(argv)

    snap = build_snapshot(btrfs_mount=args.btrfs_mount)
    if args.dry_run:
        print(json.dumps(snap, indent=2, sort_keys=True))
        return 0

    ok, err = write_json_atomic(Path(args.output), snap)
    if not ok:
        sys.stderr.write(f"smart_snapshot: failed writing {args.output}: {err}\n")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
