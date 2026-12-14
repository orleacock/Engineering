---
project: "Workstation_Operations"
entity: "Orin_Workstation"
compartment: "private"
project_type: "software"
status: "active"
local_path: "/home/orin/Projects/Engineering/scripts"
repo_head_sha: "4aeb19a1a72a"
task_umbrella: "../../Tasks/Orin_Workstation_Tasks.md"
last_synced: "2026-12-13"
---

# Workstation_Operations — Project Hub Dossier

> **Entity & Compartment Boundary**: `entity: Orin_Workstation` | `compartment: private` | `project_type: software`
> **Containment Rule**: Do not read, link, or borrow parameters from projects belonging to any entity other than `Orin_Workstation`.

---

## 1. Companion Notes & Project Navigation

| Artifact Role | File Link | Purpose |
| :--- | :--- | :--- |
| **Project Hub (`AUTO-TREE`)** | [`Workstation_Operations.md`](Workstation_Operations.md) | Canonical workstation architecture, `SESSION-HANDOFF`, and `AUTO-TREE`. |
| **Software Telemetry (`_Software.md`)** | [`Workstation_Operations_Software.md`](Workstation_Operations_Software.md) | Active workstation script inventory (`bootstrap_workstation.sh`, git boundary hooks, `model_db.py`, `gmail_mcp/`). |
| **Lessons Learned & ADRs** | [`Workstation_Operations_Lessons_Learned.md`](Workstation_Operations_Lessons_Learned.md) | Subsystem invariants and workstation ADRs. |
| **Procedural Playbooks (`_Playbooks.md`)** | [`Workstation_Operations_Playbooks.md`](Workstation_Operations_Playbooks.md) | Workstation plugin upgrade & hook verification runbooks (`PB-WS-01`). |
| **Unverified Quarantine Folder** | [`Quarantine/Quarantine_README.md`](Quarantine/Quarantine_README.md) | Holding zone for unverified notes (`[QUARANTINED — DO NOT CITE AS FACT]`). |
| **Active Task Umbrella** | [`Orin_Workstation_Tasks.md`](../../Tasks/Orin_Workstation_Tasks.md) | Single-writer task tracker for `Orin_Workstation`. |

---

## 2. Executive Architecture & Active Workstation Tooling

