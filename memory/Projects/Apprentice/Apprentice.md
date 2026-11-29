---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
project_type: "software"
status: "active"
local_path: "../../Alchemical3D/Apprentice"
repo_head_sha: "9d9b1e72ab82"
tree_hash: "f6c4b269381c"
checkpoint_head_sha: "9d9b1e72ab82"
checkpoint_tree_hash: "f6c4b269381c"
checkpoint_worktree: "clean"
task_umbrella: "../../Tasks/Alchemical-3D_Tasks.md"
last_synced: "2026-11-29"
checkpoint_lessons_digest: "e8d4187cac5d2a2d"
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

- **Core Objective**: Portable, pure Python `3.10+` stdlib local LLM sidecar plugin (`v5.0.0`, Wave `3B` active on `main @ 9d9b1e7`) prioritizing `1. Reduce Quota Usage -> 2. Provide Accuracy Support -> 3. Help Models With Simple Tasks -> 4. Operate in Parallel (Agile-Sprint Architecture)` under `Accuracy & Truth > Simplicity = Portability > Efficiency > Speed` (`README.md#L5-L30`, `ARCHITECTURE.md#L5`).
- **Primary Repository Path**: `../../Alchemical3D/Apprentice`
- **Verified Key Parameters**:
  - **Mode 2 Dual-Axis Session Lifecycle (`plugin/rules/AGENTS.md`, `apprentice/hook.py`, `apprentice/sprint.py`)**: `0-GPU` deterministic tools (`extract`, `outline`, `sieve`, `slice`, CPU `review`, `tests`, `validators`, `mode="auto"` 0-GPU routing) stay **ON from Turn 1 for all models** (`0` probes). Local GPU starts **OFF** per MCP session (`APPRENTICE_GPU_GATE=ask`, configurable `ask|auto|off`); Mid-Deep hosts (`Neon`, `Carbon`, `Argon`, `Opus`, `Fable`) offer GPU **once** (`apprentice_runtime(action="on")`; `action="0gpu"` pauses GPU only; `action="off"` stops hooks/GPU); mid-session swap to Light/Fast (`Hydrogen`, `Haiku`, `Sonnet`, `Flash`, `Mini`, `Orchestrator`) writes back `gpu_enabled=False` unless `user_confirmed=True`; dead-PID MCP restart emits deduplicated `[APPRENTICE GPU REBIND]`.
  - **4 Orthogonal MCP Tools & Wave `3B` Surface (`apprentice/capabilities.py`, `apprentice/mcp_stdio.py`)**: `apprentice_read`, `apprentice_draft`, `apprentice_review`, and `apprentice_runtime` (`4` tools, `24 / 26` schema parameters), with Wave `4` (`read.map`, `draft.large`, `deep`) sealed fail-closed (`status="wave_disabled"`, `0` probes) and deterministic rollback via `APPRENTICE_WAVE_OVERRIDE=0|1|2|3A`.
  - **Self-Calibrating Loopback Backends & Tiers (`apprentice/backends.py`, `apprentice/tiers/*`)**: Auto-discovers **LM Studio** (`127.0.0.1:1234`), **Ollama** (`:11434`), **llama.cpp** (`:8080`), or `APPRENTICE_API_URL`, scaling dynamically across **0-GPU**, **Tier S** (`1` slot; `tier_s.py` `46 L` frozen at Wave-2 limits until dedicated Tier-S sprint), **Tier M** (`2` slots, `100%` VRAM), **Tier L** (`3` slots, Wave-4 `deep=True`), and `degraded_offload` fail-closed CPU fallback.
  - **Daily Default Tier-M Model (`2026-11-29`, 24 GiB Intel Arc Pro B60 Vulkan)**: `unsloth/gemma-4-26B-A4B-it-UD-Q4_K_XL-GGUF` (`gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf`, text-only without `mmproj`, LM Studio key `gemma-4-26b-a4b-it-ud@q4_k_xl`, preset `Gemma4-26B-UD-Q4_K_XL-B60-Apprentice-Default`, `17.01 GB` / `15.84 GiB` weights) at `49,152` ctx, `2` parallel slots, `--gpu max`, `--device Vulkan1`, Flash Attention `on`, **`f16` K/V cache** (`15.68 GiB` B60 Vulkan budget / `5.78 GiB` free), `enableThinking: false` (`637.12 s` sealed 26-vector suite, `91.5%` Golden Ops Index, `+18.4%` vs B60 `Qwen3.6`, `+15.1%` vs B60 `IQ4_NL`, `100.0%` review bug recall / clean specificity / VRF, `100.0%` final / `88.9%` 1st-pass drafts, `98.0%` read recall & VRF, `2.81x` 2-slot speedup, `0` truncations). **16 GiB RX 9070 XT Fallback**: `unsloth/gemma-4-26B-A4B-it-GGUF` (`gemma-4-26B-A4B-it-UD-IQ3_S.gguf`, `11.29 GB` / `10.51 GiB` weights, preset `Gemma4-26B-UD-IQ3_S-Apprentice-Default`, `f16` K/V cache `12.93 GiB` fresh / `13.22–13.67 GiB` warm on `15.92 GiB` VRAM, beating `q8_0` KV by `+14.6–19.7%` at `33K–47K` ctx on RDNA4 `gfx1201`; `q8_0` KV `12.35 GiB` remains tight-VRAM fallback).
  - **Deterministic Grounding, Safety & Structural Ceilings (`apprentice/safety.py`, `apprentice/grounding.py`, `tests/test_wave0_capabilities_and_locks.py`)**: Pure-Python `<1 ms` line-anchor/quote verifier, `ast.parse` + allowlisted env-scrubbed smoke validation, `ZERO_ADHOC_CAD_PARSING`, loopback-only HTTP opener (`ProxyHandler({})` + `_NoRedirectHandler`), user-owned `~/.config/apprentice/validators.json`, **`plugin/rules/AGENTS.md <= 800 B`** (`789 B`), **`plugin/skills/apprentice/SKILL.md <= 2,300 B`** (`2,296 B`, Wave `3B` cap; `3,500 B` Waves `2–4` ceiling), recursive prod LOC **`10,344 / 10,500 L`** soft tripwire (`156 L` headroom), uniform `MIN_READ_FLOOR_BYTES = 4096`.
  - **Immutable Baseline Benchmark Suite (`benchmarks/`)**: `benchmarks/benchmark_suite.py` + `benchmarks/compare_runs.py` + frozen `benchmarks/fixtures/` are SHA-256 locked by `benchmarks/BASELINE_SEAL.json` (`verify-seal` runs before every benchmark). **MUST NOT be edited without express user instructions for special circumstances.** Separate from `tests/` (`163/163` fast offline unit/security/rollback tests).

