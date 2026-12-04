---
project: "Workstation_Operations"
entity: "Orin_Workstation"
compartment: "private"
project_type: "software"
status: "active"
local_path: "../scripts"
repo_head_sha: "UNTRACKED"
tree_hash: "69c5621ed72c"
checkpoint_head_sha: "UNTRACKED"
checkpoint_tree_hash: "9a76b6a0b860"
checkpoint_worktree: "untracked"
task_umbrella: "../../Tasks/Orin_Workstation_Tasks.md"
last_synced: "2026-11-30"
checkpoint_lessons_digest: "4418ca8ea34107f4"
---

# Workstation_Operations — Project Hub Dossier

> **Entity & Compartment Boundary**: `entity: Orin_Workstation` | `compartment: private` | `project_type: software`
> **Containment Rule**: Do not read, link, or borrow parameters from projects belonging to any entity other than `Orin_Workstation`.

---

## 1. Companion Notes & Project Navigation

| Artifact Role | File Link | Purpose |
| :--- | :--- | :--- |
| **Project Hub (`AUTO-TREE`)** | [`Workstation_Operations.md`](Workstation_Operations.md) | Canonical architecture overview, `SESSION-HANDOFF` kickstart state, `AUTO-TREE`, and Quarantine Zone. |
| **Software Telemetry (`_Software.md`)** | [`Workstation_Operations_Software.md`](Workstation_Operations_Software.md) | Verified runtime entrypoints, CLI flag contracts, schemas, and test receipts. |
| **Lessons Learned & ADRs** | [`Workstation_Operations_Lessons_Learned.md`](Workstation_Operations_Lessons_Learned.md) | Root-cause post-mortems (`Symptom -> Root Cause -> Permanent Guardrail`). |
| **Procedural Playbooks (`_Playbooks.md`)** | [`Workstation_Operations_Playbooks.md`](Workstation_Operations_Playbooks.md) | Reusable workstation release, benchmark, and immutable RAID deliverable runbooks (`PB-WS-*`). |
| **Unverified Quarantine Folder** | [`Quarantine/Quarantine_README.md`](Quarantine/Quarantine_README.md) | Holding zone for unverified notes/vendor quotes (`[QUARANTINED — DO NOT CITE AS FACT]`). |
| **Active Task Umbrella** | [`Orin_Workstation_Tasks.md`](../../Tasks/Orin_Workstation_Tasks.md) | Single-writer task tracker for `Orin_Workstation` (do not duplicate `- [ ]` checkboxes here). |

---

## 2. Executive Architecture & Locked Specifications

