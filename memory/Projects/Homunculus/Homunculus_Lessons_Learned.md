---
project: "Homunculus"
entity: "Alchemical-3D"
compartment: "cleanroom"
note_type: "lessons_learned"
last_synced: "2026-12-07"
---

# 🧠 Homunculus — AI Co-Engineering & Architecture Lessons Learned (`Homunculus_Lessons_Learned`)

Part of the [`README.md`](../../README.md) and companion engineering ledger for [`Homunculus`](Homunculus.md) (`https://github.com/Alchemical-3D/Homunculus`).

> [!IMPORTANT]
> **Purpose & Operating Contract (Homunculus v2)**
> Persistent engineering feedback ledger for the **Clean-Room `Homunculus` v2 Framework** (`compartment: "cleanroom"`).
> - Consult `SUBSYSTEM-INVARIANTS` and run `homunculus_memory(action="kickstart", project="Homunculus")` / `preflight` before refactoring `homunculus/` modules, MCP tools, hooks, or skill packs.
> - **Clean-Room Hygiene:** Keep active entries free of hardcoded workstation paths or sibling-project identifiers so private context never bleeds into shipped code.

---

## 1. Subsystem-Indexed Invariants & Anti-Bloat Matrix (`Chesterton's Fence`)

<!-- SUBSYSTEM-INVARIANTS:START -->
| Subsystem / Module | Must-Keep Invariants (`Chesterton's Fence`) | Retired Bloat / Anti-Patterns (`Never Re-Add`) | Reference |
| :--- | :--- | :--- | :--- |
| **`homunculus/claims/` (`homunculus_verify`)** | Closed-world quantitative/`[CALC]` lock (`27` `QUALIFIER_GROUPS`), Markdown table `(qty, noun)` cell-pair indexing, on-demand `git rev-parse --verify` SHA & 24-byte PNG `IHDR` indexing, `[TBD_SPECULATIVE_GUESS]` bracket smuggling closure, `CROSS_ENTITY_CONTAMINATION` & `ABS/ASA -> TPU` firewall, Quarantine/Lessons/Frontmatter/URL exclusion, discrete `#L` anchor checks, pure-JSON `SourceIndex` cache (`0` `pickle`), and trailing POSIX path-suffix indexing (`_normalize_file_ref`). | Rejecting `_Hardware.md` `Ø` diameters when `(.F. bore)` is stripped; flagging Homunculus `.py` tool names or `"0 <noun>"` absence phrasing as unbacked; allowing `[TBD: ... (recommend 95A)]`; mutating `Directory/` during read-only checks; pickle-based caches. | `homunculus/claims/_engine.py`, `homunculus/claims/verify.py` |
| **`homunculus/memory/` (`homunculus_memory`)** | Engine-vs-Data separation: 100% writable Git-backed Markdown in `<memory_root>/` + disposable SQLite FTS5 cache (`.cache/memory_fts.db`) + opt-in local embeddings; 3-state gravity (`pinned`, `active`, `archived`); strict `entity:` isolation + `shared` shelf (`Principles/`, `Host_Runtime/`, `Profile/`); non-blocking `audit`; clean `sync_tree` and `handoff`. | Locking `<memory_root>/` read-only with `0444`, `governance_seal.json`, or `Ring 0` sudo ceremonies; maintaining legacy static `*_memory_index.json`, `*_Decision_Router.md`, or `TIER0–TIER5` pagination sprawl. | `homunculus/memory/store.py`, `homunculus/memory/fts_index.py`, `homunculus/memory/recall.py` |
| **`homunculus/safety/` (`homunculus_audit`)** | Pure-stdlib AST zero-pip portability scanner (`include` multi-file package dirs with `__init__.py`, lazy `try/except ImportError` optional deps, `.cache/` exclusions) and live staged/worktree/push compartment & secret boundary scanner (`UTF-8/16/32`, `.xlsx/.docx/.3mf` ZIP XML, BiDi/Tag checks). | Caching `boundary_staged` results; scanning gitignored `.cache/` runtime files in `portability`; top-level `PIL`/`numpy` imports in shipped scripts. | `homunculus/safety/boundary.py`, `homunculus/safety/portability.py` |
| **`homunculus/sandbox/` (`homunculus_sandbox`)** | 3-tier Cross-OS CoW isolation (`bwrap` hardened namespaces + read-only binds -> `APFS` -> `copytree` + SHA-256 host check), `EROFS` cache fallback, `VALIDATOR_CRASH` (`rc in (2,126,127)`) + `WRONG_FAULT_SIGNATURE` fail-closed checks, and `transcript_full.jsonl` `[TRUNCATED_TRANSCRIPT_FIELD]` gate. | Counting `rc=2` CLI syntax crashes as caught faults; mutating live host files during dry-run; counting target-repo `.py` reads as oracle snoops. | `homunculus/sandbox/runner.py`, `homunculus/sandbox/_runner_engine.py` |
| **`homunculus/hook.py` & `scripts/install.py` (`CoreGuard`)** | Installed plugin copy under `~/.gemini/config/plugins/homunculus` locked read-only (`0444`) and guarded by `PreToolUse` CoreGuard; upgrades permitted exclusively via single unchained invocations of `scripts/install.py` (`install.sh`/`install.ps1`); canonical always-on rule shipped as `plugin/rules/AGENTS.md` (with automatic non-destructive `~/.claude/rules/homunculus.md` on Claude Code); zero sidecar version coupling in Homunculus global rules. | Ad-hoc agent edits to installed plugin files; shipping custom-named `rules/homunculus.md` without `trigger: always_on` (silently dropped by Antigravity); hardcoding sibling sidecar telemetry schemas into Homunculus global rules; legacy v0.3.8 `~/.gemini/config/{rules,skills}` symlinks. | `homunculus/hook.py`, `scripts/install.py`, `plugin/rules/AGENTS.md` |
| **`skills/packs/hardware/` (`inspect_hardware_ecosystem.py`)** | Pure-stdlib STEP/STL outer bounding boxes (`X × Y × Z mm`, unit scale detection + `CIRCLE`/`EDGE_CURVE` arc sampling + `VERTEX_POINT` fallback), closed-mesh volumes (`cm³`), STEP<->STL parity (`<= 0.20mm`), `Doc Ref` audit, `.cfg` pinouts, `[GIT_PROVENANCE]` header, `[COVERAGE_RECEIPT]` footer, `[CAD STOP GATE]`. | Closed `360°` circular surface histograms (`top_bores`/`cylindrical_features`), `--json-out` telemetry dumps, legacy `Hardware_Manifests/` fallback, guessing COTS parts (`Ø6.00mm (Magnet)`) or print mass (`solid_abs_g`), classifying `.F. bore` vs `.T. pin/boss` or `coaxial`, or emitting `### STEP Feature Axis & Coordinate Clusters`. | `skills/packs/hardware/hardware-cad-inspector/scripts/inspect_hardware_ecosystem.py` |
| **`skills/packs/studio/` (`audit_repo_docs.py`, `format_image.py`, `render_diagram.py`)** | Lazy `PIL` loading + `_inspect_png_stdlib`, `[COVERAGE_RECEIPT]` footer, `--repo-root` isolated link/CAD resolution, `.homunculus_brand.json` config, `repo_type == "hardware"` gating for fastener checks, zero read-only side-effects. | Top-level `PIL`/`numpy` imports; hardcoded vendor affiliate URLs; running hardware fastener checks on pure software repositories. | `skills/packs/studio/`, `homunculus/packs/__init__.py` |
| **`skills/packs/learning/` (`teach_brief.py`)** | Subagent execution containment inside `<study_briefs_root>` and brain `scratch/`, cold-start ambiguity fail-closed, `3-vector` anti-negative-hallucination guard, canonical Gemini 4 Hydrogen/Neon/Carbon routing (no `flash`/`pro` outputs), and in-process `homunculus_verify` SHA-256 pinning. | Direct unverified `<memory_root>` writes, permissive `/tmp` allowlists, `init-brief --out` inside `<memory_root>/`, or legacy `flash` model outputs. | `skills/packs/learning/teach-me/scripts/teach_brief.py` |
<!-- SUBSYSTEM-INVARIANTS:END -->

