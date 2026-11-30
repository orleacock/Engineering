---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
project_type: "software"
status: "active"
local_path: "../../Alchemical3D/Apprentice"
repo_head_sha: "5dbdb61a71e1"
tree_hash: "9c638604c5d0"
checkpoint_head_sha: "5dbdb61a71e1"
checkpoint_tree_hash: "9c638604c5d0"
checkpoint_worktree: "clean"
task_umbrella: "../../Tasks/Alchemical-3D_Tasks.md"
last_synced: "2026-11-29"
checkpoint_lessons_digest: "96445f2121add210"
---

# Apprentice — Project Hub Dossier

> **Entity & Compartment Boundary**: `entity: Alchemical-3D` | `compartment: public` | `project_type: software`
> **Containment Rule**: Do not read, link, or borrow parameters from projects belonging to any entity other than `Alchemical-3D`.

---

## 1. Companion Notes & Project Navigation

| Artifact Role | File Link | Purpose |
| :--- | :--- | :--- |
| **Project Hub (`AUTO-TREE`)** | [`Apprentice.md`](Apprentice.md) | Canonical architecture overview, `SESSION-HANDOFF` kickstart state, `AUTO-TREE`, and Quarantine Zone. |
| **Software Telemetry (`_Software.md`)** | [`Apprentice_Software.md`](Apprentice_Software.md) | Verified runtime entrypoints, CLI flag contracts, schemas, and test receipts. |
| **Lessons Learned & ADRs** | [`Apprentice_Lessons_Learned.md`](Apprentice_Lessons_Learned.md) | Root-cause post-mortems (`Symptom -> Root Cause -> Permanent Guardrail`). |
| **Procedural Playbooks (`PB-xx`)** | [`Apprentice_Playbooks.md`](Apprentice_Playbooks.md) | Portable multi-step engineering workflows (`Trigger -> Ordered Procedure -> Verification Gate`). |
| **Cold-Start Handoff & Bench Guide** | [`Apprentice_H5_Slim_Cold_Start_Handoff_Package.md`](Apprentice_H5_Slim_Cold_Start_Handoff_Package.md) | Self-contained workstation rebuild handoff: `H5-Slim` archaeology, verbatim `6`-stage hunks, `RT-01`–`RT-22` assertions, `6`-tier benchmark/soak construct guide & kickoff prompt. |
| **Unverified Quarantine Folder** | [`Quarantine/Quarantine_README.md`](Quarantine/Quarantine_README.md) | Holding zone for unverified notes/vendor quotes (`[QUARANTINED — DO NOT CITE AS FACT]`). |
| **Active Task Umbrella** | [`Alchemical-3D_Tasks.md`](../../Tasks/Alchemical-3D_Tasks.md) | Single-writer task tracker for `Alchemical-3D` (do not duplicate `- [ ]` checkboxes here). |

---

## 2. Executive Architecture & Locked Specifications

