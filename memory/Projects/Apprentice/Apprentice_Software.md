---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
telemetry_domain: "software"
local_path: "../../Alchemical3D/Apprentice"
inventory_sha256: "b5b56aca5c09"
last_synced: "2026-11-29"
---

# Apprentice — Software, CLI & Schema Telemetry (`_Software.md`)

> **Authoritative Software Truth Ledger (`sync_software_telemetry`)**: Populated via `sync_memory.py --sync-software --project Apprentice`. Used by `verify_claims.py` as primary software/CLI/schema ground truth for `Apprentice` (`entity: Alchemical-3D`).

---

## 1. Runtime Entrypoints & Module Inventory

<!-- AUTO-SOFTWARE-MODULES:START -->
| Script / Module Path | Language / Runtime | CLI Flags / Public Symbols | Line Count | SHA-256 Prefix |
| :--- | :--- | :--- | :--- | :--- |
| `install.ps1` | `PowerShell` | Executable Script / Source | `70` | `66aaaf28dd` |
| `install.sh` | `POSIX Bash` | Executable Script / Source | `97` | `70a513646f` |
| `apprentice/__init__.py` | `Python 3.10+` | Module | `6` | `d0341bbe74` |
| `apprentice/__main__.py` | `Python 3.10+` | Flags: `--session-id`, `--confirm`, `--api-url`, `action`, `--profile`, `--task`, `--mode`, `--file`, `--repo`, `--include-git-diff`, `--deep`, `--target-file`, `--prompt`, `--context-file`, `--staging-dir`, `--smoke-cmd`, `--no-git-diff`, `--focus` — Symbols: `build_parser()` (`#L15-L74`), `main()` (`#L101-L157`) | `161` | `889c49c008` |
| `apprentice/backends.py` | `Python 3.10+` | Symbols: `ModelProfile()` (`#L71-L107`), `evaluate_vram_regime()` (`#L110-L120`), `get_effective_slots()` (`#L138-L142`), `tier_effective_slots()` (`#L145-L147`), `resolve_cache_dir()` (`#L150-L157`) | `1040` | `47ad51efb1` |
| `apprentice/capabilities.py` | `Python 3.10+` | Symbols: `normalize_wave()` (`#L60-L62`), `wave_rank()` (`#L65-L66`), `get_active_wave()` (`#L69-L72`), `build_arch_c_system()` (`#L75-L77`), `build_review_1file_system()` (`#L80-L82`), `build_draft_system()` (`#L85-L87`), `build_tier_routing_hint()` (`#L333-L342`), `build_inline_contract()` (`#L345-L409`) | `409` | `901bbb8b17` |
| `apprentice/core.py` | `Python 3.10+` | Symbols: `clear_read_cache()` (`#L47-L49`), `run_read()` (`#L956-L1035`), `run_draft()` (`#L1038-L1090`), `run_review()` (`#L1249-L1446`), `run_runtime()` (`#L1449-L1561`) | `1561` | `4d67f30863` |
| `apprentice/draft_engine.py` | `Python 3.10+` | Symbols: `validate_draft_inputs()` (`#L129-L163`), `prepare_draft_request()` (`#L166-L204`), `execute_bounded_draft()` (`#L207-L368`) | `368` | `6e4548046e` |
| `apprentice/extractors.py` | `Python 3.10+` | Symbols: `build_code_outline()` (`#L234-L302`), `scan_markers()` (`#L305-L331`), `extract_from_file()` (`#L699-L729`), `sieve_log_text()` (`#L732-L805`), `slice_files()` (`#L808-L854`) | `854` | `91efe52c0f` |
| `apprentice/grounding.py` | `Python 3.10+` | Symbols: `redact_secrets()` (`#L43-L47`), `sanitize_untrusted_label()` (`#L50-L57`), `parse_structured_response()` (`#L97-L131`), `verify_grounded_items()` (`#L241-L358`), `merge_verified_spans()` (`#L376-L421`), `audit_task_term_recall()` (`#L574-L665`), `build_verbatim_hunks()` (`#L681-L908`), `extract_fenced_code()` (`#L911-L922`), `validate_staged_file()` (`#L1040-L1092`), `run_deterministic_review_checks()` (`#L1095-L1146`), `slim_wire_dict()` (`#L1183-L1341`), `compute_quota_metrics()` (`#L1344-L1353`) | `1353` | `0b8ecfee42` |
| `apprentice/hook.py` | `Python 3.10+` | Symbols: `classify_host_model()` (`#L51-L66`), `scan_transcript_delta()` (`#L213-L302`), `evaluate_hook_event()` (`#L392-L578`), `run_hook_cli()` (`#L581-L589`) | `589` | `e4ce9925fc` |
| `apprentice/mcp_stdio.py` | `Python 3.10+` | Symbols: `get_tool_definitions()` (`#L32-L34`), `dispatch_tool_call()` (`#L48-L124`), `handle_jsonrpc_message()` (`#L127-L154`), `serve_stdio()` (`#L166-L205`) | `205` | `02fc1ca617` |
| `apprentice/planner.py` | `Python 3.10+` | Symbols: `ContextChunk()` (`#L39-L46`), `ExecutionPlan()` (`#L50-L62`), `estimate_tokens()` (`#L65-L70`), `compute_context_budgets()` (`#L73-L78`), `compute_effective_chunk_cap()` (`#L81-L106`), `build_execution_plan()` (`#L638-L769`) | `769` | `e4a2dbb584` |
| `apprentice/read_pipeline.py` | `Python 3.10+` | Symbols: `build_bounded_outline_anchors()` (`#L407-L442`) | `442` | `d23ab90bdd` |
| `apprentice/review_critic.py` | `Python 3.10+` | Symbols: `check_tier_diff_ceiling()` (`#L48-L51`), `build_review_1file_schema()` (`#L54-L57`), `filter_hunk_proximity()` (`#L60-L100`), `build_verbatim_diff_blocks()` (`#L210-L273`), `run_gpu_1file_critic()` (`#L276-L409`), `run_gpu_multifile_critic()` (`#L412-L542`) | `542` | `c8958f42b6` |
| `apprentice/safety.py` | `Python 3.10+` | Symbols: `strip_dot_slash()` (`#L60-L65`), `SafetyFirewallError()` (`#L68-L69`), `validate_loopback_url()` (`#L72-L85`), `is_path_within()` (`#L88-L94`), `safe_cwd()` (`#L97-L102`), `inspect_path_security()` (`#L154-L188`), `resolve_context_items()` (`#L243-L309`), `resolve_user_validators_path()` (`#L328-L333`), `resolve_staging_dir()` (`#L418-L468`) | `502` | `9a5f33b47b` |
| `apprentice/sprint.py` | `Python 3.10+` | Symbols: `SprintJob()` (`#L16-L27`), `is_pid_alive()` (`#L38-L64`), `read_live_active_jobs()` (`#L67-L104`), `SprintManager()` (`#L107-L487`), `get_sprint_manager()` (`#L493-L494`), `resolve_gpu_gate()` (`#L514-L519`) | `774` | `bac91732d3` |
| `apprentice/validators.py` | `Python 3.10+` | Symbols: `classify_path_diff_skip()` (`#L47-L56`), `classify_diff_risk()` (`#L59-L104`), `triage_diff_manifest()` (`#L107-L131`), `run_builtin_cpu_checks()` (`#L134-L196`), `compact_cpu_checks_diff()` (`#L199-L207`), `run_test_distiller()` (`#L278-L291`), `list_registered_validators()` (`#L294-L298`), `run_user_validators()` (`#L323-L361`) | `361` | `f779febbac` |
| `apprentice/tiers/__init__.py` | `Python 3.10+` | Symbols: `normalize_tier()` (`#L27-L29`), `get_tier_strategy()` (`#L32-L34`), `get_tier_profile()` (`#L37-L39`) | `47` | `2e3f5e02ac` |
| `apprentice/tiers/base.py` | `Python 3.10+` | Symbols: `TierProfileSpec()` (`#L9-L38`), `BaseTierStrategy()` (`#L91-L206`) | `206` | `b25b5be2fd` |
| `apprentice/tiers/tier_0gpu.py` | `Python 3.10+` | Symbols: `Tier0GpuStrategy()` (`#L7-L27`) | `30` | `13cb7c2a9d` |
| `apprentice/tiers/tier_l.py` | `Python 3.10+` | Symbols: `TierLStrategy()` (`#L7-L63`) | `66` | `2e740090ce` |
| `apprentice/tiers/tier_m.py` | `Python 3.10+` | Symbols: `TierMStrategy()` (`#L7-L63`) | `66` | `6fdad2627b` |
| `apprentice/tiers/tier_s.py` | `Python 3.10+` | Symbols: `TierSStrategy()` (`#L7-L43`) | `46` | `c112741d22` |
| `benchmarks/benchmark_suite.py` | `Python 3.10+` | Flags: `--out`, `--expect-model`, `--tier`, `--min-slots`, `--trials`, `--baseline`, `--no-compare`, `--charts`, `--chart-dir`, `--fail-on-regression`, `--no-update-latest`, `--skip-seal`, `candidate`, `baseline`, `--out-dir`, `--cand-label`, `--base-label`, `--i-have-express-user-approval`, `--reason` — Symbols: `compute_manifest()` (`#L77-L86`), `manifest_digest()` (`#L89-L91`), `verify_seal()` (`#L94-L123`), `write_seal()` (`#L126-L139`), `BenchmarkSpy()` (`#L145-L246`), `main()` (`#L1574-L1645`) | `1649` | `f36a4ce7f1` |
| `benchmarks/compare_runs.py` | `Python 3.10+` | Flags: `--candidate`, `--baseline`, `--out-dir`, `--charts`, `--cand-label`, `--base-label`, `--fail-on-regression` — Symbols: `esc()` (`#L63-L64`), `calc_rel()` (`#L67-L86`), `fmt_pct()` (`#L89-L95`), `geomean()` (`#L98-L102`), `collect_total_calls_and_truncs()` (`#L187-L259`), `render_chart1()` (`#L820-L994`), `render_chart2()` (`#L997-L1154`), `render_chart3()` (`#L1157-L1314`), `main()` (`#L1413-L1437`) | `1441` | `b7ca2c81b5` |
| `benchmarks/fixtures/code/backends.py` | `Python 3.10+` | Symbols: `ModelProfile()` (`#L70-L106`), `evaluate_vram_regime()` (`#L109-L119`), `get_effective_slots()` (`#L137-L141`), `resolve_cache_dir()` (`#L144-L151`), `atomic_write_json()` (`#L169-L185`) | `997` | `daa57bad76` |
| `benchmarks/fixtures/code/capabilities.py` | `Python 3.10+` | Symbols: `normalize_wave()` (`#L69-L71`), `wave_rank()` (`#L74-L75`), `get_active_wave()` (`#L78-L81`), `build_arch_c_system()` (`#L84-L86`), `build_review_1file_system()` (`#L89-L91`), `build_draft_system()` (`#L94-L96`), `build_tier_routing_hint()` (`#L347-L356`), `build_inline_contract()` (`#L359-L408`) | `408` | `ab5e3ba1da` |
| `benchmarks/fixtures/code/grounding.py` | `Python 3.10+` | Symbols: `redact_secrets()` (`#L50-L54`), `sanitize_untrusted_label()` (`#L57-L64`), `parse_structured_response()` (`#L104-L138`), `verify_grounded_items()` (`#L230-L347`), `merge_verified_spans()` (`#L365-L410`), `audit_task_term_recall()` (`#L526-L612`), `build_verbatim_hunks()` (`#L628-L844`), `extract_fenced_code()` (`#L847-L858`), `validate_staged_file()` (`#L976-L1028`), `run_deterministic_review_checks()` (`#L1031-L1082`), `slim_wire_dict()` (`#L1100-L1250`) | `1250` | `91fec09d68` |
| `benchmarks/fixtures/code/hook.py` | `Python 3.10+` | Symbols: `classify_host_model()` (`#L50-L65`), `scan_transcript_delta()` (`#L208-L295`), `evaluate_hook_event()` (`#L360-L490`), `run_hook_cli()` (`#L493-L501`) | `501` | `c0408ece08` |
| `benchmarks/fixtures/code/review_critic.py` | `Python 3.10+` | Symbols: `check_tier_diff_ceiling()` (`#L50-L53`), `build_review_1file_schema()` (`#L56-L59`), `filter_hunk_proximity()` (`#L62-L94`), `build_verbatim_diff_blocks()` (`#L207-L270`), `run_gpu_1file_critic()` (`#L273-L400`), `run_gpu_multifile_critic()` (`#L403-L512`) | `512` | `5e334f83ee` |
| `benchmarks/fixtures/code/safety.py` | `Python 3.10+` | Symbols: `strip_dot_slash()` (`#L60-L65`), `SafetyFirewallError()` (`#L68-L69`), `validate_loopback_url()` (`#L72-L85`), `is_path_within()` (`#L88-L94`), `safe_cwd()` (`#L97-L102`), `inspect_path_security()` (`#L154-L188`), `resolve_context_items()` (`#L229-L279`), `resolve_user_validators_path()` (`#L298-L303`), `resolve_staging_dir()` (`#L388-L438`) | `472` | `c839abbeee` |
| `tests/test_backends_and_planner.py` | `Python 3.10+` | Symbols: `TestBackendsAndPlanner()` (`#L129-L1132`) | `1136` | `5c8a8bf410` |
| `tests/test_grounding.py` | `Python 3.10+` | Symbols: `TestGroundingAndOracles()` (`#L16-L353`) | `357` | `cddff7088d` |
| `tests/test_mcp_and_hook.py` | `Python 3.10+` | Symbols: `TestMcpAndHook()` (`#L32-L873`) | `877` | `d6a7fd4c1a` |
| `tests/test_safety.py` | `Python 3.10+` | Symbols: `TestSafetyFirewalls()` (`#L20-L328`) | `332` | `a94279ac3a` |
| `tests/test_sprint_and_core.py` | `Python 3.10+` | Symbols: `TestSprintAndCore()` (`#L36-L327`) | `331` | `b8de5abea2` |
| `tests/test_tier_strategies.py` | `Python 3.10+` | Symbols: `TestTierStrategies()` (`#L30-L175`) | `179` | `398af99d3b` |
| `tests/test_wave0_capabilities_and_locks.py` | `Python 3.10+` | Symbols: `TestWave0CapabilitiesAndLocks()` (`#L22-L227`) | `231` | `f69b27919a` |
| `tests/test_wave0_extractors.py` | `Python 3.10+` | Symbols: `TestWave0Extractors()` (`#L21-L288`) | `292` | `e3067d1628` |
| `tests/test_wave0_validators.py` | `Python 3.10+` | Symbols: `TestWave0Validators()` (`#L21-L208`) | `212` | `76594aa18e` |
| `tests/test_wave1_brick1a_planner.py` | `Python 3.10+` | Symbols: `TestWave1Brick1APlanner()` (`#L32-L350`) | `354` | `90ce8e2405` |
| `tests/test_wave1_brick1b_grounding.py` | `Python 3.10+` | Symbols: `TestWave1Brick1BGrounding()` (`#L18-L427`) | `431` | `b0f4ed0bb3` |
| `tests/test_wave1_brick1c_read.py` | `Python 3.10+` | Symbols: `TestWave1Brick1CRead()` (`#L34-L406`) | `410` | `56a21e7581` |
| `tests/test_wave1_brick1d_surface_and_locks.py` | `Python 3.10+` | Symbols: `TestWave1Brick1DSurfaceAndLocks()` (`#L34-L333`) | `337` | `66970f23d5` |
| `tests/test_wave2_brick2a_async.py` | `Python 3.10+` | Symbols: `TestWave2Brick2AAsync()` (`#L37-L309`) | `313` | `541390333b` |
| `tests/test_wave2_brick2b_lifecycle.py` | `Python 3.10+` | Symbols: `TestWave2Brick2BLifecycle()` (`#L33-L255`) | `259` | `a637b3f93a` |
| `tests/test_wave2_brick2c_review.py` | `Python 3.10+` | Symbols: `TestWave2Brick2CReview()` (`#L45-L294`) | `298` | `214ddf3eb2` |
| `tests/test_wave2_brick2d_surface_and_locks.py` | `Python 3.10+` | Symbols: `TestWave2Brick2DSurfaceAndLocks()` (`#L36-L234`) | `238` | `8aae4075a1` |
| `tests/test_wave2_brick2e_profiles_and_hardening.py` | `Python 3.10+` | Symbols: `TestWave2Brick2EProfilesAndHardening()` (`#L39-L204`) | `208` | `f06e16fb35` |
| `tests/test_wave2_sprint2_hardening.py` | `Python 3.10+` | Symbols: `TestWave2Sprint2Hardening()` (`#L49-L287`) | `291` | `88003f032f` |
| `tests/test_wave2_tier_cutoffs_and_matrix.py` | `Python 3.10+` | Symbols: `TestWave2TierCutoffsAndMatrix()` (`#L39-L382`) | `386` | `7a073160f6` |
| `tests/test_wave3a_tier_m_multislot_and_review.py` | `Python 3.10+` | Symbols: `TestWave3ATierMMultiSlotAndReview()` (`#L52-L2262`) | `2266` | `17bffae8f8` |
| `tests/test_wave3b_bounded_draft.py` | `Python 3.10+` | Symbols: `Wave3BBoundedDraftTests()` (`#L57-L386`) | `390` | `68a3d75ba3` |
<!-- AUTO-SOFTWARE-MODULES:END -->

