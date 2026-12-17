---
title: "Alchemical-3D — Domain Task Umbrella"
entity: "Alchemical-3D"
compartment: "public"
note_type: "task_umbrella"
last_synced: "2026-12-17"
---

# 🧪 Alchemical-3D — Active Engineering Task Umbrella (`Tasks/Alchemical-3D_Tasks.md`)

> **Single-Writer Task Governance (`entity: Alchemical-3D`)**:
> - All active checkboxes (`- [ ]` / `- [x]`) for projects owned by **`Alchemical-3D`** live exclusively in this file.
> - Project hub dossiers (`Projects/<Project>/<Project>.md`) link here and never duplicate checkboxes.

---

<!-- AUTO-ROLLUP:START -->
**Progress Summary**: `19 / 23` Tasks Complete (`82.6%`) | Open Tasks: `4` | Open `[TBD]`s: `6`

| Project | Checkpoint (`HEAD` · `Worktree`) | Open Tasks | Open `[TBD]`s | Latest Handoff / Next Kickstart |
| :--- | :--- | :---: | :---: | :--- |
| [`A3DP_Gantry_Assembly`](../Projects/A3DP_Gantry_Assembly/A3DP_Gantry_Assembly.md) (`#L90`) | `2f33452` (`clean`, `2026-11-10`) | `0` | `0` | Next: Review open tasks in `Alchemical-3D_Tasks.md`. |
| [`Alchemical_Web_Docs`](../Projects/Alchemical_Web_Docs/Alchemical_Web_Docs.md) (`#L98`) | `55b4795` (`clean`, `2026-11-10`) | `0` | `1` | Next: Review open tasks in `Alchemical-3D_Tasks.md`. |
| [`Alembic_Toolhead`](../Projects/Alembic_Toolhead/Alembic_Toolhead.md) (`#L80`) | `c7eaca6` (`clean`, `2026-11-16`) | `0` | `0` | Next: Alembic_Toolhead clean and synced on origin/main; no open tasks |
| [`Apprentice`](../Projects/Apprentice/Apprentice.md) (`#L121`) | `b1dd204` (`clean`, `2026-12-16`) | `0` | `0` | Blocker: None (`r1.3.0` LIVE on GitHub Release, PyPI `1.3.0`, Official MCP Registry & Website `9c032f8`; CI `49876199414` GREEN, `488/488` tests, `BASELINE SEAL OK`, plugin `in_sync: true`) · Next: Ready for post-`r1.3.0` work. |
| [`Brand`](../Projects/Brand/Brand.md) (`#L107`) | `49354b3` (`clean`, `2026-11-10`) | `0` | `0` | Next: Review open tasks in `Alchemical-3D_Tasks.md`. |
| [`Extras`](../Projects/Extras/Extras.md) (`#L110`) | `cfef0fd` (`clean`, `2026-11-16`) | `0` | `1` | Next: Optional: confirm functional/visual distinction between Alch_Cube_20mm_V4.stl and Alchemical_20mm_Cube.stl if desired |
| [`Homunculus`](../Projects/Homunculus/Homunculus.md) (`#L46`) | `24043b2` (`clean`, `2026-12-14`) | `3` | `0` | Blocker: None (`r1.1.2` + Track B/weekly cleanup/GFM doc-studio lint + `Unreleased` changelog; `86/86` tests, `CoreGuard: ON`) · Next: Rework `Homunculus` modeled on the `Apprentice` rework structure; SolidCraft (`solidcraft.io`) deep-dive & `hardware-cad-inspector` planning; optional Phase 6 Visual Studio advancements. |
| [`Maker-Tools`](../Projects/Maker-Tools/Maker-Tools.md) (`#L104`) | `29641c5` (`clean`, `2026-11-06`) | `0` | `0` | Next: Review open tasks in `Alchemical-3D_Tasks.md`. |
| [`Organization_Profile`](../Projects/Organization_Profile/Organization_Profile.md) (`#L101`) | `b74920e` (`clean`, `2026-11-06`) | `0` | `0` | Next: Review open tasks in `Alchemical-3D_Tasks.md`. |
| [`Pestle_Rotational_Bowden`](../Projects/Pestle_Rotational_Bowden/Pestle_Rotational_Bowden.md) (`#L93`) | `7197d2b` (`clean`, `2026-11-17`) | `0` | `0` | Blocker: `None` (`0` open tasks, `0` open `[TBD]`s) · Next: `Pestle_Rotational_Bowden` is clean and synced on `origin/main` (`7197d2b`)... |
| [`Pneuma_Remote_Air`](../Projects/Pneuma_Remote_Air/Pneuma_Remote_Air.md) (`#L85`) | `0702c9c` (`clean`, `2026-11-18`) | `1` | `4` | Blocker: Open [TBD] physical fastener counts and TPU slicer parameters awaiting bench measurement. · Next: Physically count Rear_Cover... |
<!-- AUTO-ROLLUP:END -->