- **Core Objective**: Workstation bootstrap automation (`bootstrap_workstation.sh`), multi-compartment Git pre-commit/pre-push firewall hooks (`git_pre_commit_boundary.sh`, `pre_push_engineering_guard.sh`), parent & home umbrella config sync (`umbrella_configs/{Projects,Home}.homunculus.json`), Dual-Account Gmail MCP server (`gmail_mcp/gmail_mcp_server.py`), and workstation plugin deployment for the standalone **Apprentice v3.0** local sidecar (`../../Alchemical3D/Apprentice` $\rightarrow$ `~/.gemini/config/plugins/apprentice/`).
- **Primary Repository Path**: `../scripts`
- **Verified Key Parameters**:
  - **Workstation Bootstrap**: `bootstrap_workstation.sh` ([`Workstation_Operations_Software.md`](Workstation_Operations_Software.md)) wires `Homunculus/rules/*.md`, `Homunculus/skills/*`, and `Homunculus/addons/*` into `~/.gemini/config/` (`0` duplicate `.agents/` trees), registers `memory/` in `~/.config/obsidian/obsidian.json`, `cmp -s`-verifies `/home/orin/Projects/{.homunculus.json,.geminiignore}` + `/home/orin/.homunculus.json`, and installs + `realpath -m`-verifies symlinked `.git/hooks/{pre-commit,pre-push,post-checkout,post-merge,post-rewrite}` across `/home/orin/Projects/Engineering` and `/home/orin/Projects/Alchemical3D/*`.
  - **Multi-Compartment Boundary Guard**: `git_pre_commit_boundary.sh` ([`Workstation_Operations_Software.md`](Workstation_Operations_Software.md)) and `pre_push_engineering_guard.sh` ([`Workstation_Operations_Software.md`](Workstation_Operations_Software.md)) execute `Homunculus/scripts/audit_data_boundary.py` prior to commits and pushes across `private`, `public`, and `cleanroom` compartments, paired with directory-scoped Git identities (`~/.gitconfig` `[includeIf]`), SSH host aliases (`~/.ssh/config`: `github-orleacock` and `github-alchemical`), and offline Raid snapshots (`/run/media/orin/Raid/Backup Documents/`).
  - **Dual-Account Gmail MCP Server**: `gmail_mcp/gmail_mcp_server.py` ([`Workstation_Operations_Software.md`](Workstation_Operations_Software.md)) provides OAuth 2.0 `Read + Create Drafts` access (`gmail.readonly` + `gmail.compose`) with `visibility_radar` and `verified_send_as_aliases` enforcement (`personal` `orleacock@gmail.com` + `alchemical` `orin@alchemical3d.net` / `we@alchemical3d.net`).
  - **Immutable RAID Deliverable Restore Guard (`S1-A`)**: `snapshot_homunculus_version.py` (`build_restore_script`) preserves live `~/.gemini/config/mcp_config.json` (staging redacted snapshot configs to `mcp_config.redacted_reference.json`) and prunes only `Homunculus`/`Engineering`/dangling symlinks in `~/.gemini/config/{rules,skills}`. Because the initial `v0.1.0_2026-11-10_foundation_baseline` RAID deliverable is write-once `0444`-locked (`0` in-place edits permitted), if ever running full-workstation recovery from that specific `v0.1.0` snapshot, invoke the updated `scripts/snapshot_homunculus_version.py` restore template or back up live `~/.gemini/config/mcp_config.json` and non-Homunculus user skills/rules first (its `--restore-engine-only` mode is already unaffected).
  - **Ring-0 & Memory Governance Human Turnkey (`h_sudo.sh` / `~/.local/bin/h-sudo`)**: Out-of-tree `/dev/tty` human turnkey helper ([`Workstation_Operations_Software.md`](Workstation_Operations_Software.md)) supporting `status`, `unlock [--with-memory] --files ... --reason "..."` (`unlock-all`), `seal [--with-memory] --reason "..."` (`seal-all`), `revoke`, `enroll-turnkeys`, `enroll-signer`, `policy`, `unlock-memory`, and `seal-memory`, sequencing Ring-0 and Memory Governance prompts inside a single interactive command to eliminate multi-line clipboard paste swallowing.
  - **Verified Anti-Hallucination Fast-Path Cache (`verified_fastpath.py`)**: Parent-only workstation accelerator ([`Workstation_Operations_Software.md`](Workstation_Operations_Software.md)) storing `VERIFIED_FASTPATH_V1` pure-JSON SHA-256 receipts in `.cache/verified_fastpath.json` (`0600` atomic writes, `EROFS` fallback), wired into `git_pre_commit_boundary.sh` for Stage-X `sync_memory.py --audit` deduplication while keeping `audit_data_boundary.py --staged` strictly live and uncached.
  - **Apprentice v3.0 Workstation Plugin Wiring (`bootstrap_workstation.sh#L113-L146`)**: `bootstrap_workstation.sh` removes any legacy `~/.gemini/config/plugins/bionic-sidecar` directory, deploys `Alchemical3D/Apprentice/install.sh` into `~/.gemini/config/plugins/apprentice/`, and validates the installed plugin via `agy plugin validate --strict --json`. (Core Apprentice v3.0 architecture, 4-tool MCP surface, and `20` unit tests are tracked directly in `../../Alchemical3D/Apprentice`; workstation host-runtime constraints live in [`Host_Runtime_Lessons.md`](../../Host_Runtime/Host_Runtime_Lessons.md).)
  - **Offline RAID Local Model Cold-Storage Library (`/run/media/orin/Raid/Model_Lib/`)**: Flat, zero-symlink cold storage organized as `<format>/<runtime-compat>/<publisher>/<model-repo>/` (`11` standalone GGUF bundles, `230.71 GB` / `214.88 GiB`, `19/19` GGUFs verified `LFS-SHA256-OK`, indexed in `/run/media/orin/Raid/Model_Lib/MANIFEST.md` with per-folder `SHA256SUMS`; transport to NVMe via `cp -a`): **7 `gguf/mainline/lmstudio-community/`** bundles (`Qwen3.6-35B-A3B-GGUF` `20.55 GiB`, `gemma-4-26B-A4B-it-GGUF` `16.76 GiB`, `Qwen3-Coder-30B-A3B-Instruct-GGUF` `17.35 GiB`, `Qwen3.8-27B-GGUF` `16.52 GiB`, `gemma-4-12B-it-GGUF` `11.96 GiB`, `gpt-oss-20b-GGUF` `11.28 GiB`, `Qwen3-Coder-Next-GGUF` `45.16 GiB`), **3 `gguf/mainline/unsloth/`** bundles (`gemma-4-26B-A4B-it-GGUF` `UD-IQ4_NL` `12.68 GiB` + `mmproj-BF16` `1.11 GiB`, `GLM-4.7-Flash-GGUF` `UD-Q4_K_XL` `16.32 GiB`, `Nemotron-3-Nano-30B-A3B-GGUF` `IQ4_NL` `16.93 GiB`), and **1 `gguf/custom-runtime/unsloth/`** bundle (`Inkling-2-Mini-GGUF`: `UD-Q4_K_XL` `16.42 GiB` + `UD-IQ3_XXS` `10.86 GiB` + `mmproj-BF16` + `dspark-Q8_0`, `28.25 GiB`, Unsloth root schema requiring `unslothai/llama.cpp` / Unsloth Desktop). Reserved top-level expansion buckets documented in `MANIFEST.md`: `safetensors/`, `exl2/`, `onnx/`, `runtimes/`. Acquired via CachyOS `python-huggingface-hub` (`hf 2.4.0`) + `python-hf-xet` (`1.8.0-2.1`) and sized for dedicated `24 GiB` Intel Arc Pro B60 AI inference alongside primary `RX 9070 XT` (`16 GiB` display/video, `ASRock B550 Taichi`, `62 GiB` DDR4; install `vulkan-intel` before B60 bring-up).

