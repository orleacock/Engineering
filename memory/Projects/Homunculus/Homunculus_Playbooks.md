---
project: "Homunculus"
entity: "Alchemical-3D"
compartment: "cleanroom"
note_type: "procedural_playbooks"
authoritative: false
last_synced: "2026-12-04"
---

# Homunculus — Procedural Engineering Playbooks (`PB-xx`)

> **Portable Procedural Memory (`entity: Alchemical-3D` | `authoritative: false`)**: Stores verified, multi-step **"How to Execute"** engineering workflows (`Trigger / Task Pattern -> Ordered Execution Steps -> Verification Gate`) for `Homunculus` v2. Indexed automatically via `homunculus_memory` FTS5. Quantitative specifications must still be verified via `homunculus_verify`.

---

## 1. Procedural Playbooks Ledger

| ID | Status | Date | Trigger / Task Pattern | Verification Gate | Target Files / Anchor |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `PB-HOM-01` | `active` | `2026-12-04` | Extending or refactoring `homunculus/` v2 engine modules, MCP server, hooks, or installer | `unittest discover -s tests` OK, `homunculus_audit(portability + boundary)` 0 violations, `install.py` re-sync | `homunculus/`, `scripts/install.py`, `tests/test_v2_*.py` |
| `PB-HOM-02` | `active` | `2026-12-04` | Creating or updating an optional skill pack in `skills/packs/<pack>/<skill>/` | `homunculus_audit(portability)` 0 violations, pack loads via `homunculus.packs`, `install.py --packs all` OK | `homunculus/packs/__init__.py`, `skills/packs/`, `homunculus/config.py` |

### `PB-HOM-01` [active] — Modifying & Releasing Homunculus v2 Engine Modules (`2026-12-04`)
- **Trigger / Task Pattern:** Extending or refactoring `homunculus/` core package modules (`memory/`, `claims/`, `safety/`, `sandbox/`, `hook.py`, `mcp_stdio.py`, `scripts/install.py`).
- **Ordered Execution Procedure:**
  1. Run `homunculus_memory(action="kickstart", project="Homunculus")` and `preflight` on target files.
  2. Implement pure-stdlib Python changes in `/home/orin/Projects/Alchemical3D/Homunculus` (isolated CoW verification via `homunculus_sandbox` for risky refactors).
  3. Run `python3 -B -m unittest discover -s tests -p "test_*.py"` and `homunculus_audit(mode="portability")` + `homunculus_audit(mode="boundary_worktree")`.
  4. Re-sync the installed plugin with a single unchained invocation: `python3 -B /home/orin/Projects/Alchemical3D/Homunculus/scripts/install.py --client antigravity --packs all` (verifying `CoreGuard: ON`, `read_only=True`).
  5. Run `pre-commit-gate` (`sync_tree`, `handoff`, `audit`, `boundary_staged`) and wait for explicit user confirmation before `git push`.
- **Verification Gate:** All `tests/test_v2_*.py` pass, `0` portability violations, `0` boundary findings, and installed `python3 -B -m homunculus status` reports `CoreGuard: ON`.

### `PB-HOM-02` [active] — Authoring or Updating an Optional Skill Pack (`2026-12-04`)
- **Trigger / Task Pattern:** Adding or maintaining an optional skill pack under `skills/packs/<pack>/<skill>/` (`studio`, `hardware`, `learning`, `voice`).
- **Ordered Execution Procedure:**
  1. Register the skill in `PACK_SKILLS` inside `homunculus/config.py` and (if script-backed) in `_PACK_SCRIPTS` inside `homunculus/packs/__init__.py`.
  2. Keep pack scripts 100% Python 3.10+ stdlib (optional third-party imports like `PIL` must stay lazy inside `try/except ImportError`) and import shared helpers cleanly from `homunculus._compat_paths` or `homunculus.memory` (never legacy v1 `homunculus_paths` or `memory_gateway`).
  3. Ensure `SKILL.md` references v2 `homunculus_*` MCP tools and current `skills/packs/<pack>/<skill>/` paths.
  4. Validate with `homunculus_audit(mode="portability")`, unit tests, and `scripts/install.py --client antigravity --packs all`.
- **Verification Gate:** `0` `NON_STDLIB_PIP_IMPORT` portability violations, clean standalone + `homunculus.packs` execution, and clean plugin installation.