---

<!-- AUTO-PROJECT-TASKS:START -->
# 🧪 Alchemical-3D Ecosystem Task Umbrella (`Alchemical3D_Tasks`)

Single-writer canonical task and `[TBD]` resolution queue for all 10 repositories in `/home/orin/Projects/Alchemical3D/` ([`README.md`](../README.md)). Each `### <Project>` section below is transcluded directly into its corresponding `Projects/<Project>/<Project>.md` dossier via `> **Active Task Queue**: Tracked in [`Alchemical3D_Tasks`](../Tasks/Alchemical-3D_Tasks.md#<Project>) *(Single-Writer Task Umbrella)*.` so tasks never split or drift across files.

---

## Active Ecosystem Queue

### Homunculus
> **Active Build Priority (`2026-12-17`):** Clean-Room **Homunculus v2 (`r1.1.2`)** architecture (`/home/orin/Projects/Alchemical3D/Homunculus`, `main @ 24043b2`, `86/86` `unittest OK`, `Apache-2.0`), Engine-vs-Data separation (`CoreGuard: ON` read-only runtime + 100% writable Git-backed Markdown + FTS5/Nomic dynamic memory), MCP server (`homunculus_memory`, `homunculus_verify`, `homunculus_audit`, `homunculus_sandbox`), `session-handoff`, `/problem-solve`, Track A+B context efficiency, weekly hygiene gate, and `5` modular packs (`core`, `studio`, `hardware`, `learning`, `voice`). *(Historical `v0.1.0–v0.3.8` completed milestones preserved in Git history.)*

- [ ] **`[HOMUNCULUS REWORK]` `[LOAD-BEARING]` Rework `Homunculus` (`Alchemical-3D`) Modeled on the `Apprentice` Rework Structure:** Update `Homunculus` in the `Alchemical-3D` repository with a structured architectural rework modeled after how the `Apprentice` rework was structured.
- [ ] **`[PHASE 6 — PRIORITY 2 WHEN NEEDED]` `[ISOLATED]` Visual Studio Advancements (`Auto-Layout`, `Electrical/Pinout`, `Sequence/State`):** Build and sandbox-verify inside `Homunculus` Visual Studio when needed, then trigger the workstation backport in `Orin_Workstation_Tasks.md`.
- [ ] **`[HARDWARE PACK — R&D & FEATURE PLANNING]` `[ISOLATED]` Deep Investigation, Hands-On Use Session & Feature Planning for SolidCraft (`https://solidcraft.io/`) Integration into `hardware-cad-inspector`:** Expand the incomplete `hardware-cad-inspector` optional addon (`skills/packs/hardware/hardware-cad-inspector/`, currently read-only one-pass STEP/STL envelope, volume, parity, and `.cfg` telemetry via `inspect_hardware_ecosystem.py`) by evaluating **SolidCraft** (open-source Rust parametric B-rep CAD with native `solidcraft-cli mcp` server and STEP/IGES/STL/3MF/DXF I/O):
  - **1. Deep Investigation & Local Setup:** Evaluate SolidCraft's Linux desktop/CLI install, license, offline/local runtime footprint, and full `solidcraft-cli mcp` tool schema (available primitives, feature-tree/parameter introspection, measurement queries, assembly support, and export controls).
  - **2. Hands-On Use Session:** Connect SolidCraft's MCP server in a live test session to (a) load and interrogate real Alchemical-3D `.step` hardware models and (b) author/modify a constrained parametric test part (sketches, extrusions, holes/bosses, named parameters, STEP/STL export), documenting accuracy, ergonomics, latency, and failure modes.
  - **3. Architecture & Feature Planning for `hardware-cad-inspector`:** Define the addon's v2 feature roadmap—splitting read-only deterministic inspection vs. gated parametric CAD authoring/editing, preserving zero-dependency `inspect_hardware_ecosystem.py` fallback when SolidCraft is absent, enforcing the **CAD Epistemic Boundary** (no hallucinated fastener/mating intent from raw geometry) and STEP↔STL parity / `homunculus_verify` (`VRF`) checks, and outlining `SKILL.md` + sandbox test coverage before implementation.
