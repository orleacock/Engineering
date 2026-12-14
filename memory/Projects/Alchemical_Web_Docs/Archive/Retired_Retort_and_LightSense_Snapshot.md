---
title: "Archived Portal-Only Specs — Retort Filament Dryer & Light-Sense"
project: "Alchemical_Web_Docs"
entity: "Alchemical-3D"
compartment: "public"
status: "archived"
archived_date: "2026-12-08"
source_commit: "55b4795b1e8d"
---

# Archived Portal-Only Specs — Retort & Light-Sense

> [!NOTE]
> **Archival Reason (`2026-12-08`)**
> Removed from the public `alchemical3d.net` portal during the MkDocs Material `9.x` dual-pillar modernization at the operator's direction until `Retort` and `Light-Sense` are actively picked up again. Preserved verbatim from `alchemical-3d.github.io` commit `55b4795b1e8d` (`docs/retort.md` and `docs/index.md`) so zero portal-only specifications (`INV:Alchemical_Web_Docs:2`) are lost.

---

## 1. Retort Filament Dryer (`docs/retort.md` @ `55b4795b1e8d`)

- **Summary:** Modular and expandable solid-state filament dryer and long-term storage system capable of growing from a single spool to multi-spool capacity as needed.
- **Goals:** Open-source DIY filament dryer solution assembleable in the maker's workspace using self-sourced or kit parts.
- **Key Features:**
  - Modular from `1` roll expanding to user capacity (limited by power supply and address availability; linear cost drops with expansion).
  - Interfaces with Klipper firmware (`Mainsail`/`Fluidd`) for local/remote control.
  - Single-spool variant draws power from host printer (side panel or stand-alone); multi-spool variant interfaces with host printer or runs its own host unit.
  - Active moisture and temperature monitoring for both drying and long-term storage; capable of matching host printer chamber temperatures.
- **Key Parts / Thermal Requirements:**
  - Open-source DIY build; requires printing in `ABS`, `ASA`, or `PC` (or higher-temp polymers) due to thermal requirements.
  - Supports any Klipper-based system with available USB and power output (additional power optional).
- **Associated Image Assets (Git history `55b4795b1e8d`):**
  - `docs/assets/images/img_retort/3dprofilefront.png`
  - `docs/assets/images/img_retort/3dprofilerear.png`
  - `docs/assets/images/img_retort/3dprofileside.png`

---

## 2. Light-Sense (`docs/index.md` @ `55b4795b1e8d`)

- **Summary:** Laser triangulation project aimed at automated printer tuning (first module: `Rubedo`).
- **Historical Notes:**
  - Demonstrated at MRRF (Goshen, Indiana) and ERRF (Maryland).
  - Received the BigTreeTech (BTT) "Big Brain Energy Award" at MRRF.
  - Demo Video: `https://youtu.be/c1hrP0gduRU`
  - Associated Image Assets (Git history `55b4795b1e8d`): `docs/assets/images/Award.png`, `docs/assets/images/Award.jpg`.
