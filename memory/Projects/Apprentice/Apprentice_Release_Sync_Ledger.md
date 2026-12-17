# Apprentice — Release Sync & Graduation Ledger

> **Purpose:** Authoritative, memory-only graduation manifest of every internal, packaging, local-client, memory, and external distribution surface that must be checked or refreshed whenever Apprentice cuts a release (`rX.Y.Z`) or updates verified benchmarks. Enforced by **`PB-03`** in [`Apprentice_Playbooks.md`](Apprentice_Playbooks.md). Keeps zero tracking bloat inside `Alchemical-3D/Apprentice`.

**Current Canonical Release:** `r1.3.0` (`main` `b1dd204` + GitHub Release `r1.3.0` + PyPI `apprentice-mcp 1.3.0` + Official MCP Registry `io.github.Alchemical-3D/apprentice@1.3.0` + `SHA256SUMS.txt` assets — CI `49876199414`)  
**Single Source of Truth:** `Alchemical-3D/Apprentice/benchmarks/PUBLISHED_METRICS.json` + `plugin/plugin.json`  
**Automated Gate:** `python3 -B scripts/check_metrics_drift.py && python3 -B benchmarks/benchmark_suite.py verify-seal && python3 -B -m unittest discover -s tests -p "test_*.py"`

---

## 1. Internal Repo Surfaces (Auto-Guarded by `check_metrics_drift.py` & Unit Tests)

| Surface | Path (in `Apprentice/`) | What Can Drift | Auto-Checked | Last Synced |
| :--- | :--- | :--- | :---: | :---: |
| **Canonical Version** | `plugin/plugin.json`, `apprentice/__init__.py` (`_FALLBACK_VERSION`), `scripts/install.py` (`_FALLBACK_VERSION`), `pyproject.toml` (static `version`), `server.json` (`version` + `packages[0].version`) | Release tag (`1.3.0`), `server.json` description `<= 100` chars | Drift script + unit tests | `2026-12-16` (`r1.3.0`) |
| **Runtime MCP Instructions** | `apprentice/capabilities.py` (`server_instructions()`) | Dynamic `f"r{__version__}"` (never hardcode `rX.Y.Z`), Mode 2 Auto GPU wording | Unit tests | `2026-12-16` (`r1.3.0`) |
| **Metrics Manifest** | `benchmarks/PUBLISHED_METRICS.json` | Unit count (`488`), sealed 26v, Tier S 12v, E2E v4, `r130_modular_overhaul`, `superseded_stale_tokens` (`39`) | Drift script | `2026-12-16` (`r1.3.0`) |
| **Landing & Runbooks** | `README.md`, `APPRENTICE_START_HERE.md` (`Phase 0` release-first guard), `APPRENTICE_GPU_OPTIMIZATION_GUIDE.md`, `APPRENTICE_UPDATE.md`, `ARCHITECTURE.md`, `TIER_CAPABILITY_MATRIX.md` | Version, pinned `--branch r1.3.0`, quota %, test count (`488`), internal `[CALC:`/`[TBD:` tag leaks, raw `$\rightarrow$` | Drift script (`20` targets) | `2026-12-16` (`r1.3.0`) |
| **Guides & Specs** | `docs/FAQ.md`, `docs/Quick_Start_and_Setup_Guide.md`, `docs/Modularity_and_Customization_Guide.md`, `docs/Benchmarks_and_Savings_Explained.md`, `docs/CLI_and_Headless_Automation_Guide.md`, `benchmarks/README.md` | Quota %, draft WTok, test count (`488`), pinned `--branch r1.3.0` + archive + `uvx apprentice-mcp` | Drift script + `repo_docs` | `2026-12-16` (`r1.3.0`) |
| **Baked SVG/PNG Cards** | `docs/images/apprentice_hero_card.svg`, `chart_quota_shrinkage.svg`, `chart_zero_gpu_vs_local_gpu.svg`, `chart_time_and_parallel_savings.svg`, `chart_real_world_proof_dashboard.svg`, `diagram_how_apprentice_works.svg` | Baked KPI numbers, version badges (`r1.3.0`), `488` tests, `434.5 s` B60 Tier L | Drift script + visual check | `2026-12-16` (`r1.3.0`) |
| **Plugin Rules & Skill** | `plugin/rules/AGENTS.md` (`<= 800 B`), `plugin/skills/apprentice/SKILL.md` (`<= 2,300 B`) | Version header (`# Apprentice r1.3.0`), Wave 0–4 Tier L capabilities, self-owned ledger, byte ceilings (`772 B` / `2,298 B`) | Drift script + unit tests | `2026-12-16` (`r1.3.0`) |
| **License & Legal** | `LICENSE` | Canonical plain Apache License 2.0 text (required for GitHub `licensee` `Apache-2.0` detection; zero Ko-fi/custom prose) + `MANIFEST.in` inclusion | Drift script + `gh repo view` | `2026-12-16` (`r1.3.0`) |
| **Packaging & CI** | `pyproject.toml` (`apprentice-mcp`), `MANIFEST.in`, `.github/workflows/publish-pypi.yml` (+ `release-assets` `.tar.gz`/`.zip`/`SHA256SUMS.txt`), `server.json` | Static `pyproject.toml` version parity, Trusted Publisher PyPI + OIDC MCP Registry CI (`skip-existing: true`) + deterministic release archives | `uv build` + drift script | `2026-12-16` (`r1.3.0`) |
| **Immutable Seal** | `benchmarks/BASELINE_SEAL.json`, `benchmarks/fixtures/*`, `benchmarks/benchmark_suite.py`, `benchmarks/compare_runs.py` | SHA-256 integrity (`801fc4fc...`); never modify without express user approval | `verify-seal` | Sealed (`r1.0.0`) |

