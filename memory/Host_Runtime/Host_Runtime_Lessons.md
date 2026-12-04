---
title: "Engineering Memory — Workstation Host & Local-Model Runtime Shelf"
entity: "shared"
compartment: "private"
note_type: "host_runtime_lessons"
authoritative: false
last_synced: "2026-12-01"
---

# Host_Runtime — Shared Workstation & Local-Model Runtime Ledger (`LL-HOST-xxx` / `LL-WS-xx`)

> **Cross-Project Host Shelf (`entity: shared`, `compartment: private`, `authoritative: false`)**: Stores workstation-wide tool constraints and local LLM behavioral bounds shared across repositories on this machine. Never stores client secrets, proprietary project specs, or non-portable `Principles/` prose.

<!-- SUBSYSTEM-INVARIANTS:START -->
| Subsystem / Runtime | Must-Keep Invariants (`Chesterton's Fence`) | Retired Bloat / Anti-Patterns (`Never Re-Add`) | Governing `LL-IDs` |
| :--- | :--- | :--- | :--- |
<!-- SUBSYSTEM-INVARIANTS:END -->

## 1. Quick-Lookup Runtime Index

| ID | Tier | Archetype | Date | Scope | Guardrail Summary | Location |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **`LL-HOST-01`** | `TIER2` | `[TRAP]` | `2026-11-19` | `host:antigravity_plugins` | Defer Turn-1 notices to PreInvocation pure systemMessage strings without metadata, check diff -rq before... | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |
| **`LL-HOST-02`** | `TIER2` | `[TRAP]` | `2026-11-30` | `global` | Pin llama.cpp-linux-x86_64-vulkan-avx2 to 2.83.0 on Arc Pro B60 with automaticDownloadsEnabled=false in Bionic... | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |
| **`LL-HOST-03`** | `TIER2` | `[TRAP]` | `2026-12-01` | `host:lmstudio_bionic` | Export SKIP_DEPS_UNBUNDLING=1 in environment.d and fish conf.d so RuntimeIndexProvider indexes pinned 2.83.0... | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |

---

## 2. Active Host & Local-Model Runtime Entries (`TIER0` & `TIER2`)

### `LL-HOST-01` [TIER2] [TRAP] — CLI plugin lifecycle hooks crash or silently drop Turn-1 banners when emitting systemMessage.metadata or... (`2026-11-19`)
- **Scope:** `host:antigravity_plugins`
- **Symptom / Trap:** CLI plugin lifecycle hooks crash or silently drop Turn-1 banners when emitting systemMessage.metadata or SessionStart output, unconditional plugin reinstalls break running MCP server cwds via inode swaps, and /v1/models-only probes risk unintended JIT VRAM loads.
- **Root Cause:** Antigravity hook protobuf parsing rejects systemMessage.metadata and premature SessionStart injections, deleting and recreating an active plugin directory invalidates running daemon working directories, and generic /v1/models endpoints hide loaded-vs-downloaded model state.
- **Verified Resolution & Permanent Guardrail:** Defer Turn-1 notices to PreInvocation pure systemMessage strings without metadata, check diff -rq before overwriting installed plugin directories, guard child spawns with a fallback safe cwd, and prefer /api/v0/models or /api/ps loaded-state probes with user_confirmed=True lifecycle gating. (Host Runtime Configuration).

### `LL-HOST-02` [TIER2] [TRAP] — LM Studio Vulkan 2.84.0 Partial-VRAM Spillover on Intel Arc Pro B60 (`2026-11-30`)
- **Symptom / Trap:** LM Studio Bionic auto-upgraded llama.cpp-linux-x86_64-vulkan-avx2 from 2.83.0 to 2.84.0, dropping Arc Pro B60 resident VRAM on gemma-4-26B-A4B-it-UD-Q4_K_XL from 17.53 to 12.07 GiB (18.23 GiB host VmRSS) and cutting speed 8.38x prefill (1298.5 to 154.9 tok/s) and 2.25x decode (57.18 to 25.4 tok/s).
- **Root Cause:** automaticDownloadsEnabled=true in LM Studio Bionic settings promoted llama.cpp-vulkan-avx2@2.84.0 on startup; 2.84.0 spills Q4_K_XL layers into host RAM on Intel xe Vulkan1 (rolling back only to 2.83.0 on identical kernel 7.3.6-3-cachyos restored 17.53 GiB VRAM, 1.68 GiB VmRSS, and full speed).
- **Verified Resolution & Permanent Guardrail:** Pin llama.cpp-linux-x86_64-vulkan-avx2 to 2.83.0 on Arc Pro B60 with automaticDownloadsEnabled=false in Bionic settings.json, pass --parallel 2 to lms load so outer slot metadata matches preset overrides, and verify full_vram via sidecar calibration before adopting newer Vulkan packs. (Host Runtime Configuration).

### `LL-HOST-03` [TIER2] [TRAP] — LM Studio Bionic 1.2.3-7 BackendDownloadProvider Startup Race and Headless Wayland Hang (`2026-12-01`)
- **Scope:** `host:lmstudio_bionic`
- **Symptom / Trap:** Even with autoUpdateExtensionPacks=false in apps/bionic/settings.json and vulkan-avx2@2.84.0 removed, Bionic 1.2.3-7 re-downloaded and selected 2.84.0 on restart; also --run-as-service hung indefinitely in Ozone-Wayland when all display outputs were disconnected.
- **Root Cause:** BundledDepsUnpackager delays RuntimeIndexProvider (~440ms) while refreshBackendsMasterList resolves first, leaving localVersion=null (downloadType=new) so handleExtensionPackRepair bypasses autoUpdateExtensionPacks=false; headless Wayland blocks after zwp_linux_dmabuf_v1 waiting for wl_output.
- **Verified Resolution & Permanent Guardrail:** Export SKIP_DEPS_UNBUNDLING=1 in environment.d and fish conf.d so RuntimeIndexProvider indexes pinned 2.83.0 (~45ms) before remote refresh, keep autoUpdateExtensionPacks=false and autoDeleteExtensionPacks=false in apps/bionic/settings.json, and launch headless Bionic service with --ozone-platform=x11. (Host Runtime Configuration).