- **Core Objective**: Portable, pure Python `3.10+` stdlib local LLM sidecar plugin (`v5.0.0` `H5-Slim`, Wave `3B` active on `main @ 8566fb3`) prioritizing `1. Reduce Quota Usage -> 2. Provide Accuracy Support -> 3. Help Models With Simple Tasks -> 4. Operate in Parallel (Agile-Sprint Architecture)` under `Accuracy & Truth > Simplicity = Portability > Efficiency > Speed` (`README.md#L5-L30`, `ARCHITECTURE.md#L5`).
- **Primary Repository Path**: `../../Alchemical3D/Apprentice`
- **Verified Key Parameters**:
  - **Mode 2 Dual-Axis Session Lifecycle (`plugin/rules/AGENTS.md`, `apprentice/hook.py`, `apprentice/sprint.py`)**: `0-GPU` deterministic tools (`extract`, `outline`, `sieve`, `slice`, CPU `review`, `tests`, `validators`, `mode="auto"` 0-GPU routing) stay **ON from Turn 1 for all models** (`0` probes). Local GPU defaults to **`auto`** (`APPRENTICE_GPU_GATE=auto|ask|off`; invalid non-empty fails closed to `ask`): **ON Turn 1** for Mid-Deep hosts (`Neon`, `Carbon`, `Argon`, `Opus`, `Fable`), with automated Turn-1 (`_host_gate.json`) and mid-session `0-GPU` cut-off on Light/Fast/Orchestrator hosts (`Hydrogen`, `Haiku`, `Sonnet`, `Flash`, `Mini`, `Orchestrator`) unless `user_confirmed=True`; auto-resumes on swap back to Mid-Deep unless explicitly paused via `action="0gpu"` (`action="off"` stops hooks/GPU); recency-preserving LRU `session_ids` prevents alphabetical session eviction and fires per-session `[APPRENTICE GPU REBIND]` under `ask`.
  - **4 Orthogonal MCP Tools & Wave `3B` Surface (`apprentice/capabilities.py`, `apprentice/mcp_stdio.py`)**: `apprentice_read`, `apprentice_draft`, `apprentice_review`, and `apprentice_runtime` (`4` tools, `24 / 26` schema parameters), with Wave `4` (`read.map`, `draft.large`, `deep`) sealed fail-closed (`status="wave_disabled"`, `0` probes) and deterministic rollback via `APPRENTICE_WAVE_OVERRIDE=0|1|2|3A`.
  - **Self-Calibrating Loopback Backends & Tiers (`apprentice/backends.py`, `apprentice/tiers/*`)**: Auto-discovers **LM Studio** (`127.0.0.1:1234`), **Ollama** (`:11434`), **llama.cpp** (`:8080`), or `APPRENTICE_API_URL`, scaling dynamically across **0-GPU**, **Tier S** (`1` slot; `tier_s.py` `46 L` frozen at Wave-2 limits until dedicated Tier-S sprint), **Tier M** (`2` slots, `100%` VRAM), **Tier L** (`3` slots, Wave-4 `deep=True`), and `degraded_offload` fail-closed CPU fallback.
  - **Daily Default Tier-M Model (`2026-11-29`, 24 GiB Intel Arc Pro B60 Vulkan)**: `unsloth/gemma-4-26B-A4B-it-UD-Q4_K_XL-GGUF` (`gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf`, text-only without `mmproj`, LM Studio key `gemma-4-26b-a4b-it-ud@q4_k_xl`, preset `Gemma4-26B-UD-Q4_K_XL-B60-Apprentice-Default`, `17.01 GB` / `15.84 GiB` weights) at `49,152` ctx, `2` parallel slots, `--gpu max`, `--device Vulkan1`, Flash Attention `on`, **`f16` K/V cache** (`15.68 GiB` B60 Vulkan budget / `5.78 GiB` free), `enableThinking: false` (`628.01 s` graduated `H5-Slim` `@ 8566fb3` sealed 26-vector suite: `+0.8%` ops composite vs `9d9b1e7` `637.12 s`, `3.04x` mean 2-slot speedup, `100.0%` `9/9` 1st-pass drafts, `100.0%` review bug recall / clean specificity, `98.0%` read recall / `96.8%` VRF, `0` truncations; `9d9b1e7` baseline: `91.5%` Golden Ops Index, `+18.4%` vs B60 `Qwen3.6`, `+15.1%` vs B60 `IQ4_NL`, `2.81x` 2-slot). **16 GiB RX 9070 XT Fallback**: `unsloth/gemma-4-26B-A4B-it-GGUF` (`gemma-4-26B-A4B-it-UD-IQ3_S.gguf`, `11.29 GB` / `10.51 GiB` weights, preset `Gemma4-26B-UD-IQ3_S-Apprentice-Default`, `f16` K/V cache `12.93 GiB` fresh / `13.22–13.67 GiB` warm on `15.92 GiB` VRAM, beating `q8_0` KV by `+14.6–19.7%` at `33K–47K` ctx on RDNA4 `gfx1201`; `q8_0` KV `12.35 GiB` remains tight-VRAM fallback).
  - **Deterministic Grounding, Safety & Structural Ceilings (`apprentice/safety.py`, `apprentice/grounding.py`, `tests/test_wave0_capabilities_and_locks.py`)**: Pure-Python `<1 ms` line-anchor/quote verifier, `ast.parse` + allowlisted env-scrubbed smoke validation, `ZERO_ADHOC_CAD_PARSING`, loopback-only HTTP opener (`ProxyHandler({})` + `_NoRedirectHandler`), user-owned `~/.config/apprentice/validators.json`, **`plugin/rules/AGENTS.md <= 800 B`** (`780 B`), **`plugin/skills/apprentice/SKILL.md <= 2,300 B`** (`2,262 B`, Wave `3B` cap; `3,500 B` Waves `2–4` ceiling), recursive prod LOC **`10,616 / 11,000 L`** soft tripwire (`384 L` headroom), uniform `MIN_READ_FLOOR_BYTES = 4096`.
  - **Immutable Baseline Benchmark Suite (`benchmarks/`)**: `benchmarks/benchmark_suite.py` + `benchmarks/compare_runs.py` + frozen `benchmarks/fixtures/` are SHA-256 locked by `benchmarks/BASELINE_SEAL.json` (`verify-seal` runs before every benchmark). **MUST NOT be edited without express user instructions for special circumstances.** Separate from `tests/` (`189/189` fast offline unit/security/rollback tests).