---

## 2. Configuration Schemas & Data Contracts

<!-- AUTO-SOFTWARE-SCHEMAS:START -->
| Schema / Config File | Format | Top-Level Keys / Contract Version | SHA-256 Prefix |
| :--- | :--- | :--- | :--- |
| `benchmarks/BASELINE_SEAL.json` | `JSON` | `schema_version`, `policy`, `sealed_utc`, `reason`, `manifest_sha256`, `file_count` | `8586d62c3a` |
| `benchmarks/results/20261125_220231_gemma-4-26b-a4b-it-ud_IQ3_S_7654370.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `c177f61b4a` |
| `benchmarks/results/arc_b60_vulkan_f16_kv_49k_gemma4_ud_iq4_nl.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `80e341a032` |
| `benchmarks/results/arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `be6817bc4a` |
| `benchmarks/results/arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `6c30e34f33` |
| `benchmarks/results/arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `7fa86c408e` |
| `benchmarks/results/arc_b60_vulkan_f16_kv_49k_qwen3_6_35b_a3b_q4_k_m.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `23f7b2e1dd` |
| `benchmarks/results/arc_b60_vulkan_f16_kv_49k_qwen3_coder_30b_a3b_ud_q4_k_xl.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `a2be238b1c` |
| `benchmarks/results/exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `f4e35046a6` |
| `benchmarks/results/exp_f16_kv_49k_gap1_critic_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `191a35e11c` |
| `benchmarks/results/exp_f16_kv_49k_gap1_rebalanced_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `043f486ed5` |
| `benchmarks/results/exp_f16_kv_49k_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `7cee5987ff` |
| `benchmarks/results/exp_f16_kv_49k_rootfixes_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `684aef74ba` |
| `benchmarks/results/exp_f16_kv_49k_rootfixes_run2_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `f42d1d9b15` |
| `benchmarks/results/exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `c84d6a951b` |
| `benchmarks/results/exp_f16_kv_49k_waves_abc_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `c06381effc` |
| `benchmarks/results/golden_v5_wave3b_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `c177f61b4a` |
| `benchmarks/results/latest.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `39c68cce76` |
| `benchmarks/results/post_d2d_rootfixes_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `87509ab967` |
| `benchmarks/results/post_d2d_round2_final_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `4a72b67c6a` |
| `benchmarks/results/post_d2d_round2_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `caf7a3cd33` |
| `benchmarks/results/post_diag_p1p2p4_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `98993cbd79` |
| `benchmarks/results/previous.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `f4e35046a6` |
| `benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `9fc3e6f2c6` |
| `benchmarks/results/compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `2619a870fd` |
| `benchmarks/results/compare_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `a46fb6ab6c` |
| `benchmarks/results/compare_exp_f16_kv_49k_gap1_rebalanced_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `79ed563b7a` |
| `benchmarks/results/compare_post_d2d_rootfixes_gemma4_ud_iq3_s_vs_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `f8b15c045a` |
| `benchmarks/results/h2h_452a086_run2_vs_run1/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `c9ae1b1642` |
| `benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `de616696dd` |
| `benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `bf781d16c1` |
| `benchmarks/results/h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `edd1b8c65f` |
| `benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `65cbb6b07d` |
| `benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `cbc88cab7d` |
| `benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `d731150f3d` |
| `benchmarks/results/h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `adf492a3cf` |
| `benchmarks/results/h2h_arc_b60_qwen36_f16_vs_golden_9070xt/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `eebc1a3110` |
| `benchmarks/results/h2h_arc_b60_qwen36_f16_vs_latest_9070xt/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `82b8663fd9` |
| `benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_golden/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `0cdd3dcc55` |
| `benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq3s_latest/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `3c544ae829` |
| `benchmarks/results/h2h_arc_b60_qwen3coder_vs_gemma4_iq4nl_b60/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `25c6d4c50a` |
| `benchmarks/results/h2h_f16_rootfixes_vs_golden_q8_0/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `485c2c2b2a` |
| `benchmarks/results/h2h_f16_vs_q8_0_49k/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `7df1ccc049` |
| `benchmarks/results/h2h_gap1_critic_vs_99f6ab4/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `eda2dcf872` |
| `benchmarks/results/h2h_gap1_critic_vs_golden_q8_0/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `ce11c8c280` |
| `benchmarks/results/h2h_rootfixes_vs_f16_49k/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `864d1669c4` |
| `benchmarks/results/h2h_waves_abc_final_vs_452a086/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `f2c803567f` |
| `benchmarks/results/h2h_waves_abc_final_vs_golden_q8_0/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `dd0d107e6a` |
| `benchmarks/results/h2h_waves_abc_vs_452a086/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `7bf4aab259` |
| `plugin/plugin.json` | `JSON` | `name`, `version`, `author`, `homepage`, `repository` | `3266594bd8` |
<!-- AUTO-SOFTWARE-SCHEMAS:END -->

