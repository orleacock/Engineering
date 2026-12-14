---
project: "Pneuma_Remote_Air"
parent_note: "Pneuma_Remote_Air"
entity: "Alchemical-3D"
compartment: "public"
note_type: "lessons_learned"
last_synced: "2026-11-19"
---

# 🧠 Pneuma Remote Air — Engineering Lessons Learned & Post-Mortem Ledger (`Pneuma_Remote_Air_Lessons_Learned`)

Part of the [`README.md`](../../README.md) and project-scoped troubleshooting ledger for [`Pneuma_Remote_Air`](Pneuma_Remote_Air.md) and [`Pneuma_Remote_Air_Hardware`](Pneuma_Remote_Air_Hardware.md).

> [!IMPORTANT]
> **Containment, Failed-Attempt Quarantine & Role Separation**
> 1. **Failed-Attempt Quarantine (`verify_claims.py` Auto-Exclusion):** Automatically excluded (`excluded_lessons_learned_sources`) when scanning `--sources`. Canonical specifications and active `Mode B1` assembly rules live in [`Pneuma_Remote_Air`](Pneuma_Remote_Air.md), [`Pneuma_Remote_Air_Hardware`](Pneuma_Remote_Air_Hardware.md), and `Firmware/Pneuma_Control.cfg`.
> 2. **Role Separation:** Active `Open [TBD]` items are tracked exclusively in [`Pneuma_Remote_Air`](Pneuma_Remote_Air.md) (`## 🔍 Provenance Status & Open [TBD] / [CONFLICT] Ledger`). This file records **only** historical post-mortems, retired architectures, subsystem design invariants, and coupled interface root causes.

---

## 0. Subsystem Design Invariants & Anti-Bloat Matrix (`Sectional Rebuild Reference`)

<!-- SUBSYSTEM-INVARIANTS:START -->
| Subsystem / Asset | Must-Keep Design Invariants (`Chesterton's Fence`) | Retired Assumptions / Anti-Patterns (`Never Re-Introduce`) | Canonical Source & Governing `LL-IDs` |
| :--- | :--- | :--- | :--- |
| **Dual-Pump Architecture & Pneumatic Routing (`Firmware/Pneuma_Control.cfg`, `BOM.md`)** | Dual-pump regime (`pump_cool` on `PF7` + `pump_warm` on `PF9`, `cycle_time: 0.03`); `6mm OD` umbilical tubing (`2 meters` in `BOM.md`); Teflon tape on pressure-side `1-8-NPT` threads (`>= 70 kPa`). | Assuming a single pump with a pilot-assisted `1-8-NPT` solenoid valve can blend ambient/chamber air or actuate under low pressure differential; guessing pump voltage (`12V` vs. `24V`) or wattage when unlisted in repo docs. | [`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md), [`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md) (`LL-PNE-01`, `LL-PNE-02`, `LL-PNE-04`, `LL-PNE-09`) |
| **Enclosure & Snap-Fit Covers (`Main_Body.stl`, `Rear_Cover.stl`, `Pump_Top_Cover.stl`, `Filter_Top_Cover.stl`)** | `Rear_Cover.stl` attaches via `5` `M3x5x4` brass heat-set inserts + `5` `M3x8 SHCS` (`BOM.md:6-10`, `Assembly_Guide.md:30,78`). `Pump_Top_Cover.stl` and `Filter_Top_Cover.stl` are toolless snap-fit / press-fit covers (`Assembly_Guide.md:61,66`). | Misinterpreting `16 × R1.50mm` open partial-arc snap-fit relief grooves on `Pump_Top_Cover.stl` / `Filter_Top_Cover.stl` as closed `Ø3.00mm` (`360°`) M3 fastener holes (`16x M3 screws` hallucination). | [`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md), [`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md) (`LL-PNE-05`, `LL-PNE-06`) |
| **COTS Packaging & Port Geometry (`CAD/Pneuma_Remote_Air.step`, `STL/*.stl`)** | `Main_Body.stl` has `8` total `Ø4.70mm` heat-set pockets (`5` rear cover + `2` table mount + `1` auxiliary boss) and `5 × Ø12.00mm` grommet pass-through ports (`4` top + `1` bottom). `Vacuum_Pump.stl` is a `2`-body COTS reference model (`90.10 × 124.22 × 65.50 mm`). | Treating `Vacuum_Pump.stl` (`334.62 cm³`) as a printable part (`Assembly_Guide.md:20`); assuming `Tube_Fitting.stl` exists in `STL/` (`Assembly_Guide.md:54`); or assuming `6` `Ø12.00mm` ports exist in `Main_Body.stl` just because `BOM.md` lists `6` `TPU_Grommet.stl`. | [`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md) (`LL-PNE-06`, `LL-PNE-07`, `LL-PNE-08`) |
| **Polymer Separation (`Print_Settings.md`)** | Structural enclosure parts (`Main_Body`, `Rear_Cover`, `Pump_Top_Cover`, `Filter_Top_Cover`, `Table_Mount`) use `ABS`/`ASA` (`4` walls, `5` top/bottom layers, `40%` `Grid`/`Gyroid` infill, `0.2mm` layers). | Borrowing `40%` structural `ABS`/`ASA` infill/walls onto the `3` `TPU` elastomer vibration-isolation parts (`TPU_Grommet.stl`, `Table_Mount_TPU.stl`, `Plug_Grommet_TPU.stl`) or inventing Shore hardness (`95A`/`85A`). | [`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md) (`LL-PNE-03`) |
<!-- SUBSYSTEM-INVARIANTS:END -->

