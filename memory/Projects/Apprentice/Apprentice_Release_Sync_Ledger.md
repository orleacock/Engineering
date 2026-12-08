# Apprentice — Release Sync & Distribution Ledger

> **Purpose:** Ultra-lightweight, memory-only manifest of every internal and external surface that must be checked or refreshed whenever Apprentice cuts a release (`rX.Y.Z`) or updates verified benchmarks. Enforced by **`PB-03`** in [`Apprentice_Playbooks.md`](Apprentice_Playbooks.md). Keeps zero tracking bloat inside `Alchemical-3D/Apprentice`.

**Current Canonical Release:** `r1.1.0` (`a5cf33a` pushed to `origin/main`; PyPI + MCP Registry `1.1.0.post2`)  
**Single Source of Truth:** `Alchemical-3D/Apprentice/benchmarks/PUBLISHED_METRICS.json`  
**Automated Gate:** `python3 -B scripts/check_metrics_drift.py && python3 -B benchmarks/benchmark_suite.py verify-seal`

---

## 1. Internal Repo Surfaces (Auto-Guarded by `check_metrics_drift.py`)

| Surface | Path (in `Apprentice/`) | What Can Drift | Auto-Checked | Last Synced |
| :--- | :--- | :--- | :---: | :---: |
| **Canonical Version** | `plugin/plugin.json`, `apprentice/__init__.py` | Release tag (`1.1.0`) | Unit test | `2026-12-07` (`r1.1.0`) |
| **Metrics Manifest** | `benchmarks/PUBLISHED_METRICS.json` | Unit count, sealed 26v, Tier S, E2E v4, stale tokens | Drift script | `2026-12-07` (`r1.1.0`) |
| **Landing & Runbooks** | `README.md`, `APPRENTICE_START_HERE.md`, `APPRENTICE_GPU_OPTIMIZATION_GUIDE.md` | Version, quota %, test count, Quick Install | Drift script | `2026-12-07` (`r1.1.0`) |
| **Guides & Specs** | `docs/FAQ.md`, `docs/Quick_Start_and_Setup_Guide.md`, `docs/Benchmarks_and_Savings_Explained.md`, `benchmarks/README.md` | Quota %, draft WTok, test count, `r1.0.x` refs | Drift script | `2026-12-07` (`r1.1.0`) |
| **Baked SVG/PNG Cards** | `docs/images/apprentice_hero_card.{svg,png}`, `chart_quota_shrinkage.svg`, `chart_zero_gpu_vs_local_gpu.svg`, `chart_time_and_parallel_savings.svg`, `chart_real_world_proof_dashboard.svg` | Baked KPI numbers & bar widths | Drift script | `2026-12-07` (`r1.1.0`) |
| **Plugin Rules & Skill** | `plugin/rules/AGENTS.md` (`<=800 B`), `plugin/skills/apprentice/SKILL.md` (`<=2300 B`) | Version header, active tools, byte ceilings | Unit tests | `2026-12-07` (`r1.1.0`) |
| **Packaging** | `pyproject.toml` (`apprentice-mcp`), `MANIFEST.in`, `.github/workflows/publish-pypi.yml`, `server.json` | Version (dynamic + `server.json` parity checked in CI), Trusted Publisher CI | `uv build` + drift script | `2026-12-07` (`r1.1.0`) |

---

## 2. Local Client & Memory Surfaces

| Surface | Path | Update Command / Action | Last Synced |
| :--- | :--- | :--- | :---: |
| **Installed Local Plugin** | `~/.gemini/config/plugins/apprentice` | `python3 -B scripts/install.py --sync-installed` | `2026-12-07` (`r1.1.0`) |
| **Homunculus Memory** | `memory/Projects/Apprentice/Apprentice_Software.md` | Update latest verified benchmark block; tag superseded baselines `(Historical rX.Y.Z)` | `2026-12-07` (`r1.1.0`) |
| **Launch Exports** | `Alchemical3D/Exports/Apprentice_X_Launch_Media/`, `Discord_*.md` | Re-export if headline KPI changes | `2026-12-05` (`r1.0.1` — refresh before X launch) |

---

## 3. External Public & Directory Surfaces (Update on Major Releases)

| Surface | URL / Target | Status | Last Synced |
| :--- | :--- | :---: | :---: |
| **GitHub Repo Metadata** | `Alchemical-3D/Apprentice` (About, 10 Topics, Social Preview PNG) | LIVE | `2026-12-07` (`r1.1.0`) |
| **PyPI Package** | `https://pypi.org/project/apprentice-mcp/1.1.0.post2/` (Trusted Publisher CI `47940755834`) | LIVE (`1.1.0.post2`) | `2026-12-07` (`r1.1.0`) |
| **Official MCP Registry** | `https://registry.modelcontextprotocol.io` (`io.github.Alchemical-3D/apprentice@1.1.0.post2`, OIDC CI `47940755834`) | LIVE (`1.1.0.post2`) | `2026-12-07` (`r1.1.0`) |
| **Awesome Lists (B-Tier)** | `wong2/awesome-mcp-servers` (`mcpservers.org/submit` SUBMITTED `2026-12-07`); `hesreallyhim/awesome-claude-code` (paused upstream — issues locked to collaborators) *(C-tier Glama/punkpeye/Smithery/mcp.so skipped by policy)* | `mcpservers.org` submitted | `2026-12-07` |
| **`llama.cpp` Show & Tell** | `ggml-org/llama.cpp` GitHub Discussions | Pending tonight | — |
| **Social / Community** | Reddit (old `r1.0.1` post indexed), Show HN, X, Alchemical-3D Discord | Pending Phase 3 | `r1.0.1` (Reddit only) |

---

## 4. 60-Second Release Gate Checklist

1. Run `python3 -B benchmarks/benchmark_suite.py verify-seal`
2. Run `python3 -B -m unittest discover -s tests -p "test_*.py"`
3. Update `benchmarks/PUBLISHED_METRICS.json` (add superseded tokens to `superseded_stale_tokens`)
4. Run `python3 -B scripts/check_metrics_drift.py` (must print `OK`)
5. Run `python3 -B scripts/install.py --sync-installed`
6. Update `Apprentice_Software.md` + stamp **Last Synced** dates in this ledger
