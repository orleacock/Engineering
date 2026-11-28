---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
project_type: "software"
status: "active"
local_path: "../../Alchemical3D/Apprentice"
repo_head_sha: "9d9b1e72ab82"
tree_hash: "97c16c5d137b"
checkpoint_head_sha: "9d9b1e72ab82"
checkpoint_tree_hash: "97c16c5d137b"
checkpoint_worktree: "clean"
task_umbrella: "../../Tasks/Alchemical-3D_Tasks.md"
last_synced: "2026-11-28"
checkpoint_lessons_digest: "fcf4543961292bfd"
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
  - **Daily Default Tier-M Model (`2026-11-27`)**: `unsloth/gemma-4-26B-A4B-it-GGUF` (`gemma-4-26B-A4B-it-UD-IQ3_S.gguf`, LM Studio key `gemma-4-26b-a4b-it-ud`, `11.29 GB` / `10.51 GiB` weights) at `49,152` ctx, `2` parallel slots, `--gpu max`, Flash Attention `on`, **`f16` K/V cache** (`12.93 GiB` fresh / `13.22–13.67 GiB` warm on `15.92 GiB` VRAM; beats `q8_0` KV by `+14.6–19.7%` at `33K–47K` ctx on RDNA4 `gfx1201` because Gemma 4 26B has `25/30` SWA layers so `f16` costs only `+591 MiB`; `q8_0` KV `12.35 GiB` remains the fallback when tight VRAM requires `~0.6 GiB` headroom), `enableThinking: false`.
  - **Deterministic Grounding, Safety & Structural Ceilings (`apprentice/safety.py`, `apprentice/grounding.py`, `tests/test_wave0_capabilities_and_locks.py`)**: Pure-Python `<1 ms` line-anchor/quote verifier, `ast.parse` + allowlisted env-scrubbed smoke validation, `ZERO_ADHOC_CAD_PARSING`, loopback-only HTTP opener (`ProxyHandler({})` + `_NoRedirectHandler`), user-owned `~/.config/apprentice/validators.json`, **`plugin/rules/AGENTS.md <= 800 B`** (`789 B`), **`plugin/skills/apprentice/SKILL.md <= 2,300 B`** (`2,296 B`, Wave `3B` cap; `3,500 B` Waves `2–4` ceiling), recursive prod LOC **`10,344 / 10,500 L`** soft tripwire (`156 L` headroom), uniform `MIN_READ_FLOOR_BYTES = 4096`.
  - **Immutable Baseline Benchmark Suite (`benchmarks/`)**: `benchmarks/benchmark_suite.py` + `benchmarks/compare_runs.py` + frozen `benchmarks/fixtures/` are SHA-256 locked by `benchmarks/BASELINE_SEAL.json` (`verify-seal` runs before every benchmark). **MUST NOT be edited without express user instructions for special circumstances.** Separate from `tests/` (`163/163` fast offline unit/security/rollback tests).

---

## 3. Session Handoff & Multi-Session Kickstart (`SESSION-HANDOFF`)

> **Turn-1 Cold-Resume Rule**: When resuming `Apprentice` after a break, verify `Checkpoint Provenance` against the live repository (`sync_memory.py --memory-root <memory_root> --project Apprentice --kickstart`), surface the **Where We Stopped** summary and **Next Session Kickstart & Discussion Points** to the user, and confirm alignment before mutating files. Overwrite this block in place at session wrap-up (`--save-handoff`; supports detailed `500–800+ word` stopping context and `Project State Ledger` snapshots without growing the file over time).