---

## 2. Local Client, Git & Memory Surfaces

| Surface | Path / Target | Update Command / Action | Last Synced |
| :--- | :--- | :--- | :---: |
| **Installed Local Plugin** | `~/.gemini/config/plugins/apprentice` | `python3 -B scripts/install.py --sync-installed` | `2026-12-16` (`r1.3.0 @ b1dd204`, `in_sync: true`) |
| **Local vs. Remote Git Tags** | `Alchemical-3D/Apprentice` (`git tag -l`) | Local tag `r1.3.0` matches `origin/main` (`b1dd204`) & GitHub Release `r1.3.0` (`0` unreleased commits) | `2026-12-16` (`r1.3.0`) |
| **Homunculus Memory** | `memory/Projects/Apprentice/Apprentice.md`, `Apprentice_Release_Sync_Ledger.md`, `Tasks/Alchemical-3D_Tasks.md` | Hub, handoff, task umbrella & sync ledger updated to `r1.3.0 @ b1dd204` | `2026-12-16` (`r1.3.0`) |
| **Launch Kits & Schedule** | Conversation `Apprentice And Homunculus Release Calendar` (`apprentice_r1.1.1_launch_kit.md`, `llama_cpp_show_and_tell_card.png`) | Option A (`Dec 8–18, 2026`) synced to `r1.1.1` (`280/280`, 0 stale tokens, 6 tweets `<= 280`, HN title `77` chars) | `2026-12-08` (`r1.1.1`) |
| **Launch Exports** | `Alchemical3D/Exports/Discord_Homunculus_Apprentice_Announcement.md` (`r1.1.1` refreshed); `Apprentice_X_Launch_Media/` (`r1.0.1` legacy — superseded by `apprentice_hero_card.png`) | Refreshed Discord recap to `r1.1.1`; use `r1.1.1` hero cards for X | `2026-12-08` (`r1.1.1`) |

---

## 3. External Public & Directory Surfaces (A/B/S-Tier Only — C-Tier Skipped by Policy)

| Surface | URL / Target | Status | Last Synced |
| :--- | :--- | :---: | :---: |
| **Alchemical-3D Website** | `alchemical-3d.github.io` (`docs/index.md`, `docs/ai/index.md`, `docs/ai/apprentice.md`, `docs/assets/images/ai/chart_real_world_proof_dashboard.svg`) | LIVE (`r1.3.0` across all pages + mirrored SVG, `9c032f8`, Pages CI `49875837102`) | `2026-12-16` (`r1.3.0`) |
| **GitHub Repo Metadata** | `Alchemical-3D/Apprentice` (About, 10 Topics, Social Preview PNG, `Apache-2.0` License, `homepageUrl` PyPI, Discussions ON) | LIVE (`apache-2.0`, PyPI URL, Discussions ON) | `2026-12-08` (`r1.1.1`) |
| **PyPI Package (A-Tier)** | `https://pypi.org/project/apprentice-mcp/1.3.0/` (Trusted Publisher CI `49876199414`) | LIVE (`1.3.0`, immutable on PyPI) | `2026-12-16` (`r1.3.0`) |
| **Official MCP Registry (A-Tier)** | `https://registry.modelcontextprotocol.io` (`io.github.Alchemical-3D/apprentice@1.3.0`, OIDC CI `49876199414`) | LIVE (`1.3.0`) | `2026-12-16` (`r1.3.0`) |
| **Awesome Lists & Directories (B-Tier)** | `wong2/awesome-mcp-servers` (`https://mcpservers.org/servers/alchemical-3d/apprentice`, README badge added); `hesreallyhim/awesome-claude-code` (paused upstream) *(C-tier skipped by policy)* | **LIVE** (`mcpservers.org`) | `2026-12-09` |
| **Wave 0 — `llama.cpp` Show & Tell** | `https://github.com/ggml-org/llama.cpp/discussions/34155` | **LIVE** (`2026-12-08`, `6:08 PM CST`) | `2026-12-08` |
| **Wave 1 — Show HN & X Thread** | `https://news.ycombinator.com/submit` + X 6-tweet thread | Scheduled **Thu Dec 10 (`8:00–9:30 AM CST`)** | — |
| **Wave 1 — `r/LocalLLaMA`** | `r/LocalLLaMA` (with `apprentice_hero_card.png` / `llama_cpp_show_and_tell_card.png`) | Scheduled **Fri Dec 11 (`9:00–11:00 AM CST`)** | — |
| **Wave 1 — `r/ClaudeAI` (+ `r/cursor`)** | `r/ClaudeAI` (4 days before Homunculus `r/ClaudeAI`) | Scheduled **Mon Dec 14 (`9:00–11:00 AM CST`)** | — |