---

## 3. Deterministic Test & Verification Receipts

<!-- AUTO-SOFTWARE-TESTS:START -->
| Test File | Test Classes | AST test_* Count | SHA-256 Prefix |
| :--- | :--- | :---: | :---: |
| `tests/test_backends_and_planner.py` | `_MockBackendServer`, `TestBackendsAndPlanner` | `21` | `5c8a8bf410` |
| `tests/test_grounding.py` | `TestGroundingAndOracles` | `7` | `cddff7088d` |
| `tests/test_mcp_and_hook.py` | `TestMcpAndHook` | `17` | `d6a7fd4c1a` |
| `tests/test_safety.py` | `TestSafetyFirewalls` | `10` | `a94279ac3a` |
| `tests/test_sprint_and_core.py` | `TestSprintAndCore` | `7` | `b8de5abea2` |
| `tests/test_tier_strategies.py` | `TestTierStrategies` | `7` | `398af99d3b` |
| `tests/test_wave0_capabilities_and_locks.py` | `TestWave0CapabilitiesAndLocks` | `4` | `f69b27919a` |
| `tests/test_wave0_extractors.py` | `TestWave0Extractors` | `7` | `e3067d1628` |
| `tests/test_wave0_validators.py` | `TestWave0Validators` | `4` | `76594aa18e` |
| `tests/test_wave1_brick1a_planner.py` | `TestWave1Brick1APlanner` | `8` | `90ce8e2405` |
| `tests/test_wave1_brick1b_grounding.py` | `TestWave1Brick1BGrounding` | `10` | `b0f4ed0bb3` |
| `tests/test_wave1_brick1c_read.py` | `TestWave1Brick1CRead` | `6` | `56a21e7581` |
| `tests/test_wave1_brick1d_surface_and_locks.py` | `TestWave1Brick1DSurfaceAndLocks` | `5` | `66970f23d5` |
| `tests/test_wave2_brick2a_async.py` | `TestWave2Brick2AAsync` | `5` | `541390333b` |
| `tests/test_wave2_brick2b_lifecycle.py` | `TestWave2Brick2BLifecycle` | `4` | `a637b3f93a` |
| `tests/test_wave2_brick2c_review.py` | `TestWave2Brick2CReview` | `6` | `214ddf3eb2` |
| `tests/test_wave2_brick2d_surface_and_locks.py` | `TestWave2Brick2DSurfaceAndLocks` | `3` | `8aae4075a1` |
| `tests/test_wave2_brick2e_profiles_and_hardening.py` | `TestWave2Brick2EProfilesAndHardening` | `3` | `f06e16fb35` |
| `tests/test_wave2_sprint2_hardening.py` | `TestWave2Sprint2Hardening` | `6` | `88003f032f` |
| `tests/test_wave2_tier_cutoffs_and_matrix.py` | `TestWave2TierCutoffsAndMatrix` | `5` | `7a073160f6` |
| `tests/test_wave3a_tier_m_multislot_and_review.py` | `TestWave3ATierMMultiSlotAndReview` | `29` | `17bffae8f8` |
| `tests/test_wave3b_bounded_draft.py` | `Wave3BBoundedDraftTests` | `8` | `68a3d75ba3` |