---

## 3. Session Handoff & Multi-Session Kickstart (`SESSION-HANDOFF`)

> **Turn-1 Cold-Resume Rule**: When resuming `Apprentice` after a break, verify `Checkpoint Provenance` against the live repository (`sync_memory.py --memory-root <memory_root> --project Apprentice --kickstart`), surface the **Where We Stopped** summary and **Next Session Kickstart & Discussion Points** to the user, and confirm alignment before mutating files. Overwrite this block in place at session wrap-up (`--save-handoff`; supports detailed `500–800+ word` stopping context and `Project State Ledger` snapshots without growing the file over time).

<!-- SESSION-HANDOFF:START -->
- **Last Session Timestamp**: `2026-11-29`
- **Checkpoint Provenance**: `HEAD SHA: 9d9b1e72ab82` | `Tree Hash: f6c4b269381c` | `Worktree: clean` | `Last Verification: B60 Champion arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl.json (637.12s, 91.5% Golden Ops, 100% review/draft, LL-29 synced) | Prior H5-Slim Soak 31.26m + CoW 179/179 PASS (VRF-3afe67e158e1, LL-28 & PB-02)`
- **Where We Stopped (Verified State & Context)**:
  Clean unmodified baseline main @ 9d9b1e7 (v5.0.0, 10,344 L). Workstation rebuild GPU & LM Studio Bionic (1.2.3-7, Vulkan 2.83.0) bring-up on 24 GiB Intel Arc Pro B60 (--device Vulkan1, ReBAR active) complete; sealed 26-vector B60 benchmark matrix finished and daily default updated to text-only gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf (key gemma-4-26b-a4b-it-ud@q4_k_xl, preset Gemma4-26B-UD-Q4_K_XL-B60-Apprentice-Default, 49,152 ctx, 2 slots, f16 KV, enableThinking=false, 637.12s, 91.5% Golden Ops Index, 100% review/draft, 88.9% 1st-pass, 2.81x 2-slot; UD-IQ3_S kept as 16 GiB RX 9070 XT fallback). Prior H5-Slim endurance soak (31.26m, 19r/482ev/0 anom) + CoW red-team (179/179 PASS, 10,328 L / -16 L) blueprint remains ready in Projects/Apprentice/Apprentice_H5_Slim_Cold_Start_Handoff_Package.md for immediate return to Apprentice development.
