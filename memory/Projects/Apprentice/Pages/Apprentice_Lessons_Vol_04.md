---
project: "Apprentice"
parent_note: "Apprentice_Lessons_Learned"
entity: "Alchemical-3D"
compartment: "public"
note_type: "lessons_learned_page"
volume: 4
last_synced: "2026-12-03"
---
# Apprentice — Lessons Learned — Volume 04

> **Paginated Continuation of [`Apprentice_Lessons_Learned.md`](../Apprentice_Lessons_Learned.md)**: Overflow book page (`<= 22 KB` / `<= 12` entries per page).

---

## 2. Active Lessons Continuation (`TIER0` & `TIER2`)

### `LL-34` [TIER2] [TRADE-OFF] — Post-freeze Tier M drift raised questions about opening draft.bounded, enabling review_error_only... (`2026-11-30`)
- **Scope:** `subsys:tier_s`
- **Decision Context & Options:** Post-freeze Tier M drift raised questions about opening draft.bounded, enabling review_error_only, disabling schema_include_summary, or guarding read_pipeline.py 1ch->2ch for Tier S.
- **Why Chosen Path Won (& Cost Paid):** Live 12K & 16K e4b validation (1-slot, Q4_K_M) after Phase 1 Wave-3B fixes & D-09 cleanup proved 100% 1-file read recall (0/45 truncations), 0/20 (0.0%) clean-file review FPs with 86.7-100% bug recall (b02_math ZeroDivisionError emitted warn on 12K), and <16ms async/busy overlap, while DR01-DR03 draft probe scored 7/9 (77.8%, DR02_cli_selftest 1/3 at 19-30s) and read_pipeline 1ch->2ch had 0/9 Tier M expansions.
- **Transferable Rule & Invalidation Boundary:** Keep draft.bounded in MEDIUM_PLUS_TIERS, keep review_error_only=False and schema_include_summary=True on Tier S, and leave read_pipeline.py 1ch->2ch untouched; default to INACTION unless live 12K+16K e4b data proves failure. (apprentice/tiers/tier_s.py (`SBX-20261130_104803-11dd07bc`)).

### `LL-35` [TIER2] [TRAP] — install.sh ran unconditional find -exec rm -rf on any positional TARGET_DIR and interpolated unquoted... (`2026-11-30`)
- **Symptom / Trap:** install.sh ran unconditional find -exec rm -rf on any positional TARGET_DIR and interpolated unquoted paths into JSON/shell hooks, while install.ps1 wrote UTF-8 BOM JSON and lacked target guards.
- **Root Cause:** In-place inode-preserving sync used blind recursive delete without dangerous-path or ownership-sentinel checks, and separate bash/PS1 templates drifted on quoting and encoding.
- **Verified Resolution & Permanent Guardrail:** Delegate install.sh and install.ps1 to pure-Python scripts/install.py with validate_target_dir() dangerous-path/ownership firewall, BOM-free json.dumps, shlex/Windows path quoting, and manifest-tracked --uninstall; verified by tests/test_installer_safety.py. ([`Apprentice.md`](../Apprentice.md) (`212/212 unittest | 26-vec Tier M PASS (-0.9% 4-cat, 100% VRF/Bugs/Drafts, 3.04x) | BOUNDARY_CLEAN | 0/283 portability | BASELINE SEAL OK`)).

### `LL-36` [TIER2] [TRAP] — Windows git autocrlf=true clones fail BASELINE_SEAL.json verify-seal; nvidia-smi [N/A] aborts all NVIDIA... (`2026-11-30`)
- **Symptom / Trap:** Windows git autocrlf=true clones fail BASELINE_SEAL.json verify-seal; nvidia-smi [N/A] aborts all NVIDIA GPU discovery; multi-NVIDIA rigs miss _detect_hw_fingerprint cache isolation; adding telemetry to backends.py pushes backends.py+safety.py past the 80,000 B sync-tasks test cap.
- **Root Cause:** compute_manifest() hashed raw bytes without .gitattributes; probe_local_gpus() wrapped all nvidia-smi lines in one ValueError handler and _detect_hw_fingerprint() passed include_nvidia=False; backends.py sat within 1 KB of the 80,000 B combined test cap.
- **Verified Resolution & Permanent Guardrail:** Keep .gitattributes LF rules and CRLF-normalized hashing in compute_manifest(); isolate OS GPU probes in apprentice/gpu_probe.py (keeping backends+safety < 80,000 B and LOC <= 11,000); parse nvidia-smi per-line tolerating [N/A]; keep include_nvidia=True in _detect_hw_fingerprint(). (apprentice/gpu_probe.py,apprentice/backends.py,benchmarks/benchmark_suite.py,.gitattributes,tests/test_cross_hardware_portability.py).

