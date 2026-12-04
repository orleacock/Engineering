---
title: "Engineering Memory"
memory_mode: "obsidian"
default_entity: "Alchemical-3D"
schema_version: "2.0.0"
last_synced: "2026-12-04"
---

# Engineering Memory — Dual-Mode Engineering Memory Hub (Homunculus v2)

> **Supreme Governing Priority Hierarchy (`1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed`)**
> 100% writable, Git-backed Markdown operating identically in **Headless Mode** and **Obsidian Vault Mode** (`memory_mode: obsidian`), automatically indexed into a disposable SQLite FTS5 cache (`.cache/memory_fts.db`) via `homunculus_memory`. All internal links use portable POSIX relative paths.

---

## 1. Directory & Containment Architecture

| Directory | Purpose & Governance |
| :--- | :--- |
| [`Directory/`](Directory/Directory_Index.md) | Human- and AI-readable visual directory trees (`Directory_Index.md` + entity-isolated `<Entity>_Directory.md`) for zero-shell file location in Obsidian and agent sessions. |
| [`Profile/`](Profile/Decision_Profile.md) | Compact (`<= 60` lines, `pinned`) co-engineering decision and architectural trade-off profile surfaced automatically during `homunculus_memory` (`kickstart` / `recall` / `preflight`). |
| [`Principles/`](Principles/Engineering_Principles.md) | Clean-room cross-cutting engineering principles (`PRIN-xxx`, `entity: "shared"`, `compartment: "cleanroom"`, `authoritative: false`), promoted via `homunculus_memory(action="promote_principle")`. |
| [`Host_Runtime/`](Host_Runtime/Host_Runtime_Lessons.md) | Workstation-shared host & local-model runtime lessons (`entity: "shared"`, `compartment: "private"`), isolated from client entities and clean-room `Principles/`. |
| [`Projects/`](Projects/) | Self-contained per-project folders (`Projects/<Project>/`): `<Project>.md` (Hub + `AUTO-TREE` + `SESSION-HANDOFF`), domain telemetry (`_Hardware.md` / `_Software.md`), `_Lessons_Learned.md`, `_Playbooks.md`, `Archive/`, and `Quarantine/`. |
| [`Tasks/`](Tasks/) | Single-writer, entity-partitioned task umbrellas (`Tasks/<Entity>_Tasks.md`). All active checkboxes (`- [ ]`) live here so project dossiers never drift out of sync. |
| [`Standards_and_Specs/`](Standards_and_Specs/) | Authoritative cross-project engineering standards, verification rules, voice/brand guides, and workstation MCP standards. |
| [`Templates/`](Templates/) | Sparse local overrides and custom brand color palettes (`Color_Palettes/*.md`). Canonical templates live in `../Alchemical3D/Homunculus/templates/`. |
| [`Diagrams/`](Diagrams/) | Deterministic `.svg` technical diagrams and the Obsidian ecosystem map (`Project_Ecosystem_Map.canvas`). |
| [`AGENTS.md`](AGENTS.md) | Compact directory-scoped dynamic memory rules (3-state gravity: `pinned` / `active` / `archived`, entity isolation, and quarantine). |

---

## 2. Multi-Customer / Peer-Entity Isolation Law

- Every project dossier in `Projects/<Project>/<Project>.md` declares an explicit `entity:` and `compartment:` in YAML frontmatter.
- **Zero Cross-Entity Contamination**: `homunculus_memory` isolates recall strictly to the active `entity:` plus the `shared` shelf (`Principles/`, `Host_Runtime/`, `Profile/`). Never cross-link distinct entities without explicit user authorization.

---

## 3. Indexed Projects & Entity Roster