<!-- SESSION-HANDOFF:START -->
- **Last Session Timestamp**: `2026-11-28`
- **Checkpoint Provenance**: `HEAD SHA: 9d9b1e72ab82` | `Tree Hash: 97c16c5d137b` | `Worktree: clean` | `Last Verification: H5-Slim Clean-Room Soak 31.26m (0 anom, 19/19 PR recall) | CoW Hardened 179/179 PASS (163 unit + 16 RT-01..RT-22, 10,328 L / -16 L) | VRF-3afe67e158e1 | LL-28 & PB-02 synced`
- **Where We Stopped (Verified State & Context)**:
  Workstation rebuild pause on unmodified clean baseline main @ 9d9b1e7 (v5.0.0, 10,344 L). Completed full Async Scheduler & GPU Utilization forensics, container-vs-live /compact amnesia RCA, 8-architecture simplistic-vs-detailed overlay, live RX 9070 XT 3-arm hardware A/B proving unthrottled 2-slot H5-Slim (63.84s) beats ColdCap (88.18s) & WarmLRU (90.03s), unmasked 31.26-minute clean-room live GPU endurance soak (19 rounds, 482 events, 57.2% GPU share, 98.58% grounding, +5.29M net tok, 0 anomalies, flat 1071.1 MB RSS, 0 slot leaks), and post-soak under-layer red-teaming (RT-19..RT-22) verified at 179/179 PASS in CoW (10,328 L, -16 L net negative, contract 1,152 B <= 1,180 B). Full self-contained cold-start blueprint + verbatim 6-stage hunks + RT-01..RT-22 assertions + 6-tier benchmark/soak construct guide + workstation restore kit persisted in Projects/Apprentice/Apprentice_H5_Slim_Cold_Start_Handoff_Package.md.
- **Active Project State Ledger & Blockers**: Workstation rebuild in progress (zero code blockers; live Apprentice repo 100% clean at 9d9b1e7; back up Engineering/memory vault, gitignored benchmarks/results/ golden baselines & ~/.config/homunculus/ before wipe)
- **Next Session Kickstart & Discussion Points**:
  1. After workstation rebuild, restore repos, run bash install.sh --client antigravity, verify 9d9b1e7 clean + verify-seal + 163/163 unit tests + LM Studio Tier-M f16 KV (49,152 ctx, 2 slots, enableThinking=false).
  2. Read Projects/Apprentice/Apprentice_H5_Slim_Cold_Start_Handoff_Package.md and confirm alignment on Six-Stage Atomic Deployment (git tag pre-h5-slim-9d9b1e7, 1 reversible commit per stage).
  3. Review Stage 1 (apprentice/sprint.py) diff alone or Stages 1-3 together before making any live edits.
- **Open Discussion / Alignment Questions**: Confirm whether to inspect Stage 1 (sprint.py) alone or Stages 1-3 together first, and whether to include the optional +0 L hook.py#L454/#L548 newly_done[:4] burst guard during Stage 6.
<!-- SESSION-HANDOFF:END -->

---

## 4. Repository File Tree (`AUTO-TREE`)

