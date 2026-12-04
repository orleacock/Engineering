---
project: "Workstation_Operations"
entity: "Orin_Workstation"
compartment: "private"
note_type: "procedural_playbooks"
authoritative: false
last_synced: "2026-12-04"
---

# Workstation_Operations — Procedural Engineering Playbooks (`PB-xx`)

> **Portable Procedural Memory (`entity: Orin_Workstation` | `authoritative: false`)**: Stores verified, multi-step **"How to Execute"** workstation workflows (`Trigger / Task Pattern -> Ordered Execution Steps -> Verification Gate`). Indexed automatically via `homunculus_memory` FTS5.

---

## 1. Procedural Playbooks Ledger

| ID | Status | Date | Trigger / Task Pattern | Verification Gate | Target Files / Anchor |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `PB-WS-01` | `active` | `2026-12-04` | Workstation Homunculus v2 / Apprentice plugin upgrade, release cutover, and git hook verification | Unit tests OK, `homunculus_audit(boundary + portability)` 0 violations, `bootstrap_workstation.sh --check` OK | `scripts/bootstrap_workstation.sh`, `scripts/git_pre_commit_boundary.sh`, `scripts/pre_push_engineering_guard.sh` |

### `PB-WS-01` [active] — Workstation Plugin Upgrade & Release Verification (`2026-12-04`)
- **Trigger / Task Pattern:** Upgrading or cutting over Homunculus v2 or Apprentice on the workstation, or auditing multi-repo boundary hooks.
- **Ordered Execution Procedure:**
  1. Run unit tests (`python3 -B -m unittest discover -s tests -p "test_*.py"`) and `homunculus_audit(mode="portability")` + `homunculus_audit(mode="boundary_worktree")` on the target repository.
  2. Re-sync installed plugins using single unchained installer invocations (`Alchemical3D/Homunculus/scripts/install.py --client antigravity --packs all` and/or `Alchemical3D/Apprentice/scripts/install.py --sync-installed`).
  3. Run `bash /home/orin/Projects/Engineering/scripts/bootstrap_workstation.sh --check` to verify hooks, umbrella configs, and Obsidian vault registration.
  4. Run `pre-commit-gate` (`homunculus_memory(sync_tree + handoff + audit)` and `homunculus_audit(boundary_staged)`), commit cleanly, and push only after explicit user confirmation.
- **Verification Gate:** Unit suites pass, `0` boundary/portability violations, `CoreGuard: ON`, and `bootstrap_workstation.sh --check` exits `0`.
