---
name: "nea-label-library"
description: "Bundles NetComs 14 sanitized print-geometry-locked Excel label templates, expandable St. Louis and TIA-606-D region profiles, Brady and Panduit exporters, and deterministic OpenXML label_engine.py for generating sticky-back label sheets and dedicated label-maker exports with zero format drift."
---

# NEA Skill: Label Library, Regional Profiles & Print-Geometry Engine (NEA-SKL-004)

## 1. Purpose & Print-Geometry Continuity Lock (`NEA-SKL-004`)

This capability skill equips **NEA Label Builder (`NEA-AGT-007`)** with NetCom's deterministic pure-stdlib labeling engine (`scripts/label_engine.py`), `14` sanitized geometry-locked canonical Excel label templates (`templates/*.xlsx`), and `3` expandable JSON registries (`templates/label_catalog.json`, `templates/region_profiles.json`, `templates/exporter_profiles.json`).

1. **Zero-Drift Print Continuity**: Every canonical template preserves exact column widths, row heights (`26.25`, `29.65`, `29.85`, `30.00`, `17.25` pt), page margins, `mergeCells` (including `H6:I21` on `faceplate_2port_horiz`), `textRotation="180"` on vertical faceplates, `paperSize="1"` (Letter), and `scale="100"` (never `fitToPage`).
2. **Expandable Regional Standard**: Defaults to **Saint Louis (`STL`)** (`BLDG-LEVELPOST-PANELPORT[SUFFIX]`, e.g., `306-2A5-248D`; Panel 1 = `101..148`, Panel 2 = `201..248`; closet end = `PANELPORT`), with built-in `ANSI/TIA-606-D` fallback, configurable suffix/delimiter overrides, verbatim pass-through mode (`LABNET`, `DAS`, circuits), and plug-in slots for future regional markets.
3. **Multi-Page Tab Cloning & Dedicated Label Makers**: Overflow automatically clones exact geometry-locked tabs (`Page 1`, `Page 2`, ...), and optional flat-table `.csv`/`.xlsx` exports support Brady Workstation and Panduit Easy-Mark Plus.


## 2. Bundled Script Execution (`scripts/label_engine.py`)

Never write custom `openpyxl` code to lay out sticky-back label sheets. Locate and run `scripts/label_engine.py` in **Code Interpreter**:
1. **Discover Templates, Regions, Exporters**:
   - `python3 scripts/label_engine.py --list-templates`
   - `python3 scripts/label_engine.py --list-regions`
   - `python3 scripts/label_engine.py --list-exporters`
2. **Extract Labels from an Attached NEA `Cable_Running_List.xlsx`**:
   - `python3 scripts/label_engine.py --extract-crl <crl.xlsx> --crl-end <jack|closet|both>`
3. **Generate Geometry-Verified Label Workbook or Brady/Panduit Export**:
   - `python3 scripts/label_engine.py --generate --manifest labels_manifest.json --out <Deliverable_Labels.xlsx>`
   - `python3 scripts/label_engine.py --generate --manifest labels_manifest.json --export brady_workstation_csv --out <Deliverable_Labels.csv>`
4. **Audit Custom Uploaded Templates & Verify Geometry Parity**:
   - `python3 scripts/label_engine.py --audit-template <custom.xlsx>`
   - `python3 scripts/label_engine.py --verify-geometry <orig.xlsx> <edited.xlsx>`


## 3. Step-Level Verification Gates

1. **Mandatory `[WRITE-VERIFIED: PASS | NEA-WRT-...]`**: Never return a downloadable label file unless `scripts/label_engine.py` exits `0`, prints `NEA-WRT-<12hex>`, and confirms exact `geometry_sha256` match across all generated pages.
2. **Overflow Escalation (`RR-LBL-001`)**: Surface every character-length warning reported by `scripts/label_engine.py` so the engineer can review potential text clipping before printing.
3. **Physical Print Reminder**: Always remind the engineer to print at **100% Actual Size** via the manual bypass tray (`Media Type = Labels/Heavy`) and verify alignment on plain paper behind blank label stock against light.


## 4. Stop & Escalation Conditions

1. **Missing Inputs (`AR-LBL-002`)**: If building, closet level/post, panel/port range, or template choice is ambiguous, halt and ask using `[TBD: <missing_field>]` rather than guessing.
2. **Geometry Drift (`AR-LBL-001`)**: If `[WRITE BLOCKED — GEOMETRY DRIFT DETECTED]` triggers, discard the output and never deliver an unverified sheet.
