"""Unit & Red-Team tests for C1 (parity/validators), C3 (EOD critic + model updates), and C4 (pre-commit hook)."""
from __future__ import annotations

import json
import os
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import check_release_parity as crp
import daily_workstation_brief as dwb
import eod_diff_critic as eod
import run_repo_validator as rrv


class TestC1ReleaseParityAndValidators(unittest.TestCase):
    def test_release_parity_ok_and_drift_detection(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            alc = root / "Alchemical3D"
            plug = root / "plugins"
            site_docs = alc / "alchemical-3d.github.io" / "docs"
            (site_docs / "ai").mkdir(parents=True)

            for name, pkg_dir, manifest_name, ver, site_file in (
                ("Apprentice", "apprentice", ".apprentice-manifest.json", "1.3.0", "apprentice.md"),
                ("Homunculus", "homunculus", ".homunculus-manifest.json", "1.1.2", "homunculus.md"),
            ):
                repo = alc / name
                (repo / "plugin").mkdir(parents=True)
                (repo / "plugin" / "plugin.json").write_text(json.dumps({"version": ver}), encoding="utf-8")
                (repo / "server.json").write_text(json.dumps({"version": ver}), encoding="utf-8")
                (repo / "pyproject.toml").write_text(f'version = "{ver}"\n', encoding="utf-8")
                (plug / pkg_dir).mkdir(parents=True)
                (plug / pkg_dir / manifest_name).write_text(json.dumps({"version": ver, "git_sha": "abc123456789"}), encoding="utf-8")
                (site_docs / "ai" / site_file).write_text(f"Release r{ver}\n", encoding="utf-8")

            (site_docs / "index.md").write_text("Apprentice r1.3.0 and Homunculus r1.1.2\n", encoding="utf-8")
            (site_docs / "ai" / "index.md").write_text("Apprentice r1.3.0 and Homunculus r1.1.2\n", encoding="utf-8")

            with mock.patch.object(crp, "_git_head_sha", return_value="abc123456789"):
                res_ok = crp.run_parity_check(alchemical_root=alc, plugins_root=plug)
                self.assertEqual(res_ok["exit_code"], crp.EXIT_OK)
                self.assertEqual(res_ok["finding_count"], 0)

            # Introduce website version drift
            (site_docs / "ai" / "apprentice.md").write_text("Release r1.2.0\n", encoding="utf-8")
            with mock.patch.object(crp, "_git_head_sha", return_value="abc123456789"):
                res_drift = crp.run_parity_check(alchemical_root=alc, plugins_root=plug)
                self.assertEqual(res_drift["exit_code"], crp.EXIT_DRIFT)
                self.assertTrue(any("apprentice.md" in f for f in res_drift["findings"]))

    def test_repo_validator_skips_unrelated_repos_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            fake_repo = Path(td) / "Random_Hardware_Repo"
            fake_repo.mkdir()
            for suite_name, fn in rrv.SUITES.items():
                rc, msg = fn(fake_repo)
                self.assertEqual(rc, 0, f"{suite_name} failed on unrelated repo: {msg}")
                self.assertIn("[SKIP]", msg)


class TestC3EodCriticAndModelUpdates(unittest.TestCase):
    def test_eod_critic_skips_gpu_when_clean(self) -> None:
        res = eod.run_eod_batch(Path("/tmp/fake"), [])
        self.assertEqual(res["status"], "clean")
        self.assertEqual(res["exit_code"], eod.EXIT_OK)

        md = eod.render_nightly_markdown(
            timestamp="2026-12-17 23:00 CST",
            dirty_repos=[],
            batch_res=res,
            focus="gpu+validators",
            gpu_policy="auto",
            overall_rc=eod.EXIT_OK,
        )
        self.assertIn("All repositories clean", md)

    def test_eod_reviewable_filter_and_model_updates_unmounted(self) -> None:
        self.assertFalse(eod.has_reviewable_changes({"dirty_count": 1, "dirty_sample": [" M part.stl"]}))
        self.assertTrue(eod.has_reviewable_changes({"dirty_count": 1, "dirty_sample": [" M script.py"]}))

        with tempfile.TemporaryDirectory() as td:
            mu = dwb.run_model_catalog_updates(
                model_db_script=Path(td) / "model_db.py",
                db_root=Path(td) / "unmounted",
            )
            self.assertEqual(mu["status"], "skipped")


class TestC4PreCommitCpuLayer(unittest.TestCase):
    def test_pre_commit_blocks_broken_python_and_allows_clean_and_cad(self) -> None:
        hook_script = Path(__file__).resolve().parent / "git_pre_commit_boundary.sh"
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "TestRepo"
            repo.mkdir()
            subprocess.run(["git", "-C", str(repo), "init", "-q"], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.email", "test@example.com"], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.name", "Test"], check=True)

            # 1. Clean Python + CAD STL file -> should PASS without CAD firewall block
            (repo / "good.py").write_text("def add(a: int, b: int) -> int:\n    return a + b\n", encoding="utf-8")
            (repo / "part.stl").write_bytes(b"solid test\nendsolid test\n")
            subprocess.run(["git", "-C", str(repo), "add", "good.py", "part.stl"], check=True)
            p_ok = subprocess.run(["bash", str(hook_script)], cwd=str(repo), capture_output=True, text=True, check=False)
            self.assertEqual(p_ok.returncode, 0, f"Expected pass, got: {p_ok.stderr}\n{p_ok.stdout}")

            # 2. Broken Python syntax -> Apprentice 0-GPU check should BLOCK (rc != 0)
            (repo / "broken.py").write_text("def oops(:\n    pass\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "broken.py"], check=True)
            p_bad = subprocess.run(["bash", str(hook_script)], cwd=str(repo), capture_output=True, text=True, check=False)
            self.assertNotEqual(p_bad.returncode, 0)
            self.assertIn("Apprentice 0-GPU pre-commit", p_bad.stderr)


if __name__ == "__main__":
    unittest.main()
