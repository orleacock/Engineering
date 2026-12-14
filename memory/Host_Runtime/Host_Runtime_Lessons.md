---
title: "Engineering Memory — Workstation Host & Local-Model Runtime Shelf"
entity: "shared"
compartment: "private"
note_type: "host_runtime_lessons"
authoritative: false
last_synced: "2026-12-13"
---

# Host_Runtime — Shared Workstation & Local-Model Runtime Ledger (`LL-HOST-xxx` / `LL-WS-xx`)

> **Cross-Project Host Shelf (`entity: shared`, `compartment: private`, `authoritative: false`)**: Stores workstation-wide tool constraints and local LLM behavioral bounds shared across repositories on this machine. Never stores client secrets, proprietary project specs, or non-portable `Principles/` prose.

<!-- SUBSYSTEM-INVARIANTS:START -->
| Subsystem / Runtime | Must-Keep Invariants (`Chesterton's Fence`) | Retired Bloat / Anti-Patterns (`Never Re-Add`) | Governing `LL-IDs` |
| :--- | :--- | :--- | :--- |
<!-- SUBSYSTEM-INVARIANTS:END -->

## 1. Quick-Lookup Runtime Index

| ID | Status | Archetype | Date | Scope | Guardrail Summary | Location |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **`LL-HOST-01`** | `active` | `[TRAP]` | `2026-11-19` | `host:antigravity_plugins` | Defer Turn-1 notices to `PreInvocation` pure `systemMessage` strings without metadata, check `diff -rq` before overwriting installed plugin dirs, and guard child spawns with safe cwd. | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |
| **`LL-HOST-004`** | `active` | `[WIN]` | `2026-12-10` | `host:llama_server` | Retired LM Studio Bionic; keep pinned `llama.cpp` builds under `~/.local/opt/llama.cpp/<build>` (`current -> b13146`) and GGUFs in `~/Documents/Models/`. | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |
| **`LL-HOST-005`** | `active` | `[WIN]` | `2026-12-10` | `host:llama_server` | Optimal Arc Pro B60 flags for Qwen4-35B-A3B (`-b 4096 -ub 1024 -ctk f16 -ctv f16 --spec-type draft-mtp --spec-draft-n-max 3 --kv-unified --flash-attn on --jinja`, never `q8_0` KV). | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |
| **`LL-HOST-006`** | `active` | `[TRADE-OFF]` | `2026-12-13` | `host:llama_server` | Keep `llama-qwen4-apprentice.service` enabled as boot default (single B60) and `llama-qwen4-dualgpu.service` static/on-demand; never embed local service names in public repos. | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |
| **`LL-HOST-02`** | `archived` | `[TRAP]` | `2026-11-30` | `global` | *(Archived `2026-12-13` — superseded by `LL-HOST-004`: LM Studio Bionic retired.)* | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |
| **`LL-HOST-03`** | `archived` | `[TRAP]` | `2026-12-01` | `host:lmstudio_bionic` | *(Archived `2026-12-13` — superseded by `LL-HOST-004`: LM Studio Bionic retired.)* | [Host_Runtime_Lessons.md](Host_Runtime_Lessons.md) |

---

## 2. Host & Local-Model Runtime Entries (`active` & `archived`)

### `LL-HOST-01` [ACTIVE] [TRAP] — CLI plugin lifecycle hooks crash or silently drop Turn-1 banners when emitting systemMessage.metadata or... (`2026-11-19`)
- **Scope:** `host:antigravity_plugins`
- **Symptom / Trap:** CLI plugin lifecycle hooks crash or silently drop Turn-1 banners when emitting systemMessage.metadata or SessionStart output, unconditional plugin reinstalls break running MCP server cwds via inode swaps, and /v1/models-only probes risk unintended JIT VRAM loads.
- **Root Cause:** Antigravity hook protobuf parsing rejects systemMessage.metadata and premature SessionStart injections, deleting and recreating an active plugin directory invalidates running daemon working directories, and generic /v1/models endpoints hide loaded-vs-downloaded model state.
- **Verified Resolution & Permanent Guardrail:** Defer Turn-1 notices to PreInvocation pure systemMessage strings without metadata, check diff -rq before overwriting installed plugin directories, guard child spawns with a fallback safe cwd, and prefer /api/v0/models or /api/ps loaded-state probes with user_confirmed=True lifecycle gating. (Host Runtime Configuration).

