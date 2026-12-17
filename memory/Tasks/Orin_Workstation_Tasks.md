---
title: "Orin Workstation — Domain Task Umbrella"
entity: "Orin_Workstation"
compartment: "private"
note_type: "task_umbrella"
last_synced: "2026-12-17"
---

# 🖥️ Orin_Workstation — Active Engineering Task Umbrella (`Tasks/Orin_Workstation_Tasks.md`)

> **Single-Writer Task Governance (`entity: Orin_Workstation`)**:
> - All active checkboxes (`- [ ]` / `- [x]`) for projects owned by **`Orin_Workstation`** live exclusively in this file.
> - Transcluded into [`Workstation_Operations`](../Projects/Workstation_Operations/Workstation_Operations.md) and [`README.md`](../README.md).

---

<!-- AUTO-ROLLUP:START -->
**Progress Summary**: `1 / 3` Tasks Complete (`33.3%`) | Open Tasks: `2` | Open `[TBD]`s: `0`

| Project | Checkpoint (`HEAD` · `Worktree`) | Open Tasks | Open `[TBD]`s | Latest Handoff / Next Kickstart |
| :--- | :--- | :---: | :---: | :--- |
| [`Workstation_Operations`](../Projects/Workstation_Operations/Workstation_Operations.md) (`#L28`) | `6186379` (`clean`, `2026-12-17`) | `2` | `0` | Blocker: None (`Homunculus r1.1.2` + `Apprentice r1.3.0` + `homunculus-embed.service` active) · Next: General workstation & memory cleanup; optional Syncthing local client pairing. |
<!-- AUTO-ROLLUP:END -->

---

<!-- AUTO-PROJECT-TASKS:START -->
## Workstation_Operations
> *(Historical Nov 2026 `Bionic` / `Apprentice v2.x` / `Homunculus v0.3.x` completed milestones preserved in Git history.)*

### Local Machine, Accounts & Cleanup (`[GENERAL]`)
- [ ] **`[CLEANUP]` General Workstation & Memory Cleanup:** Clean up experiments, archive results, and prune/archive stale test docs, unused ledgers, and memory artifacts across the workstation and memory vault.
- [ ] **[DEFERRED — AWAITING LOCAL CLIENT SETUP] Part 2 — Local / Offline Workstation Redundancy (Syncthing):** Syncthing is active on the main server; install/configure local workstation Syncthing client when ready and pair `/home/orin/Projects/Engineering/` (using pre-staged `.stignore` to exclude `.git/`, while separately deciding whether to replicate gitignored raw archives outside `Engineering/` such as `../Alchemical3D/Homunculus/addons/author-voice-cadence/corpus_inbox/*` `~54 MB`).
- [x] **[COMPLETED 2026-11-01] Dual-Account GitHub SSH (`orleacock` + `Orin-Alchemical-3D`), Gmail MCP (`personal` + `alchemical`), 3-Compartment Boundary Firewall (`homunculus_audit`) & Pre-Upgrade Backup Removal:** Wired `IdentitiesOnly=yes` SSH across `Engineering` and `Alchemical-3D` clones, provisioned Dual-Account Gmail MCP (`Read + Create Drafts`, `visibility_radar`, `we@alchemical3d.net` `sendAs`), enforced compartment boundary auditing, and removed the `480K` pre-upgrade safety backup.
<!-- AUTO-PROJECT-TASKS:END -->

---

## 🧭 Untracked / On-Demand Future Expansion (No Active Checkbox)
- **`Workstation_Operations` `[DEFERRED — POST-MODULE MATURATION]` `[ISOLATED]` Evaluate `Homunculus` `hardware-cad-inspector` Integration Scope with `Apprentice` (`r1.3.0+`):** Moved to untracked (`2026-11-17`, modernized `2026-12-17`). `Apprentice` (`Alchemical3D/Apprentice/apprentice/safety.py`) enforces `ZERO_ADHOC_CAD_PARSING` blocking raw `.step`/`.stp`/`.stl`/`.3mf`/`.iges`/`.igs`/`.fcstd` files. Once `hardware-cad-inspector` (`inspect_hardware_ecosystem.py`) completes module maturation, evaluate whether `Apprentice` should read only structured `inspect_hardware_ecosystem.py` outer-envelope (`X×Y×Z mm`) & STEP↔STL parity outputs (never raw CAD meshes) and route pilot reports through `Quarantine/` before `homunculus_verify` promotion.
