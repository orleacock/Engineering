# Homunculus — Release Sync & Graduation Ledger

> **Purpose:** Authoritative, memory-only graduation manifest of every internal, packaging, local-client, memory, and external distribution surface that must be checked or refreshed whenever Homunculus cuts a release (`rX.Y.Z`) or updates core workflows/packs. Enforced by **`PB-HOM-03`** in [`Homunculus_Playbooks.md`](Homunculus_Playbooks.md). Keeps zero tracking bloat inside `Alchemical-3D/Homunculus`.

**Current Canonical Release:** `r1.1.2` (`main` `74ada6d` + GitHub Release `r1.1.2` + PyPI `homunculus-mcp 1.1.2` + Official MCP Registry `io.github.Alchemical-3D/homunculus@1.1.2` + `SHA256SUMS.txt` assets — CI `48902310447`)  
**Single Source of Truth:** `Alchemical-3D/Homunculus/plugin/plugin.json` + `homunculus/__init__.py`  
**Automated Gate:** `python3 -B scripts/check_docs_drift.py && python3 -B -m unittest discover -s tests -p "test_*.py"`

---

## 1. Internal Repo Surfaces (Auto-Guarded by `check_docs_drift.py` & Unit Tests)

| Surface | Path (in `Homunculus/`) | What Can Drift | Auto-Checked | Last Synced |
| :--- | :--- | :--- | :---: | :---: |
| **Canonical Version** | `plugin/plugin.json`, `homunculus/__init__.py`, `pyproject.toml` (static `version`), `server.json` (`version` + `packages[0].version`) | Release tag (`1.1.2`), `server.json` description `<= 100` chars | Drift script & tests | `2026-12-11` (`r1.1.2`) |
| **Runtime MCP Instructions** | `homunculus/mcp_stdio.py` (`initialize`) | Dynamic `__version__`, compact Project State Ledger contract, 4-tool surface | Unit tests | `2026-12-11` (`r1.1.2`) |
| **Landing & Runbooks** | `README.md`, `ARCHITECTURE.md`, `HOMUNCULUS_START_HERE.md` (`Phase 0` release-first guard), `HOMUNCULUS_UPDATE.md` | Version, test count (`67`), pinned `--branch r1.1.2` Quick Install, core/pack counts (`8` + `4`), `LICENSE` links | Drift script + `repo_docs` | `2026-12-11` (`r1.1.2`) |
| **Guides & FAQ** | `docs/FAQ.md`, `docs/Quick_Start_and_Setup_Guide.md`, `docs/Memory_and_Obsidian_Guide.md`, `docs/Workflows_and_Skill_Packs_Guide.md` | Release refs, pinned `--branch r1.1.2`, tool/pack counts, `uvx homunculus-mcp` standalone note, Ko-fi restricted to `README.md` + `docs/FAQ.md` only | Drift script + `repo_docs` | `2026-12-13` |
| **Commands & Reference Guide** | `docs/Commands_and_Reference_Guide.md` | Added/removed chat slash commands, MCP tools/actions/params (`mcp_stdio.py`), CLI subcommands/flags (`__main__.py`), installer flags (`scripts/install.py`, `install.sh`, `install.ps1`), pack scripts (`packs/__init__.py`), hooks/markers (`hook.py`), env vars | Drift script (live parity) + `homunculus_verify` + `repo_docs` | `2026-12-13` (`VRF-8c4d1819732f`) |
| **Baked SVG/PNG Cards** | `docs/images/homunculus_hero_card.{svg,png}`, `diagram_how_homunculus_works.svg`, `diagram_kickstart_handoff_loop.svg`, `diagram_memory_fts5_vs_nomic.svg`, `diagram_obsidian_neural_graph.svg`, `diagram_workflows_and_packs.svg` | Baked version pills (`r1.1.2`), `67/67` tests, `8 Core + 4 Packs`, SVG-vs-PNG mtime sync | Drift script | `2026-12-11` (`r1.1.2`) |
| **Plugin Rules, Skills & Templates** | `plugin/rules/AGENTS.md`, `skills/core/*`, `skills/packs/*`, `templates/diagrams/Diagram_Blueprints/*` | Active skill/pack names (`8` Core + `4` Packs), compact ledger contract, prompt budget (`3,364 B`), clean Unicode `→` | Unit tests | `2026-12-11` (`r1.1.2`) |
| **License & Legal** | `LICENSE` | Canonical plain Apache License 2.0 text (required for GitHub `licensee` `Apache-2.0` detection; zero Ko-fi/custom prose) + `MANIFEST.in` inclusion | Drift script + `gh repo view` | `2026-12-11` (`r1.1.2`) |
| **Packaging & CI** | `pyproject.toml` (`homunculus-mcp`), `MANIFEST.in`, `.github/workflows/publish-pypi.yml` (+ `release-assets` `.tar.gz`/`.zip`/`SHA256SUMS.txt`), `server.json` | Static `pyproject.toml` version parity, Trusted Publisher PyPI + OIDC MCP Registry CI (`skip-existing: true`) + deterministic release archives | `uv build` + drift script | `2026-12-11` (`r1.1.2`) |

