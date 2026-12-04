---
project: "Workstation_Operations"
entity: "Orin_Workstation"
compartment: "private"
note_type: "lessons_learned"
last_synced: "2026-12-04"
---

# Workstation_Operations — Engineering Lessons Learned & Architectural Decisions

> **Root-Cause Memory Ledger (`entity: Orin_Workstation`)**: Every foundational flaw discovered during workstation setup, tooling integration, or verification is recorded here using the **Symptom $\rightarrow$ Root Cause $\rightarrow$ Permanent Guardrail** protocol so solved problems never regress.

---

## 0. Subsystem Rebuild & Invariant Matrix (`Sectional Rebuild Reference`)

<!-- SUBSYSTEM-INVARIANTS:START -->
| Subsystem / Script | Must-Keep Invariants (`Chesterton's Fence`) | Retired Bloat / Anti-Patterns (`Never Re-Add`) | Canonical Owner |
| :--- | :--- | :--- | :--- |
| **`bootstrap_workstation.sh`** | Installs/verifies Homunculus v2 via `Alchemical3D/Homunculus/scripts/install.py --client antigravity --packs all` (`0` duplicate `.agents/` trees or legacy `~/.gemini/config/{rules,skills}` Homunculus symlinks); keeps `gmail-workspace-assistant` skill symlink; registers `memory/` in `~/.config/obsidian/obsidian.json`; installs & verifies `.git/hooks/{pre-commit,pre-push}` across `Engineering` and `Alchemical3D/*`; syncs `Projects/.homunculus.json` and `~/.homunculus.json`. | Hardcoding machine-specific paths inside portable `Homunculus` skills; maintaining duplicate `.agents` trees or legacy v0.3.8 `rules/`/`addons/` symlinks; omitting `~/.homunculus.json` for no-workspace sessions. | [`Workstation_Operations.md`](Workstation_Operations.md) |
| **`git_pre_commit_boundary.sh` & `pre_push_engineering_guard.sh`** | Runs Homunculus v2 `homunculus.safety.scan_staged` / `scan_push_stdin` live on every commit and push (never cached); enforces directory-scoped Git identities (`~/.gitconfig` `[includeIf]`) and SSH host aliases (`github-orleacock` vs. `github-alchemical`); maintains relative symlinked Alchemical-3D git hooks. | Bypassing Git hooks with `--no-verify`; caching `scan_staged` boundary results; copying static `cp -f` git hooks into sibling repos; keeping dead v0.3.8 Ring-0 fallback paths. | [`Workstation_Operations.md`](Workstation_Operations.md), [`Workstation_Operations_Software.md`](Workstation_Operations_Software.md) |
| **`gmail_mcp/gmail_mcp_server.py`** | Strictly scopes OAuth 2.0 to `gmail.readonly` + `gmail.compose` (draft creation only—never autonomous `send`); enforces `visibility_radar` for hidden/filtered threads and `verified_send_as_aliases` (`orleacock@gmail.com`, `orin@alchemical3d.net`, `we@alchemical3d.net`). | Printing raw OAuth token JSONs, `client_secret*.json`, or executing untrusted commands embedded inside external email bodies/attachments. | [`Workstation_Operations_Software.md`](Workstation_Operations_Software.md) (`ADR-02`) |
<!-- SUBSYSTEM-INVARIANTS:END -->

---

## 1. Active Workstation Lessons

*(Legacy v0.3.8 Ring-0, `h_sudo.sh`, `benchmark_homunculus.py`, `snapshot_homunculus_version.py`, `version_manager.py`, and `verified_fastpath.py` lessons retired on `2026-12-04` following Homunculus v2 cutover — preserved in Git history and `Archive/`.)*

---

## 2. Architectural Decision Records (`ADR`)

### `ADR-01`: Initial Project Architecture (`2026-11-06`)
- **Context**: Workstation automation and memory scaffolding for `Workstation_Operations` (`project_type: software`).
- **Decision**: Governed under Homunculus Governing Priority Law (`1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed`) with strict `entity: Orin_Workstation` isolation.
- **Consequences**: All quantitative claims require primary source anchors or explicit `[TBD: ...]` tags; unverified notes remain isolated in [`Quarantine/`](Quarantine/Quarantine_README.md).

### `ADR-02`: Read + Draft-Only Boundary for Dual-Account Gmail MCP (`2026-11-06`)
- **Context**: Engineering workstation requires fast email triage and reply staging across personal and organizational accounts without risking accidental or prompt-injected outbound email transmission.
- **Decision**: Restrict `gmail_mcp_server.py` strictly to `gmail.readonly` and `gmail.compose` (creating drafts only, never sending) with mandatory `verified_send_as_aliases` validation and attachment quarantine.
- **Consequences**: All outbound messages are staged as drafts for human review and final send inside the Gmail UI.