---

## 1. Lessons Learned Ledger (`Symptom -> Root Cause -> Guardrail`)

| ID | Date | Symptom / Failure Observed | Root Cause | Permanent Guardrail / Rule or Code Fix | Verification Anchor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `LL-PNE-06` | `2026-11-05` | `Main_Body.stl` `8` heat-set pockets vs. `BOM.md` `5 + 2` allocation | CAD has `5` rear + `2` table + `1` aux boss; `BOM.md` lacks table-mount screws | Quarantine in `Open [TBD]` Ledger without guessing screw length | [`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md) |
| `LL-PNE-08` | `2026-11-05` | Phantom `Tube_Fitting.stl` reference & `5 × Ø12.00mm` ports vs. `6` `TPU_Grommet` | No `Tube_Fitting.stl` exists in STL/CAD; `6th` grommet is spare (`5` active ports) | Track in `Open [TBD]` Ledger and `_Hardware.md` | [`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md) |
| `LL-PNE-09` | `2026-11-05` | Multi-pump Klipper `[gcode_macro M106]` ignores `P<index>` | Stock `M106` checks only `params.S` with `pump_warm` commented out | Explicitly bind `params.P` or separate fan macros | [`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md) |
| `LL-PNE-10` | `2026-11-18` | Non-zero `shutdown_speed` kept part-cooling pumps running on MCU fault | Diaphragm `[fan_generic]` pumps inherited hotend `[heater_fan]` fail-safe | Keep `shutdown_speed: 0` on `pump_cool` & `pump_warm` | [`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md) |
| `LL-PNE-11` | `2026-11-18` | Builders printed non-printable COTS `Vacuum_Pump` models | COTS pump STL/STEP lived alongside printable housing parts | Segregate `Vacuum_Pump.{stl,step}` as non-printed COTS across docs | [`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md) |

### `LL-PNE-06` [ARCHIVED] [TRAP] — `Main_Body.stl` `8` Heat-Set Insert Pockets vs. `BOM.md` `5 + 2` Insert Allocation
- **Status Note (ARCHIVED — 2026-12-13):** Superseded by v2.01 CAD paths and LL-PNE-11 (retired v1.x Main_Body.stl / STL/ / CAD/ refs).
- **Symptom / Trap:** Assuming `Main_Body.stl` contains only `5` or `7` `Ø4.70mm` (`R2.35mm`) heat-set insert pockets based solely on `BOM.md:6,12` (`5` Rear Cover + `2` Optional Table Mount = `7` inserts).
- **Root Cause:** `Main_Body.stl` physically contains `8` `Ø4.70mm` heat-set insert pockets (`5` on the rear cover flange at `X = -65.00mm`, `2` on the bottom table-mount bosses at `Y = -58.50mm`, plus `1` unindexed auxiliary boss at `(21.0, 2.0, -32.2)`). Additionally, `BOM.md:6,12` lists `2` optional table-mount inserts (`Main Body (Optional)`) but `0` corresponding M3 mounting screws.
- **Verified Resolution & Permanent Guardrail:** Documented in [`Pneuma_Remote_Air`](Pneuma_Remote_Air.md)'s `Open [TBD] / [CONFLICT] Ledger` (`[TBD: table_mount_m3_screw_length_and_8th_insert_boss]`) so builders and auditors neither under-count the physical pockets nor invent an unverified screw length.

### `LL-PNE-08` [ARCHIVED] [TRAP] — Phantom `Tube_Fitting.stl` Reference & `5 × Ø12.00mm` Ports vs. `6` `TPU_Grommet` BOM Count
- **Status Note (ARCHIVED — 2026-12-13):** Superseded by v2.01 CAD paths and LL-PNE-11 (retired v1.x CAD/Pneuma_Remote_Air.step and stale TBD keys).
- **Symptom / Trap:** Referencing `Tube_Fitting.stl` as an existing file in `STL/` (`Assembly_Guide.md:54`) or claiming `Main_Body.stl` has `6` `Ø12.00mm` ports to match the `6` `TPU_Grommet.stl` listed in `BOM.md:22`.
- **Root Cause:** `Tube_Fitting.stl` is cited in `Assembly_Guide.md:54` (`> [!WARNING]`) for builds without `1-8-NPT` threaded fittings, but no `Tube_Fitting.stl` exists in `STL/` or `CAD/Pneuma_Remote_Air.step`. Meanwhile, `Main_Body.stl` has `5 × Ø12.00mm` (`R6.00mm`) pass-through ports (`4` top + `1` bottom) alongside `1 × Ø17.50mm` rear cable port (`Plug_Grommet_TPU.stl`), meaning the `6th` `TPU_Grommet.stl` in `BOM.md:22` is a spare (`5` active ports).
- **Verified Resolution & Permanent Guardrail:** Tracked in [`Pneuma_Remote_Air`](Pneuma_Remote_Air.md) (`[TBD: missing_Tube_Fitting_stl_and_grommet_port_count]`) and [`Pneuma_Remote_Air_Hardware`](Pneuma_Remote_Air_Hardware.md).

### `LL-PNE-09` [TIER2] [TRAP] — Multi-Pump Klipper `[gcode_macro M106]` `P<index>` Indexing Limitation
- **Symptom / Trap:** Assuming the stock `[gcode_macro M106]` in `Firmware/Pneuma_Control.cfg:22-30` supports independent slicer `M106 P<index> S<value>` addressing for `pump_cool` vs. `pump_warm`.
- **Root Cause:** The stock `[gcode_macro M106]` checks only `params.S` (`SET_FAN_SPEED FAN=pump_cool SPEED={s}`) and leaves `SET_FAN_SPEED FAN=pump_warm` commented out (`#`), ignoring `params.P`.
- **Verified Resolution & Permanent Guardrail:** Documented in [`Pneuma_Remote_Air`](Pneuma_Remote_Air.md) and [`Pneuma_Remote_Air_Hardware`](Pneuma_Remote_Air_Hardware.md) so multi-fan slicer configurations (`M106 P2`/`P3` or thermal regime macros) explicitly bind `params.P` or separate fan macros rather than silently driving only `pump_cool`.

### `LL-PNE-10` [TIER2] [TRAP] — Setting non-zero emergency shutdown duty on part-cooling diaphragm air pumps forces both pumps to run... (`2026-11-18`)
- **Historical Context (Inert Origin):** Matured from LL-PNE-04 (resolved in 0702c9c where pre-fix Pneuma_Control.cfg set shutdown_speed: 1 on diaphragm pumps instead of reserving full-speed fail-safe behavior solely for hotend [heater_fan] sections).
- **Lineage:** Derived from `LL-PNE-04` ([`Archive/Pneuma_Remote_Air_Lessons_Archive.md#L41-L46`](Archive/Pneuma_Remote_Air_Lessons_Archive.md#L41-L46))
- **Symptom / Trap:** Setting non-zero emergency shutdown duty on part-cooling diaphragm air pumps forces both pumps to run continuously during an MCU fault or emergency stop.
- **Root Cause:** Diaphragm part-cooling pumps wired as [fan_generic] sections must de-energize on MCU shutdown rather than inheriting hotend heatsink fan fail-safe assumptions.
- **Verified Resolution, Guardrail & Applicability Boundary:** Keep shutdown_speed: 0 on both [fan_generic pump_cool] and [fan_generic pump_warm] in Firmware/Pneuma_Control.cfg so part-cooling air pumps de-energize cleanly on Klipper MCU shutdown (`Firmware/Pneuma_Control.cfg` ([`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md)) (`0702c9c`)).

### `LL-PNE-11` [TIER2] [TRAP] — Instructing builders to print every file in the STL directory without excluding COTS reference models... (`2026-11-18`)
- **Scope:** `pattern:cots_reference_cad`
- **Historical Context (Inert Origin):** Matured from LL-PNE-07 (v1.x STL/Vacuum_Pump.stl & CAD/Pneuma_Remote_Air.step COTS reference model exclusion) onto v2.01 STL_Files/ and STEP_Files/ paths.
- **Lineage:** Derived from `LL-PNE-07` ([`Archive/Pneuma_Remote_Air_Lessons_Archive.md#L48-L53`](Archive/Pneuma_Remote_Air_Lessons_Archive.md#L48-L53))
- **Symptom / Trap:** Instructing builders to print every file in the STL directory without excluding COTS reference models causes wasted prints, and STEP assembly pump spacing can differ slightly from standalone COTS STL exports.
- **Root Cause:** STL_Files/Pneuma_201 - Vacuum_Pump.stl (90.10 x 124.22 x 65.50 mm, 2 bodies, 334.62 cm3) and STEP_Files/Pneuma_201 - Vacuum_Pump.step are non-printed COTS diaphragm pump reference models rather than printable housing parts.
- **Verified Resolution, Guardrail & Applicability Boundary:** Explicitly segregate STL_Files/Pneuma_201 - Vacuum_Pump.stl and STEP_Files/Pneuma_201 - Vacuum_Pump.step as non-printed COTS reference models across BOM.md, Assembly_Guide.md, and Pneuma_Remote_Air_Hardware.md (`STL_Files/Pneuma_201 - Vacuum_Pump.stl` ([`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md)), `STEP_Files/Pneuma_201 - Vacuum_Pump.step` ([`Pneuma_Remote_Air_Hardware.md`](Pneuma_Remote_Air_Hardware.md)), `BOM.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md)), `Assembly_Guide.md` ([`Pneuma_Remote_Air.md`](Pneuma_Remote_Air.md))).
