# Homunculus — Release Sync & Distribution Ledger

> **Purpose:** Ultra-lightweight, memory-only manifest of every internal and external surface that must be checked or refreshed whenever Homunculus cuts a release (`rX.Y.Z`). Enforced by **`PB-HOM-03`** in [`Homunculus_Playbooks.md`](Homunculus_Playbooks.md). Keeps zero tracking bloat inside `Alchemical-3D/Homunculus`.

**Current Canonical Release:** `r1.1.1` (`9710dac` pushed to `origin/main`; GitHub Release `r1.1.1` + PyPI/MCP Registry `1.1.1`)  
**Single Source of Truth:** `Alchemical-3D/Homunculus/plugin/plugin.json` + `homunculus/__init__.py`  
**Automated Gate:** `python3 -B scripts/check_docs_drift.py && python3 -B -m unittest discover -s tests -p "test_*.py"`

---

## 1. Internal Repo Surfaces (Auto-Guarded by `check_docs_drift.py`)

| Surface | Path (in `Homunculus/`) | What Can Drift | Auto-Checked | Last Synced |
| :--- | :--- | :--- | :---: | :---: |
| **Canonical Version** | `plugin/plugin.json`, `homunculus/__init__.py` | Release tag (`1.1.1`) | Drift script & tests | `2026-12-07` (`r1.1.1`) |
| **Landing & Runbooks** | `README.md`, `ARCHITECTURE.md`, `HOMUNCULUS_START_HERE.md`, `HOMUNCULUS_UPDATE.md` | Version, test count (`65`), AI-guided Quick Install, core/pack counts (`8` + `4`) | Drift script | `2026-12-07` (`r1.1.1`) |
| **Guides & FAQ** | `docs/FAQ.md`, `docs/Quick_Start_and_Setup_Guide.md`, `docs/Memory_and_Obsidian_Guide.md`, `docs/Workflows_and_Skill_Packs_Guide.md` | Release refs, tool/pack counts, handoff/FTS5/`/problem-solve` specs | Drift script | `2026-12-07` (`r1.1.1`) |
| **Baked SVG/PNG Cards** | `docs/images/homunculus_hero_card.{svg,png}`, `diagram_how_homunculus_works.svg`, `diagram_kickstart_handoff_loop.svg`, `diagram_memory_fts5_vs_nomic.svg`, `diagram_obsidian_neural_graph.svg`, `diagram_workflows_and_packs.svg` | Baked version pills (`r1.1.1`), `65/65` tests, `8 Core + 4 Packs` | Drift script | `2026-12-07` (`r1.1.1`) |
| **Plugin Rules & Skills** | `plugin/rules/AGENTS.md`, `skills/core/*`, `skills/packs/*` | Active skill/pack names (`8` Core + `4` Packs), compact ledger contract, prompt budget (`3,400 B`) | Unit tests | `2026-12-07` (`r1.1.1`) |
| **Packaging** | `pyproject.toml` (`homunculus-mcp`), `MANIFEST.in`, `.github/workflows/publish-pypi.yml`, `server.json` | Version (`1.1.1` unified + `server.json` parity checked in CI), Trusted Publisher CI | `uv build` + drift script | `2026-12-07` (`r1.1.1`) |

---

## 2. Local Client & Memory Surfaces

| Surface | Path | Update Command / Action | Last Synced |
| :--- | :--- | :--- | :---: |
| **Installed Local Plugin** | `~/.gemini/config/plugins/homunculus` | `python3 -B scripts/install.py --sync-installed` | `2026-12-07` (`r1.1.1`) |
| **Homunculus Memory** | `memory/Projects/Homunculus/Homunculus.md`, `Homunculus_Software.md` | Update architecture/version facts on major releases | `2026-12-07` (`r1.1.1`) |
| **Launch Exports** | `Alchemical3D/Exports/Discord_Homunculus_Apprentice_Announcement.md` | Refresh version badge if re-sharing | `2026-12-05` (`r1.0.1`) |

---

## 3. External Public & Directory Surfaces (A/B/S-Tier Only — C-Tier Skipped by Policy)

| Surface | URL / Target | Status | Last Synced |
| :--- | :--- | :---: | :---: |
| **GitHub Repo Metadata** | `Alchemical-3D/Homunculus` (About, 12 Topics, Social Preview PNG) | LIVE | `2026-12-07` (`r1.1.1`) |
| **PyPI Package (A-Tier)** | `https://pypi.org/project/homunculus-mcp/1.1.1/` (Trusted Publisher CI `47977536932`) | LIVE (`1.1.1`) | `2026-12-07` (`r1.1.1`) |
| **Official MCP Registry (A-Tier)** | `https://registry.modelcontextprotocol.io` (`io.github.Alchemical-3D/homunculus@1.1.1`, OIDC CI `47977536932`) | LIVE (`1.1.1`) | `2026-12-07` (`r1.1.1`) |
| **Awesome Lists (B-Tier)** | `wong2/awesome-mcp-servers` (`mcpservers.org/submit` SUBMITTED `2026-12-07`); `hesreallyhim/awesome-claude-code` (paused upstream — issues locked to collaborators) *(C-tier Glama/punkpeye/Smithery/PulseMCP/mcp.so skipped by policy)* | `mcpservers.org` submitted | `2026-12-07` |
| **Obsidian Community (S-Tier)** | `r/ObsidianMD`, Obsidian Forum (Share & Showcase) | Pending Phase 3 | — |
| **Social / Community (S-Tier)** | Show HN, `r/ClaudeAI`, `r/LocalLLaMA`, X, Alchemical-3D Discord | Pending Phase 3 | — |

---

## 4. 60-Second Release Gate Checklist

1. Run `python3 -B -m unittest discover -s tests -p "test_*.py"` (`65/65` OK)
2. Update `SUPERSEDED_TOKENS` in `scripts/check_docs_drift.py` when bumping release, test count, or core-skill count
3. Run `python3 -B scripts/check_docs_drift.py` (must print `OK` with `server.json` parity)
4. Verify `uv build` sdist/wheel build cleanly (includes `plugin/plugin.json`)
5. Run `python3 -B scripts/install.py --sync-installed`
6. Stamp **Last Synced** dates in this ledger