---

## 3. Session Handoff & Multi-Session Kickstart (`SESSION-HANDOFF`)

> **Turn-1 Cold-Resume Rule**: When resuming `Workstation_Operations` after a break, verify `Checkpoint Provenance` against the live repository (`sync_memory.py --memory-root <memory_root> --project Workstation_Operations --kickstart`), surface the **Where We Stopped** summary and **Next Session Kickstart & Discussion Points** to the user, and confirm alignment before mutating files. Overwrite this block in place at session wrap-up (`--save-handoff`; supports detailed `500–800+ word` stopping context and `Project State Ledger` snapshots without growing the file over time).

<!-- SESSION-HANDOFF:START -->
- **Last Session Timestamp**: `2026-11-19`
- **Checkpoint Provenance**: `HEAD SHA: UNTRACKED` | `Tree Hash: 9a76b6a0b860` | `Worktree: untracked` | `Last Verification: SBX-BOOTSTRAP-0-ERR | audit_memory_hygiene:0-defects | 96/96 Homunculus + 20/20 Apprentice unittest OK`
- **Where We Stopped (Verified State & Context)**:
  Completed Tracks 1-3 ecosystem cleanup: removed ~/.agents duplicate tree and orphaned bionic/Oct-14 skills, restored ~/.gemini/config symlink+hooks.json parity (bootstrap_workstation.sh --check 0 errors), purged deleted Apprentice v2 references from Workstation_Operations_Software.md/Workstation_Operations.md/Orin_Workstation_Tasks.md, updated Engineering/README.md and benchmark_homunculus.py to 10 core skills, moved 2 loose study_briefs into project subdirs, and modernized all 13 Project Hubs/Playbooks/Lessons.
- **Active Project State Ledger & Blockers**: None (Ring-0/0444 Governance_and_Constraint_Architecture.md#L71 pending optional human turnkey)
- **Next Session Kickstart & Discussion Points**:
  1. Review remaining Ring-0/0444 Track 4 proposals and commit Engineering, Apprentice, and Homunculus when ready
<!-- SESSION-HANDOFF:END -->

---

## 4. Repository File Tree (`AUTO-TREE`)

<!-- AUTO-TREE:START -->
```text
Repository: scripts | HEAD SHA: UNTRACKED | Tree Hash: 69c5621ed72c
  gmail_mcp/
  gmail_mcp/gmail-workspace-assistant/
  gmail_mcp/gmail-workspace-assistant/SKILL.md
  gmail_mcp/gmail_mcp_server.py
  gmail_mcp/README.md
  gmail_mcp/requirements.txt
  umbrella_configs/
  umbrella_configs/Home.homunculus.json
  umbrella_configs/Projects.homunculus.json
  benchmark_history.jsonl
  benchmark_homunculus.py
  bootstrap_workstation.sh
  git_pre_commit_boundary.sh
  h_sudo.sh
  homunculus_version.json
  model_db.py
  pre_push_engineering_guard.sh
  snapshot_homunculus_version.py
  telemetry_pulse_history.jsonl
  verified_fastpath.py
  version_manager.py
```
<!-- AUTO-TREE:END -->

---

## 5. Quarantine Zone (Unverified Notes, Scratch Specs & Open `[TBD]`s)

> [!WARNING]
> **`[QUARANTINED — DO NOT CITE AS FACT]`**: Everything inside this section (and inside [`Quarantine/`](Quarantine/Quarantine_README.md)) is explicitly unverified holding data. Downstream documentation, BOMs, calculations, and `verify_claims.py` must **never** treat items in this section as verified ground truth until they are empirically verified and moved to Section 2 or the Domain Telemetry notes.

<!-- QUARANTINE-ZONE:START -->
- *(No unverified quarantine items — all workstation operational scripts verified in `scripts/`.)*
<!-- QUARANTINE-ZONE:END -->
