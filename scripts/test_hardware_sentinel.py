"""Unit & Red-Team tests for smart_snapshot.py and hardware_sentinel.py."""
from __future__ import annotations

import datetime as dt
import json
import os
import stat
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import daily_workstation_brief as dwb
import hardware_sentinel as hs
import smart_snapshot as ss


class TestSmartSnapshot(unittest.TestCase):
    def test_parse_nvme_healthy_and_critical(self) -> None:
        disk = {"name": "nvme1n1", "device": "/dev/nvme1n1", "model": "WD_BLACK SN850X", "transport": "nvme", "size": "931.5G", "rotational": False}
        healthy = {
            "smart_status": {"passed": True},
            "temperature": {"current": 36},
            "nvme_smart_health_information_log": {
                "critical_warning": 0,
                "percentage_used": 4,
                "available_spare": 100,
                "media_errors": 0,
                "power_on_hours": 1200,
            },
        }
        r_ok = ss.parse_smartctl_payload(disk, healthy)
        self.assertEqual(r_ok["severity"], "ok")
        self.assertTrue(r_ok["smart_passed"])
        self.assertEqual(r_ok["temperature_c"], 36)
        self.assertEqual(r_ok["findings"], [])

        faulty = {
            "smart_status": {"passed": True},
            "temperature": {"current": 42},
            "nvme_smart_health_information_log": {
                "critical_warning": 0,
                "percentage_used": 85,
                "available_spare": 100,
                "media_errors": 3,
            },
        }
        r_bad = ss.parse_smartctl_payload(disk, faulty)
        self.assertEqual(r_bad["severity"], "critical")
        self.assertTrue(any("media_errors=3" in f for f in r_bad["findings"]))

    def test_parse_sata_usb_attributes_and_btrfs_scrub(self) -> None:
        disk = {"name": "sdb", "device": "/dev/sdb", "model": "ST4000VN008", "transport": "usb", "size": "3.6T", "rotational": True}
        payload = {
            "smart_status": {"passed": True},
            "ata_smart_attributes": {
                "table": [
                    {"id": 5, "raw": {"value": 0}},
                    {"id": 194, "raw": {"value": 38}},
                    {"id": 197, "raw": {"value": 2}},
                    {"id": 198, "raw": {"value": 0}},
                    {"id": 199, "raw": {"value": 1}},
                ]
            },
        }
        rec = ss.parse_smartctl_payload(disk, payload)
        self.assertEqual(rec["severity"], "critical")
        self.assertEqual(rec["temperature_c"], 38)
        self.assertEqual(rec["pending_sectors"], 2)
        self.assertEqual(rec["udma_crc_errors"], 1)

        standby_payload = {
            "smartctl": {
                "exit_status": 2,
                "messages": [{"string": "Device is in STANDBY mode, exit(2)", "severity": "information"}],
            }
        }
        rec_sleep = ss.parse_smartctl_payload(disk, standby_payload)
        self.assertTrue(rec_sleep["standby"])
        self.assertEqual(rec_sleep["severity"], "ok")
        self.assertEqual(rec_sleep["findings"], [])

        scrub_never = ss.parse_btrfs_scrub_output("UUID: abc\n\tno stats available\n")
        self.assertTrue(scrub_never["never_run"])
        self.assertEqual(scrub_never["total_errors"], 0)

        scrub_err = ss.parse_btrfs_scrub_output(
            "UUID: abc\nScrub started:    Thu Dec 17 03:00:01 2026\nStatus:           finished\nError summary:    csum=2 read=1\n"
        )
        self.assertEqual(scrub_err["status"], "finished")
        self.assertEqual(scrub_err["total_errors"], 3)

    def test_write_json_atomic_rejects_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            victim = base / "victim.json"
            victim.write_text("KEEP", encoding="utf-8")
            sym = base / "snap.json"
            sym.symlink_to(victim)
            ok, err = ss.write_json_atomic(sym, {"a": 1})
            self.assertFalse(ok)
            self.assertIn("symlink", (err or "").lower())
            self.assertEqual(victim.read_text(encoding="utf-8"), "KEEP")

            out = base / "sub" / "snap.json"
            ok2, err2 = ss.write_json_atomic(out, {"ok": True})
            self.assertTrue(ok2, err2)
            self.assertEqual(stat.S_IMODE(out.stat().st_mode), 0o644)