---

## 3. Session Handoff & Multi-Session Kickstart (`SESSION-HANDOFF`)

> **Turn-1 Cold-Resume Rule**: When resuming `Apprentice` after a break, verify `Checkpoint Provenance` against the live repository (`sync_memory.py --memory-root <memory_root> --project Apprentice --kickstart`), surface the **Where We Stopped** summary and **Next Session Kickstart & Discussion Points** to the user, and confirm alignment before mutating files. Overwrite this block in place at session wrap-up (`--save-handoff`; supports detailed `500–800+ word` stopping context and `Project State Ledger` snapshots without growing the file over time).

<!-- SESSION-HANDOFF:START -->
- **Last Session Timestamp**: `2026-11-29`
- **Checkpoint Provenance**: `HEAD SHA: 5dbdb61a71e1` | `Tree Hash: 9c638604c5d0` | `Worktree: clean` | `Last Verification: 5dbdb61 | SBX-20261129_182813-bd8ab7e1 PASS (3/3 controls, 4/4 +faults, 0 host mutations) | 189/189 unittest OK | live B60 GPU Second-Eyes SPR-697cce10 18.45s +52.4K tok 100% VRF | AGENTS 780/800B | SKILL 2262/2300B | prod_loc 10616/11000L | BASELINE SEAL OK | BOUNDARY_CLEAN | install.sh OK`
- **Where We Stopped (Verified State & Context)**:
  Shipped Option A Mode-2 auto GPU gate + 4 root fixes at 5dbdb61 (recency LRU session_ids, default gpu_gate=auto with Turn-1 _host_gate.json Light/Fast cutoff & Mid-Deep auto-resume, repeated per-session ask rebind, AGENTS.md 780B GPU AUTO) and synced live Antigravity plugin via install.sh
- **Active Project State Ledger & Blockers**: None
- **Next Session Kickstart & Discussion Points**:
  1. Verify automatic Turn-1 B60 GPU engagement on next fresh Mid-Deep session (0 ask-first) and monitor daily Wave 3B telemetry; begin Tier S sprint or Wave 4 Tier L when prioritized
- **Open Discussion / Alignment Questions**: Cleared 0.0s GPU root cause permanently across sprint.py, hook.py, AGENTS.md, SKILL.md, and live Antigravity plugin install
<!-- SESSION-HANDOFF:END -->

---

## 4. Repository File Tree (`AUTO-TREE`)