### `LL-HOST-02` [ARCHIVED] [TRAP] — LM Studio Vulkan 2.84.0 Partial-VRAM Spillover on Intel Arc Pro B60 (`2026-11-30`)
- **Status-Note:** Archived `2026-12-13` — superseded by `LL-HOST-004` (LM Studio Bionic retired in favor of standalone `llama-server b13146`).
- **Symptom / Trap:** LM Studio Bionic auto-upgraded llama.cpp-linux-x86_64-vulkan-avx2 from 2.83.0 to 2.84.0, dropping Arc Pro B60 resident VRAM on gemma-4-26B-A4B-it-UD-Q4_K_XL from 17.53 to 12.07 GiB (18.23 GiB host VmRSS) and cutting speed 8.38x prefill (1298.5 to 154.9 tok/s) and 2.25x decode (57.18 to 25.4 tok/s).
- **Root Cause:** automaticDownloadsEnabled=true in LM Studio Bionic settings promoted llama.cpp-vulkan-avx2@2.84.0 on startup; 2.84.0 spills Q4_K_XL layers into host RAM on Intel xe Vulkan1 (rolling back only to 2.83.0 on identical kernel 7.3.6-3-cachyos restored 17.53 GiB VRAM, 1.68 GiB VmRSS, and full speed).
- **Verified Resolution & Permanent Guardrail:** Pin llama.cpp-linux-x86_64-vulkan-avx2 to 2.83.0 on Arc Pro B60 with automaticDownloadsEnabled=false in Bionic settings.json, pass --parallel 2 to lms load so outer slot metadata matches preset overrides, and verify full_vram via sidecar calibration before adopting newer Vulkan packs. (Host Runtime Configuration).

### `LL-HOST-03` [ARCHIVED] [TRAP] — LM Studio Bionic 1.2.3-7 BackendDownloadProvider Startup Race and Headless Wayland Hang (`2026-12-01`)
- **Status-Note:** Archived `2026-12-13` — superseded by `LL-HOST-004` (LM Studio Bionic retired in favor of standalone `llama-server b13146`).
- **Scope:** `host:lmstudio_bionic`
- **Symptom / Trap:** Even with autoUpdateExtensionPacks=false in apps/bionic/settings.json and vulkan-avx2@2.84.0 removed, Bionic 1.2.3-7 re-downloaded and selected 2.84.0 on restart; also --run-as-service hung indefinitely in Ozone-Wayland when all display outputs were disconnected.
- **Root Cause:** BundledDepsUnpackager delays RuntimeIndexProvider (~440ms) while refreshBackendsMasterList resolves first, leaving localVersion=null (downloadType=new) so handleExtensionPackRepair bypasses autoUpdateExtensionPacks=false; headless Wayland blocks after zwp_linux_dmabuf_v1 waiting for wl_output.
- **Verified Resolution & Permanent Guardrail:** Export SKIP_DEPS_UNBUNDLING=1 in environment.d and fish conf.d so RuntimeIndexProvider indexes pinned 2.83.0 (~45ms) before remote refresh, keep autoUpdateExtensionPacks=false and autoDeleteExtensionPacks=false in apps/bionic/settings.json, and launch headless Bionic service with --ozone-platform=x11. (Host Runtime Configuration).