---

## 2. Local Client, Git & Memory Surfaces

| Surface | Path / Target | Update Command / Action | Last Synced |
| :--- | :--- | :--- | :---: |
| **Installed Local Plugin** | `~/.gemini/config/plugins/homunculus` | Single unchained `python3 -B scripts/install.py --sync-installed` (verify `--inspect` reports `in_sync: true`, `installed_read_only: true`) | `2026-12-13` (`r1.1.2+main`) |
| **Local vs. Remote Git Tags** | `Alchemical-3D/Homunculus` (`git tag -l`) | `git fetch --tags` — ensure local tag `r1.1.2` matches `origin/main` & GitHub Release | `2026-12-13` (`r1.1.2`) |
| **Homunculus Memory** | `memory/Projects/Homunculus/Homunculus.md`, `Homunculus_Software.md` | Update architecture/version facts on major releases | `2026-12-13` (`r1.1.2+main`) |
| **Launch Kits & Schedule** | Conversation `Apprentice And Homunculus Release Calendar` (`homunculus_r1.1.1_launch_kit.md`) | Option A Wave 2 (`Dec 16–18, 2026`) synced to `r1.1.1` (`65/65`, 0 stale tokens, 6 tweets `<= 280`, HN title `79` chars) | `2026-12-08` (`r1.1.1`) |
| **Launch Exports** | `Alchemical3D/Exports/Discord_Homunculus_Apprentice_Announcement.md` | Refreshed to `r1.1.1` (`65` tests, PyPI/MCP Registry, Discussions links) | `2026-12-08` (`r1.1.1`) |

---

## 3. External Public & Directory Surfaces (A/B/S-Tier Only — C-Tier Skipped by Policy)

| Surface | URL / Target | Status | Last Synced |
| :--- | :--- | :---: | :---: |
| **Alchemical-3D Website** | `alchemical-3d.github.io` (`docs/index.md`, `docs/ai/index.md`, `docs/ai/homunculus.md`, `docs/assets/images/ai/diagram_workflows_and_packs.svg`) | LIVE (`r1.1.2` across all pages + synced 8-skill SVG, `7ead85e`) | `2026-12-11` (`r1.1.2`) |
| **GitHub Repo Metadata** | `Alchemical-3D/Homunculus` (About, 12 Topics, Social Preview PNG, `Apache-2.0` License, `homepageUrl` PyPI, Discussions ON) | LIVE (`apache-2.0`, PyPI URL, Discussions ON) | `2026-12-08` (`r1.1.1`) |
| **PyPI Package (A-Tier)** | `https://pypi.org/project/homunculus-mcp/1.1.2/` (Trusted Publisher CI `48902310447`) | LIVE (`1.1.2`, immutable on PyPI) | `2026-12-11` (`r1.1.2`) |
| **Official MCP Registry (A-Tier)** | `https://registry.modelcontextprotocol.io` (`io.github.Alchemical-3D/homunculus@1.1.2`, OIDC CI `48902310447`) | LIVE (`1.1.2`) | `2026-12-11` (`r1.1.2`) |
| **Awesome Lists & Directories (B-Tier)** | `wong2/awesome-mcp-servers` (`https://mcpservers.org/servers/alchemical-3d/homunculus`, README badge added); `hesreallyhim/awesome-claude-code` (paused upstream) *(C-tier skipped by policy)* | **LIVE** (`mcpservers.org`) | `2026-12-09` |
| **Wave 2 — Show HN & X Thread** | `https://news.ycombinator.com/submit` + X 6-tweet thread (6 days after Apprentice Show HN) | Scheduled **Wed Dec 16 (`8:00–9:30 AM CST`)** | — |
| **Wave 2 — Obsidian Community (S-Tier)** | `r/ObsidianMD` + Obsidian Forum (Share & Showcase) | Scheduled **Thu Dec 17 (`9:00–11:00 AM CST`)** | — |
| **Wave 2 — `r/ClaudeAI` (+ `r/cursor` / Discord)** | `r/ClaudeAI` (4 days after Apprentice `r/ClaudeAI`) + optional Discord recap | Scheduled **Fri Dec 18 (`9:00–11:00 AM CST`)** | — |

