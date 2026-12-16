---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
project_type: "software"
status: "r1.2.0 modular overhaul + P1/P5 root fixes verified on main (Wave 4 Tier L, 488/488 tests)"
local_path: "/home/orin/Projects/Alchemical3D/Apprentice"
repo_head_sha: "43280bb48621"
tree_hash: "b2cec322fd74"
checkpoint_head_sha: "18ff541a1e39"
checkpoint_tree_hash: "3ab2687b930f"
checkpoint_worktree: "clean"
task_umbrella: "../../Tasks/Alchemical-3D_Tasks.md"
last_synced: "2026-12-16"
checkpoint_lessons_digest: "501a1c8a6e1b261d"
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

- **Core Objective**: Portable, pure Python `3.10+` stdlib local LLM sidecar plugin (`r1.2.0` modular overhaul + P1/P5 root fixes on `main @ 43280bb`, Wave `4` active) prioritizing `1. Reduce Quota Usage -> 2. Provide Accuracy Support -> 3. Help Models With Simple Tasks -> 4. Operate in Parallel (Agile-Sprint Architecture)` under `Accuracy & Truth > Simplicity = Portability > Efficiency > Speed` (`README.md`, `ARCHITECTURE.md`, `CHANGELOG.md`).
- **Primary Repository Path**: `../../Alchemical3D/Apprentice`
- **Verified Key Parameters**:
  - **Mode 2 Dual-Axis Session Lifecycle (`plugin/rules/AGENTS.md`, `apprentice/hook.py`, `apprentice/hook_fastpath.py`, `apprentice/sprint.py`)**: `0-GPU` deterministic tools (`extract`, `outline`, `sieve`, `slice`, dir/glob `C08a` reads, `PostToolUse` `C02` auto-sieve, CPU `review`, `tests`, `validators`, `mode="auto"` 0-GPU routing) stay **ON from Turn 1 for all models** (`0` probes). Local GPU defaults to **`auto`** (`APPRENTICE_GPU_GATE=auto|ask|off`; invalid non-empty fails closed to `ask`): **ON Turn 1** for Mid-Deep hosts (`Neon`, `Carbon`, `Argon`, `Opus`, `Fable`), with automated Turn-1 (`_host_gate.json`) and mid-session `0-GPU` cut-off on Light/Fast/Orchestrator hosts (`Hydrogen`, `Haiku`, `Sonnet`, `Flash`, `Mini`, `Orchestrator`) unless `user_confirmed=True`.
  - **4 Orthogonal MCP Tools & Wave `4` Surface (`apprentice/capabilities.py`, `apprentice/mcp_stdio.py`, `apprentice/review_compound.py`)**: `apprentice_read`, `apprentice_draft`, `apprentice_review` (including compound `gpu+tests+validators` `C05`), and `apprentice_runtime` (`4` tools, `26` schema parameters), with Wave `4` Tier `L` (`deep=True, async_job=True`, `draft.large` `<= 130 L`, `tasks=[<= max_slots]`) live and deterministic rollback via `APPRENTICE_WAVE_OVERRIDE=0|1|2|3A|3B`.
  - **Self-Calibrating Loopback Backends & Tiers (`apprentice/backends.py`, `apprentice/backend_probes.py`, `apprentice/tiers/*`)**: Auto-discovers **llama.cpp** (`127.0.0.1:8080`, default headless backbone), **LM Studio** (`:1234`), **Ollama** (`:11434`), or `APPRENTICE_API_URL`, scaling dynamically across **0-GPU**, **Tier S** (`1` slot), **Tier M** (`2` slots), **Tier L** (`2–3` slots, Wave-4 `deep=True`), and `degraded_offload` fail-closed CPU fallback.
  - **Active Workstation Default Tier-L Model (`2026-12-13`, `LL-HOST-006` / `LL-HOST-007`)**: `swift-qwen4-35b-a3b-gsq-rco-iq3-s` on single-GPU 24 GiB Intel Arc Pro B60 (`llama-qwen4-apprentice.service`, `131,072` ctx, `2` slots, `full_vram`, `pp ~ 1,182.6 tok/s`, `tg ~ 79.78 tok/s`); optional on-demand Dual-GPU 3-slot (`llama-qwen4-dualgpu.service`) stays static. *(Historical `v5.0.0`/`r1.0.x` Tier-M daily defaults — `gemma-4-26B-A4B-it-UD-Q4_K_XL` on B60 / `UD-IQ3_S` on RX 9070 XT — retained in `Apprentice_Software.md` for longitudinal comparison.)*
  - **Deterministic Grounding, Safety & Structural Ceilings (`apprentice/safety.py`, `apprentice/_text_safety.py`, `apprentice/grounding.py`, `apprentice/mcp_stdio.py`)**: Pure-Python `<1 ms` line-anchor/quote verifier, `<= 8,800 B` slim wire-envelope cap (`C04`), centralized secret/PEM/ANSI/BiDi redaction (`_text_safety.py`, `BL-01..06`), fail-closed `validators.json` (`C07`), loopback-only HTTP opener (`ProxyHandler({})` + `_NoRedirectHandler`), **`plugin/rules/AGENTS.md <= 800 B`** (`772 B`), **`plugin/skills/apprentice/SKILL.md <= 2,300 B`** (`2,298 B`), `57` prod modules (`21,250` LOC), and uniform `MIN_READ_FLOOR_BYTES = 4096`.
  - **Immutable Baseline Benchmark Suite (`benchmarks/`)**: `benchmarks/benchmark_suite.py` + `benchmarks/compare_runs.py` + frozen `benchmarks/fixtures/` are SHA-256 locked by `benchmarks/BASELINE_SEAL.json` (`801fc4fc...`; `verify-seal` runs before every benchmark). **MUST NOT be edited without express user instructions for special circumstances.** Separate from `tests/` (`488/488` fast offline unit/security/rollback tests across `59` test files).