### `LL-HOST-004` [ACTIVE] [WIN] — Retired LM Studio Bionic, Relocated Models to ~/Documents/Models, Upgraded llama-server to b13146 & Verified Qwen4-35B-A3B Tier L (`2026-12-10`)
- **Scope:** `host:llama_server`
- **Symptom / Trap:** Pinned llama.cpp b12900 rejected Qwen4-35B-A3B with unknown pre-tokenizer type 'qwen4', and local GGUF weights were coupled inside ~/.lmstudio/models/ under retiring LM Studio Bionic.
- **Root Cause:** LM Studio Bionic was retired (~8.1 GiB reclaimed) in favor of standalone pinned llama-server b13146 (commit ade310008), which adds native qwen4 pre-tokenizer + qwen4exp PLE/MTP support without regressing Gemma-4-26B on Arc Pro B60 (17.79 GiB VRAM, 66.5 tok/s tg, +19.6% vs b12900). Qwen4-35B-A3B-UD-IQ4_XS passed the sealed Apprentice benchmark (N=1 quick, 2 slots, 65K ctx, Tier L, 21.75 GiB B60 VRAM) with 100% rubric recall, 100% VRF, 100% bug recall (0 FP), 100% 1st-pass drafts, 101.0 tok/s tg (+47% vs Gemma-4), +22.2% faster reviews, +15.6% faster drafts, and -34.8% slower prefill-bound reads (1208 vs 1489 pp tok/s).
- **Guardrail:** Keep pinned llama.cpp versions side-by-side under ~/.local/opt/llama.cpp/<build> with current->b13146 (b12900 retained for rollback), store local NVMe GGUFs in ~/Documents/Models/ (updated in llama-server.service and model_db.py), and verify any new build on Arc Pro B60 for full_vram before flipping current.

### `LL-HOST-005` [ACTIVE] [WIN] — Qwen4-35B-A3B Arc Pro B60 Optimal Flags & Full N=3 Sealed Benchmark Win (+10.9% All-5-Cat, 462s vs 588s) (`2026-12-10`)
- **Scope:** `host:llama_server`
- **Symptom / Trap:** Needed empirically verified optimal Arc Pro B60 flags and apples-to-apples N=3 sealed Apprentice benchmark for Qwen4-35B-A3B Tier L vs Gemma-4-26B Tier M.
- **Root Cause:** 9-config B60 sweep confirmed C0_baseline (-b 4096 -ub 1024, f16 KV, draft-mtp n=3) beat every single-axis variant on composite score (49.48) and 2-slot decode (29.4 tok/s). Full apples-to-apples N=3 sealed Apprentice benchmark vs r1.1.1 Gemma-4-26B-UD-Q4_K_XL passed (GATE: PASS, All-5-Cat +10.9%, Op-4-Cat +12.7%): 462.1s vs 588.2s total suite (+27.3%), Reads 3.65s vs 4.60s (+25.9%), Reviews 1.93s vs 2.59s (+33.7%), Drafts 8.56s vs 10.54s (+23.2%), Decode 101.6 vs 68.8 tok/s (+47.7%), 2-slot 3.60x vs 2.77x (+30.0%), 100.0% rubric/VRF/bug recall (0 FP)/first-pass drafts (9/9), 0.0% think leak, 21.75/23.91 GiB B60 VRAM.
- **Guardrail:** For Qwen4-35B-A3B-UD-IQ4_XS on single Intel Arc Pro B60 (llama-server b13146, 65K ctx, 2 slots, Tier L), lock flags to -b 4096 -ub 1024 -ctk f16 -ctv f16 -ot per_layer_token_embd.weight=CPU --spec-type draft-mtp --spec-draft-n-max 3 --kv-unified --flash-attn on --jinja (default threads, no --cache-ram). Never use q8_0 KV on B60 Qwen4 (halves 18K prefill 975->515 tok/s for only 0.73 GiB saved), avoid -ub 2048 (+1.04 GiB VRAM, <1 GiB free), and keep MTP at n=3 (n=4 degrades 2-slot decode 29.4->19.8 tok/s).

### `LL-HOST-006` [ACTIVE] [TRADE-OFF] — Tier-L Default Single-GPU Arc Pro B60 (llama-qwen4-apprentice.service) vs. On-Demand Dual-GPU (llama-qwen4-dualgpu.service) (`2026-12-13`)
- **Scope:** `host:llama_server`
- **Symptom / Trap:** Choosing daily default local LLM service on dual-GPU workstation (Arc Pro B60 24 GiB + RX 9070 XT 16 GiB).
- **Root Cause:** Direct Core-5 (68ba4c3) H2H overlay proved 100% accuracy/VRF/0-FP parity and identical common 4-stage cloud quota savings (-88.1% wire, -50% turns) across both setups. Single-GPU B60 (65K ctx, 2 slots, 475.64s 26v, 115.94s Tier-L 10g) stays enabled as daily default to keep the RX 9070 XT free; Dual-GPU (262K ctx, 3 slots, 382.44s 26v [-19.6%], 76.24s Tier-L 10g [-34.2%], +45.2% pp, +149.5% B60 VRAM free, unlocks 1-turn sync tasks=[3]) stays static/on-demand for heavy dev/benchmark sessions.
- **Guardrail:** Keep llama-qwen4-apprentice.service enabled as boot default and llama-qwen4-dualgpu.service static (manual on-demand flip only). Never embed workstation service names or local dual-GPU prompts inside public Apprentice or Homunculus release packages; isolate machine-local prompts to ~/.gemini/config/.