---

## 2. Active Lessons (`pinned` & `active`)

### `LL-V2-01` [pinned] [TRAP] — Ask Before Coding Heuristics & Keep Retired v0.3.x Artifacts Out of Active Memory (`2026-12-04`)
- **Scope:** `global`
- **Symptom / Trap:** Adding deeper regex heuristics into core engines whenever an edge case appears creates recursive false-positive churn, and leaving retired v0.3.x Ring-0 scripts, legacy index files, or superseded plans alongside the living v2 ecosystem poisons FTS5 recall and misleads both local agents and new users.
- **Root Cause:** Deterministic validators measure *structure*, not *human design intent*, and FTS5 indexes all `active`/`pinned` Markdown notes indiscriminately across the vault.
- **Verified Resolution & Permanent Guardrail:** Halt and ask the engineer (`ask_question` / `[TBD: ...]`) before adding heuristics to core validators, and delete/archive retired scripts and superseded v0.3.x docs cleanly (relying on Git revision history rather than keeping dead copies alongside active v2 code and memory).

### `LL-V2-02` [pinned] [TRAP] — Antigravity silently skips custom-named `plugin/rules/*.md` files lacking `trigger: always_on`, and Claude Code ignores `~/.claude/plugins/*/rules/` (`2026-12-07`)
- **Scope:** `host:antigravity_plugins`
- **Symptom / Trap:** `agy plugin list` reported `homunculus` enabled with `1 rule` alongside active hooks, MCP tools, and 13 skills, yet `<user_rules>` never injected `plugin/rules/homunculus.md` (silently dropping ALL Homunculus always-on rules and the Project State Ledger). Similarly, Claude Code does not auto-load `~/.claude/plugins/homunculus/rules/*`, and standalone `uvx homunculus-mcp` ships no rule files.
- **Root Cause:** Antigravity only auto-injects standalone `AGENTS.md`/`GEMINI.md` files without frontmatter (other `rules/*.md` files without `trigger: always_on` fall back to `manual`), and deduplicates rules by resolved file path rather than basename. Claude Code auto-loads `~/.claude/rules/*.md` (and `<workspace>/.claude/rules/*.md`), while standalone MCP hosts rely on `initialize.instructions`.
- **Verified Resolution & Permanent Guardrail:** Ship Homunculus's canonical rule as `plugin/rules/AGENTS.md` (zero frontmatter, cleanly coexisting alongside sibling plugins like `apprentice/rules/AGENTS.md`), auto-export `~/.claude/rules/homunculus.md` non-destructively (with manifest-tracked safe uninstall) on `--client claude`, include compact ledger guidance in `mcp_stdio.py` `initialize.instructions`, and keep `test_v2_phase1_core_guard.py` + `test_v2_phase4_packaging.py` asserting `rules/AGENTS.md` exists and `rules/homunculus.md` does not.

