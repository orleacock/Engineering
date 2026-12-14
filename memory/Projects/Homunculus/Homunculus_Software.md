---
project: "Homunculus"
entity: "Alchemical-3D"
compartment: "cleanroom"
telemetry_domain: "software"
local_path: "/home/orin/Projects/Alchemical3D/Homunculus"
last_synced: "2026-12-13"
---

# Homunculus — Software, CLI & MCP Telemetry (`_Software.md`)

> **Authoritative Software Truth Ledger**: Indexed by `homunculus_memory` FTS5 and verified by `homunculus_verify` for `Homunculus` (`r1.1.2`, `entity: Alchemical-3D`).

---

## 1. Core Python Package (`homunculus/`) & Installer

| Module Path | Role | Line Count |
| :--- | :--- | :---: |
| `homunculus/__init__.py` | Package version (`1.1.2` / `r1.1.2`) & metadata | `4` |
| `homunculus/__main__.py` | Unified CLI (`status`, `memory` incl. `weekly-cleanup`, `verify`, `audit`, `sandbox`, `hook`, `mcp`; `DEFAULT_CHAR_BUDGET=8000`, `--compact`, `--limit`) | `343` |
| `homunculus/config.py` | Workspace `.homunculus.json` discovery, `safe_cwd()`, pack registry (`VALID_PACKS`, `PACK_SKILLS`) | `201` |
| `homunculus/_shell.py` | Cross-OS shell tokenization, UTF-8 stdio & Windows path helpers | `111` |
| `homunculus/hook.py` | `SessionStart`/`PreInvocation` banner, Turn-1 weekly cleanup notice, lean post-compact resync & freshness-gated `working_ledger.md` pointer, and `PreToolUse` CoreGuard | `992` |
| `homunculus/mcp_stdio.py` | Pure-stdlib JSON-RPC stdio MCP server (`homunculus_memory` 14 actions incl. `weekly_cleanup`, `homunculus_verify`, `homunculus_audit`, `homunculus_sandbox`), workspace-less home `.homunculus.json` fallback & `initialize.instructions` | `542` |
| `homunculus/_compat_paths.py` | Lightweight pure-stdlib shared helpers (frontmatter, flock, AST stdlib check, engine loader) | `343` |
| `homunculus/_compat_gateway.py` | Pure-stdlib v2 compatibility facade for optional pack scripts (`upsert_hardware_manifest`, `get_context_pack`, `promote_document`) | `314` |
| `homunculus/memory/store.py` | Writable Markdown vault CRUD, 3-state gravity (`pinned`/`active`/`archived`), `Status-Note`-stripped indexing, dated `Handoffs/` with archived/quarantine anchor filters, `summary` & `limit`, `promote_principle` | `1,203` |
| `homunculus/memory/fts_index.py` | Automatic SQLite FTS5 indexer (`.cache/memory_fts.db`) with per-chunk `chunks_vec` preservation & selective archival eviction | `421` |
| `homunculus/memory/recall.py` | Entity-isolated `kickstart`, `preflight`, shelf-aware `1200`/`900` Markdown-safe truncation, `overflow_index` (`K=6`), `compact=True` mode & `ledger_memory_line` | `768` |
| `homunculus/memory/embeddings.py` | Opt-in local OpenAI-compatible embeddings reranker (Nomic prefixes, RRF, fail-fast) | `234` |
| `homunculus/memory/hygiene.py` | Non-blocking vault hygiene audit (`Projects/` + `Handoffs/`, relative/Windows/wikilink cross-entity checks) & zero-daemon weekly Sunday→Monday cleanup gate (`~/.cache/homunculus/weekly/`, CRLF-normalized SHA-256 diff, fail-closed `ack`) | `577` |
| `homunculus/memory/migrate.py` | Non-destructive v0.3.8 -> r1.x migration (unlocks `0444`, archives legacy seals) | `158` |
| `homunculus/memory/tree.py` | `AUTO-TREE` and `Directory/` index generator | `147` |
| `homunculus/claims/verify.py` + `_engine.py` | Deterministic claim/math/citation verifier (`VRF-<12hex>`) | `55` + `4,617` |
| `homunculus/safety/boundary.py` + `_boundary_engine.py` | Live staged/worktree/push secret & compartment firewall (thread-safe `RLock`) | `95` + `1,217` |
| `homunculus/safety/portability.py` + `_portability_engine.py` | Zero-PII & zero-pip AST portability auditor | `15` + `408` |
| `homunculus/sandbox/runner.py` + `_runner_engine.py` | Cross-OS Copy-on-Write (`bwrap`/APFS/`copytree`) validation sandbox | `100` + `2,183` |
| `homunculus/packs/__init__.py` | Lazy loader & isolated subprocess runner (`run_repo_docs_audit`) for optional skill packs | `92` |
| `scripts/install.py` + `install.sh` / `install.ps1` | Cross-OS atomic installer (`rules/AGENTS.md`, Claude `~/.claude/rules/homunculus.md`, Cursor `.mdc`, Generic `AGENTS.md`, `--inspect`, `--sync-installed` w/ `git_sha` provenance refresh, `--uninstall`) | `1,154` |
| `scripts/check_docs_drift.py` | Release metadata, `server.json`, superseded-token & live `Commands_and_Reference_Guide.md` command/action/flag/pack parity guard | `185` |

