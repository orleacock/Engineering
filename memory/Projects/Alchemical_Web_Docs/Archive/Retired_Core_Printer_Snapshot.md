---
title: "Archived Portal-Only Specs — Core Printer Reference Architecture"
project: "Alchemical_Web_Docs"
entity: "Alchemical-3D"
compartment: "public"
status: "archived"
archived_date: "2026-12-08"
source_commit: "55b4795b1e8d"
---

# Archived Portal-Only Specs — Core Printer

> [!NOTE]
> **Archival Reason (`2026-12-08`)**
> Removed from the public `alchemical3d.net` portal at the operator's direction as the Alchemical-3D hardware lineup has matured past the original Core Printer concept into modular standalone subsystems (`Alembic_Toolhead`, `Pneuma_Remote_Air`, `A3DP_Gantry_Assembly`, `Pestle_Rotational_Bowden`). Preserved verbatim from `alchemical-3d.github.io` commit `55b4795b1e8d` (`docs/core.md`) for historical provenance.

---

## Core Printer Reference Specifications (`docs/core.md` @ `55b4795b1e8d`)

- **Build Volume:** `300x300x300` initial target (expandable up to `~350mm`).
- **Speed Target:** Up to `300mm/s` with Klipper accelerometer resonance compensation.
- **Enclosure:** Fully enclosed or open-air removable/printable panels with optional chamber air circulation and VOC filtration.
- **Frame & Linear Motion:** `20x20 mm` (`2020`) aluminum extrusion frame and gantry frame with optional bracing; `1x MGN12H` rail on X-axis and `5x MGN9H` rails across Y and Z axes.
- **Belts & Tensioning:** `9mm` `2GT` belts across X, Y, and Z (belt-driven Z-axis) with mechanically assisted hex-wrench belt tensioners.
- **Motors & Power:** `NEMA 17` `42STH48-2504AC` (`SPEEDY POWER` or equivalent) mounted outside the heated chamber (below/rear with active exhaust cooling) and external electronics bay; `24V` standard with lower-bay space for optional `48V` power supplies; mains-powered heated bed recommended (`24V` optional).
- **Hotends & MCUs:** Supported `Goliath`, `Dragon`, and `V6` hotends; `Fysetc Spider`, `Octopus`, and `Manta M8P` MCUs; Klipper + Mainsail/Fluidd.
- **Printed Parts:** Required `ABS` or `ASA` (`PC` or `PC-ABS` acceptable).
- **Associated Image Asset (Git history `55b4795b1e8d`):** `docs/assets/images/img_core/alchemical-3d_core.png`.
