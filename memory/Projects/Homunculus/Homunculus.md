---
project: "Homunculus"
entity: "Alchemical-3D"
compartment: "cleanroom"
project_type: "software"
status: "v2.0.0-alpha.1 (Engine-vs-Data Separation, FTS5 Dynamic Memory, MCP Server & Modular Packs)"
local_path: "/home/orin/Projects/Alchemical3D/Homunculus"
repo_head_sha: "f58cff7"
tree_hash: "ce51732b594d"
task_umbrella: "../../Tasks/Alchemical-3D_Tasks.md"
last_synced: "2026-12-04"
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
  - `homunculus_memory` (`kickstart`, `preflight`, `recall`, `add`, `set_status`, `handoff`, `sync_tree`, `audit`, `promote_principle`, `migrate`, `init`, `init_project`)
  - `homunculus_verify` (deterministic quantitative/dimensional `[CALC]` & citation verification -> `VRF-<12hex>`)
  - `homunculus_audit` (`boundary_staged`, `boundary_worktree`, `boundary_paths`, `portability`, `memory_hygiene`, `repo_docs`)
  - `homunculus_sandbox` (cross-OS Copy-on-Write `bwrap`/APFS/`copytree` isolated validation bench)
- **Modular Skill Packs (`skills/core/` + `skills/packs/`):**
  - `core`: `project-memory`, `claim-verification`, `pre-commit-gate`, `engineering-sandbox`, `subagent-orchestrator`, `skill-architect`
  - Optional packs: `studio` (`doc-and-card-studio`, `visual-studio`), `hardware` (`hardware-cad-inspector`), `learning` (`teach-me`), `voice` (`author-voice-cadence`).

---

## 📍 Repository & File Tree (`AUTO-TREE`)
- **Local Path:** `/home/orin/Projects/Alchemical3D/Homunculus`
- **GitHub Remote:** `git@github-alchemical:Alchemical-3D/Homunculus.git`
- **Installed Plugin:** `~/.gemini/config/plugins/homunculus` (`CoreGuard: ON`, packs: `core, studio, hardware, learning, voice`)

<!-- AUTO-TREE:START -->
```text
Repository: Homunculus | HEAD SHA: f58cff7eb1d0 | Tree Hash: ce51732b594d
  .gitignore
  HOMUNCULUS_START_HERE.md
  HOMUNCULUS_UPDATE.md
  LICENSE.md
  README.md
  docs/
  docs/Architecture_and_Memory_Guide.md
  docs/Data_Safety_and_Packs_Guide.md
  homunculus/
  homunculus/__init__.py
  homunculus/__main__.py
  homunculus/_compat_gateway.py
  homunculus/_compat_paths.py
  homunculus/claims/
  homunculus/claims/__init__.py
  homunculus/claims/_engine.py
  homunculus/claims/verify.py
  homunculus/config.py
  homunculus/hook.py
  homunculus/mcp_stdio.py
  homunculus/memory/
  homunculus/memory/__init__.py
  homunculus/memory/embeddings.py
  homunculus/memory/fts_index.py
  homunculus/memory/hygiene.py
  homunculus/memory/migrate.py
  homunculus/memory/recall.py
  homunculus/memory/store.py
  homunculus/memory/tree.py
  homunculus/packs/
  homunculus/packs/__init__.py
  homunculus/safety/
  homunculus/safety/__init__.py
  homunculus/safety/_boundary_engine.py
  homunculus/safety/_portability_engine.py
  homunculus/safety/boundary.py
  homunculus/safety/portability.py
  homunculus/sandbox/
  homunculus/sandbox/__init__.py
  homunculus/sandbox/_runner_engine.py
  homunculus/sandbox/runner.py
  install.ps1
  install.sh
  plugin/
  plugin/claude_hooks.json.template
  plugin/hooks.json.template
  plugin/mcp_config.json.template
  plugin/plugin.json
  plugin/rules/
  plugin/rules/homunculus.md
  scripts/
  scripts/.gitkeep
  scripts/install.py
  skills/
  skills/.gitkeep
  skills/claim-verification/
  skills/claim-verification/scripts/
  skills/core/
  skills/core/claim-verification/
  skills/core/claim-verification/SKILL.md
  skills/core/engineering-sandbox/
  skills/core/engineering-sandbox/SKILL.md
  skills/core/pre-commit-gate/
  skills/core/pre-commit-gate/SKILL.md
  skills/core/project-memory/
  skills/core/project-memory/SKILL.md
  skills/core/skill-architect/
  skills/core/skill-architect/SKILL.md
  skills/core/subagent-orchestrator/
  skills/core/subagent-orchestrator/SKILL.md
  skills/doc-and-card-studio/
  skills/doc-and-card-studio/scripts/
  skills/engineering-sandbox/
  skills/engineering-sandbox/scripts/
  skills/memory-hygiene/
  skills/memory-hygiene/scripts/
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
  skills/packs/learning/teach-me/scripts/teach_brief.py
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
  skills/project-memory/
  skills/project-memory/scripts/
  skills/skill-architect/
  skills/skill-architect/scripts/
  skills/teach-me/
  skills/teach-me/scripts/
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
  tests/test_v2_phase1_core_guard.py
  tests/test_v2_phase2_memory.py
  tests/test_v2_phase3_engines_mcp.py
  tests/test_v2_phase4_packaging.py
```
<!-- AUTO-TREE:END -->

---

## Session Handoff
<!-- SESSION-HANDOFF:START -->
- **Updated:** `2026-12-04`
- **Summary:** Enabled dedicated CPU Nomic Embed v1.5 (homunculus-embed.service on :8085, 0 VRAM), hardened embeddings.py/recall.py/fts_index.py (adaptive cosine filter, Nomic prefixes, N1 hyphenated IDs, query-first fail-fast, NaN/corrupt-blob guards, archive opt-in weight), and red-team hardened Antigravity/Claude hook.py + hooks.json.template (once-per-conversation banner dedup, Windows-safe hook exec, 14/14 CoreGuard attack vectors blocked). Verified 24/24 unit tests, 0/86 portability, 33/33 Suite 2, Apprentice 26-vector [GATE: PASS] (+0.1%), 3/3 Suite 3 cold-agent coexistence, and 2/2 live agy hook red-team tests.
- **Next Steps:**
- Commit and push hardened Homunculus v2 hook/memory changes and Engineering embedding configs
- Start fresh agy session so live MCP server reloads schema v3 cleanly
<!-- SESSION-HANDOFF:END -->