---

## 3. Session Handoff & Multi-Session Kickstart (`SESSION-HANDOFF`)

> **Turn-1 Cold-Resume Rule**: When resuming `Apprentice` after a break, verify `Checkpoint Provenance` against the live repository (`sync_memory.py --memory-root <memory_root> --project Apprentice --kickstart`), surface the **Where We Stopped** summary and **Next Session Kickstart & Discussion Points** to the user, and confirm alignment before mutating files. Overwrite this block in place at session wrap-up (`--save-handoff`; supports detailed `500–800+ word` stopping context and `Project State Ledger` snapshots without growing the file over time).

<!-- SESSION-HANDOFF:START -->
- **Updated:** `2026-12-16`
- **HEAD SHA:** `43280bb48621`
- **Summary:** Completed all 10 deep rework validation phases plus root-cause fixes for `S1_slim` facade re-export grounding (`5935669`), dynamic synthetic-secret fixture guidance (`1e92f12`), P5 unprobed Linux DRM sandbox guard, and P1 Pass-2 behavioral smoke self-heal (`43280bb`). Pushed `Apprentice @ 43280bb` to `origin/main` and synced the local Antigravity plugin (`in_sync: true`, `bundle_digest: 9d6d564f0362`). Verified `488/488` offline tests PASS on host (`46.44` s) & inside `bwrap` RO-root CoW (`SBX-20261216_083148-1ae5fed0`), `26`-vector B60 & Dual-GPU `3`-slot `regression_gate=PASS`, Test 8 live cloud E2E `-44.5%` billed `WTok5x` (`-50.8%` Neon), Test 10 `31`-min clean-room endurance soak (`100.0%` VRF across `235` samples), `20/20` live-B60 Repeat-RCA (`SIB1` `12/12`, forced blind heals `4/4` genuine @ `9.66` s avg), `[BASELINE SEAL OK]`, `check_metrics_drift.py` PASS (`20` files), `boundary_staged` `0` findings, and `portability` `0/447` violations.
- **Next Steps:**
- Clean up local merged branch `refactor/apprentice-cleanup` (keeping `pre-cleanup-0dd03ac`), close/archive remaining informational `P2–P4` observations & workstation housekeeping, and execute `PB-03` release tag/package cut on explicit approval.
<!-- SESSION-HANDOFF:END -->

---

## 4. Repository File Tree (`AUTO-TREE`)