- [x] **[COMPLETED 2026-12-03] `[HOMUNCULUS v2.0.0-alpha.1 CUTOVER & REGRESSION VERIFICATION]`** Promoted `v2-remodel` (`117935f`) to `Alchemical-3D/Homunculus` `main`, re-synced locked Antigravity plugin (`CoreGuard: ON`, all 5 packs), removed temporary `Homunculus-v2` worktree, pushed `Homunculus` (`117935f`), `Apprentice` (`8042bdd`, synced `.apprentice-manifest.json`), and `Engineering` (`4416485`); verified `20/20` Homunculus tests, `258/258` Apprentice tests, 26-vector Tier M benchmark `[GATE: PASS]` (`592.95s`, `-0.9%` ops, `100%` VRF/reads/bugs/drafts/1st-pass), and `7/7` Day2Day cold-agent E2E coexistence (`0` errors).
- [x] **[COMPLETED 2026-12-04] `[P0–P2 — HOMUNCULUS v2 VAULT DETOX, CORE DOCS & ORPHAN/DEAD-SCRIPT REMOVAL]`** Rewrote `Profile/Decision_Profile.md`, `Governance_and_Constraint_Architecture.md`, `Verifiable_Accuracy_and_Anti_Hallucination.md`, `Standards_Index.md`, the 4 Voice/Style standards, `Homunculus.md`, `Homunculus_Software.md`, `Homunculus_Lessons_Learned.md`, `Homunculus_Playbooks.md`, `Workstation_Operations*`, `memory/README.md`, and `Engineering/README.md` for Homunculus v2; removed retired v0.3.8 Homunculus companion docs, `Pages/Homunculus_Lessons_Vol_02.md`, `Version_Logs/`, legacy `Directory/*_{memory_index.json,Decision_Router.md}` + `lineage_registry.json`, stale `.cache/` files, duplicate `/home/orin/study_briefs`, and 5 dead v0.3.8 scripts in `Engineering/scripts/`; modernized `bootstrap_workstation.sh`, `git_pre_commit_boundary.sh`, and `pre_push_engineering_guard.sh`; refreshed all Obsidian visual directory trees (`Directory_Index.md`, `Alchemical-3D_Directory.md`, `Orin_Workstation_Directory.md`, `NetCom_Directory.md`) and `AUTO-TREE` blocks.
- [x] **[COMPLETED 2026-12-04] `[P3–P4 — HOMUNCULUS v2 REPO MODERNIZATION & PACK PORTABILITY]`** Added pure-stdlib `homunculus/_compat_gateway.py`, fixed `resolve_pack_script()` pack-category lookup in `homunculus/packs/__init__.py`, migrated all 5 optional pack scripts (`0/86` portability violations, `5/5` `--help` PASS) and pack `SKILL.md`s, removed orphaned v0.3.8 `adapters/`, `templates/memory/`, `templates/community_sdk/`, and 7 legacy `docs/*.md` files, modernized `templates/hooks/{pre-commit,pre-push,post-worktree-sync}.sh` and `docs/{Architecture_and_Memory_Guide,Data_Safety_and_Packs_Guide}.md`, unlocked 23 legacy `0444`/`0555` source files, verified `21/21` unit tests OK, and re-synced the locked Antigravity plugin.