**Latest Verified Test Receipt (`2026-11-29`):** 182/182 unittest OK (`17.983 s` @ `8566fb3`, including `36` permanent `H5-Slim` + Arc Pro B60 hardening vectors) | Clean-Room CoW verified across Issues #1–#4 (`BOUNDARY_CLEAN`, `0/265` portability, `BASELINE SEAL OK`) + `33.29`-min live B60 soak (`99.30%` VRF, `+2.92M` net tok, `0` latches/leaks) + prior `v5.0.0` CoW receipt `SBX-20261127_194239-c61dfd69` PASS (`4/4` controls, `24/24` W0-R2, `52/52` `+faults`, `0` host mutations)
<!-- AUTO-SOFTWARE-TESTS:END -->


---

## 4. Verified Runtime Benchmarks & Target GPU VRAM Tiers

- **Target Full-VRAM GPU Tiers (User Specification)**: `8 GB`, `12 GB`, `16 GB`, `24 GB`, `32 GB` VRAM (zero CPU layer offloading as primary deployment center; voluntary partial-CPU MoE offloading supported via self-calibrating EMA).
- **Immutable Baseline Benchmark Suite (`benchmarks/`, `v5.0.0` Wave `3B`, `26` Live Vectors x `N=3` Cold Trials)**:
  - **Active Daily Default (`2026-11-29`, 24 GiB Intel Arc Pro B60 Vulkan) — `gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf` (text-only, `f16` KV)**: `gemma-4-26b-a4b-it-ud@q4_k_xl` (`17.01 GB` / `15.84 GiB` weights, no `mmproj`, preset `Gemma4-26B-UD-Q4_K_XL-B60-Apprentice-Default`, `49,152` ctx, `2` parallel slots, `--gpu max`, `--device Vulkan1`, Flash Attention `on`, **`f16` K/V cache**, `enableThinking: false`, LM Studio Bionic `1.2.3-7` / `llama.cpp-linux-x86_64-vulkan-avx2@2.83.0`): **`15.68 GiB` B60 Vulkan budget (`5.78 GiB` free)**; **graduated `H5-Slim @ 8566fb3`** (`arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl.json`): **`628.01 s`** suite (`+1.5%` faster vs `9d9b1e7`), `pp = 1,284.5 tok/s`, `tg = 56.52 tok/s`, **`+0.8%` (`100.8%` Index) Ops 4-Cat Composite vs `9d9b1e7`**, **`3.04x`** mean 2-slot speedup (`ISO01 2.10x`, `ISO02 7.25x`, `ISO04 1.54x`), **`100.0%` (`9/9`) first-pass drafts**, **`100.0%` review bug recall / clean specificity** (`1,657.3 B` wire), **`98.0%` read recall / `96.8%` VRF**, `0` truncations, `0.0%` reasoning share; **`v5.0.0 @ 9d9b1e7` baseline** (`arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl.json`): **`637.12 s`** suite, `pp = 1,267.2 tok/s`, `tg = 57.31 tok/s`, `98.0%` read recall (`100.0%` conceptual) & `98.0%` VRF (`93.6%` valid-read savings, `1,093.4 B` read wire), `100.0%` review bug recall / clean specificity / VRF (`1,643.1 B` wire), `100.0%` final / `88.9%` first-pass drafts, `2.81x` 2-slot speedup, `0` truncations, `0.0%` reasoning share; H2H Ops 4-Cat Composite **`+18.4%`** vs B60 `Qwen3.6-35B-A3B Q4_K_M`, **`+15.1%`** vs B60 `Gemma 4 26B UD-IQ4_NL`, **`-8.5%`** (`91.5%` Index) vs RX 9070 XT Golden (`7654370`), **`-13.1%`** (`86.9%` Index) vs RX 9070 XT Latest (`e6e81de`).
  - **Arc Pro B60 Vulkan Contenders (`2026-11-29`, `49,152` ctx / `2` slots / `f16` KV / `--device Vulkan1`)**: (1) `qwen3.6-35b-a3b` (`Q4_K_M`, Tier `L`, `18.61 GiB` B60 budget): `645.74 s`, `pp = 1,322.6`, `tg = 67.94`, `99.2%` read recall/VRF, `2.19x` 2-slot, `100.0%` (`44.4%` 1st) drafts, but failed clean-file review specificity (`71.7%`, `4,523.2 B` review wire); (2) `gemma-4-26b-a4b-it@iq4_nl` (+`mmproj`, Tier `M`, `15.22 GiB` B60 budget): `764.19 s`, `pp = 1,354.0`, `tg = 51.37`, `98.0%` recall / `96.8%` VRF, `100.0%` bugs/spec, `100.0%` (`44.4%` 1st) drafts, `2.53x` 2-slot; (3) `qwen3-coder-30b-a3b-instruct` (`UD-Q4_K_XL`, Tier `L`, `18.84 GiB` B60 budget, pure 48-layer GQA on non-FA ANV Vulkan): `984.67 s`, `pp = 1,313.9`, `tg = 69.08`, `93.0%` recall (`83.3%` conceptual) / `97.8%` VRF, `55.6%` draft pass, `1.70x` 2-slot; (4) `inkling-2-mini` (`UD-Q4_K_XL`, looped MoE): DNF (halted at `30 m`; `24.91 tok/s` raw decode breached `DEGRADED_TG_FLOOR = 25.0` and `63–92%` reasoning bleed because `inkling` is absent from `THINKING_HINT_RE`).
  - **16 GiB RX 9070 XT Fallback Default (`2026-11-27`) — `gemma-4-26B-A4B-it-UD-IQ3_S.gguf` (`f16` KV)**: `gemma-4-26b-a4b-it-ud` (`11.29 GB` / `10.51 GiB` weights, `49,152` ctx, `2` parallel slots, `--gpu max`, Flash Attention `on`, **`f16` K/V cache**, `enableThinking: false`): **`12.93 GiB` fresh / `13.22–13.67 GiB` warm** on `15.92 GiB` VRAM (`+591 MiB` vs `q8_0` KV because Gemma 4 26B has `25/30` SWA layers; beats `q8_0` KV by `+5.8%` at `16K`, `+14.6%` at `33K`, `+19.7%` at `47K`, and `+16.0%` on 2-slot concurrent decode on ROCm `gfx1201`). Post-Wave-3B root-fixes 26-vector receipt (`exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json` / verified at `9d9b1e7`): **`362.69 s`** suite, `pp = 2,951 tok/s`, `tg = 84.56 tok/s`, **`100.0%` VRF**, **`100.0%` review bug recall (`0` clean FP)**, **`100.0%` first-pass drafts**, `0` truncations, **`2.76x`** 2-slot speedup, **`+4.4%`** 4-category composite (**`[GATE: PASS]`**). Paired Live Cloud E2E v3 (`mode2_live_e2e_paired_results_v3_polished.json`): **Hydrogen `H1–H4`** `-22.1%` WTok5x (`4/4` PASS, `0` GPU calls; matched `H1–H3` **`-30.6%` WTok5x & `8.9s` faster** than Stock); **Neon `N1–N5`** verified Mode-2 GPU opt-in (`N1 -31.4%`, `N4 -2.7%` w/ `[call:run_gpu_1file_critic]`, `N5` Turn-1 pause -> Turn-2 Tier-M GPU activation).
  - **Immutable `q8_0` Golden Baseline (`2026-11-25`) — `gemma-4-26B-A4B-it-UD-IQ3_S.gguf` (`q8_0` KV fallback)**: `12.35 GiB` used / `3.57 GiB` free, `pp = 3,219.1 tok/s`, `tg = 84.3 tok/s`, `373.66 s` suite, `100.0%` VRF, `96.4%` reads (`91.7%` conceptual), `100.0%` bug recall (`0` FP), `9/9` (`100.0%`) first-pass drafts, `1.93x` 2-slot speedup (`golden_v5_wave3b_gemma4_ud_iq3_s.json`, **`PASS`** `+6.4%` Ops Composite vs `UD-IQ4_NL`, `+154.3%` vs `gpt-oss-20b`). Keep `q8_0` KV as fallback when tight VRAM requires reclaiming `~0.6 GiB`.
  - **Prior 4-Bit Reference (`2026-11-25`) — `gemma-4-26B-A4B-it-UD-IQ4_NL.gguf`** (`13.61 GB`, `49,152` ctx / `2` slots / `q8_0` KV): `14.73 GiB` used / `1.19 GiB` free, `pp = 3,902 tok/s`, `tg = 75.9 tok/s`, `412.0 s` suite, `100.0%` VRF, `100.0%` bug recall (`0` FP), `100.0%` draft pass (`66.7%` first-pass), `0` truncations.
  - **Rejected Harmony Contender (`2026-11-25`) — `gpt-oss-20b` (`MXFP4`, `12.11 GB`)**: `12.56 GiB` used / `3.36 GiB` free, `pp = 5,425 tok/s`, `tg = 120.5 tok/s`, but Harmony forced thinking (`reasoning_off=''`) burned `88.5%` completion tokens on reasoning and caused `35` `length` truncations (`1,018.7 s` suite, `28.4%` bug recall, `30.6%` conceptual recall, `85.0%` VRF, `-41.5%` Operational Composite vs `UD-IQ4_NL`).