<!-- AUTO-TREE:START -->
```text
Repository: Apprentice | HEAD SHA: 43280bb48621 | Tree Hash: b2cec322fd74
  .gitattributes
  .github/
  .github/workflows/
  .github/workflows/publish-pypi.yml
  .gitignore
  APPRENTICE_GPU_OPTIMIZATION_GUIDE.md
  APPRENTICE_START_HERE.md
  APPRENTICE_UPDATE.md
  ARCHITECTURE.md
  CHANGELOG.md
  LICENSE
  MANIFEST.in
  README.md
  TIER_CAPABILITY_MATRIX.md
  apprentice/
  apprentice/__init__.py
  apprentice/__main__.py
  apprentice/_fs_io.py
  apprentice/_hook_io.py
  apprentice/_hook_state.py
  apprentice/_hook_transcript.py
  apprentice/_log_sieve.py
  apprentice/_proc_utils.py
  apprentice/_profile_schema.py
  apprentice/_review_focus.py
  apprentice/_session_store.py
  apprentice/_syntax_patterns.py
  apprentice/_telemetry_core.py
  apprentice/_text_safety.py
  apprentice/_wave.py
  apprentice/backend_probes.py
  apprentice/backends.py
  apprentice/capabilities.py
  apprentice/chunking.py
  apprentice/cli_batch.py
  apprentice/cli_digest.py
  apprentice/cli_headless.py
  apprentice/contracts.py
  apprentice/core.py
  apprentice/diff_triage.py
  apprentice/dir_extractors.py
  apprentice/draft_engine.py
  apprentice/draft_validation.py
  apprentice/extractors.py
  apprentice/git_diff.py
  apprentice/glob_expand.py
  apprentice/gpu_probe.py
  apprentice/grounding.py
  apprentice/hook.py
  apprentice/hook_cache.py
  apprentice/hook_fastpath.py
  apprentice/lifecycle.py
  apprentice/mcp_schemas.py
  apprentice/mcp_stdio.py
  apprentice/planner.py
  apprentice/post_tool_sieve.py
  apprentice/read_cache.py
  apprentice/read_pipeline.py
  apprentice/review_compound.py
  apprentice/review_critic.py
  apprentice/review_engine.py
  apprentice/runtime_engine.py
  apprentice/safety.py
  apprentice/sprint.py
  apprentice/tiers/
  apprentice/tiers/__init__.py
  apprentice/tiers/base.py
  apprentice/tiers/tier_0gpu.py
  apprentice/tiers/tier_l.py
  apprentice/tiers/tier_m.py
  apprentice/tiers/tier_s.py
  apprentice/validators.py
  apprentice/wire_budget.py
  benchmarks/
  benchmarks/BASELINE_SEAL.json
  benchmarks/PUBLISHED_METRICS.json
  benchmarks/README.md
  benchmarks/_tier_bench_common.py
  benchmarks/benchmark_suite.py
  benchmarks/compare_runs.py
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
  benchmarks/results/.gitkeep
  benchmarks/results/20261125_220231_gemma-4-26b-a4b-it-ud_IQ3_S_7654370.json
  benchmarks/results/20261130_190058_gemma-4-26b-a4b-it-ud_q4_k_xl_Q4_K_XL_aa3dcac.json
  benchmarks/results/20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd.json
  benchmarks/results/arc_b60_vulkan_f16_kv_49k_gemma4_ud_iq4_nl.json
  benchmarks/results/arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl.json
  benchmarks/results/arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl.json
  benchmarks/results/arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl.json
  benchmarks/results/arc_b60_vulkan_f16_kv_49k_qwen3_6_35b_a3b_q4_k_m.json
  benchmarks/results/arc_b60_vulkan_f16_kv_49k_qwen3_coder_30b_a3b_ud_q4_k_xl.json
  benchmarks/results/compare_20261130_190058_gemma-4-26b-a4b-it-ud_q4_k_xl_Q4_K_XL_aa3dcac_vs_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl/
  benchmarks/results/compare_20261130_190058_gemma-4-26b-a4b-it-ud_q4_k_xl_Q4_K_XL_aa3dcac_vs_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl/comparison_summary.json
  benchmarks/results/compare_20261130_190058_gemma-4-26b-a4b-it-ud_q4_k_xl_Q4_K_XL_aa3dcac_vs_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl/metrics_ledger.txt
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/chart1_speed_wallclock_reasoning.png
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/comparison_summary.json
  benchmarks/results/compare_20261204_022216_gemma-4-26b-a4b-it-ud_UD-Q4_K_XL_8042bdd_vs_previous/metrics_ledger.txt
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
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/chart1_speed_wallclock_reasoning.png
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/comparison_summary.json
  benchmarks/results/compare_rework_1e92f12_dualgpu_vs_overlay_dualgpu/metrics_ledger.txt
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/chart1_speed_wallclock_reasoning.png
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/comparison_summary.json
  benchmarks/results/compare_rework_23f4f56_vs_day1_9d9b1e7_b60_gemma4/metrics_ledger.txt
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/chart1_speed_wallclock_reasoning.png
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/comparison_summary.json
  benchmarks/results/compare_rework_23f4f56_vs_pre_overhaul_48dd875_b60_swift/metrics_ledger.txt
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/chart1_speed_wallclock_reasoning.png
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/comparison_summary.json
  benchmarks/results/compare_rework_23f4f56_vs_r111_8f9c563_b60_gemma4/metrics_ledger.txt
  benchmarks/results/compare_wave1_vs_h5_slim/
  benchmarks/results/compare_wave1_vs_h5_slim/comparison_summary.json
  benchmarks/results/compare_wave1_vs_h5_slim/metrics_ledger.txt
  benchmarks/results/compare_wave1_vs_latest/
  benchmarks/results/compare_wave1_vs_latest/comparison_summary.json
  benchmarks/results/compare_wave1_vs_latest/metrics_ledger.txt
  benchmarks/results/compare_wave1_vs_previous/
  benchmarks/results/compare_wave1_vs_previous/comparison_summary.json
  benchmarks/results/compare_wave1_vs_previous/metrics_ledger.txt
  benchmarks/results/compare_wave1_vs_win_remediation/
  benchmarks/results/compare_wave1_vs_win_remediation/comparison_summary.json
  benchmarks/results/compare_wave1_vs_win_remediation/metrics_ledger.txt
  benchmarks/results/compare_wave2_vs_h5_slim/
  benchmarks/results/compare_wave2_vs_h5_slim/comparison_summary.json
  benchmarks/results/compare_wave2_vs_h5_slim/metrics_ledger.txt
  benchmarks/results/compare_wave2_vs_latest/
  benchmarks/results/compare_wave2_vs_latest/comparison_summary.json
  benchmarks/results/compare_wave2_vs_latest/metrics_ledger.txt
  benchmarks/results/compare_wave2_vs_wave1/
  benchmarks/results/compare_wave2_vs_wave1/comparison_summary.json
  benchmarks/results/compare_wave2_vs_wave1/metrics_ledger.txt
  benchmarks/results/compare_wave2_vs_win_remediation/
  benchmarks/results/compare_wave2_vs_win_remediation/comparison_summary.json
  benchmarks/results/compare_wave2_vs_win_remediation/metrics_ledger.txt
  benchmarks/results/compare_win_remediation_26v_vs_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl/
  benchmarks/results/compare_win_remediation_26v_vs_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl/comparison_summary.json
  benchmarks/results/compare_win_remediation_26v_vs_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl/metrics_ledger.txt
  benchmarks/results/compare_win_remediation_26v_vs_latest/
  benchmarks/results/compare_win_remediation_26v_vs_latest/chart1_speed_wallclock_reasoning.png
  benchmarks/results/compare_win_remediation_26v_vs_latest/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/compare_win_remediation_26v_vs_latest/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/compare_win_remediation_26v_vs_latest/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/compare_win_remediation_26v_vs_latest/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/compare_win_remediation_26v_vs_latest/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/compare_win_remediation_26v_vs_latest/comparison_summary.json
  benchmarks/results/compare_win_remediation_26v_vs_latest/metrics_ledger.txt
  benchmarks/results/exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_gap1_critic_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_gap1_rebalanced_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_rootfixes_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_rootfixes_run2_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_waves_abc_gemma4_ud_iq3_s.json
  benchmarks/results/golden_v5_wave3b_gemma4_ud_iq3_s.json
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
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/comparison_summary.json
  benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/metrics_ledger.txt
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/comparison_summary.json
  benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/metrics_ledger.txt
  benchmarks/results/h2h_f16_vs_q8_0_49k/
  ... (truncated)
```
<!-- AUTO-TREE:END -->

---

## 5. Quarantine Zone (Unverified Notes, Scratch Specs & Open `[TBD]`s)

> [!WARNING]
> **`[QUARANTINED — DO NOT CITE AS FACT]`**: Everything inside this section (and inside [`Quarantine/`](Quarantine/Quarantine_README.md)) is explicitly unverified holding data. Downstream documentation, BOMs, calculations, and `verify_claims.py` must **never** treat items in this section as verified ground truth until they are empirically verified and moved to Section 2 or the Domain Telemetry notes.

<!-- QUARANTINE-ZONE:START -->
- `None` *(All `v5.0.0` + `H5-Slim` specifications verified at `8566fb3`; place unverified notes here or in [`Quarantine/`](Quarantine/Quarantine_README.md) prior to verification.)*
<!-- QUARANTINE-ZONE:END -->
