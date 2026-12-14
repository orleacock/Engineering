---
project: "Workstation_Operations"
entity: "Orin_Workstation"
compartment: "private"
telemetry_domain: "software"
local_path: "/home/orin/Projects/Engineering/scripts"
last_synced: "2026-12-13"
---

# Workstation_Operations — Software, CLI & Schema Telemetry (`_Software.md`)

> **Authoritative Software Truth Ledger**: Indexed by `homunculus_memory` FTS5 and verified by `homunculus_verify` for `Workstation_Operations` (`entity: Orin_Workstation`).

---

## 1. Active Runtime Entrypoints & Scripts (`Engineering/scripts/`)

| Script / Module Path | Language / Runtime | Purpose |
| :--- | :--- | :--- |
| `bootstrap_workstation.sh` | `POSIX Bash` | Idempotent workstation bootstrap & verifier (installs Homunculus v2 + Apprentice plugins, syncs umbrella configs, wires git hooks, registers Obsidian vault) |
| `git_pre_commit_boundary.sh` | `POSIX Bash` + `Python 3.10+` | Live pre-commit compartment & secret firewall powered by Homunculus v2 (`homunculus.safety.scan_staged`) |
| `pre_push_engineering_guard.sh` | `POSIX Bash` + `Python 3.10+` | Live pre-push boundary, remote-lock & author-identity guard powered by Homunculus v2 (`homunculus.safety.scan_push_stdin`) |
| `model_db.py` | `Python 3.10+` | Local LLM hardware/benchmark inventory and catalog database |
| `gmail_mcp/gmail_mcp_server.py` | `Python 3.10+` | Dual-account OAuth 2.0 Read + Draft-Only Gmail MCP server (`visibility_radar` + `verified_send_as_aliases`) |
| `very_cold_storage.sh` | `POSIX Bash` | Cold-storage archive helper under `Engineering/scripts/` |

---

## 2. Configuration Schemas

| Schema / Config File | Format | Top-Level Keys |
| :--- | :--- | :--- |
| `umbrella_configs/Home.homunculus.json` | `JSON` | `schema_version`, `homunculus_rel_path`, `memory_mode`, `memory_dir`, `study_briefs_dir`, `compartment_firewall` |
| `umbrella_configs/Projects.homunculus.json` | `JSON` | `schema_version`, `homunculus_rel_path`, `memory_mode`, `memory_dir`, `study_briefs_dir`, `compartment_firewall` |
