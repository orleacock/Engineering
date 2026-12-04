---
project: "Homunculus"
entity: "Alchemical-3D"
compartment: "cleanroom"
project_type: "software"
status: "v0.3.8 Graduated Baseline (03afb8c86cf3, BMK-20261119_140039-cbdb27bc)"
local_path: "/home/orin/Projects/Alchemical3D/Homunculus"
repo_head_sha: "b78351274d2b"
tree_hash: "f2be16277e01"
checkpoint_head_sha: "b78351274d2b"
checkpoint_tree_hash: "b6b8ac5ad1cf"
checkpoint_worktree: "clean"
task_umbrella: "../../Tasks/Alchemical-3D_Tasks.md"
last_synced: "2026-12-03"
checkpoint_lessons_digest: "d8395d93bee58f41"
---

## 🧭 Homunculus Companion Notes & Project Navigation

| Artifact Role | File Link | Purpose |
| :--- | :--- | :--- |
| **Project Hub (`AUTO-TREE`)** | [`Homunculus.md`](Homunculus.md) | Canonical architecture overview, `SESSION-HANDOFF`, `AUTO-TREE`, and `[TBD]` Ledger. |
| **Software Telemetry** | [`Homunculus_Software.md`](Homunculus_Software.md) | Runtime entrypoints, CLI flags, public symbols, and JSON schemas. |
| **Version Worklogs & Artifact Registry** | [`Version_Logs_and_Artifact_Registry.md`](Version_Logs/Version_Logs_and_Artifact_Registry.md) | **Non-authoritative** per-version worklogs (`W-1`), rejected/failed-ideas ledgers, and non-destructive artifact classification registry (`W-5`, `authoritative: false`). |
| **Lessons Learned & Post-Mortems** | [`Homunculus_Lessons_Learned.md`](Homunculus_Lessons_Learned.md) | Root-cause post-mortems (`Symptom -> Root Cause -> Permanent Guardrail`). |
| **Procedural Playbooks (`PB-xx`)** | [`Homunculus_Playbooks.md`](Homunculus_Playbooks.md) | Portable multi-step engineering workflows (`Trigger -> Ordered Procedure -> Verification Gate`). |
| **Clean-Room Promotion Diff** | [`Homunculus_Cleanroom_Promotion_Diff.md`](Homunculus_Cleanroom_Promotion_Diff.md) | Authoritative file-by-file validation & promotion manifest (`Parent Workstation` vs. `Clean-Room`). |
| **Stateful Memory Deployment Plan** | [`Homunculus_Stateful_Memory_Deployment_Plan.md`](Homunculus_Stateful_Memory_Deployment_Plan.md) | Locked 5-Sprint architecture, `TIER0`–`TIER5` gravity rules, pitfall guards, and per-sprint audit gates. |
| **Script & Skill Interaction Matrix** | [`Homunculus_Script_Skill_Interaction_Matrix.md`](Homunculus_Script_Skill_Interaction_Matrix.md) | **Non-authoritative** maintainer lookup table mapping what each skill/script touches (`authoritative: false`). |
| **Version & Benchmark Ledger** | [`Homunculus_Version_and_Benchmark_Ledger.md`](Homunculus_Version_and_Benchmark_Ledger.md) | **Non-authoritative** `v0.Y.Z` version history & standardized side-by-side benchmark scorecards (`authoritative: false`). |
| **`teach-me` Sandbox Condition Dossier** | [`Homunculus_Teach_Me_Sandbox_Dossier.md`](Homunculus_Teach_Me_Sandbox_Dossier.md) | **Non-authoritative** staged empirical probes & `TM-COND-01`–`TM-COND-11` findings for the standalone `teach-me` session (`authoritative: false`). |
| **Unverified Quarantine Zone** | [`Quarantine/Quarantine_README.md`](Quarantine/Quarantine_README.md) | Holding zone for unverified notes (`[QUARANTINED — DO NOT CITE AS FACT]`). |
| **Active Task Umbrella** | [`Alchemical-3D_Tasks.md`](../../Tasks/Alchemical-3D_Tasks.md#Homunculus) | Single-writer task tracker for `Alchemical-3D` (zero duplicate checkboxes in hub). |

---

# 🧬 Homunculus (Portable AI Co-Engineering & Verification Framework)

Part of the [`README.md`](../../README.md)

## 🔒 Concept & Design Philosophy ("Why")
- **Core Identity & Domain-General Engineering Mission (`Truth > Comfort`):** `Homunculus` is a portable, **AI-agnostic engineering framework** carrying hardened lessons learned, dual-mode project memory, deterministic claim/math fact-checking, token-lean subagent orchestration, and publication-grade visual documentation tooling into a ready-to-ship package. It is engineered for **all day-to-day engineering and design disciplines** (software, mechanical, electrical/structured cabling, firmware, and systems—not restricted to maker-space projects) under the foundational mandate of **Truth and Accuracy over comfort**.
- **Governing 4-Tier Priority Law (`1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed`):** Feature selection and runtime architecture strictly prioritize deterministic accuracy first, token/context efficiency second, multi-compartment data safety third, and execution speed fourth—achieving speed *through* first-pass verified accuracy and cross-OS zero-install portability rather than trading away truth. Modules requiring user corpus setup time (`addons/author-voice-cadence/`) ship as dormant **Zero-Install Drop-In Add-Ons** under `Homunculus/addons/` so the core `skills/` tree works on Day 0.
- **Open-Source Release (`Apache-2.0` — Zero Cost to Entry) + Voluntary Support (`Ko-fi`) & Commercial Consulting:** Released as an **open-source project (`Apache-2.0`)** on GitHub (`https://github.com/Alchemical-3D/Homunculus`) with **zero cost to entry** so engineers, developers, and enterprise teams can adopt and audit the full framework immediately:
  - **Open-Source Core & Extension SDK (`Apache-2.0`):** Ships 100% readable, editable Python + Markdown source code permitting unlimited personal, open-source, commercial, employer, and client engineering work with mandatory `Alchemical-3D` attribution on redistribution (`LICENSE.md`) and explicit patent grant protection.
  - **Sustainability & Services (`Ko-fi` + Consulting & Workshops):** Paired with voluntary community support via [**Ko-fi (`ko-fi.com/alchemical3d`)**](https://ko-fi.com/alchemical3d) and commercial **1-on-1 Workspace Setup Consulting, Custom Domain Skill Engineering, and Live Team Workshops** (`we@alchemical3d.net` / Alchemical-3D Discord).
- **Dual-Mode Memory (`Headless` vs. `Obsidian` + `Standalone Zero-Vault Cold-Start`):**
  - **Standalone Zero-Vault & Zero-History Doctrine:** `Homunculus` is engineered to operate 100% standalone when deployed on an external workstation **without** any access to our `memory/` Vault, our project names (`Pneuma`, `Alembic`, `NEA`), or our prior conversation history. Every rule, skill, and CLI oracle operates directly on any arbitrary repository (`--repo <path>`), dynamically discovers project entities (`verify_claims.py`) and CAD stems (`inspect_hardware_ecosystem.py`) without hardcoded project lists, and can bootstrap a fresh project or standalone memory folder on demand (`sync_memory.py --init-memory` / `--init-project <Name> --repo-path <Path>`).
  - **Path A — Headless Memory (`CLI / Pure Markdown / SharePoint-Safe`):** Runs structured Markdown dossiers, single-writer task queues, `AUTO-TREE` snapshots, and `[TBD]` quarantine without requiring Obsidian—skipping Obsidian-only UI surfaces (`.obsidian/graph.json`, `.base` views, `> **Active Task Queue**: Tracked in `...` *(Single-Writer Task Umbrella)*.` GUI dependencies).
  - **Path B — Obsidian Visual-Brain Memory:** Full Vault experience adding synced `.base` portfolio tables, `graph.json` semantic coloring, and live `> **Active Task Queue**: Tracked in `...` *(Single-Writer Task Umbrella)*.` transclusions on user preference.
  - **Visual Studio Sequencing (`Homunculus` First $\rightarrow$ Local Backport Later):** Baseline `.svg`-first `Visual Studio` (`render_diagram.py`, opt-in `300 DPI` `--png`, showcase cards, and `--export-canvas`) ships in both Headless and Obsidian modes; net-new Visual Studio advancements (`Auto-Layout`, `Electrical/Pinout`, `Sequence/State`) are treated as **Priority 2** when needed, built and tested in `Homunculus` first, and **backported to the local native workstation (``<legacy_builder_workspace>``) afterward with lessons learned**.
- **Dual Deployment (`Optional Installer` + `Zero-Install Drop-In`) Across OS & Enterprise Locked-Down Stations (`1. Linux -> 2. macOS -> 3. Windows`):**
  - **Single Unified Cross-OS Archive:** Zero hardcoded user/account paths (`pathlib`, dynamic workspace root discovery).
  - **Track 1 — Automated Installer (`install.sh` / `install.ps1`):** One-command adapter wiring where local permissions allow.
  - **Track 2 — Zero-Install "Drop-In & Point" Mode (`Locked-Down Corporate IT Safe`):** Full manual file-drop layout and `HOMUNCULUS_START_HERE.md` pointer instructions requiring **zero** admin privileges, **zero** script installation, **zero** symlinks, and **zero** `pip` packages.
- **Multi-Client Primary Build + Post-Core `MS365 / Copilot` Packaging Assessment:** Phase 1–4 builds and validates the primary package for **Universal `AGENTS.md`**, **Antigravity/Gemini**, **Claude Code**, **Claude Cowork**, and **Cursor** first; **Microsoft 365 Copilot / GitHub Copilot** compatibility (including whether Copilot requires a separate lighter package or dedicated manifest/instruction bundle) is explicitly sequenced **after** the primary adapters and core engine are built and proven.
- **Anti-Bloat, Deferred Side-Effects & User-Readiness Discipline (`rules/co-engineering-partner.md` + `pre-commit-gate`):** Enforces a generic, client-agnostic execution restraint across all sessions: (1) **Zero Mid-Task Churn** (never re-render `.svg`/`.png` visuals, rebuild memory trees/indexes, or run heavy end-of-pass audits after intermediate edits—batch derived updates into `pre-commit-gate`), (2) **Explicit User-Readiness Gate** (never push to a remote server, publish artifacts, or mutate shared state before the user explicitly confirms readiness in the current turn), and (3) **Turn-Budget Restraint** (execute only the tool calls required for the active turn's goal; log side discoveries as `[ISOLATED]` rather than launching unsolicited side quests).
- **Synergistic Skill Builder & Permission-Based Cleanup Protocol (`skills/skill-architect` + `scripts/audit_skill_hygiene.py`):** Ships a unified two-mode meta-skill that prevents skill rot and wasted turns across the lifecycle:
  - **Mode 1 — Synergistic Skill Builder (`Create / Extend`):** Runs a pre-creation overlap check against existing `rules/` and `skills/` (preferring extending an existing skill over spawning a redundant one), automatically wires new skills into Dual-Mode Memory (`AUTO-TREE` + single-writer `Tasks/*.md`), Truth Oracles (`verify_claims.py` `[TBD]`), and `pre-commit-gate`, and enforces delta-only instructions (zero repetition of always-on rules).
  - **Mode 2 — Permission-Based Cleanup Protocol (`Audit / Consolidate`):** Audits user-created skills, rules, and scripts for trigger collisions, duplicated rule text, and turn-wasting patterns (`ls`/`find` wandering, mid-edit hooks/syncs) while respecting `Chesterton's Fence`—emitting tiered, opt-in advisory proposals (`[KEEP — DOMAIN SPECIFIC]`, `[SUGGESTED TRIM — ALREADY IN CORE RULES]`, `[CANDIDATE MERGE]`, `[TURN-WASTE HAZARD]`) rather than authoritarian auto-deletions. Executed on a **Two-Touch Cadence**: (1) up-front parent-system validation and design, and (2) a full pre-release cleanup pass across `Homunculus`'s own release skills at the `Phase 3 -> Phase 4` boundary.
- **Parent-First Validation & Clean-Room Downstream Architecture (``<legacy_builder_workspace>`` $\leftrightarrow$ `Homunculus` via [`Homunculus_Lessons_Learned`](Homunculus_Lessons_Learned.md)):** Core co-engineering rules, anti-bloat gates, and `skill-architect` (`+ audit_skill_hygiene.py`) are hardened and dogfooded on the parent workstation (``<legacy_builder_workspace>``) first so real-world weaknesses are captured in [`Homunculus_Lessons_Learned`](Homunculus_Lessons_Learned.md) before porting into `/home/orin/Projects/Alchemical3D/Homunculus` (which operates under strict zero-PII / zero-path sanitization via `audit_data_boundary.py` + `scripts/audit_portability.py`), while standalone `Homunculus` innovations (declarative `homunculus_safety.json` engine, cross-OS/drop-in adapters, and Priority 2 Visual Studio upgrades) feed back into ``<legacy_builder_workspace>`` post-validation.

## 📍 Repository & File Inventory
- **Local Path:** `/home/orin/Projects/Alchemical3D/Homunculus` (Consolidated Single-Source Clean-Room Git Repository on the workstation — `0` duplicate copies; baseline **`v0.3.8`** tagged at **`03afb8c86cf3`** — **`96 / 96` `unittest OK`**, `homunculus_paths.py --verify-seal` `PASS` (`43` Ring-0 entries, `0` open leases), `0` portability, boundary, doc, or hygiene defects across **`114` clean-room tracked files** with [`Homunculus_Software.md`](Homunculus_Software.md))
- **GitHub Remote:** `git@github-alchemical:Alchemical-3D/Homunculus.git` (`https://github.com/Alchemical-3D/Homunculus` — Open-Source `Apache-2.0` Core + Ko-fi & Commercial Consulting)
- **Living Documentation & Reference:** `README.md`, `HOMUNCULUS_START_HERE.md` (Zero-Install Drop-In entry point), `LICENSE.md` (`Apache-2.0`), `docs/Capabilities_and_Architecture_Guide.md`, `docs/Commands_and_Prompts_Reference.md`, `docs/Developer_Data_Safety_Guidelines.md`, `docs/Release_and_Community_Guide.md`, `docs/FAQ.md`, `docs/Memory_Setup_README.md`, `docs/Quick_Start_and_Setup_Guide.md`, `install.sh` + `install.ps1` (Track 1 installers), `.gitignore`
- **Clean-Room Module Directories (`114` Files):** `rules/` (3 `always_on` rules: `co-engineering-partner.md`, `data-and-credential-safety.md`, `verifiable-accuracy.md`), `skills/` (`10` core skills across `Ring 0` kernel skills including `memory-hygiene` + `Ring 1` consumer skills, plus `skills/skill-architect/references/{ring0_sudo_protocol,cleanup_and_builder_walkthroughs}.md`), `addons/` (`addons/author-voice-cadence` and `addons/hardware-cad-inspector` `Ring 2` Drop-In add-ons), `adapters/` (`agents_md/AGENTS.md`, `antigravity/`, `claude_code/CLAUDE.md`, `claude_cowork/`, `cursor/`), `hooks/`, `templates/` (`memory/` including `AGENTS.md`, `Engineering_Principles.md` + `Quarantine_Note.md`, `diagrams/`, `hooks/`, `ignore/`, `community_sdk/Addon_Memory_Integration_Playbook.md`), `scripts/` (`homunculus_paths.py`, `memory_gateway.py`, `kernel_seal.json`, `script_contracts.json`, `audit_portability.py`, `audit_data_boundary.py`, `build_adapters.py`), `tests/` (`test_foundation.py`, `test_data_safety.py`, `test_adapters.py`, `test_project_memory.py`, `test_claim_verification.py`, `test_core_skills.py`, `test_teach_me.py`, `test_v030_memory_platform.py`, `test_v037_memory_hygiene.py`, `test_v038_option_d_plus.py`)
- **CAD & Firmware Directories:** _None (Pure Software / AI Skill & Tooling Suite)_
- **Standards Applied:** [`Governance_and_Constraint_Architecture`](../../Standards_and_Specs/Governance_and_Constraint_Architecture.md), [`Verifiable_Accuracy_and_Anti_Hallucination`](../../Standards_and_Specs/Verifiable_Accuracy_and_Anti_Hallucination.md), [`Author_Voice_and_Cadence`](../../Standards_and_Specs/Author_Voice_and_Cadence.md), [`Image_and_Style_Rules`](../../Standards_and_Specs/Image_and_Style_Rules.md), [`Alchemical3D_Color_Template`](../../Templates/Color_Palettes/Alchemical3D_Color_Template.md), [`Homunculus_Talking_Points`](Homunculus_Talking_Points.md), [`Homunculus_Lessons_Learned`](Homunculus_Lessons_Learned.md)

<!-- AUTO-TREE:START -->
```text
Repository: Homunculus | HEAD SHA: 117935fcbc74 | Tree Hash: f2be16277e01
  .gitignore
  HOMUNCULUS_START_HERE.md
  HOMUNCULUS_UPDATE.md
  LICENSE.md
  README.md
  adapters/
  adapters/.gitkeep
  adapters/agents_md/
  adapters/agents_md/AGENTS.md
  adapters/agents_md/README.md
  adapters/antigravity/
  adapters/antigravity/README.md
  adapters/antigravity/hooks.json
  adapters/claude_code/
  adapters/claude_code/CLAUDE.md
  adapters/claude_code/README.md
  adapters/claude_code/settings.json
  adapters/claude_cowork/
  adapters/claude_cowork/README.md
  adapters/cursor/
  adapters/cursor/README.md
  adapters/cursor/rules/
  adapters/cursor/rules/homunculus-co-engineering-partner.mdc
  adapters/cursor/rules/homunculus-data-and-credential-safety.mdc
  adapters/cursor/rules/homunculus-verifiable-accuracy.mdc
  docs/
  docs/Capabilities_and_Architecture_Guide.md
  docs/Commands_and_Prompts_Reference.md
  docs/Developer_Data_Safety_Guidelines.md
  docs/FAQ.md
  docs/Memory_Setup_README.md
  docs/Quick_Start_and_Setup_Guide.md
  docs/Release_and_Community_Guide.md
  homunculus/
  homunculus/__init__.py
  homunculus/__main__.py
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
  templates/community_sdk/
  templates/community_sdk/Addon_Memory_Integration_Playbook.md
  templates/community_sdk/README.md
  templates/community_sdk/addon_skeleton/
  templates/community_sdk/addon_skeleton/SKILL.md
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
  templates/memory/
  templates/memory/AGENTS.md
  templates/memory/Decision_Profile.md
  templates/memory/Engineering_Principles.md
  templates/memory/Global_Standards_Index.md
  templates/memory/Memory_Map_README.md
  templates/memory/Project_Hardware.md
  templates/memory/Project_Hub.md
  templates/memory/Project_Lessons_Learned.md
  templates/memory/Project_Playbooks.md
  templates/memory/Project_Software.md
  templates/memory/Quarantine_Note.md
  templates/memory/Task_Umbrella.md
  tests/
  tests/.gitkeep
  tests/test_v2_phase1_core_guard.py
  tests/test_v2_phase2_memory.py
  tests/test_v2_phase3_engines_mcp.py
  tests/test_v2_phase4_packaging.py
```
<!-- AUTO-TREE:END -->

## ⚠️ Paramount Architectural & Decontamination Hazards
- **Zero Personalization / Entity Leakage Invariant:** Never copy `/home/orin` filesystem paths, `orleacock` personal account handles, independent enterprise data (`NetCom` / `NEA`), personal Discord archives (`corpus_inbox/`), personal stylometric tables, or vendor affiliate parameters (`?affp=6182`, `dt_id=Alchemical3D`) into `/home/orin/Projects/Alchemical3D/Homunculus`.
- **License Boundary Invariant (`Apache-2.0` Open-Source + Attribution):** Maintain the permissive OSI **`Apache-2.0` License** (`LICENSE.md`) across the entire `Homunculus` repository (`rules/`, `skills/`, `adapters/`, `scripts/`, `templates/`, `docs/`) so individual engineers and enterprise teams can adopt `Homunculus` with zero cost to entry (driving Ko-fi support and commercial consulting/workshop engagements) while legally requiring `Alchemical-3D` copyright attribution on any redistribution.
- **No Silent Degradation of Bound Files:** Never drop always-on rule guardrails (`co-engineering-partner`, `verifiable-accuracy`) or safety gates (`verify_claims.py` `SHA-256` receipts, copy-on-write sandbox containment) merely to simplify packaging—engineer explicit rule, recommended-rule, or adapter bindings per target client.

## 📐 Verified Specs & Key Content (Locked `v1.0` Product Matrix)
1. **Primary Client Adapter Matrix (`adapters/` — Phase 1–4 Core, `MS365 / Copilot` Assessed Post-Core):**
   - **Primary `v1.0` Build (`Phases 1–4`):** Out-of-the-box bindings for **Universal `AGENTS.md`**, **Antigravity / Gemini CLI**, **Claude Code** (`CLAUDE.md` + `.claude/`), **Claude Cowork** (designated local working folder + `SKILL.md` folder/zip upload), and **Cursor** (`.cursor/rules/*.mdc`), plus client context-egress ignore templates (`.cursorignore`, `.claudeignore`, `.geminiignore`) and locked-down workstation "Drop-In & Point" guides (`Phase 2B`).
   - **Post-Core Assessment (`Phase 5`):** Evaluate and package **Microsoft 365 Copilot / Copilot** compatibility (whether as a dedicated `Homunculus Lite` package or adapter bundle) **after** the primary clients and core engine are built and verified.
2. **Developer Data Safety Platform & Agnostic Core Rules (`rules/`, `docs/` & `scripts/` — `Phase 2A` Built in `Homunculus` First $\rightarrow$ Local Derivation):**
   - **5-Pillar Developer Data Safety Guidelines & Boundary Engine:** Ships `docs/Developer_Data_Safety_Guidelines.md`, client-agnostic `rules/data-and-credential-safety.md`, and declarative `scripts/audit_data_boundary.py` (`homunculus_safety.json` multi-compartment schema + zero-config default protection covering: (1) zero secret read/echo/context-window egress, (2) declarative compartment/remote/author boundaries, (3) UTF-8/16/32 + `.step`/`.stl`/`.svg`/`.xlsx`/`.ipynb` metadata decontamination, (4) untrusted external input/MCP prompt-injection quarantine, and (5) destructive command & `--no-verify` hook-bypass locks). Built in `Homunculus` first so the local workstation's `data-and-credential-safety` layer derives directly from it.
   - **Co-Engineering, Anti-Bloat & Verifiable Accuracy Core Rules:** Client-agnostic `rules/co-engineering-partner.md` (anti-sycophancy, load-bearing foundation checks, Project State Ledger, blast-radius gates, **Anti-Bloat / Deferred Side-Effects batching**, **Explicit User-Readiness Gates** for external pushes/mutations, and **Skill Synergy & Permission-Based Cleanup Governance**) and `rules/verifiable-accuracy.md` (`Accuracy > Efficiency`, closed-world literals, `[TBD: <var>]` abstention, dimensional `[CALC: ...]` verification).
3. **Deterministic Claim Verifier, Skill Architect & Pre-Commit Gate (`skills/` & `scripts/` — Locked):**
   - `claim-verification` (`verify_claims.py` `VRF-<12hex>` `SHA-256` receipts, `#L` verbatim slice checks, `[TBD]` ledger quarantine + Zero-CLI structured claim-audit table mode for restricted M365 environments) paired with `pre-commit-gate` (`X -> Y -> Z` pre-commit sequence) and `audit_portability.py`.
   - **`skill-architect` (`skills/skill-architect/SKILL.md` + `scripts/audit_skill_hygiene.py`):** Unified two-mode skill providing **Mode 1: Synergistic Skill Builder** (pre-creation overlap check, automatic Dual-Mode Memory / Truth Oracle / `pre-commit-gate` wiring, and delta-only authoring) and **Mode 2: Permission-Based Cleanup Protocol** (context-respecting, non-destructive redundancy and turn-waste auditor emitting `[KEEP]`, `[SUGGESTED TRIM]`, `[CANDIDATE MERGE]`, and `[TURN-WASTE HAZARD]` proposals)—validated on the parent workstation first and executed as a pre-release cleanup pass at the `Phase 3 -> Phase 4` boundary.
4. **Subagent Orchestration & Cross-OS Engineering Sandbox (`skills/` & `adapters/` — Locked):** Turn-1 parallel scatter-gather swarms (`AUTO-TREE` zero-`ls`/`find` routing, Anchored Evidence Packets with `0` double-reads, `lite`/`fast`/`deep` tier routing) paired with the **Cross-OS `engineering-sandbox`** (`Linux` `bwrap`+`btrfs` CoW $\rightarrow$ `macOS` APFS/worktree $\rightarrow$ `Windows` `git worktree`/temp-copy fallback + `+faults` adversarial injection).
5. **Dual-Mode Engineering Memory (`skills/project-memory/`, `templates/memory/`, `docs/Memory_Setup_README.md` — Completed in `Phase 3A` & Stateful Memory `v1.1`):** User-selectable **Headless CLI/Markdown Mode** vs. **Obsidian Visual-Brain Mode** (`--convert-mode`), featuring: (a) **Zero-Prompt Turn-1 Read-Only Task Triage** (`AUTO-ROLLUP` checkpoints + handoff pulses in `Tasks/<Entity>_Tasks.md` via multi-level `.homunculus.json` lookup) alongside `--kickstart` for active project work, (b) **Separate Hardware & Software Telemetry Functions** (`--sync-hardware` $\rightarrow$ `<Project>_Hardware.md` vs. `--sync-software` $\rightarrow$ `<Project>_Software.md`), (c) **Multi-Customer / Peer-Entity Containment Firewall & `0444` Governance Seal** (`entity:` frontmatter tag + `CROSS_ENTITY_CONTAMINATION` + `Directory/governance_seal.json`), (d) **First-Class Quarantine Zone** (`Projects/<Project>/Quarantine/` + `<!-- QUARANTINE-ZONE:START/END -->`), and (e) **Sparse Local Overrides & Lazy Project Deliverable Templates** (`--eject-templates` + on-demand `--create-project-template`).
6. **Visual Studio (`skills/visual-studio` — Baseline Completed in `Phase 3B`, Expansions as Priority 2 $\rightarrow$ Local Backport):**
   - **Priority 1 Baseline:** Clean-room `.svg`-default `render_diagram.py` (`~0.05s`, `--strict` collision/overflow gate, `templates/diagrams/Diagram_Palettes.json` clean-room slate/cyan `#38BDF8`/`#0284C7` tokens, opt-in `300 DPI` `--png`, and `--github-card`) active across both Headless and Obsidian modes.
   - **Priority 2 Advancements (Built in `Homunculus` When Needed $\rightarrow$ Backported Locally After Testing):** **Auto-Layout Engine**, **Electrical/Harness/Pinout Schematics**, and **Sequence/State-Machine/Process Flowcharts**.
7. **Domain Telemetry Oracles, Generic Doc/Card Formatter & End-User Command Deck (`skills/`, `docs/` — Completed in `Phase 3B`):** Pure-stdlib `inspect_hardware_ecosystem.py` (`STEP/STL` CAD geometry + `.cfg` firmware pins + `--json-out` + `entity:`-preserving `--sync-manifest`), lazy-PIL `format_image.py` + `audit_repo_docs.py` (`--skip-image-check` + pure-stdlib PNG header fallback), and `docs/Commands_and_Prompts_Reference.md`.
8. **Side-Loaded Drop-In Add-Ons (`addons/` — Completed in `Phase 3B`) & Strictly Excluded (`Clean-Room Firewall`):**
   - *Side-Loaded Drop-In Add-Ons (`addons/author-voice-cadence/` & `addons/hardware-cad-inspector/`):* Ship dormant under `addons/` (`author-voice-cadence` with configurable `--tier-config` in `extract_voice_cadence.py`, and `hardware-cad-inspector` with `inspect_hardware_ecosystem.py`) so installers can activate them via Zero-Install Drop-In when needed.
   - *Strictly Excluded:* Zero `/home/orin` paths, `orleacock` / `orin@alchemical3d.net` identifiers, personal Discord corpus/stylometrics, Alchemical-3D affiliate tags (`?affp=6182`, `dt_id=Alchemical3D`), `NEA` / `NetCom` assets, or private `gmail_mcp` / SSH configs.
9. **Promoted Core Skill #9 — Universal Engineering & Technical Learning Engine (`skills/teach-me/` — Multi-Domain `Brief+` & Throw-Away Subagent Tutor; Shipped in `v0.3.1` (`D1`–`D8` & `R0-TM-01`–`R0-TM-10`), Historical Condition Staging in [`Homunculus_Teach_Me_Sandbox_Dossier.md`](Homunculus_Teach_Me_Sandbox_Dossier.md)):**
   - **Core Mechanic:** `/teach-me about "<Subject X>" impact on "<Subject Y>"` engineered across **all engineering disciplines** (mechanical/CAD `.step`/`.stl`, kinematics, pneumatics, thermal dissipation, electrical/PCBs, stepper motors/drivers, CAN bus, power rails, structured cabling/RF, firmware/Klipper `.cfg`, and software systems).
   - **Architecture Locks (`2026-11-06` + Shipped in `v0.3.1` (`D1`–`D8` & `R0-TM-01`–`R0-TM-10`)):**
     1. **Core Active Skill (`skills/teach-me/SKILL.md` + `scripts/teach_brief.py`):** Promoted as Core Skill #9 inside Clean-Room `Homunculus/skills/teach-me/`.
     2. **Non-Consumed Sibling Storage (`<memory_root>/../study_briefs/`):** Placed adjacent to `memory/` and shielded by a 3-layer anti-consumption firewall (`sync_memory.py` exclusion, `.cursorignore`/`.claudeignore`/`.geminiignore` rules, and `status: "UNPROMOTED_STUDY_BRIEF"` frontmatter) so study items are never consumed as authoritative specs without explicit `--promote` validation (`verify_claims.py --strict-provenance`).
     3. **`Brief+` Context-Tailored Format:** Concise first-principles mental model + causal coupling/math (`[CALC: ...]`) + trade-off envelope + `1–2` verified overlap examples grounded directly in the active engineering context (`file#Lstart-Lend`, CAD/PCB/motor/config telemetry, `VRF-<12hex>` receipt).
     4. **Throw-Away Subagent Isolation, Smart Whole-Word Naming & Solid-Line Datasheet Card (`SBX-20261106_145314-2fa5c587`):** Runs 100% of research, file/CAD/spec reads, and `verify_claims.py` validation inside a disposable subagent, generates clean whole-word `<Subject>_on_<Impact>` filenames (`--slug`, `--rename-clean`), and relays a pixel-aligned Solid-Line Datasheet Card (`┏━━ 🎓 TEACH-ME // BRIEF+ ... ━━┓` + clickable `▸`/`↳` fields + `┗━━ ... ━━┛` rail) to the active window (`0` context contamination).

## 🔗 Companion Projects & Kinematic / System Links
- [`Brand`](../../Projects/Brand/Brand.md) — Supplies official Alchemical-3D vector marks (`Alchemical-3D-Badge-Gradient-PRIMARY-Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.svg`) and Dark Slate palette tokens (`Alchemical3D_Color_Template`).
- [`Maker-Tools`](../../Projects/Maker-Tools/Maker-Tools.md) & [`Alchemical_Web_Docs`](../../Projects/Alchemical_Web_Docs/Alchemical_Web_Docs.md) — Ecosystem companion portals (`we@alchemical3d.net`, `https://discord.gg/aE49DW2xXe`, `https://ko-fi.com/alchemical3d`) connecting open-source GitHub releases, community Discord channels, and consulting services.
- **Bidirectional R&D & Lessons-Learned Loop (``<legacy_builder_workspace>`` $\leftrightarrow$ [`Homunculus_Lessons_Learned`](Homunculus_Lessons_Learned.md) $\leftrightarrow$ `Homunculus`):** Co-engineering rules, anti-bloat gates, and `skill-architect` (`+ audit_skill_hygiene.py`) are dogfooded on the parent workstation first with findings logged in [`Homunculus_Lessons_Learned`](Homunculus_Lessons_Learned.md), while `/home/orin/Projects/Alchemical3D/Homunculus` serves as the single authoritative engine repository on disk (`0` duplicate copies).

## 🔍 Provenance Status & Open [TBD] / [CONFLICT] Ledger
> [!NOTE]
> Figures inside this ledger are quarantined by `verify_claims.py` and are **not** treated as authorized source truth until resolved.

- **Git & Provenance Baseline:** Consolidated single-source Clean-Room repository at `/home/orin/Projects/Alchemical3D/Homunculus` (`0` duplicate `Engineering/Homunculus` copies; baseline tag `v0.1.0` at `31aa0cb0a918`; Stateful Memory `v1.1` `TIER0`–`TIER5` + `0444` governance seal; Vector 3 zero-shell Turn-1 read-only task triage; sparse `<memory_root>/Templates/` override model; verified via `audit_portability.py`, `audit_data_boundary.py --compartment cleanroom --worktree`, `audit_skill_hygiene.py --strict-structure`, and full `unittest` suite under `Orin <109475365+Orin-Alchemical-3D@users.noreply.github.com>`, remote `git@github-alchemical:Alchemical-3D/Homunculus.git`).
- **Open `[TBD]` & `[CONFLICT]` Items (`open_tbd_count: 0`):** `None` *(All `v1.0` architectural, client-adapter, MS365/Copilot/Cowork compatibility, dual-deployment, `Apache-2.0` open-source licensing, and Visual Studio priority decisions locked).*

## 🚀 Session Handoff & Multi-Session Kickstart (`SESSION-HANDOFF`)
<!-- SESSION-HANDOFF:START -->
- **Updated:** `2026-12-03`
- **HEAD SHA:** `117935f`
- **Summary:** Promoted Homunculus v2.0.0-alpha.1 (117935f) from v2-remodel to main, re-synced locked Antigravity plugin from Alchemical3D/Homunculus, removed temporary Homunculus-v2 worktree, and verified 20/20 unit tests plus 7/7 Day2Day E2E coexistence with Apprentice 1.0.1 (26-vector [GATE: PASS]).
- **Next Steps:**
- Fix 7 legacy homunculus_paths / memory_gateway imports across the 5 optional pack scripts in skills/packs/*/scripts/ so homunculus_audit(mode='portability') passes 0/118
- Consider pushing Apprentice main (8042bdd) when ready
<!-- SESSION-HANDOFF:END -->

## 🎯 Active Tasks
*(Transcluded live from `### Homunculus` in [`Alchemical3D_Tasks`](../../Tasks/Alchemical-3D_Tasks.md) (`Tasks/Alchemical3D_Tasks.md#Homunculus`) — edit checkboxes in one place only)*

> **Active Task Queue**: Tracked in [`Alchemical3D_Tasks`](../../Tasks/Alchemical-3D_Tasks.md#Homunculus) *(Single-Writer Task Umbrella)*.

---

## 🔒 Quarantine Zone (Unverified Notes, Scratch Specs & Open `[TBD]`s)

> [!WARNING]
> **`[QUARANTINED — DO NOT CITE AS FACT]`**: Everything inside this section (and inside [`Quarantine/`](Quarantine/Quarantine_README.md)) is explicitly unverified holding data. Downstream documentation, BOMs, calculations, and `verify_claims.py` must **never** treat items in this section as verified ground truth until they are empirically verified and moved to Verified Specs.

<!-- QUARANTINE-ZONE:START -->
- `None` *(All `v0.3.8` architectural specifications verified; place unverified hypotheses or preliminary notes here or in [`Quarantine/`](Quarantine/Quarantine_README.md) prior to verification.)*
<!-- QUARANTINE-ZONE:END -->