### `LL-HOST-007` [ACTIVE] [WIN] — Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S Single-B60 Optimization, 2-Slot MTP=2 Tuning & Dual-GPU Cutover (131K f16, 441.55s N=3, -38% Pi) (`2026-12-14`)
- **Scope:** `host:llama_server`
- **Symptom / Trap:** Unsloth UD-IQ4_XS capped single Intel Arc Pro B60 at 65K ctx (1.95 GiB free; 131K tripped <1 GiB 0-GPU guard), Swift IQ3_XXS (3.25 bpw) had ~50% L5 draft pass rate, 3 slots regressed single-B60 ISO04 to 0.86x, and Pi defaulted to 65K.
- **Root Cause:** Exhaustive 15-config runtime sweep + 5-model cross-cut + N=3 hardening proved GSQ-RCO IQ3_S (3.50 bpw, -21% Code KLD vs IQ3_XXS) + Swift RL hits the single-B60 Pareto optimum: --parallel 2 eliminates 3-slot MoE expert-read amplification (+30% agg decode), --spec-draft-n-max 2 raises MTP acceptance 45%->58% (+32% 2-slot decode 60.6->80.0 tok/s, tg1s 66.6->71.0), and b13171 offers zero gain over b13146 (q8_0 KV still -42% pp on Qwen4 head_dim=256). Single-B60 Official N=3 sealed 26v PASSED in 441.55s (+12.3% All-5-Cat, +14.5% Op-4-Cat vs r1.1.1, Reads -34.2% vs UD-IQ4_XS, 100% rubric/VRF/recall, 0 FP, 0% think leak), Tier-L 10g passed 30/30 (98.55s/116.66s cold, 76.43s warm), and untruncated Pi high-thinking cut wall-clock -38.0% (172.0s vs 277.5s) and tokens -34.8%; single-B60 f16 ceilings verified to 163K/2s (ub=1024, 2.44G free) and 196K/2s (ub=512, 2.61G free). Full Dual-GPU overlay on Swift IQ3_S (262K/3s f16, mtp=2) set new all-time records: N=3 26v PASS 367.40s (+20.4% All-5-Cat/+18.6% Op-4-Cat vs r1.1.1, -16.8% vs Single-B60, -3.9% vs UD-IQ4_XS Dual-GPU 382.44s; cal 1,777.8 pp / 107.78 tg), Tier-L 10g 20/20 (91.48s cold, 67.42s warm vs 76.24s historical), and dualgpu-max (384K/1s) held 71.2 tok/s decode + 100% needle recall at 131K tokens (512K f16 ceiling booted at 0.58G B60 / 1.95G 9070XT free).
- **Guardrail:** Pin Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S (15.47 GiB Shard 1 + 20.27 GiB Q8_0 engram Shard 2) as daily single-B60 default (llama-qwen4-apprentice.service: b13146, 131K ctx, --parallel 2, f16 KV, --spec-draft-n-max 2, -ub 1024; 20.09/23.91 GiB, 3.82 GiB free) and Pi default (~/.pi/agent/settings.json + models.json). Keep --parallel 2 on single B60 (3 slots drops parallel decode -30%), keep Q8_0 engram (never swap IQ4_NL), never use q8_0 KV on Vulkan Qwen4 even on b13171 (DKQ=256 cuts pp -42%), and retain dual-GPU profiles static/on-demand on Swift IQ3_S (262K/3s = 7.14G B60 + 4.12G 9070XT free; 384K/1s = 4.07G B60 + 3.77G 9070XT free).