### Alembic_Toolhead
- [x] **[COMPLETED 2026-11-16] `[LOAD-BEARING]` Provenance Diff & BOM Reconciliation (`8` Dirty Working-Tree Files, `VRF-8febb5171548`, `VRF-f03ddd62239a`):** Verified disk working-tree `BOM.md` retained all `HEAD` (`3ff29ce`) fasteners (stale `LL-ALM-01` divergence note reconciled in [`Alembic_Toolhead`](../Projects/Alembic_Toolhead/Alembic_Toolhead.md)); fixed `Assembly_Guide.md` `2` O-ring routing (`PC4-M10` + `Intake ↔ Manifold_Frame`), `(2) M3x65mm SHCS`, `(4) M3x8mm SHCS` carriage mount + `(2) M3x8mm SHCS` Chainflex clamp, `(2) M3x5x4mm`×2 (`4` total) + `(2) M2x3.5x3mm` insert specs, retained `2.85mm` mandrel, removed `Tg` literals in `Print_Settings.md`, switched BDsensor shim phrasing in `BOM.md` to generic height selection, added `Alembic_Toolhead_V201 - Intake_6mmOD.step` (`[TBD: intake_stl_upload]`), passed `audit_repo_docs.py` (`0` issues), `format_image.py --inspect` (`3/3`), and `verify_claims.py` (`0` unbacked claims).
- [x] **[COMPLETED 2026-11-16] `[ISOLATED]` CAD-to-BOM Coverage, AI Transparency Footers & Release Push (`3ff29ce..43ead67`, `VRF-d59804719911`, `VRF-cba1b9f1bbcb`):** Documented `Alembic_Toolhead_V201 - Intake_6mmOD.step` (covered via STEP) and COTS reference models (`Alembic_Toolhead_V201 - PC4-M10 Bowden Pass-Through.step`, `Alembic_Toolhead_V201 - Pnuematic_Fitting_6mmOD.step`) in `BOM.md`, kept `Belt_Clamp_9mm.step` silently optional, retained `Dragon-MZE` STLs, appended standard AI transparency footers to all `5` docs, verified `0` `audit_repo_docs.py` issues / `0` unbacked claims / `0` `[TBD]` offenders (`--fail-on-tbd`) / `BOUNDARY_CLEAN`, committed clean working tree + `3` formatted hero PNGs, and pushed `main -> main` (`3ff29ce..43ead67`).
- [x] **[COMPLETED 2026-11-16] `[ISOLATED]` Upload Standalone `Intake_6mmOD.stl` & Sync `BOM.md`:** Uploaded standalone `STL_Files/Intake_6mmOD.stl` (`17.00 × 20.00 × 57.20 mm`, `11.15 cm³`, `MATCH (<=0.2mm)` vs `Alembic_Toolhead_V201 - Intake_6mmOD.step`) and updated `BOM.md` to reference `Intake_6mmOD.stl` directly (`15` STLs total, `116.89 cm³`).

### Pneuma_Remote_Air
- [x] **[COMPLETED 2026-11-10] `[LOAD-BEARING]` Fix 14 Image & Inline-CSS Audit Issues (`0702c9c`):** Stripped all inline HTML `style="border-radius..."` attributes in `Assembly_Guide.md` and formatted all `6` assembly showcase PNGs (`Heatset_Body.png`, `Heatset_Back.png`, `Pump_Mount.png`, `Pneuma_Explode.png`, `Pneuma_Complete_Ext.png`, `Pneuma_Complete_Table.png`) via `format_image.py` (`20px` shadow margin, `#FFFFFF` interior; `audit_repo_docs.py`: `0` load-bearing, `0` isolated).
- [x] **[COMPLETED 2026-11-10] `[LOAD-BEARING]` Reconcile Dual-Pump Architecture, Fail-Safe `shutdown_speed: 0` & Fastener `[TBD]` Tagging (`0702c9c`, `VRF-01c5a7f61d28`, `VRF-886f22bb9de0`, `VRF-ea4740d35e19`, `VRF-c35e0e00f877`):** Standardized `BOM.md` and `Assembly_Guide.md` on Dual-Pump (`2` Vacuum Pumps, `0` Solenoid Valves with Legacy `v1.x` note), updated `Firmware/Pneuma_Control.cfg` to `shutdown_speed: 0` on `pump_cool`/`pump_warm` (documenting that hotend heatsink `[heater_fan]` remains `shutdown_speed: 1`), replaced placeholder `Print_Settings.md` with split Structural (`ABS`/`ASA`/`PETG`) vs. Elastomer (`TPU` `[TBD]`) tables, synced `Pneuma_201` filenames, documented as-needed tube fittings vs. blanking plugs, updated Discord invite (`aE49DW2xXe`), fixed typos, and added AI transparency footers.
- [ ] **`[ISOLATED]` Physical Bench Fastener Count & TPU Slicer Parameter Measurement (`Open [TBD]` Resolution):** Physically count and record exact fastener quantities/lengths for `Rear_Cover`, `Front_Cover`, 2nd `Pump_Mount` heat-sets, and optional `Table_Mount_TPU` screws in `BOM.md` / `Assembly_Guide.md`, and measure/record `TPU` Shore hardness and slicer parameters (`layer_height`, `walls`, `top/bottom`, `infill`) in `Print_Settings.md`.