### `LL-37` [TIER2] [TRAP] — Cold prefill dropped -35% to -48% under --cache-ram 0; FA=off crept +4.38 GiB VRAM to 23.86/23.91 GiB... (`2026-12-01`)
- **Scope:** `subsys:llama_runtime`
- **Symptom / Trap:** Cold prefill dropped -35% to -48% under --cache-ram 0; FA=off crept +4.38 GiB VRAM to 23.86/23.91 GiB across mixed 2-slot shapes causing 17.4s TTM stalls; q8_0 KV on Vulkan D=512 collapsed prefill 6.1x for 0.59 GiB VRAM.
- **Root Cause:** --cache-ram 0 disables --cache-idle-slots leaving stale KV cells in the unified buffer; FA=off pads heterogeneous Gemma 4 V-cache to 2048 and accumulates multi-shape Vulkan BOs; Vulkan lacks fast KHR_coopmat q8_0 KV kernels for head_dim=512.
- **Verified Resolution & Permanent Guardrail:** Never pass --cache-ram 0 with --kv-unified (use host-RAM-tiered 512/1024/2048/4096 MiB); keep --flash-attn on as multi-slot default and never promote FA=off from single-prompt llama-bench alone; benchmark q8_0 KV against f16 before enabling. Champion: FA=on -b 2048 -ub 1024 --cache-ram 4096 f16/f16 (616.8s [GATE: PASS], 17.76 GiB flat VRAM). (`APPRENTICE_GPU_OPTIMIZATION_GUIDE.md` ([`Apprentice.md`](../Apprentice.md)) (`SBX-20261201_143431-dc34e1e6 | 232/232 PASS | 26-vec 616.8s [GATE: PASS]`)).

### `LL-38` [TIER2] [TRADE-OFF] — 8 GB Tier S 4B models (gemma-4-E4B-it-Q4_K_M) suffered 62.5% read recall, 76.0% VRF, 66.7% bug recall, and... (`2026-12-03`)
- **Scope:** `subsys:tier_s`
- **Decision Context & Options:** 8 GB Tier S 4B models (gemma-4-E4B-it-Q4_K_M) suffered 62.5% read recall, 76.0% VRF, 66.7% bug recall, and prompt-injection bypasses under legacy 6K repack / summary=True / 12K ctx, while 24K-32K ctx diluted 4B recall to 75.0%
- **Why Chosen Path Won (& Cost Paid):** Legacy Tier S caps (repack=6000, max_post_pf_untargeted=1, schema_include_summary=True, review_error_only=False) starved output tokens and handed off 57.4 KB files, whereas 24K-32K context stretched 4B attention past its sweet spot
- **Transferable Rule & Invalidation Boundary:** Keep official Tier S floor at 8 GB (<=6.5 GiB VRAM delta, 16384 ctx, -ub 1024, f16 KV on SWA / q8_0 fallback, 1 slot) with tier_s.py S2 settings (repack=18000 auto-clamped, targeted<=3, untargeted<=2, arch_c_max_out=1536, schema_include_summary=False, review_error_only=True, review_max_out=768) verified via benchmarks/tier_s_benchmark.py (`apprentice/tiers/tier_s.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `benchmarks/tier_s_benchmark.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `benchmarks/tier_m_benchmark.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `APPRENTICE_GPU_OPTIMIZATION_GUIDE.md` ([`Apprentice.md`](../Apprentice.md)) (`257/257 PASS | 12-config Tier S sweep (81.2% read recall, 95.0% VRF, 100% bug/clean/INJ, +3.32-3.37 GiB VRAM) | [BASELINE SEAL OK] | BOUNDARY_CLEAN | 0/297 portability | 0/18 docs`)).