<!-- AUTO-PROJECT-INDEX:START -->
| Project | Entity | Compartment | Archetype | Checkpoint | Hub Dossier | Domain Telemetry | Task Umbrella |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **A3DP_Gantry_Assembly** | `Alchemical-3D` | `public` | `hardware` | `2f33452` (`clean`) | [`A3DP_Gantry_Assembly.md`](Projects/A3DP_Gantry_Assembly/A3DP_Gantry_Assembly.md) | [`_Hardware.md`](Projects/A3DP_Gantry_Assembly/A3DP_Gantry_Assembly_Hardware.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Alchemical_Web_Docs** | `Alchemical-3D` | `public` | `software` | `55b4795` (`clean`) | [`Alchemical_Web_Docs.md`](Projects/Alchemical_Web_Docs/Alchemical_Web_Docs.md) | [`_Software.md`](Projects/Alchemical_Web_Docs/Alchemical_Web_Docs_Software.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Alembic_Toolhead** | `Alchemical-3D` | `public` | `hardware` | `c7eaca6` (`clean`) | [`Alembic_Toolhead.md`](Projects/Alembic_Toolhead/Alembic_Toolhead.md) | [`_Hardware.md`](Projects/Alembic_Toolhead/Alembic_Toolhead_Hardware.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Apprentice** | `Alchemical-3D` | `public` | `software` | `8042bdd` (`clean`) | [`Apprentice.md`](Projects/Apprentice/Apprentice.md) | [`_Software.md`](Projects/Apprentice/Apprentice_Software.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Brand** | `Alchemical-3D` | `public` | `software` | `49354b3` (`clean`) | [`Brand.md`](Projects/Brand/Brand.md) | [`_Software.md`](Projects/Brand/Brand_Software.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Extras** | `Alchemical-3D` | `public` | `hardware` | `cfef0fd` (`clean`) | [`Extras.md`](Projects/Extras/Extras.md) | [`_Hardware.md`](Projects/Extras/Extras_Hardware.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Homunculus** | `Alchemical-3D` | `cleanroom` | `software` | `f58cff7` (`clean`) | [`Homunculus.md`](Projects/Homunculus/Homunculus.md) | [`_Software.md`](Projects/Homunculus/Homunculus_Software.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Maker-Tools** | `Alchemical-3D` | `public` | `software` | `29641c5` (`clean`) | [`Maker-Tools.md`](Projects/Maker-Tools/Maker-Tools.md) | [`_Software.md`](Projects/Maker-Tools/Maker-Tools_Software.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **NetCom_Engineering_Assistant** | `NetCom` | `private` | `software` | `4416485` (`clean`) | [`NetCom_Engineering_Assistant.md`](Projects/NetCom_Engineering_Assistant/NetCom_Engineering_Assistant.md) | [`_Software.md`](Projects/NetCom_Engineering_Assistant/NetCom_Engineering_Assistant_Software.md) | [`NetCom_Tasks.md`](Tasks/NetCom_Tasks.md) |
| **Organization_Profile** | `Alchemical-3D` | `public` | `software` | `b74920e` (`clean`) | [`Organization_Profile.md`](Projects/Organization_Profile/Organization_Profile.md) | [`_Software.md`](Projects/Organization_Profile/Organization_Profile_Software.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Pestle_Rotational_Bowden** | `Alchemical-3D` | `public` | `hardware` | `7197d2b` (`clean`) | [`Pestle_Rotational_Bowden.md`](Projects/Pestle_Rotational_Bowden/Pestle_Rotational_Bowden.md) | [`_Hardware.md`](Projects/Pestle_Rotational_Bowden/Pestle_Rotational_Bowden_Hardware.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Pneuma_Remote_Air** | `Alchemical-3D` | `public` | `hardware` | `0702c9c` (`clean`) | [`Pneuma_Remote_Air.md`](Projects/Pneuma_Remote_Air/Pneuma_Remote_Air.md) | [`_Hardware.md`](Projects/Pneuma_Remote_Air/Pneuma_Remote_Air_Hardware.md) | [`Alchemical-3D_Tasks.md`](Tasks/Alchemical-3D_Tasks.md) |
| **Workstation_Operations** | `Orin_Workstation` | `private` | `software` | `4416485` (`clean`) | [`Workstation_Operations.md`](Projects/Workstation_Operations/Workstation_Operations.md) | [`_Software.md`](Projects/Workstation_Operations/Workstation_Operations_Software.md) | [`Orin_Workstation_Tasks.md`](Tasks/Orin_Workstation_Tasks.md) |
<!-- AUTO-PROJECT-INDEX:END -->
