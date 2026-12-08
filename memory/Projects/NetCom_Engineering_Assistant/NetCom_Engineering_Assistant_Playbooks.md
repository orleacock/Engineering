---
project: "NetCom_Engineering_Assistant"
entity: "NetCom"
compartment: "private"
note_type: "procedural_playbooks"
authoritative: false
last_synced: "2026-12-08"
---

# NetCom_Engineering_Assistant — Procedural Engineering Playbooks (`PB-xx`)

> **Portable Procedural Memory (`entity: NetCom` | `authoritative: false`)**: Stores verified, multi-step **"How to Execute"** engineering workflows (`Trigger / Task Pattern -> Ordered Execution Steps -> Verification Gate`) for `NetCom_Engineering_Assistant` (`NEA v2.2.3`). Indexed automatically via `homunculus_memory` FTS5. Quantitative workbook and script specifications must still be verified against primary repository sources via `homunculus_verify`.

---

## 1. Procedural Playbooks Ledger

| ID | Status | Date | Trigger / Task Pattern | Verification Gate | Target Files / Anchor |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `PB-NEA-01` | `active` | `2026-12-08` | Editing NEA agent instructions, Knowledge `.txt` packs, Skills, or OpenXML scripts in `NEA_v2.2.3` | `build_copilot_agents.py` `[PASS]` (`<= 6,500` chars, `dash_lines == [1, 4]`, 3 Core Skill zips) + `inspect_nea_workbooks.py` `--scope review`/`repair` `IMMUTABLE == PASS` | `.agents/skills/nea-copilot-builder/SKILL.md`, `Scripts/build_copilot_agents.py`, `Scripts/inspect_nea_workbooks.py`, `Scripts/edit_nea_workbooks.py` |
| `PB-NEA-02` | `active` | `2026-12-08` | User explicitly declares a deployment state (e.g., packaging `NEA_v2.2.3_Delivery.zip` for NetCom M365 rollout) | `build_copilot_agents.py` `[PASS]` + `package_nea_delivery.py` writes `/home/orin/Downloads/NEA_v2.2.3_Delivery.zip` (excluding `.agents/`, `Testbeds/`, `Historical/`, `.nea_inspect_cache.json`) | `Scripts/package_nea_delivery.py`, `NEA_User_and_DevOps_Manual.md` |

### `PB-NEA-01` [active] — Master-Copy Iteration & 6-Agent Contract Verification (`2026-12-08`)
- **Trigger / Task Pattern:** Modifying any instruction, Knowledge `.txt` file, Core Guardrail Skill, or Python OpenXML engine script inside `/home/orin/Projects/Engineering/NEA_v2.2.3`.
- **Ordered Execution Procedure:**
  1. Read `/home/orin/Projects/Engineering/NEA_v2.2.3/.agents/skills/nea-copilot-builder/SKILL.md` (and [`NetCom_Engineering_Assistant_Module_Launchpad.md`](NetCom_Engineering_Assistant_Module_Launchpad.md) if adding a new module).
  2. Edit only inside the master repository `/home/orin/Projects/Engineering/NEA_v2.2.3/` (never touch `/home/orin/Downloads/` or `Historical/`).
  3. Run `python3 /home/orin/Projects/Engineering/NEA_v2.2.3/Scripts/build_copilot_agents.py` to sync shared `.txt` Knowledge packs, rebuild the 3 Core Guardrail `<skill-name>.zip` archives, and run contract assertions.
  4. When `inspect_nea_workbooks.py` or `edit_nea_workbooks.py` changes, run scoped telemetry checks on `Templates/` (`--scope review` and `--scope repair`) and verify `IMMUTABLE == PASS` (`0` bytes modified).
- **Verification Gate:** `build_copilot_agents.py` exits `0` with `[PASS] All M365 Copilot Agent Builder & Skill ZIP/YAML Contract Checks Verified`, all 6 agents stay `<= 6,500` chars, and `Templates/*.xlsx` remain immutable.

### `PB-NEA-02` [active] — On-Demand Deployment Delivery Packaging (`2026-12-08`)
- **Trigger / Task Pattern:** User explicitly requests a deployment package or release email for NetCom M365 Copilot rollout (never run during routine development iterations).
- **Ordered Execution Procedure:**
  1. Confirm `NEA_User_and_DevOps_Manual.md` (`NEA-MAN-001`) reflects all current agent names, prompts, and capabilities.
  2. Run `python3 /home/orin/Projects/Engineering/NEA_v2.2.3/Scripts/package_nea_delivery.py` (which invokes `build_copilot_agents.py`, cleans stale `NEA_*` archives in `/home/orin/Downloads/`, and builds `/home/orin/Downloads/NEA_v2.2.3_Delivery.zip`).
  3. Verify the archive excludes `.agents/`, `Testbeds/`, `Historical/`, `__pycache__/`, `.git/`, and `.nea_inspect_cache.json`, and ships `NEA_User_and_DevOps_Manual.md` at archive root.
- **Verification Gate:** Single `/home/orin/Downloads/NEA_v2.2.3_Delivery.zip` generated cleanly (zero `.zee` archives, zero excluded directories leaked).