### A3DP_Gantry_Assembly
- [x] **[COMPLETED 2026-11-02] Repository Unification, 20 GitHub-Native Alert Conversions & Claim Verification (`VRF-6cd82426be23`):** Converted all `20` legacy blockquotes in `Assembly_Guide.md` to `> [!NOTE]`/`> [!WARNING]` alerts, fixed `README.md:52` typo, appended AI transparency footers across all `5` docs, and verified `145/145` claims (`0` issues).

### Pestle_Rotational_Bowden
- [x] **[COMPLETED 2026-11-16] `[LOAD-BEARING]` Fix 2 Studio-Grey Card Interior PNGs:** Re-ran `format_image.py --force` on `images/Pestle_Title_Formatted.png` (`1576x462`) and `images/PestleExploded3_Formatted.png` (`1794x1005`) to convert studio-grey card interiors to `#FFFFFF` (`format_image.py --inspect`: `2/2 [PASS]`; `audit_repo_docs.py`: `0` load-bearing issues, `3` isolated monolithic-doc warnings; `BOUNDARY_CLEAN`; uncommitted locally pending next `Pestle_Rotational_Bowden` tasks).
- [x] **[COMPLETED 2026-11-17] `[LOAD-BEARING]` Resolve Internal Fastener & Heat-Set Conflicts (`0` Open `[TBD]`s):** Operator-verified resolutions applied in `README.md` and `Pestle_Rotational_Bowden_Hardware.md`: corrected `M3x5x4` heat-set BOM `7 -> 6` (`3` Main Body, `1` Lever, `2` Transmission Plate); standardized BOM & Steps `10–11` on `SHCS` (`M3x16`/`M3x20` retained as stack-depth sub-assembly fasteners); clarified `(1)` `F5-12M` thrust bearing at Step `12` with optional shim washers under the `M5` bolt head at Step `10`; mapped all `7` STLs + `Pestle_Rev-1.2.step` in `Releases/1.2/`.
- [x] **[COMPLETED 2026-11-17] `[ISOLATED]` Monolithic `README.md` Brand Unification, CAD/STL Manifest, License & AI Footer (`7197d2b`, `VRF-fb1fbd62965b`):** Kept user-approved Monolithic `README.md` format (skipping multi-file split), added `Alchemical-3D` hex brand/color-swatch badges, navigation bar, `7`-STL + STEP manifest, KB-3D affiliate disclosure, `Related Ecosystem Projects`, `GPLv3` License section (`LICENSE.md`), Ko-fi/Discord block, and AI transparency footer; verified `verify_claims.py --fail-on-tbd` (`74/74 PASS`, `0` unbacked, `0` `[TBD]`), `audit_repo_docs.py` (`0` load-bearing issues), and `BOUNDARY_CLEAN`, committed and pushed `bac7c2d..7197d2b` (`main -> main`).

### Alchemical_Web_Docs
- [x] **[COMPLETED 2026-11-02] MkDocs Image/Link Unification, Showcase Card Formatting & Claim Verification (`VRF-e5a13399a32f`):** Fixed `5` root-relative image/`mailto:` issues and `9` legacy domain/affiliate/typo items across `docs/*.md`, formatted `4` showcase PNGs (`#FFFFFF` `20px` card spec), appended AI footers, and verified `0` issues.

### Organization_Profile
- [x] **[COMPLETED 2026-11-02] `we@alchemical3d.net` Send-As Alias (`Path A`) & `profile/README.md` Unification (`VRF-3b88c1f9d028`):** Verified `we@alchemical3d.net` Workspace forwarding + `sendAs` alias, fixed `4` typos, added `Maker-Tools` to the storefront lineup, and appended the AI transparency footer.