<!-- AUTO-TREE:START -->
```text
Repository: Apprentice | HEAD SHA: 5dbdb61a71e1 | Tree Hash: 9c638604c5d0
  apprentice/
  apprentice/tiers/
  apprentice/tiers/__init__.py
  apprentice/tiers/base.py
  apprentice/tiers/tier_0gpu.py
  apprentice/tiers/tier_l.py
  apprentice/tiers/tier_m.py
  apprentice/tiers/tier_s.py
  apprentice/__init__.py
  apprentice/__main__.py
  apprentice/backends.py
  apprentice/capabilities.py
  apprentice/core.py
  apprentice/draft_engine.py
  apprentice/extractors.py
  apprentice/grounding.py
  apprentice/hook.py
  apprentice/mcp_stdio.py
  apprentice/planner.py
  apprentice/read_pipeline.py
  apprentice/review_critic.py
  apprentice/safety.py
  apprentice/sprint.py
  apprentice/validators.py
  benchmarks/
  benchmarks/fixtures/
  benchmarks/fixtures/code/
  benchmarks/fixtures/code/backends.py
  benchmarks/fixtures/code/capabilities.py
  benchmarks/fixtures/code/grounding.py
  benchmarks/fixtures/code/hook.py
  benchmarks/fixtures/code/review_critic.py
  benchmarks/fixtures/code/safety.py
  benchmarks/fixtures/docs/
  benchmarks/fixtures/docs/assembly_guide.md
  benchmarks/fixtures/docs/hardware_bom.md
  benchmarks/fixtures/docs/print_settings.md
  benchmarks/results/
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart1_speed_wallclock_reasoning.png
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/comparison_summary.json
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/metrics_ledger.txt
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart1_speed_wallclock_reasoning.png
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/comparison_summary.json
  benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/metrics_ledger.txt
  benchmarks/results/compare_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/
  benchmarks/results/compare_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/comparison_summary.json
  benchmarks/results/compare_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/metrics_ledger.txt
  benchmarks/results/compare_exp_f16_kv_49k_gap1_rebalanced_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/
  benchmarks/results/compare_exp_f16_kv_49k_gap1_rebalanced_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/comparison_summary.json
  benchmarks/results/compare_exp_f16_kv_49k_gap1_rebalanced_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/metrics_ledger.txt
  benchmarks/results/compare_post_d2d_rootfixes_gemma4_ud_iq3_s_vs_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s/
  benchmarks/results/compare_post_d2d_rootfixes_gemma4_ud_iq3_s_vs_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s/comparison_summary.json
  benchmarks/results/compare_post_d2d_rootfixes_gemma4_ud_iq3_s_vs_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s/metrics_ledger.txt
  benchmarks/results/h2h_452a086_run2_vs_run1/
  benchmarks/results/h2h_452a086_run2_vs_run1/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_452a086_run2_vs_run1/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_452a086_run2_vs_run1/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_452a086_run2_vs_run1/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_452a086_run2_vs_run1/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_452a086_run2_vs_run1/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_452a086_run2_vs_run1/comparison_summary.json
  benchmarks/results/h2h_452a086_run2_vs_run1/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/comparison_summary.json
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/comparison_summary.json
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/comparison_summary.json
  benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/comparison_summary.json
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/comparison_summary.json
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/comparison_summary.json
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/comparison_summary.json
  benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/comparison_summary.json
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/comparison_summary.json
  benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/chart2_efficiency_accuracy_comparison.svg
  ... (truncated at 160 entries)
```
<!-- AUTO-TREE:END -->

---

## 5. Quarantine Zone (Unverified Notes, Scratch Specs & Open `[TBD]`s)

> [!WARNING]
> **`[QUARANTINED — DO NOT CITE AS FACT]`**: Everything inside this section (and inside [`Quarantine/`](Quarantine/Quarantine_README.md)) is explicitly unverified holding data. Downstream documentation, BOMs, calculations, and `verify_claims.py` must **never** treat items in this section as verified ground truth until they are empirically verified and moved to Section 2 or the Domain Telemetry notes.

<!-- QUARANTINE-ZONE:START -->
- `None` *(All `v5.0.0` + `H5-Slim` specifications verified at `8566fb3`; place unverified notes here or in [`Quarantine/`](Quarantine/Quarantine_README.md) prior to verification.)*
<!-- QUARANTINE-ZONE:END -->
