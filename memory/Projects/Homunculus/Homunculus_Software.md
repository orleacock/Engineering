---
project: "Homunculus"
entity: "Alchemical-3D"
compartment: "cleanroom"
telemetry_domain: "software"
local_path: "/home/orin/Projects/Alchemical3D/Homunculus"
last_synced: "2026-12-04"
---

# Homunculus — Software, CLI & MCP Telemetry (`_Software.md`)

> **Authoritative Software Truth Ledger**: Indexed by `homunculus_memory` FTS5 and verified by `homunculus_verify` for `Homunculus` (`v2.0.0-alpha.1`, `entity: Alchemical-3D`).

---

## 1. Core Python Package (`homunculus/`) & Installer

| Module Path | Role | Line Count |
| :--- | :--- | :---: |
| `homunculus/__init__.py` | Package version (`2.0.0-alpha.1`) & metadata | `4` |
| `homunculus/__main__.py` | Unified CLI (`status`, `memory`, `verify`, `audit`, `sandbox`, `hook`, `mcp`) | `289` |
| `homunculus/config.py` | Workspace `.homunculus.json` discovery, pack registry (`VALID_PACKS`, `PACK_SKILLS`) | `165` |
| `homunculus/hook.py` | `PreToolUse` CoreGuard protecting installed read-only plugin runtime | `285` |
| `homunculus/mcp_stdio.py` | Pure-stdlib JSON-RPC stdio MCP server (`homunculus_memory`, `homunculus_verify`, `homunculus_audit`, `homunculus_sandbox`) | `429` |
| `homunculus/_compat_paths.py` | Lightweight pure-stdlib shared helpers (frontmatter, flock, AST stdlib check, engine loader) | `317` |
| `homunculus/_compat_gateway.py` | Pure-stdlib v2 compatibility facade for optional pack scripts (`upsert_hardware_manifest`, `get_context_pack`, `promote_document`) | `147` |
| `homunculus/memory/store.py` | Writable Markdown vault CRUD, 3-state gravity (`pinned`/`active`/`archived`), `handoff`, `promote_principle` | `727` |
| `homunculus/memory/fts_index.py` | Automatic SQLite FTS5 indexer (`.cache/memory_fts.db`) | `385` |
| `homunculus/memory/recall.py` | Entity-isolated `kickstart`, `preflight`, and ranked `recall` | `293` |
| `homunculus/memory/embeddings.py` | Opt-in local OpenAI-compatible embeddings reranker | `190` |
| `homunculus/memory/hygiene.py` | Non-blocking vault hygiene audit | `191` |
| `homunculus/memory/migrate.py` | Non-destructive v0.3.8 -> v2 migration (unlocks `0444`, archives legacy seals) | `148` |
| `homunculus/memory/tree.py` | `AUTO-TREE` and `Directory/` index generator | `143` |
| `homunculus/claims/verify.py` + `_engine.py` | Deterministic claim/math/citation verifier (`VRF-<12hex>`) | `58` + `4,567` |
| `homunculus/safety/boundary.py` + `_boundary_engine.py` | Live staged/worktree/push secret & compartment firewall | `87` + `1,199` |
| `homunculus/safety/portability.py` + `_portability_engine.py` | Zero-PII & zero-pip AST portability auditor | `15` + `408` |
| `homunculus/sandbox/runner.py` + `_runner_engine.py` | Cross-OS Copy-on-Write (`bwrap`/APFS/`copytree`) validation sandbox | `90` + `2,128` |
| `homunculus/packs/__init__.py` | Lazy loader for optional skill packs (`studio`, `hardware`, `learning`, `voice`) | `62` |
| `scripts/install.py` + `install.sh` / `install.ps1` | Cross-OS pure-stdlib installer (`--client`, `--packs`, `--upgrade`, `--uninstall`, `--clean-legacy-symlinks`) | `410` |

---

## 2. Optional Skill Pack Scripts (`skills/packs/`)

| Pack | Script Path | Purpose |
| :--- | :--- | :--- |
| `studio` | `skills/packs/studio/doc-and-card-studio/scripts/audit_repo_docs.py` | Markdown, link, alert, and card compliance auditor |
| `studio` | `skills/packs/studio/doc-and-card-studio/scripts/format_image.py` | Rounded-corner drop-shadow card formatter (lazy `PIL` + stdlib PNG inspector) |
| `studio` | `skills/packs/studio/visual-studio/scripts/render_diagram.py` | Publication-grade SVG (+ opt-in PNG) engineering diagram renderer |
| `hardware` | `skills/packs/hardware/hardware-cad-inspector/scripts/inspect_hardware_ecosystem.py` | Pure-stdlib STEP/STL outer envelopes, closed-mesh volumes, and `.cfg` pinout telemetry |
| `learning` | `skills/packs/learning/teach-me/scripts/teach_brief.py` | Throw-away subagent `Brief+` technical explainer & verifier |
| `voice` | `skills/packs/voice/author-voice-cadence/scripts/extract_voice_cadence.py` | Stylometric cadence & exemplar extractor |

---

## 3. Unit Test Suite (`tests/`)

| Test File | Scope |
| :--- | :--- |
| `tests/test_v2_phase1_core_guard.py` | Config, pack parsing, and `PreToolUse` CoreGuard enforcement |
| `tests/test_v2_phase2_memory.py` | Writable Markdown store, SQLite FTS5 indexing, entity isolation, and v0.3.8 migration |
| `tests/test_v2_phase3_engines_mcp.py` | Claims, boundary, portability, sandbox, and MCP JSON-RPC stdio server |
| `tests/test_v2_phase4_packaging.py` | Cross-client installer, read-only locking, and legacy symlink cleanup |