<!-- AUTO-TREE:START -->
```text
Repository: Apprentice | HEAD SHA: 9d9b1e72ab82 | Tree Hash: 97c16c5d137b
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
  benchmarks/results/h2h_f16_vs_q8_0_49k/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_f16_vs_q8_0_49k/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_f16_vs_q8_0_49k/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_f16_vs_q8_0_49k/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_f16_vs_q8_0_49k/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_f16_vs_q8_0_49k/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_f16_vs_q8_0_49k/comparison_summary.json
  benchmarks/results/h2h_f16_vs_q8_0_49k/metrics_ledger.txt
  benchmarks/results/h2h_gap1_critic_vs_99f6ab4/
  benchmarks/results/h2h_gap1_critic_vs_99f6ab4/comparison_summary.json
  benchmarks/results/h2h_gap1_critic_vs_99f6ab4/metrics_ledger.txt
  benchmarks/results/h2h_gap1_critic_vs_golden_q8_0/
  benchmarks/results/h2h_gap1_critic_vs_golden_q8_0/comparison_summary.json
  benchmarks/results/h2h_gap1_critic_vs_golden_q8_0/metrics_ledger.txt
  benchmarks/results/h2h_rootfixes_vs_f16_49k/
  benchmarks/results/h2h_rootfixes_vs_f16_49k/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_rootfixes_vs_f16_49k/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_rootfixes_vs_f16_49k/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_rootfixes_vs_f16_49k/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_rootfixes_vs_f16_49k/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_rootfixes_vs_f16_49k/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_rootfixes_vs_f16_49k/comparison_summary.json
  benchmarks/results/h2h_rootfixes_vs_f16_49k/metrics_ledger.txt
  benchmarks/results/h2h_waves_abc_final_vs_452a086/
  benchmarks/results/h2h_waves_abc_final_vs_452a086/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_waves_abc_final_vs_452a086/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_waves_abc_final_vs_452a086/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_waves_abc_final_vs_452a086/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_waves_abc_final_vs_452a086/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_waves_abc_final_vs_452a086/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_waves_abc_final_vs_452a086/comparison_summary.json
  benchmarks/results/h2h_waves_abc_final_vs_452a086/metrics_ledger.txt
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/chart1_speed_wallclock_reasoning.png
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/chart1_speed_wallclock_reasoning.svg
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/chart2_efficiency_accuracy_comparison.png
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/chart2_efficiency_accuracy_comparison.svg
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/chart3_flat_relative_performance_scorecard.png
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/chart3_flat_relative_performance_scorecard.svg
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/comparison_summary.json
  benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/metrics_ledger.txt
  benchmarks/results/h2h_waves_abc_vs_452a086/
  benchmarks/results/h2h_waves_abc_vs_452a086/comparison_summary.json
  benchmarks/results/h2h_waves_abc_vs_452a086/metrics_ledger.txt
  benchmarks/results/20261125_220231_gemma-4-26b-a4b-it-ud_IQ3_S_7654370.json
  benchmarks/results/exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_gap1_critic_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_gap1_rebalanced_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_rootfixes_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_rootfixes_run2_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json
  benchmarks/results/exp_f16_kv_49k_waves_abc_gemma4_ud_iq3_s.json
  benchmarks/results/golden_v5_wave3b_gemma4_ud_iq3_s.json
  benchmarks/results/latest.json
  benchmarks/results/post_d2d_rootfixes_gemma4_ud_iq3_s.json
  benchmarks/results/post_d2d_round2_final_gemma4_ud_iq3_s.json
  benchmarks/results/post_d2d_round2_gemma4_ud_iq3_s.json
  benchmarks/results/post_diag_p1p2p4_gemma4_ud_iq3_s.json
  benchmarks/results/previous.json
  benchmarks/BASELINE_SEAL.json
  benchmarks/benchmark_suite.py
  benchmarks/compare_runs.py
  benchmarks/README.md
  plugin/
  plugin/rules/
  plugin/rules/AGENTS.md
  plugin/skills/
  plugin/skills/apprentice/
  plugin/skills/apprentice/SKILL.md
  plugin/claude_hooks.json.template
  plugin/hooks.json.template
  plugin/mcp_config.json.template
  plugin/plugin.json
  tests/
  tests/test_backends_and_planner.py
  tests/test_grounding.py
  tests/test_mcp_and_hook.py
  tests/test_safety.py
  tests/test_sprint_and_core.py
  tests/test_tier_strategies.py
  tests/test_wave0_capabilities_and_locks.py
  tests/test_wave0_extractors.py
  tests/test_wave0_validators.py
  tests/test_wave1_brick1a_planner.py
  tests/test_wave1_brick1b_grounding.py
  tests/test_wave1_brick1c_read.py
  tests/test_wave1_brick1d_surface_and_locks.py
  tests/test_wave2_brick2a_async.py
  tests/test_wave2_brick2b_lifecycle.py
  tests/test_wave2_brick2c_review.py
  tests/test_wave2_brick2d_surface_and_locks.py
  tests/test_wave2_brick2e_profiles_and_hardening.py
  tests/test_wave2_sprint2_hardening.py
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
