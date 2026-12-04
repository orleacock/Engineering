---
project: "Pneuma_Remote_Air"
entity: "Alchemical-3D"
compartment: "public"
note_type: "procedural_playbooks"
authoritative: false
last_synced: "2026-11-13"
---

# Pneuma_Remote_Air — Procedural Engineering Playbooks (`PB-xx`)

> **Portable Procedural Memory (`entity: Alchemical-3D` | `authoritative: false`)**: Stores verified, multi-step **"How to Execute"** engineering workflows (`Trigger / Task Pattern -> Ordered Execution Steps -> Verification Gate`) for `Pneuma_Remote_Air` and its `Alchemical-3D` ecosystem companions. Indexed automatically via `homunculus_memory` FTS5. Quantitative hardware/software specifications must still be verified against primary repository sources via `homunculus_verify`.

---

## 1. Procedural Playbooks Ledger (`Trigger -> Ordered Procedure -> Verification Gate`)

| ID | Tier | Date | Trigger / Task Pattern | Verification Gate | Target Files / Anchor |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `PB-ALCH-01` | `TIER2` | `2026-11-10` | When auditing, unifying, or reconciling an Alchemical-3D hardware repository across STEP/STL CAD... | homunculus_verify exits 0 (0 unbacked claims), audit_repo_docs.py and homunculus_audit(mode="boundary_staged") exit 0, and... | `README.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md)), `BOM.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md)), `Assembly_Guide.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md)), `Print_Settings.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md)) |

### `PB-ALCH-01` [TIER2] — Alchemical-3D Hardware Repository Unification, CAD/Firmware/BOM Reconciliation & Dual-Lesson Reinforcement... (`2026-11-10`)
- **Trigger / Task Pattern:** When auditing, unifying, or reconciling an Alchemical-3D hardware repository across STEP/STL CAD envelopes, Klipper .cfg pinouts, BOM tables, and Assembly Guides.
- **Ordered Execution Procedure:** 1. Read <Project>.md, <Project>_Hardware.md, <Project>_Lessons_Learned.md, and <Project>_Playbooks.md in 1 parallel turn and run `homunculus_memory(action="recall")`. -> 2. Run audit_repo_docs.py and inspect_hardware_ecosystem.py (--sync-manifest when needed) without ad-hoc CAD parsing. -> 3. Reconcile BOM/Assembly/Print_Settings prose using inline [TBD: ...] tags for unrecorded engineer intent and run `homunculus_verify` (<=2 passes). -> 4. Log root-cause lessons via `homunculus_memory(action="add")` or update playbooks directly and run `pre-commit-gate`.
- **Verification Gate:** homunculus_verify exits 0 (0 unbacked claims), audit_repo_docs.py and homunculus_audit(mode="boundary_staged") exit 0, and homunculus_memory(action="audit") passes with 0 violations. (`README.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md)), `BOM.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md)), `Assembly_Guide.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md)), `Print_Settings.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md))).