---

## 4. Pre-Release Graduation Gate Checklist (One-Pass Gate — Run BEFORE Tagging or Publishing)

> **Immutable-Registry Rule:** PyPI and the Official MCP Registry are immutable per version string. Complete **every step below in one pass BEFORE pushing tags or publishing a GitHub Release** so no follow-up re-cuts are needed.

1. **Whole-Repo Stale-Info & Skill-Pack Sweep (`*.md` + `docs/images/*.svg` + `skills/`):**
   - Grep *every* Markdown file, SVG `<text>` line, and `skills/` pack file across the repo for: prior release tags framed as current, superseded test counts, superseded `AGENTS.md` byte sizes (`wc -c plugin/rules/AGENTS.md`), superseded Core/Pack skill counts, legacy `v0.3.x` rule/trigger names (`verifiable-accuracy.md`, manual copy paths, `/learn`), and outdated workflow descriptions.
   - Verify every runnable CLI command, MCP tool/action, installer flag, hook marker, and pack script in `docs/Commands_and_Reference_Guide.md`, `HOMUNCULUS_START_HERE.md`, `Quick_Start_and_Setup_Guide.md`, and `HOMUNCULUS_UPDATE.md` against `scripts/install.py`, `homunculus/__main__.py`, `homunculus/mcp_stdio.py`, `homunculus/hook.py`, and `homunculus/packs/__init__.py` (catching both newly added and removed commands).
2. **SVG Layout, Raster PNG & Visual Inspection Gate:**
   - Verify every SVG card grid, skill count badge, and footer reflects the exact current Core + Pack inventory and `AGENTS.md` size; re-render `homunculus_hero_card.png` (`rsvg-convert`) whenever `homunculus_hero_card.svg` changes.
   - Visually inspect every modified SVG (via temporary `rsvg-convert` PNG) and hero PNG with `read_file` to catch clipping, overlap, or missing cards.
3. **Drift-Guard Ratchet (`scripts/check_docs_drift.py`):**
   - Append every newly retired version, test count, rule byte size, skill count, and legacy filename to `SUPERSEDED_TOKENS` in `scripts/check_docs_drift.py`.
   - Run `python3 -B scripts/check_docs_drift.py` (must print `OK` with version parity, live `Commands_and_Reference_Guide.md` command/action/pack parity, pinned `--branch r<ver>`, `Phase 0` guard, and `LICENSE` present).
4. **Offline Suite & Compliance Audits:**
   - Run `python3 -B -m unittest discover -s tests -p "test_*.py"` (`77/77` OK).
   - Run `homunculus_verify` on `docs/Commands_and_Reference_Guide.md` against live source files (`0` unbacked claims — catches removed/renamed commands and stale defaults).
   - Run `homunculus_audit(mode="portability")` (`0` violations), `homunculus_audit(mode="repo_docs")` (`0` issues), and `homunculus_audit(mode="boundary_worktree")` (`0` findings).
   - Verify plain `LICENSE` is canonical Apache-2.0 text (no Ko-fi outside `README.md` + `docs/FAQ.md`).
5. **Downstream Portal & Shared Asset Sweep (`alchemical-3d.github.io`):**
   - Grep the *entire* `alchemical-3d.github.io/docs/` tree (`docs/index.md`, `docs/ai/index.md`, `docs/ai/homunculus.md`, and `docs/assets/images/ai/diagram_workflows_and_packs.svg`) for prior release pills/stats; mirror any updated shared SVGs byte-for-byte; verify `/releases/latest` links and `mkdocs build --strict` PASS.
6. **Local Plugin, Exports & Memory Sync:**
   - Run single unchained `python3 -B scripts/install.py --sync-installed` and confirm `--inspect` reports `in_sync: true`, `installed_read_only: true`, and exact `git_tag`.
   - Refresh `Exports/Discord_Homunculus_Apprentice_Announcement.md`, `Homunculus_Software.md`, and stamp **Last Synced** dates in this ledger.