### `LL-060` [PINNED] [WIN] — Acyclic 4-layer rework, hook_fastpath & hardened public safety CLI (b4a3fef) (`2026-12-18`)
- **Scope:** `global`
- **Symptom / Trap:** Completed full 5-phase architectural rework + MR-02 pre-push red-team hardening (`1a951d4..b4a3fef`, merged to main, installed runtime synced `in_sync: true`, Engineering `pre_push_engineering_guard.sh` migrated in lockstep).
- **Root Cause:** Monolithic engines (`claims/_engine.py` 4617L, `sandbox/_runner_engine.py` 2195L), eager hook/MCP/safety imports, `_boundary_engine.py` crutch shim, and pre-push gaps (deleted/overwritten history smuggling, evil merge `--cc`, NUL-poisoned text, diff-header `+++ /dev/null` spoofing, `.lstrip("./")` stripping root `.env`).
- **Guardrail:** Keep homunculus/ strictly acyclic (0 cycles, 0 sys.modules writes, 0 load_engine_module, 0 cross-module private prod imports, 0 dead imports), keep hook_fastpath.py at 0 heavy imports, invoke pre-push checks via public `python3 -B -m homunculus.safety` (never `_boundary_engine.py`), and keep normalize_relpath() (never `.lstrip("./")`) plus RT-01..RT-14 tests green (`133/133` tests, `SBX-20261218_074041-796fdb32`, `VRF-3170e957c3fb`).