class TestHardwareSentinel(unittest.TestCase):
    def test_kernel_noise_filtering_and_fault_escalation(self) -> None:
        lines = [
            "2026-12-17T08:10:12-0600 orldkp kernel: [UFW BLOCK] IN=enp5s0 OUT=",
            "2026-12-17T08:10:13-0600 orldkp kernel: amdgpu 0000:0e:00.0: [drm] *ERROR* Unsupported screen format RA24 little-endian (0x34324152)",
            "2026-12-17T08:10:14-0600 orldkp kernel: ata5: failed to resume link (SControl 0)",
        ]
        clean = hs.classify_kernel_lines(lines)
        self.assertEqual(clean["severity"], "ok")
        self.assertEqual(clean["suppressed_benign"], 3)
        self.assertEqual(clean["critical_count"], 0)
        self.assertEqual(clean["warning_count"], 0)

        fault_lines = lines + [
            "2026-12-17T09:00:01-0600 orldkp kernel: blk_update_request: I/O error, dev sda, sector 123456",
            "2026-12-17T09:00:02-0600 orldkp kernel: some unexpected driver warning xyz",
        ]
        res = hs.classify_kernel_lines(fault_lines)
        self.assertEqual(res["severity"], "critical")
        self.assertEqual(res["critical_count"], 1)
        self.assertEqual(res["warning_count"], 1)

    def test_sensors_fan_stall_and_thermal_thresholds(self) -> None:
        sensors_data = {
            "k10temp-pci-00c3": {"Tctl": {"temp1_input": 65.0}},
            "xe-pci-1100": {"mctrl": {"temp4_input": 72.0}, "vram": {"temp3_input": 68.0}, "fan1": {"fan1_input": 0.0}},
            "nvme-pci-0100": {"Composite": {"temp1_input": 35.0}},
        }
        parsed = hs.parse_sensors_json(sensors_data)
        self.assertEqual(parsed["severity"], "critical")
        self.assertTrue(any("fan stall" in f["message"].lower() for f in parsed["findings"]))

    def test_btrfs_stats_and_snapshot_symlink_rejection(self) -> None:
        ok_btrfs = hs.parse_btrfs_device_stats(
            "[/dev/nvme1n1p2].write_io_errs    0\n[/dev/nvme1n1p2].corruption_errs  0\n"
        )
        self.assertEqual(ok_btrfs["severity"], "ok")

        bad_btrfs = hs.parse_btrfs_device_stats(
            "[/dev/nvme1n1p2].write_io_errs    0\n[/dev/nvme1n1p2].corruption_errs  2\n"
        )
        self.assertEqual(bad_btrfs["severity"], "critical")
        self.assertEqual(bad_btrfs["total_errors"], 2)

        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            real = base / "real.json"
            real.write_text("{}", encoding="utf-8")
            sym = base / "snap.json"
            sym.symlink_to(real)
            res = hs.read_storage_snapshot(sym)
            self.assertEqual(res["severity"], "critical")
            self.assertFalse(res["present"])

    def test_anomaly_only_apprentice_digest_skipped_when_healthy(self) -> None:
        now_iso = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        with tempfile.TemporaryDirectory() as td:
            snap = Path(td) / "storage_health.json"
            snap.write_text(
                json.dumps({
                    "schema_version": 1,
                    "generated_at_utc": now_iso,
                    "drives": [{"name": "nvme1n1", "model": "SN850X", "transport": "nvme", "smart_passed": True, "temperature_c": 35, "severity": "ok", "findings": []}],
                    "btrfs_scrub": {"status": "finished", "last_scrub_at": "Thu Dec 17 03:00:01 2026", "total_errors": 0, "never_run": False},
                    "services": {"smartd": "active", "btrfs_scrub_timer": "active", "paccache_timer": "active"},
                }),
                encoding="utf-8",
            )
            with (
                mock.patch.object(hs, "collect_kernel_anomalies", return_value={"severity": "ok", "since": "24h", "suppressed_benign": 5, "critical_count": 0, "warning_count": 0, "critical": [], "warnings": []}),
                mock.patch.object(hs, "collect_sensors_health", return_value={"severity": "ok", "readings": [], "findings": []}),
                mock.patch.object(hs, "collect_btrfs_stats", return_value={"mount": "/home/orin", "severity": "ok", "total_errors": 0, "counters": {"corruption_errs": 0}}),
                mock.patch.object(hs, "collect_journal_retention", return_value={"severity": "ok", "boots": 5, "span_hours": 120.0, "findings": []}),
                mock.patch.object(hs, "triage_anomalies_with_apprentice") as m_dig,
            ):
                res = hs.run_hardware_sentinel(smart_snapshot_path=snap, apprentice_root=Path("/tmp/fake"))
                self.assertEqual(res["severity"], "ok")
                self.assertEqual(res["exit_code"], hs.EXIT_OK)
                m_dig.assert_not_called()

    def test_brief_renders_hw_and_weekly_disk_sections(self) -> None:
        repos = [{"name": "Engineering", "path": "/tmp/e", "branch": "main", "dirty_count": 0, "dirty_sample": [], "ahead": 0, "behind": 0, "ok": True}]
        ok_batch = {"status": "ok", "exit_code": 0, "jobs_total": 1, "counts": {"ok": 1, "findings": 0, "error": 0}}
        ok_mem = {"audit": {"status": "ok", "error_count": 0, "warning_count": 0, "index": {"files_indexed": 10, "chunks_indexed": 20}}}
        hw_res = {
            "severity": "warn",
            "exit_code": 1,
            "anomaly_count": 1,
            "kernel": {"severity": "ok", "since": "7 days ago", "suppressed_benign": 10, "critical_count": 0, "warning_count": 0, "critical": [], "warnings": []},
            "sensors": {"severity": "ok", "readings": [{"component": "CPU (Ryzen Tctl)", "temp_c": 52.0, "fan_rpm": None}], "findings": []},
            "btrfs": {"mount": "/home/orin", "severity": "ok", "total_errors": 0, "counters": {}},
            "storage": {
                "present": True, "age_hours": 0.2, "severity": "ok", "findings": [],
                "drives": [{"name": "nvme1n1", "model": "SN850X", "transport": "nvme", "smart_passed": True, "temperature_c": 34, "percentage_used": 2, "media_errors": 0, "severity": "ok", "findings": []}],
                "btrfs_scrub": {"status": "finished", "last_scrub_at": "Thu Dec 17 03:00:01 2026", "total_errors": 0},
                "services": {"smartd": "active", "btrfs_scrub_timer": "active", "paccache_timer": "active"},
            },
            "journal": {"severity": "ok", "boots": 4, "span_hours": 96.0, "findings": []},
            "disk_hygiene": {
                "severity": "warn",
                "filesystems": [{"mount": "/", "used_gib": 138.0, "free_gib": 788.0, "total_gib": 928.0, "used_pct": 14.9}],
                "caches": {"pacman_pkg_gib": 15.0, "pacman_stale_download_dirs": 2, "user_cache_gib": 7.6, "apprentice_staging_mib": 0.1, "gmail_attachments_mib": 0.0, "tmp_homunculus_mib": 0.0},
                "findings": [{"severity": "warn", "message": "/var/cache/pacman/pkg is 15.0 GiB"}],
            },
            "apprentice_digest": {"invoked": True, "ok": True, "mode": "gpu", "digest": "- Root cause: stale pacman cache."},
        }
        md = dwb.render_brief_markdown(
            timestamp="2026-12-17 11:20 CST", repos=repos, batch_res=ok_batch,
            mem_res=ok_mem, overall_rc=dwb.EXIT_FINDINGS, include_weekly=True, hw_res=hw_res,
        )
        self.assertIn("## 4. Hardware Threat & Storage Sentinel", md)
        self.assertIn("## 5. Weekly Disk & Cache Hygiene (Read-Only)", md)
        self.assertIn("Apprentice Anomaly Triage", md)
        self.assertIn("SN850X", md)


if __name__ == "__main__":
    unittest.main()