---

## 2. Core & Optional Skill Pack Scripts

| Pack | Script Path | Purpose |
| :--- | :--- | :--- |
| `core` | `skills/core/problem-solve/scripts/problem_solve.py` | Parallel CoW empirical debugging, diff-masking audit & live Decisions graduation |
| `studio` | `skills/packs/studio/doc-and-card-studio/scripts/audit_repo_docs.py` | Markdown, link, alert, and card compliance auditor |
| `studio` | `skills/packs/studio/doc-and-card-studio/scripts/format_image.py` | Rounded-corner drop-shadow card formatter (lazy `PIL` + stdlib PNG inspector) |
| `studio` | `skills/packs/studio/visual-studio/scripts/render_diagram.py` | Publication-grade SVG (+ opt-in PNG) engineering diagram renderer |
| `hardware` | `skills/packs/hardware/hardware-cad-inspector/scripts/inspect_hardware_ecosystem.py` | Pure-stdlib STEP/STL outer envelopes, closed-mesh volumes, and `.cfg` pinout telemetry |
| `learning` | `skills/packs/learning/teach-me/scripts/teach_brief.py` | Throw-away subagent `Brief+` technical explainer & verifier |
| `voice` | `skills/packs/voice/author-voice-cadence/scripts/extract_voice_cadence.py` | Stylometric cadence & exemplar extractor |

---

## 3. Unit Test Suite (`tests/` — `10` suites, `85` tests)

| Test File | Scope |
| :--- | :--- |
| `tests/test_v2_phase1_core_guard.py` | Config, pack parsing, `plugin/rules/AGENTS.md` budget & compact ledger contract, `PreToolUse` CoreGuard |
| `tests/test_v2_phase2_memory.py` | Writable Markdown store, SQLite FTS5 + Nomic RRF, entity isolation, dated handoffs, `ledger_memory_line`, v0.3.8 migration |
| `tests/test_v2_phase3_engines_mcp.py` | Claims, boundary, portability, sandbox, MCP JSON-RPC stdio round-trip & `initialize.instructions` |
| `tests/test_v2_phase4_packaging.py` | Cross-client installer (`antigravity`, `claude` global/workspace rules, `cursor`, `generic`), read-only locking, `--inspect`/`--sync-installed` |
| `tests/test_v2_phase5_pack_runtime.py` | Optional pack scripts (`studio`, `hardware`, `learning`, `voice`) executed from read-only installed plugin |
| `tests/test_v2_phase6_cross_os.py` | Windows NT pipe-deadlock guard, PowerShell CoreGuard red-team, Python 3.10–3.13 eager annotations, cross-OS quoting |
| `tests/test_v2_phase7_install_safety.py` | Fail-closed install/uninstall target guards, symlink safety, non-destructive workspace rule preservation |
| `tests/test_wave22_handoff_and_verify.py` | `handoff` `body_file` parity, `>4 KB` audit spill bundles, PEP 515 & warning-synonym verification |
| `tests/test_problem_solve.py` | `/problem-solve` context seed, parallel CoW sandbox eval, diff-masking red-team & verified Decisions graduation |
| `tests/test_v2_context_efficiency.py` | Track A + lean Track B (recall truncation safety, `overflow_index`, `compact=True`, home fallback, `list_handoffs` `summary`/`limit`, lean compaction resync & freshness-gated `working_ledger.md` hooks), 4 hygiene-engine regression tests & Option A weekly cleanup gate (`PLUGIN_DATA` parity, SHA-256 rollover diff, fail-closed `ack`) |