### Maker-Tools
- [x] **[COMPLETED 2026-11-02] Typo Fix, AI Transparency Footers & Claim Verification (`VRF-076c174de9c5`):** Fixed `Tools_and_Hardware.md:12` typo, appended AI transparency footers across all `3` docs, and verified `282/282` supported claims (`0` issues).

### Brand
- [x] **[COMPLETED 2026-11-02] Typo Fix, `mailto:` Link & Claim Verification (`VRF-6a3a65d81b80`):** Fixed `README.md:3` `guideline` typo, wrapped `we@alchemical3d.net` in `mailto:`, appended the AI transparency footer, and verified `0` issues.

### Extras
- [x] **[COMPLETED 2026-11-16] `[ISOLATED]` Author Calibration Cube `README.md` (`Optional`, `7c8db38..cfef0fd`, `VRF-f451a8fad091`):** Created `README.md` from Printables model `#318865` (`Alchemical_20mm_Cube`, `CC BY-NC 4.0`, Voron-inspired multi-test cube covering dimensional accuracy, overhangs, bridging, pressure advance, and circular accuracy), XY/Z shrinkage compensation (`scale_factor = 20.00 / measured_mm`), and verified `Alch_Cube_20mm_V4.stl` (`4.40 cm³`) + `Alchemical_20mm_Cube.stl` (`4.35 cm³`) telemetry; passed `audit_repo_docs.py` (`0` issues), `verify_claims.py --fail-on-tbd` (`14/14`, `0` unbacked, `0` `[TBD]`), and `BOUNDARY_CLEAN`, committed and pushed `main -> main` (`7c8db38..cfef0fd`).

### Apprentice
> *(Historical `v5.0.0`, `H5-Slim`, `r1.0.x`, and `r1.1.x` completed milestones preserved in Git history.)*

- [x] **[COMPLETED 2026-12-11 / 2026-12-13] `[WAVE 4 TIER L + CORE-5 PROACTIVE HARDENING]`** Graduated Wave `4` `Tier L` (`deep=True`, `draft.large` `<=130L`, `tasks=[<=max_slots]`) in `r1.2.0` (`c522991`) and deployed Core-5 proactive/security hardening (`b861192..48dd875` + GFM spacing fix `18ff541`: `BL-01..06`, `C07` fail-closed validators, `C03` fast-path hooks, `C04` `<=8,800 B` wire cap, `C02` `PostToolUse` auto-sieve, `C08a` dir/glob `0-GPU` `outline`/`extract`, `C05` compound `gpu+tests+validators` review; `423/423` offline tests PASS, `[BASELINE SEAL OK]`, `0/376` portability, `0/17` `repo_docs`).
- [x] **[COMPLETED 2026-12-16] `[APPRENTICE r1.3.0 PUBLIC BETA — MODULAR OVERHAUL, FACADE GROUNDING & DISTRIBUTION]`** Cut and published `r1.3.0` (`b1dd204`, followed by `e5b4998` intent-scoped GPU critic, Tier-L cross-file deep pass & 0-GPU retry loop breaker): `488/488` offline tests PASS (`59` test files, `57` prod modules), `S1_slim` facade re-export grounding (`5935669`), GitHub Release `r1.3.0`, PyPI `apprentice-mcp 1.3.0`, Official MCP Registry `io.github.Alchemical-3D/apprentice@1.3.0`, `alchemical-3d.github.io` sync (`9c032f8`), and local Antigravity plugin sync (`in_sync: true`).
<!-- AUTO-PROJECT-TASKS:END -->

---

## 🧭 Untracked / On-Demand Future Expansion (No Active Checkbox)
- **`Homunculus` `[PHASE 5 — POST-CORE]` `[ISOLATED]` Assess & Package `MS365 / Copilot` Edition (`Homunculus Lite`):** Moved to untracked (`2026-11-17`). When needed, evaluate `< 8,000`-char instruction ceiling, SharePoint/OneDrive grounding, Cloud Code Interpreter vs. Zero-CLI fallback, and `.github/copilot-instructions.md`.