- **Core Objective**: Workstation bootstrap automation (`bootstrap_workstation.sh`), multi-compartment Git pre-commit/pre-push firewall hooks (`git_pre_commit_boundary.sh`, `pre_push_engineering_guard.sh`), parent & home umbrella config sync (`umbrella_configs/{Projects,Home}.homunculus.json`), local LLM benchmark/model database (`model_db.py`), Dual-Account Gmail MCP server (`gmail_mcp/gmail_mcp_server.py`), and Antigravity plugin deployment for **Homunculus v2** (`../../Alchemical3D/Homunculus` -> `~/.gemini/config/plugins/homunculus/`) and **Apprentice** (`../../Alchemical3D/Apprentice` -> `~/.gemini/config/plugins/apprentice/`).
- **Primary Repository Path**: `/home/orin/Projects/Engineering/scripts`
- **Verified Key Parameters**:
  - **Workstation Bootstrap**: `bootstrap_workstation.sh` deploys Homunculus v2 via `Alchemical3D/Homunculus/scripts/install.py --client antigravity --packs all` and Apprentice via `Alchemical3D/Apprentice/scripts/install.py --client antigravity`, preserves the workstation-local `gmail-workspace-assistant` skill symlink, registers `memory/` in `~/.config/obsidian/obsidian.json`, syncs `/home/orin/Projects/{.homunculus.json,.geminiignore}` + `/home/orin/.homunculus.json`, and wires `.git/hooks/{pre-commit,pre-push}` across `/home/orin/Projects/Engineering` and `/home/orin/Projects/Alchemical3D/*`.
  - **Multi-Compartment Boundary Guard**: `git_pre_commit_boundary.sh` and `pre_push_engineering_guard.sh` execute Homunculus v2 `homunculus.safety.scan_staged` / `scan_push_stdin` live prior to every commit and push across `private`, `public`, and `cleanroom` compartments, paired with directory-scoped Git identities (`~/.gitconfig` `[includeIf]`) and SSH host aliases (`github-orleacock` vs `github-alchemical`).
  - **Dual-Account Gmail MCP Server**: `gmail_mcp/gmail_mcp_server.py` provides OAuth 2.0 `Read + Create Drafts` access (`gmail.readonly` + `gmail.compose`) with `visibility_radar` and `verified_send_as_aliases` enforcement (`personal` `orleacock@gmail.com` + `alchemical` `orin@alchemical3d.net` / `we@alchemical3d.net`).
  - **Offline RAID Local Model Cold-Storage Library (`/run/media/orin/Raid/Model_Lib/`)**: Flat, zero-symlink cold storage organized as `<format>/<runtime-compat>/<publisher>/<model-repo>/` (`11` standalone GGUF bundles, `230.71 GB` / `214.88 GiB`, `19/19` GGUFs verified `LFS-SHA256-OK`, indexed in `/run/media/orin/Raid/Model_Lib/MANIFEST.md` with per-folder `SHA256SUMS`; transport to NVMe via `cp -a`): **7 `gguf/mainline/lmstudio-community/`** bundles (`Qwen3.6-35B-A3B-GGUF` `20.55 GiB`, `gemma-4-26B-A4B-it-GGUF` `16.76 GiB`, `Qwen3-Coder-30B-A3B-Instruct-GGUF` `17.35 GiB`, `Qwen3.8-27B-GGUF` `16.52 GiB`, `gemma-4-12B-it-GGUF` `11.96 GiB`, `gpt-oss-20b-GGUF` `11.28 GiB`, `Qwen3-Coder-Next-GGUF` `45.16 GiB`), **3 `gguf/mainline/unsloth/`** bundles (`gemma-4-26B-A4B-it-GGUF` `UD-IQ4_NL` `12.68 GiB` + `mmproj-BF16` `1.11 GiB`, `GLM-4.7-Flash-GGUF` `UD-Q4_K_XL` `16.32 GiB`, `Nemotron-3-Nano-30B-A3B-GGUF` `IQ4_NL` `16.93 GiB`), and **1 `gguf/custom-runtime/unsloth/`** bundle (`Inkling-2-Mini-GGUF`: `UD-Q4_K_XL` `16.42 GiB` + `UD-IQ3_XXS` `10.86 GiB` + `mmproj-BF16` + `dspark-Q8_0`, `28.25 GiB`).

---

## 3. Session Handoff (`SESSION-HANDOFF`)

<!-- SESSION-HANDOFF:START -->
- **Updated:** `2026-12-04`
- **Summary:** Deployed isolated CPU-only homunculus-embed.service (systemd --user on 127.0.0.1:8085, ~/.local/share/homunculus/embed-runtime, 284 MB RAM, 0 MiB VRAM), enabled Nomic Embed across ~/.homunculus.json, Projects/.homunculus.json, Engineering/.homunculus.json and umbrella_configs templates, and verified bootstrap_workstation.sh --check (0 errors) plus live fallback recovery (8.46 ms stopped -> 23.84 ms restarted, 141/141 vectors preserved).
- **Next Steps:**
- Commit and push Engineering .homunculus.json + umbrella_configs + refreshed handoffs
<!-- SESSION-HANDOFF:END -->

---

## 4. Repository File Tree (`AUTO-TREE`)

<!-- AUTO-TREE:START -->
```text
Repository: scripts | HEAD SHA: 4aeb19a1a72a | Tree Hash: f767552df428
  bootstrap_workstation.sh
  git_pre_commit_boundary.sh
  gmail_mcp/
  gmail_mcp/README.md
  gmail_mcp/gmail-workspace-assistant/
  gmail_mcp/gmail-workspace-assistant/SKILL.md
  gmail_mcp/gmail_mcp_server.py
  gmail_mcp/requirements.txt
  model_db.py
  pre_push_engineering_guard.sh
  umbrella_configs/
  umbrella_configs/Home.homunculus.json
  umbrella_configs/Projects.homunculus.json
  very_cold_storage.sh
```
<!-- AUTO-TREE:END -->
