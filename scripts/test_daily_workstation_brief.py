"""Unit & Red-Team tests for daily_workstation_brief.py."""
from __future__ import annotations

import os
import stat
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import daily_workstation_brief as dwb


class TestDailyWorkstationBriefRedTeam(unittest.TestCase):
    def test_atomic_write_rejects_symlink_and_fifo(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            victim = base / "victim.md"
            victim.write_text("KEEP\n", encoding="utf-8")

            sym = base / "brief.md"
            sym.symlink_to(victim)
            ok, err = dwb.write_brief_atomic(sym, "HIJACK")
            self.assertFalse(ok)
            self.assertIn("symlink", (err or "").lower())
            self.assertEqual(victim.read_text(encoding="utf-8"), "KEEP\n")

            if hasattr(os, "mkfifo"):
                fifo = base / "trap.fifo"
                os.mkfifo(str(fifo))
                ok_f, _ = dwb.write_brief_atomic(fifo, "HIJACK")
                self.assertFalse(ok_f)

            out = base / "sub" / "Daily_Brief.md"
            ok_w, err_w = dwb.write_brief_atomic(out, "# OK\n")
            self.assertTrue(ok_w, err_w)
            self.assertEqual(out.read_text(encoding="utf-8"), "# OK\n")
            if os.name == "posix":
                self.assertEqual(stat.S_IMODE(out.stat().st_mode), 0o600)

    def test_daily_vs_weekly_separation_and_exit_codes(self) -> None:
        repos_clean = [{"name": "r1", "path": "/tmp/r1", "branch": "main", "dirty_count": 0, "dirty_sample": [], "ahead": 0, "behind": 0, "ok": True}]
        repos_dirty = [{"name": "r1", "path": "/tmp/r1", "branch": "main", "dirty_count": 2, "dirty_sample": [" M a.py"], "ahead": 1, "behind": 0, "ok": True}]
        ok_batch = {"status": "ok", "exit_code": 0, "jobs_total": 1, "counts": {"ok": 1, "findings": 0, "error": 0}}
        ok_mem = {"audit": {"status": "ok", "error_count": 0, "warning_count": 0, "index": {"files_indexed": 10, "chunks_indexed": 20}}}

        md_daily = dwb.render_brief_markdown(
            timestamp="2026-12-15 07:30 CST", repos=repos_clean, batch_res=ok_batch,
            mem_res=ok_mem, overall_rc=dwb.EXIT_OK, include_weekly=False,
        )
        self.assertIn("Cadence: `daily`", md_daily)
        self.assertNotIn("Weekly Cleanup", md_daily)

        ok_mem_wk = {**ok_mem, "weekly_cleanup": {"current_week": "2026-W51", "pending": False, "changed_total": 0}}
        md_weekly = dwb.render_brief_markdown(
            timestamp="2026-12-20 19:00 CST", repos=repos_dirty, batch_res=ok_batch,
            mem_res=ok_mem_wk, overall_rc=dwb.EXIT_FINDINGS, include_weekly=True,
        )
        self.assertIn("Cadence: `weekly`", md_weekly)
        self.assertIn("Weekly Cleanup", md_weekly)
        self.assertIn("Dirty Worktree Summary", md_weekly)

    def test_missing_apprentice_fails_closed(self) -> None:
        res = dwb.run_apprentice_batch_checks(None, [])
        self.assertEqual(res["exit_code"], dwb.EXIT_ERROR)

    def test_notify_skips_when_rc_zero_or_no_display(self) -> None:
        with mock.patch("daily_workstation_brief.subprocess.run") as m_run:
            dwb.maybe_notify(dwb.EXIT_OK, "all clear", enabled=True)
            m_run.assert_not_called()
            with mock.patch.dict(os.environ, {}, clear=True):
                dwb.maybe_notify(dwb.EXIT_FINDINGS, "dirty", enabled=True)
                m_run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
