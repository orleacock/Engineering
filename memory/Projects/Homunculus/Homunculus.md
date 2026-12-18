---
project: "Homunculus"
entity: "Alchemical-3D"
compartment: "cleanroom"
project_type: "software"
status: "r1.1.2 (Engine-vs-Data Separation, FTS5+Nomic Dynamic Memory, Session Handoff, Track A+B Context Efficiency, Commands Guide, /problem-solve, MCP Server, CoreGuard & Modular Packs)"
local_path: "/home/orin/Projects/Alchemical3D/Homunculus"
repo_head_sha: "b4a3feff6a7c"
tree_hash: "36dc21419369"
task_umbrella: "../../Tasks/Alchemical-3D_Tasks.md"
last_synced: "2026-12-18"
---

## 🧭 Homunculus Companion Notes & Project Navigation

| Artifact Role | File Link | Purpose |
| :--- | :--- | :--- |
| **Project Hub (`AUTO-TREE`)** | [`Homunculus.md`](Homunculus.md) | Canonical v2 architecture overview, `SESSION-HANDOFF`, and `AUTO-TREE`. |
| **Software Telemetry** | [`Homunculus_Software.md`](Homunculus_Software.md) | Live `homunculus/` package modules, MCP tools, CLI entrypoints, and `tests/test_v2_*.py` receipts. |
| **Lessons Learned & Invariants** | [`Homunculus_Lessons_Learned.md`](Homunculus_Lessons_Learned.md) | Subsystem invariants (`Chesterton's Fence`) and active v2 guardrails. |
| **Procedural Playbooks (`PB-xx`)** | [`Homunculus_Playbooks.md`](Homunculus_Playbooks.md) | Reusable v2 release, testing, and skill-pack workflows (`PB-HOM-01`, `PB-HOM-02`). |
| **Unverified Quarantine Zone** | [`Quarantine/Quarantine_README.md`](Quarantine/Quarantine_README.md) | Holding zone for unverified notes (`[QUARANTINED — DO NOT CITE AS FACT]`). |
| **Active Task Umbrella** | [`Alchemical-3D_Tasks.md`](../../Tasks/Alchemical-3D_Tasks.md#Homunculus) | Single-writer task tracker for `Alchemical-3D`. |

---

# 🧬 Homunculus v2 (Portable AI Co-Engineering & Verification Framework)

Part of [`README.md`](../../README.md)

## 🔒 Concept & Architecture ("Why")
- **Core Identity (`Truth > Comfort`):** `Homunculus` is a portable, pure-stdlib Python `3.10+` AI co-engineering framework (`Apache-2.0`, `https://github.com/Alchemical-3D/Homunculus`) providing dynamic Markdown-first FTS5 memory, deterministic claim/math verification, multi-compartment data/portability audits, Copy-on-Write sandboxing, and modular domain skill packs.
- **Governing 4-Tier Priority Law:** `1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed`.
- **Engine-vs-Data Separation (v2 Core Remodel):**
  - **Protected Engine (`CoreGuard`):** Installed plugin runtime under `~/.gemini/config/plugins/homunculus` is locked read-only (`0444`) and guarded by `PreToolUse` `homunculus hook`. Upgrades run strictly through single, unchained invocations of `scripts/install.py` (`install.sh` / `install.ps1`).
  - **Writable Dynamic Memory (`<memory_root>/`):** 100% writable Git-backed Markdown (Headless or Obsidian Vault mode) indexed automatically into a disposable SQLite FTS5 cache (`.cache/memory_fts.db`) with opt-in local embeddings and 3-state gravity (`pinned`, `active`, `archived`).
- **4-Tool MCP Server (`homunculus_homunculus`):**
  - `homunculus_memory` (`kickstart`, `preflight`, `recall`, `add`, `set_status`, `handoff`, `list_handoffs`, `sync_tree`, `audit`, `weekly_cleanup`, `promote_principle`, `migrate`, `init`, `init_project`)
  - `homunculus_verify` (deterministic quantitative/dimensional `[CALC]` & citation verification -> `VRF-<12hex>`)
  - `homunculus_audit` (`boundary_staged`, `boundary_worktree`, `boundary_paths`, `portability`, `memory_hygiene`, `repo_docs`)
  - `homunculus_sandbox` (cross-OS Copy-on-Write `bwrap`/APFS/`copytree` isolated validation bench)
- **Modular Skill Packs (`skills/core/` + `skills/packs/`):**
  - `core` (`8` skills): `project-memory`, `session-handoff`, `claim-verification`, `pre-commit-gate`, `engineering-sandbox`, `subagent-orchestrator`, `skill-architect`, `problem-solve`
  - Optional packs (`4` packs): `studio` (`doc-and-card-studio`, `visual-studio`), `hardware` (`hardware-cad-inspector`), `learning` (`teach-me`), `voice` (`author-voice-cadence`).

---

## 📍 Repository & File Tree (`AUTO-TREE`)
- **Local Path:** `/home/orin/Projects/Alchemical3D/Homunculus`
- **GitHub Remote:** `git@github-alchemical:Alchemical-3D/Homunculus.git`
- **Installed Plugin:** `~/.gemini/config/plugins/homunculus` (`CoreGuard: ON`, packs: `core, studio, hardware, learning, voice`)

<!-- AUTO-TREE:START -->
```text
Repository: Homunculus | HEAD SHA: b4a3feff6a7c | Tree Hash: 36dc21419369
  .github/
  .github/workflows/
  .github/workflows/ci.yml
  .github/workflows/publish-pypi.yml
  .gitignore
  ARCHITECTURE.md
  CHANGELOG.md
  HOMUNCULUS_START_HERE.md
  HOMUNCULUS_UPDATE.md
  LICENSE
  MANIFEST.in
  README.md
  docs/
  docs/Commands_and_Reference_Guide.md
  docs/FAQ.md
  docs/Memory_and_Obsidian_Guide.md
  docs/Quick_Start_and_Setup_Guide.md
  docs/Workflows_and_Skill_Packs_Guide.md
  docs/images/
  docs/images/diagram_how_homunculus_works.svg
  docs/images/diagram_kickstart_handoff_loop.svg
  docs/images/diagram_memory_fts5_vs_nomic.svg
  docs/images/diagram_obsidian_neural_graph.svg
  docs/images/diagram_workflows_and_packs.svg
  docs/images/homunculus_hero_card.svg
  homunculus/
  homunculus/__init__.py
  homunculus/__main__.py
  homunculus/ast_utils.py
  homunculus/claims/
  homunculus/claims/__init__.py
  homunculus/claims/auditor.py
  homunculus/claims/calc.py
  homunculus/claims/constants.py
  homunculus/claims/index.py
  homunculus/claims/provenance.py
  homunculus/claims/registry.py
  homunculus/claims/transcript.py
  homunculus/claims/verify.py
  homunculus/config.py
  homunculus/fs_io.py
  homunculus/hook.py
  homunculus/hook_fastpath.py
  homunculus/hook_state.py
  homunculus/mcp_schemas.py
  homunculus/mcp_stdio.py
  homunculus/memory/
  homunculus/memory/__init__.py
  homunculus/memory/embeddings.py
  homunculus/memory/fts_index.py
  homunculus/memory/gateway.py
  homunculus/memory/handoffs.py
  homunculus/memory/hygiene.py
  homunculus/memory/kickstart.py
  homunculus/memory/migrate.py
  homunculus/memory/recall.py
  homunculus/memory/store.py
  homunculus/memory/tree.py
  homunculus/memory/weekly.py
  homunculus/packs/
  homunculus/packs/__init__.py
  homunculus/proc_utils.py
  homunculus/safety/
  homunculus/safety/__init__.py
  homunculus/safety/__main__.py
  homunculus/safety/boundary.py
  homunculus/safety/decoder.py
  homunculus/safety/git_adapter.py
  homunculus/safety/policy.py
  homunculus/safety/portability.py
  homunculus/safety/scanner.py
  homunculus/sandbox/
  homunculus/sandbox/__init__.py
  homunculus/sandbox/ab_eval.py
  homunculus/sandbox/cli_runner.py
  homunculus/sandbox/cow.py
  homunculus/sandbox/runner.py
  homunculus/sandbox/transcript.py
  homunculus/shell.py
  homunculus/text_utils.py
  install.ps1
  install.sh
  plugin/
  plugin/claude_hooks.json.template
  plugin/hooks.json.template
  plugin/mcp_config.json.template
  plugin/plugin.json
  plugin/rules/
  plugin/rules/AGENTS.md
  pyproject.toml
  scripts/
  scripts/.gitkeep
  scripts/check_docs_drift.py
  scripts/install.py
  server.json
  skills/
  skills/.gitkeep
  skills/core/
  skills/core/claim-verification/
  skills/core/claim-verification/SKILL.md
  skills/core/engineering-sandbox/
  skills/core/engineering-sandbox/SKILL.md
  skills/core/pre-commit-gate/
  skills/core/pre-commit-gate/SKILL.md
  skills/core/problem-solve/
  skills/core/problem-solve/SKILL.md
  skills/core/problem-solve/references/
  skills/core/problem-solve/references/playbook.md
  skills/core/problem-solve/scripts/
  skills/core/problem-solve/scripts/problem_solve.py
  skills/core/project-memory/
  skills/core/project-memory/SKILL.md
  skills/core/session-handoff/
  skills/core/session-handoff/SKILL.md
  skills/core/skill-architect/
  skills/core/skill-architect/SKILL.md
  skills/core/subagent-orchestrator/
  skills/core/subagent-orchestrator/SKILL.md
  skills/packs/
  skills/packs/hardware/
  skills/packs/hardware/hardware-cad-inspector/
  skills/packs/hardware/hardware-cad-inspector/SKILL.md
  skills/packs/hardware/hardware-cad-inspector/scripts/
  skills/packs/hardware/hardware-cad-inspector/scripts/inspect_hardware_ecosystem.py
  skills/packs/learning/
  skills/packs/learning/teach-me/
  skills/packs/learning/teach-me/SKILL.md
  skills/packs/learning/teach-me/references/
  skills/packs/learning/teach-me/references/brief_authoring_playbook.md
  skills/packs/learning/teach-me/scripts/
  skills/packs/learning/teach-me/scripts/teach_attestation.py
  skills/packs/learning/teach-me/scripts/teach_brief.py
  skills/packs/learning/teach-me/scripts/teach_slugs.py
  skills/packs/studio/
  skills/packs/studio/doc-and-card-studio/
  skills/packs/studio/doc-and-card-studio/SKILL.md
  skills/packs/studio/doc-and-card-studio/references/
  skills/packs/studio/doc-and-card-studio/references/doc_templates.md
  skills/packs/studio/doc-and-card-studio/scripts/
  skills/packs/studio/doc-and-card-studio/scripts/audit_repo_docs.py
  skills/packs/studio/doc-and-card-studio/scripts/format_image.py
  skills/packs/studio/visual-studio/
  skills/packs/studio/visual-studio/SKILL.md
  skills/packs/studio/visual-studio/scripts/
  skills/packs/studio/visual-studio/scripts/diagram_builder.py
  skills/packs/studio/visual-studio/scripts/diagram_palettes.py
  skills/packs/studio/visual-studio/scripts/render_diagram.py
  skills/packs/voice/
  skills/packs/voice/author-voice-cadence/
  skills/packs/voice/author-voice-cadence/SKILL.md
  skills/packs/voice/author-voice-cadence/corpus_inbox/
  skills/packs/voice/author-voice-cadence/corpus_inbox/.gitkeep
  skills/packs/voice/author-voice-cadence/scripts/
  skills/packs/voice/author-voice-cadence/scripts/extract_voice_cadence.py
  skills/packs/voice/author-voice-cadence/templates/
  skills/packs/voice/author-voice-cadence/templates/Cadence_Report_Template.md
  skills/packs/voice/author-voice-cadence/templates/Voice_Profile_Template.md
  templates/
  templates/.gitkeep
  templates/diagrams/
  templates/diagrams/Diagram_Blueprints/
  templates/diagrams/Diagram_Blueprints/Benchmark_Progression_Dashboard_Blueprint.md
  templates/diagrams/Diagram_Blueprints/Column_DataFlow_Blueprint.md
  templates/diagrams/Diagram_Blueprints/Engineering_Comparison_Card_Blueprint.md
  templates/diagrams/Diagram_Blueprints/Hardware_Pinout_and_Pneumatic_Blueprint.md
  templates/diagrams/Diagram_Blueprints/Layered_Architecture_Blueprint.md
  templates/diagrams/Diagram_Blueprints/Spatial_Topology_Blueprint.md
  templates/diagrams/Diagram_Palettes.json
  templates/homunculus_safety.example.json
  templates/hooks/
  templates/hooks/post-worktree-sync.sh
  templates/hooks/pre-commit.sh
  templates/hooks/pre-push.sh
  templates/ignore/
  templates/ignore/.claudeignore
  templates/ignore/.cursorignore
  templates/ignore/.geminiignore
  tests/
  tests/.gitkeep
  tests/_test_compat.py
  tests/test_architecture_invariants.py
  tests/test_phase0_bug_fixes.py
  tests/test_problem_solve.py
  tests/test_safety_prepush_redteam.py
  tests/test_v2_context_efficiency.py
  tests/test_v2_entity_isolation_and_sandbox_tier.py
  tests/test_v2_phase1_core_guard.py
  tests/test_v2_phase2_memory.py
  tests/test_v2_phase3_engines_mcp.py
  tests/test_v2_phase4_packaging.py
  tests/test_v2_phase5_pack_runtime.py
  tests/test_v2_phase6_cross_os.py
  tests/test_v2_phase7_install_safety.py
  tests/test_v2_watchdog_and_receipts.py
  tests/test_wave22_handoff_and_verify.py
```
<!-- AUTO-TREE:END -->

---

## Session Handoff
<!-- SESSION-HANDOFF:START -->
- **Updated:** `2026-12-14`
- **HEAD SHA:** `24043b207449`
- **Summary:** Ported stale `stash@{0}` GFM alert & bold-header blank-line spacing lint into v2 `doc-and-card-studio` (`SKILL.md`, `references/doc_templates.md`, `scripts/audit_repo_docs.py`), fixed `hardware-cad-inspector/SKILL.md:11`, added unit test coverage (`test_audit_repo_docs_gfm_alert_and_bold_header_spacing`), added `## Unreleased` section to `CHANGELOG.md`, dropped `stash@{0}`, and synced the locked Antigravity plugin (`CoreGuard: ON`, `in_sync: true`). Verified `86/86` tests PASS, `check_docs_drift.py` PASS (`14` files), `boundary_worktree` `0` findings, `portability` `0/115` violations, and `audit_repo_docs.py` `0/35` issues.
- **Next Steps:**
- Decide whether to push `24043b2` to `origin/main` and cut `r1.1.3` (`PB-HOM-03`) or branch the next shippable module cleanly off `main`
<!-- SESSION-HANDOFF:END -->