- **Active Project State Ledger & Blockers**: None (Apprentice repo 100% clean at 9d9b1e7; B60 champion gemma-4-26b-a4b-it-ud@q4_k_xl live on 127.0.0.1:1234; minor future backlog logged in LL-29: inkling missing from THINKING_HINT_RE in apprentice/backends.py & sealed suite VRAM= reads amdgpu sysfs)
- **Next Session Kickstart & Discussion Points**:
  1. Read Projects/Apprentice/Apprentice_H5_Slim_Cold_Start_Handoff_Package.md and confirm alignment on Six-Stage Atomic Deployment (git tag pre-h5-slim-9d9b1e7, 1 reversible commit per stage)
  2. Review Stage 1 (apprentice/sprint.py) diff alone or Stages 1-3 together before making any live edits
  3. Optional post-H5-Slim backlog: add inkling to THINKING_HINT_RE in apprentice/backends.py
- **Open Discussion / Alignment Questions**: Confirm whether to inspect Stage 1 (sprint.py) alone or Stages 1-3 together first, and whether to include the optional +0 L hook.py#L454/#L548 newly_done[:4] burst guard during Stage 6.
<!-- SESSION-HANDOFF:END -->

---

## 4. Repository File Tree (`AUTO-TREE`)

<!-- AUTO-TREE:START -->
```text
Repository: Apprentice | HEAD SHA: 9d9b1e72ab82 | Tree Hash: f6c4b269381c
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
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/comparison_summary.json
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/comparison_summary.json
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/metrics_ledger.txt
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/chart2_efficiency_accuracy_comparison.svg
  ... (truncated at 160 entries)
```
<!-- AUTO-TREE:END -->

---

## 5. Quarantine Zone (Unverified Notes, Scratch Specs & Open `[TBD]`s)

> [!WARNING]
> **`[QUARANTINED — DO NOT CITE AS FACT]`**: Everything inside this section (and inside [`Quarantine/`](Quarantine/Quarantine_README.md)) is explicitly unverified holding data. Downstream documentation, BOMs, calculations, and `verify_claims.py` must **never** treat items in this section as verified ground truth until they are empirically verified and moved to Section 2 or the Domain Telemetry notes.

<!-- QUARANTINE-ZONE:START -->
- `None` *(All `v5.0.0` specifications verified at `9d9b1e7`; place unverified notes here or in [`Quarantine/`](Quarantine/Quarantine_README.md) prior to verification.)*
<!-- QUARANTINE-ZONE:END -->