---

## 4. Pre-Release Graduation Gate Checklist (One-Pass Gate — Run BEFORE Tagging or Publishing)

> **Immutable-Registry Rule:** PyPI and the Official MCP Registry are immutable per version string. Complete **every step below in one pass BEFORE pushing tags or publishing a GitHub Release** so no follow-up re-cuts are needed.

1. **Whole-Repo Stale-Info & Roadmap Sweep (`*.md` + `docs/images/*.svg`):**
   - Grep *every* Markdown file, JSON manifest, and SVG `<text>` line across the repo for: prior release tags framed as current (`state of the system`), superseded unit-test counts, superseded rule/skill byte sizes, superseded benchmark numbers, legacy backend ordering, and stale roadmap/gated-off wording (`on roadmap`, `being built`, `stay gated off`, `coming soon`, `future`) for any capability that just graduated.
   - Verify every runnable CLI command in `APPRENTICE_START_HERE.md`, `Quick_Start_and_Setup_Guide.md`, `APPRENTICE_GPU_OPTIMIZATION_GUIDE.md`, and `benchmarks/README.md` against actual script flags and tier guards.
2. **SVG Geometry, Raster PNG & Visual Inspection Gate:**
   - After editing any SVG metric, tier card, or bar chart, verify bar widths/labels stay proportional and re-render every paired raster `.png` (`rsvg-convert`) so SVG and PNG never drift.
   - Visually inspect every modified SVG (via temporary `rsvg-convert` PNG) and hero PNG with `read_file` to catch text clipping, overlap, or leftover numbers.
3. **Drift-Guard Ratchet (`benchmarks/PUBLISHED_METRICS.json` + `scripts/check_metrics_drift.py`):**
   - Update `benchmarks/PUBLISHED_METRICS.json` with new release metrics AND append every newly retired version, test count, superseded metric, and retired roadmap phrase to `superseded_stale_tokens`.
   - Run `python3 -B benchmarks/benchmark_suite.py verify-seal` (`[BASELINE SEAL OK]`) and `python3 -B scripts/check_metrics_drift.py` (must print `OK` across all `17` targets + pinned `--branch r<ver>` + `Phase 0` guard + zero `[CALC:`/`[TBD:` leaks).
4. **Offline Suite & Compliance Audits:**
   - Run `python3 -B -m unittest discover -s tests -p "test_*.py"` (`299/299` OK; includes LOC `<= 11,800`, `AGENTS.md <= 800 B`, `SKILL.md <= 2,300 B`, and uptime-independent tests).
   - Run `homunculus_audit(mode="portability")` (`0` violations), `homunculus_audit(mode="repo_docs")` (`0` issues), and `homunculus_audit(mode="boundary_worktree")` (`0` findings).
   - Verify plain `LICENSE` is canonical Apache-2.0 text (no Ko-fi outside `README.md` + `docs/FAQ.md`).
5. **Downstream Portal & Shared Asset Sweep (`alchemical-3d.github.io`):**
   - Grep the *entire* `alchemical-3d.github.io/docs/` tree (`docs/index.md`, `docs/ai/index.md`, `docs/ai/apprentice.md`, and `docs/assets/images/ai/*.svg`) for prior release pills/stats; mirror any updated shared SVGs byte-for-byte; verify `/releases/latest` links and `mkdocs build --strict` PASS.
6. **Local Plugin, Exports & Memory Sync:**
   - Run `python3 -B scripts/install.py --sync-installed` and confirm `--inspect` reports `in_sync: true` and exact `git_tag`.
   - Refresh `Exports/Discord_Homunculus_Apprentice_Announcement.md`, `Apprentice_Software.md`, and stamp **Last Synced** dates in this ledger.
