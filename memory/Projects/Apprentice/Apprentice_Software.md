---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
telemetry_domain: "software"
local_path: "../../Alchemical3D/Apprentice"
inventory_sha256: "aabb3b3b3be4"
last_synced: "2026-12-14"
---

# Apprentice — Software, CLI & Schema Telemetry (`_Software.md`)

> **Authoritative Software Truth Ledger (`sync_software_telemetry`)**: Indexed by `homunculus_memory` FTS5 and verified by `homunculus_verify` as primary software/CLI/schema ground truth for `Apprentice` (`entity: Alchemical-3D`).

---

## 1. Runtime Entrypoints & Module Inventory

<!-- AUTO-SOFTWARE-MODULES:START -->
| Script / Module Path | Language / Runtime | CLI Flags / Public Symbols | Line Count | SHA-256 Prefix |
| :--- | :--- | :--- | :--- | :--- |
| `install.ps1` | `PowerShell` | Executable Script / Source | `61` | `d7a2a3a080` |
| `install.sh` | `POSIX Bash` | Executable Script / Source | `16` | `01a7ad0008` |
| `apprentice/__init__.py` | `Python 3.10+` | Module | `6` | `f216e17006` |
| `apprentice/__main__.py` | `Python 3.10+` | Flags: `--session-id`, `--confirm`, `--api-url`, `action`, `--profile`, `--task`, `--mode`, `--file`, `--repo`, `--include-git-diff`, `--deep`, `--target-file`, `--prompt`, `--context-file`, `--staging-dir`, `--smoke-cmd`, `--no-git-diff`, `--focus` — Symbols: `build_parser()` (`#L15-L74`), `main()` (`#L101-L157`) | `161` | `7157284c28` |
| `apprentice/backend_probes.py` | `Python 3.10+` | Symbols: `sanitize_engine_build()` (`#L11-L13`), `probe_result()` (`#L16-L31`), `probe_openai_compat_endpoint()` (`#L45-L90`), `extract_direct_timings()` (`#L93-L105`), `check_vram_weight_headroom()` (`#L108-L116`), `detect_perf_regression()` (`#L119-L133`) | `133` | `3ba1f7bb09` |
| `apprentice/backends.py` | `Python 3.10+` | Symbols: `ModelProfile()` (`#L67-L105`), `evaluate_vram_regime()` (`#L116-L131`), `get_effective_slots()` (`#L149-L153`), `tier_effective_slots()` (`#L156-L158`), `resolve_cache_dir()` (`#L161-L167`) | `1080` | `0727d38b6a` |
| `apprentice/capabilities.py` | `Python 3.10+` | Symbols: `normalize_wave()` (`#L60-L62`), `wave_rank()` (`#L65-L66`), `get_active_wave()` (`#L69-L72`), `build_arch_c_system()` (`#L75-L77`), `build_review_1file_system()` (`#L80-L82`), `build_draft_system()` (`#L85-L87`), `build_tier_routing_hint()` (`#L333-L342`), `build_inline_contract()` (`#L350-L418`) | `418` | `d2db798bf5` |
| `apprentice/core.py` | `Python 3.10+` | Symbols: `clear_read_cache()` (`#L42-L44`), `run_read()` (`#L1085-L1152`), `run_draft()` (`#L1155-L1204`), `run_review()` (`#L1363-L1560`), `run_runtime()` (`#L1563-L1675`) | `1675` | `1471d4c5eb` |
| `apprentice/draft_engine.py` | `Python 3.10+` | Symbols: `validate_draft_inputs()` (`#L128-L162`), `prepare_draft_request()` (`#L165-L203`), `execute_bounded_draft()` (`#L206-L376`) | `376` | `da288c7227` |
| `apprentice/extractors.py` | `Python 3.10+` | Symbols: `build_code_outline()` (`#L234-L302`), `scan_markers()` (`#L305-L331`), `extract_from_file()` (`#L699-L729`), `sieve_log_text()` (`#L732-L805`), `slice_files()` (`#L808-L854`) | `854` | `19db45f34b` |
| `apprentice/gpu_probe.py` | `Python 3.10+` | Symbols: `make_gpu_entry()` (`#L20-L46`), `query_xe_vram_bytes()` (`#L49-L84`), `find_nvidia_smi()` (`#L87-L97`), `probe_macos_gpus()` (`#L100-L121`), `probe_windows_gpus()` (`#L124-L157`) | `157` | `d1484b43d7` |
| `apprentice/grounding.py` | `Python 3.10+` | Symbols: `redact_secrets()` (`#L44-L48`), `sanitize_untrusted_label()` (`#L51-L58`), `parse_structured_response()` (`#L98-L132`), `verify_grounded_items()` (`#L242-L359`), `merge_verified_spans()` (`#L377-L422`), `audit_task_term_recall()` (`#L575-L666`), `build_verbatim_hunks()` (`#L682-L991`) | `1450` | `d68e52ba7d` |
| `apprentice/hook.py` | `Python 3.10+` | Symbols: `classify_host_model()` (`#L119-L134`), `scan_transcript_delta()` (`#L349-L465`), `evaluate_hook_event()` (`#L610-L843`), `run_hook_cli()` (`#L849-L877`) | `877` | `c33c1679bd` |
| `apprentice/mcp_stdio.py` | `Python 3.10+` | Symbols: `get_tool_definitions()` (`#L32-L34`), `dispatch_tool_call()` (`#L48-L124`), `handle_jsonrpc_message()` (`#L127-L154`), `serve_stdio()` (`#L169-L212`) | `212` | `1c2f663216` |
| `apprentice/planner.py` | `Python 3.10+` | Symbols: `ContextChunk()` (`#L40-L46`), `ExecutionPlan()` (`#L50-L61`), `estimate_tokens()` (`#L64-L69`), `compute_context_budgets()` (`#L72-L77`), `compute_effective_chunk_cap()` (`#L80-L105`), `build_execution_plan()` (`#L599-L726`) | `726` | `8ff2e7cbea` |
| `apprentice/read_pipeline.py` | `Python 3.10+` | Symbols: `build_bounded_outline_anchors()` (`#L407-L442`) | `442` | `6359a8309a` |
| `apprentice/review_critic.py` | `Python 3.10+` | Symbols: `check_tier_diff_ceiling()` (`#L65-L68`), `filter_hunk_proximity()` (`#L71-L111`), `build_verbatim_diff_blocks()` (`#L216-L279`), `run_gpu_1file_critic()` (`#L282-L416`), `run_gpu_multifile_critic()` (`#L419-L550`) | `550` | `114ea1e1f1` |
| `apprentice/safety.py` | `Python 3.10+` | Symbols: `strip_dot_slash()` (`#L51-L56`), `SafetyFirewallError()` (`#L59-L60`), `validate_loopback_url()` (`#L63-L76`), `is_path_within()` (`#L79-L85`), `safe_cwd()` (`#L88-L93`), `inspect_path_security()` (`#L145-L179`), `resolve_context_items()` (`#L234-L300`), `resolve_user_validators_path()` (`#L319-L324`), `resolve_cache_base()` (`#L409-L412`), `resolve_staging_dir()` (`#L424-L468`) | `502` | `c8f0c97fbc` |
| `apprentice/sprint.py` | `Python 3.10+` | Symbols: `SprintJob()` (`#L16-L27`), `is_pid_alive()` (`#L34-L60`), `read_live_active_jobs()` (`#L63-L98`), `SprintManager()` (`#L101-L450`), `get_sprint_manager()` (`#L456-L457`), `resolve_gpu_gate()` (`#L482-L489`) | `777` | `630f26027a` |
| `apprentice/validators.py` | `Python 3.10+` | Symbols: `count_diff_lines()` (`#L52-L56`), `classify_path_diff_skip()` (`#L59-L68`), `classify_diff_risk()` (`#L71-L116`), `triage_diff_manifest()` (`#L119-L143`), `run_builtin_cpu_checks()` (`#L146-L210`), `compact_cpu_checks_diff()` (`#L213-L221`), `run_test_distiller()` (`#L323-L336`), `list_registered_validators()` (`#L339-L343`), `run_user_validators()` (`#L368-L406`) | `406` | `ac19b7348f` |
| `apprentice/tiers/__init__.py` | `Python 3.10+` | Symbols: `normalize_tier()` (`#L25-L27`), `get_tier_strategy()` (`#L30-L32`), `get_tier_profile()` (`#L35-L37`) | `45` | `e78748a298` |
| `apprentice/tiers/base.py` | `Python 3.10+` | Symbols: `TierProfileSpec()` (`#L9-L35`), `BaseTierStrategy()` (`#L85-L181`), `MultiSlotTierStrategy()` (`#L184-L234`) | `234` | `e0287390ff` |
| `apprentice/tiers/tier_0gpu.py` | `Python 3.10+` | Symbols: `Tier0GpuStrategy()` (`#L7-L27`) | `30` | `7871ea0afc` |
| `apprentice/tiers/tier_l.py` | `Python 3.10+` | Symbols: `TierLStrategy()` (`#L7-L17`) | `20` | `3ef794fde8` |
| `apprentice/tiers/tier_m.py` | `Python 3.10+` | Symbols: `TierMStrategy()` (`#L7-L17`) | `20` | `37403a1f33` |
| `apprentice/tiers/tier_s.py` | `Python 3.10+` | Symbols: `TierSStrategy()` (`#L7-L55`) | `58` | `b7ac35aa72` |
| `benchmarks/benchmark_suite.py` | `Python 3.10+` | Flags: `--out`, `--expect-model`, `--tier`, `--min-slots`, `--trials`, `--quick`, `--baseline`, `--no-compare`, `--charts`, `--chart-dir`, `--fail-on-regression`, `--no-update-latest`, `--skip-seal`, `candidate`, `baseline`, `--out-dir`, `--cand-label`, `--base-label`, `--i-have-express-user-approval`, `--reason` — Symbols: `compute_manifest()` (`#L77-L87`), `manifest_digest()` (`#L90-L92`), `verify_seal()` (`#L95-L124`), `write_seal()` (`#L127-L140`), `BenchmarkSpy()` (`#L146-L247`), `main()` (`#L1722-L1794`) | `1798` | `d65dc566cd` |
| `benchmarks/compare_runs.py` | `Python 3.10+` | Flags: `--candidate`, `--baseline`, `--out-dir`, `--charts`, `--cand-label`, `--base-label`, `--fail-on-regression` — Symbols: `esc()` (`#L63-L64`), `calc_rel()` (`#L67-L86`), `fmt_pct()` (`#L89-L95`), `geomean()` (`#L98-L102`), `collect_total_calls_and_truncs()` (`#L187-L259`), `render_chart1()` (`#L858-L1032`), `render_chart2()` (`#L1035-L1192`), `render_chart3()` (`#L1195-L1354`), `main()` (`#L1467-L1491`) | `1495` | `2172a02f9e` |
| `benchmarks/tier_m_benchmark.py` | `Python 3.10+` | Module | `21` | `cdf29c8bd1` |
| `benchmarks/tier_s_benchmark.py` | `Python 3.10+` | Flags: `--trials`, `--quick`, `--idle-vram-gib`, `--out` — Symbols: `run_tier_s_benchmark()` (`#L267-L542`), `build_parser()` (`#L545-L551`), `main()` (`#L554-L557`) | `561` | `d207df43da` |
| `benchmarks/fixtures/code/backends.py` | `Python 3.10+` | Symbols: `ModelProfile()` (`#L70-L106`), `evaluate_vram_regime()` (`#L109-L119`), `get_effective_slots()` (`#L137-L141`), `resolve_cache_dir()` (`#L144-L151`), `atomic_write_json()` (`#L169-L185`) | `997` | `daa57bad76` |
| `benchmarks/fixtures/code/capabilities.py` | `Python 3.10+` | Symbols: `normalize_wave()` (`#L69-L71`), `wave_rank()` (`#L74-L75`), `get_active_wave()` (`#L78-L81`), `build_arch_c_system()` (`#L84-L86`), `build_review_1file_system()` (`#L89-L91`), `build_draft_system()` (`#L94-L96`), `build_tier_routing_hint()` (`#L347-L356`), `build_inline_contract()` (`#L359-L408`) | `408` | `ab5e3ba1da` |
| `benchmarks/fixtures/code/grounding.py` | `Python 3.10+` | Symbols: `redact_secrets()` (`#L50-L54`), `sanitize_untrusted_label()` (`#L57-L64`), `parse_structured_response()` (`#L104-L138`), `verify_grounded_items()` (`#L230-L347`), `merge_verified_spans()` (`#L365-L410`), `audit_task_term_recall()` (`#L526-L612`), `build_verbatim_hunks()` (`#L628-L844`), `extract_fenced_code()` (`#L847-L858`), `validate_staged_file()` (`#L976-L1028`), `run_deterministic_review_checks()` (`#L1031-L1082`), `slim_wire_dict()` (`#L1100-L1250`) | `1250` | `91fec09d68` |
| `benchmarks/fixtures/code/hook.py` | `Python 3.10+` | Symbols: `classify_host_model()` (`#L50-L65`), `scan_transcript_delta()` (`#L208-L295`), `evaluate_hook_event()` (`#L360-L490`), `run_hook_cli()` (`#L493-L501`) | `501` | `c0408ece08` |
| `benchmarks/fixtures/code/review_critic.py` | `Python 3.10+` | Symbols: `check_tier_diff_ceiling()` (`#L50-L53`), `build_review_1file_schema()` (`#L56-L59`), `filter_hunk_proximity()` (`#L62-L94`), `build_verbatim_diff_blocks()` (`#L207-L270`), `run_gpu_1file_critic()` (`#L273-L400`), `run_gpu_multifile_critic()` (`#L403-L512`) | `512` | `5e334f83ee` |
| `benchmarks/fixtures/code/safety.py` | `Python 3.10+` | Symbols: `strip_dot_slash()` (`#L60-L65`), `SafetyFirewallError()` (`#L68-L69`), `validate_loopback_url()` (`#L72-L85`), `is_path_within()` (`#L88-L94`), `safe_cwd()` (`#L97-L102`), `inspect_path_security()` (`#L154-L188`), `resolve_context_items()` (`#L229-L279`), `resolve_user_validators_path()` (`#L298-L303`), `resolve_staging_dir()` (`#L388-L438`) | `472` | `c839abbeee` |
| `scripts/install.py` | `Python 3.10+` | Flags: `--client`, `--target`, `target_pos`, `--python`, `--uninstall`, `--inspect`, `--sync-installed`, `--dry-run`, `--os` — Symbols: `InstallSafetyError()` (`#L41-L42`), `validate_target_dir()` (`#L89-L154`), `build_bundle()` (`#L228-L281`), `install_bundle()` (`#L305-L370`), `uninstall_bundle()` (`#L373-L420`), `inspect_installs()` (`#L434-L493`), `sync_installed_bundles()` (`#L496-L534`), `build_parser()` (`#L537-L551`), `main()` (`#L554-L626`) | `630` | `213f215592` |
| `tests/test_b1_multifile_and_table_grounding.py` | `Python 3.10+` | Symbols: `TestB1MultiFileAndTableGrounding()` (`#L64-L228`) | `232` | `eb20b96604` |
| `tests/test_b234_hook_hardening.py` | `Python 3.10+` | Symbols: `TestB234HookHardening()` (`#L42-L202`) | `206` | `c067952052` |
| `tests/test_backends_and_planner.py` | `Python 3.10+` | Symbols: `TestBackendsAndPlanner()` (`#L128-L1124`) | `1128` | `d3873bc9fc` |
| `tests/test_benchmark_vram_telemetry.py` | `Python 3.10+` | Symbols: `TestBenchmarkVramTelemetry()` (`#L60-L191`) | `195` | `f20e9fdfcb` |
| `tests/test_cross_hardware_portability.py` | `Python 3.10+` | Symbols: `TestCrossHardwarePortability()` (`#L198-L602`) | `606` | `34d74359da` |
| `tests/test_engagement_nudges.py` | `Python 3.10+` | Symbols: `TestEngagementNudges()` (`#L31-L426`) | `430` | `7da1e3cb3c` |
| `tests/test_error_hardening.py` | `Python 3.10+` | Symbols: `TestErrorHardening()` (`#L29-L167`) | `171` | `59e2dc63ac` |
| `tests/test_grounding.py` | `Python 3.10+` | Symbols: `TestGroundingAndOracles()` (`#L16-L353`) | `357` | `cddff7088d` |
| `tests/test_installer_safety.py` | `Python 3.10+` | Symbols: `TestInstallerSafetyAndPortability()` (`#L29-L301`) | `305` | `2d7bb8f8e1` |
| `tests/test_mcp_and_hook.py` | `Python 3.10+` | Symbols: `TestMcpAndHook()` (`#L32-L991`) | `995` | `2a52176343` |
| `tests/test_r101_headless_runtime.py` | `Python 3.10+` | Symbols: `TestR101HeadlessRuntime()` (`#L22-L179`) | `183` | `a33c0d8839` |
| `tests/test_safety.py` | `Python 3.10+` | Symbols: `TestSafetyFirewalls()` (`#L20-L328`) | `332` | `5df79b6100` |
| `tests/test_security_hardening.py` | `Python 3.10+` | Symbols: `TestSecurityHardening()` (`#L19-L285`) | `289` | `3f84a9c58e` |
| `tests/test_sprint_and_core.py` | `Python 3.10+` | Symbols: `TestSprintAndCore()` (`#L36-L336`) | `340` | `dc8d186f71` |
| `tests/test_tier_s_phase1.py` | `Python 3.10+` | Symbols: `TestTierSPhase1()` (`#L17-L75`) | `79` | `c14bd1d4e5` |
| `tests/test_tier_strategies.py` | `Python 3.10+` | Symbols: `TestTierStrategies()` (`#L30-L175`) | `179` | `246611c55a` |
| `tests/test_wave0_capabilities_and_locks.py` | `Python 3.10+` | Symbols: `TestWave0CapabilitiesAndLocks()` (`#L22-L227`) | `231` | `057c518578` |
| `tests/test_wave0_extractors.py` | `Python 3.10+` | Symbols: `TestWave0Extractors()` (`#L21-L288`) | `292` | `e3067d1628` |
| `tests/test_wave0_validators.py` | `Python 3.10+` | Symbols: `TestWave0Validators()` (`#L21-L208`) | `212` | `76594aa18e` |
| `tests/test_wave1_brick1a_planner.py` | `Python 3.10+` | Symbols: `TestWave1Brick1APlanner()` (`#L32-L350`) | `354` | `90ce8e2405` |
| `tests/test_wave1_brick1b_grounding.py` | `Python 3.10+` | Symbols: `TestWave1Brick1BGrounding()` (`#L18-L427`) | `431` | `03861d1cb6` |
| `tests/test_wave1_brick1c_read.py` | `Python 3.10+` | Symbols: `TestWave1Brick1CRead()` (`#L36-L410`) | `414` | `bdaae80a66` |
| `tests/test_wave1_brick1d_surface_and_locks.py` | `Python 3.10+` | Symbols: `TestWave1Brick1DSurfaceAndLocks()` (`#L34-L333`) | `337` | `f01d11e03b` |
| `tests/test_wave2_brick2a_async.py` | `Python 3.10+` | Symbols: `TestWave2Brick2AAsync()` (`#L37-L309`) | `313` | `cc1d203d98` |
| `tests/test_wave2_brick2b_lifecycle.py` | `Python 3.10+` | Symbols: `TestWave2Brick2BLifecycle()` (`#L33-L255`) | `259` | `a637b3f93a` |
| `tests/test_wave2_brick2c_review.py` | `Python 3.10+` | Symbols: `TestWave2Brick2CReview()` (`#L45-L297`) | `301` | `55b72a53c8` |
| `tests/test_wave2_brick2d_surface_and_locks.py` | `Python 3.10+` | Symbols: `TestWave2Brick2DSurfaceAndLocks()` (`#L36-L234`) | `238` | `8abc7ea53e` |
| `tests/test_wave2_brick2e_profiles_and_hardening.py` | `Python 3.10+` | Symbols: `TestWave2Brick2EProfilesAndHardening()` (`#L35-L200`) | `204` | `4fdb42e4be` |
| `tests/test_wave2_sprint2_hardening.py` | `Python 3.10+` | Symbols: `TestWave2Sprint2Hardening()` (`#L50-L287`) | `291` | `6c04a3ddfb` |
| `tests/test_wave2_tier_cutoffs_and_matrix.py` | `Python 3.10+` | Symbols: `TestWave2TierCutoffsAndMatrix()` (`#L39-L382`) | `386` | `96b0329ccf` |
| `tests/test_wave3a_tier_m_multislot_and_review.py` | `Python 3.10+` | Symbols: `TestWave3ATierMMultiSlotAndReview()` (`#L52-L2262`) | `2266` | `62f9c09d24` |
| `tests/test_wave3b_bounded_draft.py` | `Python 3.10+` | Symbols: `Wave3BBoundedDraftTests()` (`#L58-L389`) | `393` | `3be7efb895` |
<!-- AUTO-SOFTWARE-MODULES:END -->

---

## 2. Configuration Schemas & Data Contracts

<!-- AUTO-SOFTWARE-SCHEMAS:START -->
| Schema / Config File | Format | Top-Level Keys / Contract Version | SHA-256 Prefix |
| :--- | :--- | :--- | :--- |
| `benchmarks/BASELINE_SEAL.json` | `JSON` | `schema_version`, `policy`, `sealed_utc`, `reason`, `manifest_sha256`, `file_count` | `c00c50a4a3` |
| `benchmarks/results/20261125_220231_gemma-4-26b-a4b-it-ud_IQ3_S_7654370.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `c177f61b4a` |
| `benchmarks/results/20261130_190058_gemma-4-26b-a4b-it-ud_q4_k_xl_Q4_K_XL_aa3dcac.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `2b1abd9400` |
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
| `benchmarks/results/latest.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `7e93943ec0` |
| `benchmarks/results/post_d2d_rootfixes_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `87509ab967` |
| `benchmarks/results/post_d2d_round2_final_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `4a72b67c6a` |
| `benchmarks/results/post_d2d_round2_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `caf7a3cd33` |
| `benchmarks/results/post_diag_p1p2p4_gemma4_ud_iq3_s.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `98993cbd79` |
| `benchmarks/results/previous.json` | `JSON` | `schema_version`, `official_baseline`, `seal_verified`, `seal_sha256`, `trials`, `timestamp_utc` | `b21be0bf1d` |
| `benchmarks/results/compare_20261130_190058_gemma-4-26b-a4b-it-ud_q4_k_xl_Q4_K_XL_aa3dcac_vs_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl/comparison_summary.json` | `JSON` | `meta`, `section0_silicon`, `aggregates`, `section1_reads`, `section1_rollups`, `section2_reviews` | `42f9f963ad` |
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
| `plugin/plugin.json` | `JSON` | `name`, `version`, `author`, `homepage`, `repository` | `95876654f0` |
<!-- AUTO-SOFTWARE-SCHEMAS:END -->

---

## 3. Deterministic Test & Verification Receipts

<!-- AUTO-SOFTWARE-TESTS:START -->
| Test File | Test Classes | AST test_* Count | SHA-256 Prefix |
| :--- | :--- | :---: | :---: |
| `tests/test_b1_multifile_and_table_grounding.py` | `TestB1MultiFileAndTableGrounding` | `8` | `eb20b96604` |
| `tests/test_b234_hook_hardening.py` | `TestB234HookHardening` | `5` | `c067952052` |
| `tests/test_backends_and_planner.py` | `_MockBackendServer`, `TestBackendsAndPlanner` | `21` | `d3873bc9fc` |
| `tests/test_benchmark_vram_telemetry.py` | `TestBenchmarkVramTelemetry` | `6` | `f20e9fdfcb` |
| `tests/test_cross_hardware_portability.py` | `TestCrossHardwarePortability` | `12` | `34d74359da` |
| `tests/test_engagement_nudges.py` | `TestEngagementNudges` | `10` | `7da1e3cb3c` |
| `tests/test_error_hardening.py` | `_FakeResp`, `TestErrorHardening` | `5` | `59e2dc63ac` |
| `tests/test_grounding.py` | `TestGroundingAndOracles` | `7` | `cddff7088d` |
| `tests/test_installer_safety.py` | `TestInstallerSafetyAndPortability` | `6` | `2d7bb8f8e1` |
| `tests/test_mcp_and_hook.py` | `TestMcpAndHook` | `18` | `2a52176343` |
| `tests/test_r101_headless_runtime.py` | `TestR101HeadlessRuntime` | `8` | `a33c0d8839` |
| `tests/test_safety.py` | `TestSafetyFirewalls` | `10` | `5df79b6100` |
| `tests/test_security_hardening.py` | `TestSecurityHardening` | `9` | `3f84a9c58e` |
| `tests/test_sprint_and_core.py` | `TestSprintAndCore` | `7` | `dc8d186f71` |
| `tests/test_tier_s_phase1.py` | `TestTierSPhase1` | `5` | `c14bd1d4e5` |
| `tests/test_tier_strategies.py` | `TestTierStrategies` | `7` | `246611c55a` |
| `tests/test_wave0_capabilities_and_locks.py` | `TestWave0CapabilitiesAndLocks` | `4` | `057c518578` |
| `tests/test_wave0_extractors.py` | `TestWave0Extractors` | `7` | `e3067d1628` |
| `tests/test_wave0_validators.py` | `TestWave0Validators` | `4` | `76594aa18e` |
| `tests/test_wave1_brick1a_planner.py` | `TestWave1Brick1APlanner` | `8` | `90ce8e2405` |
| `tests/test_wave1_brick1b_grounding.py` | `TestWave1Brick1BGrounding` | `10` | `03861d1cb6` |
| `tests/test_wave1_brick1c_read.py` | `TestWave1Brick1CRead` | `6` | `bdaae80a66` |
| `tests/test_wave1_brick1d_surface_and_locks.py` | `TestWave1Brick1DSurfaceAndLocks` | `5` | `f01d11e03b` |
| `tests/test_wave2_brick2a_async.py` | `TestWave2Brick2AAsync` | `5` | `cc1d203d98` |
| `tests/test_wave2_brick2b_lifecycle.py` | `TestWave2Brick2BLifecycle` | `4` | `a637b3f93a` |
| `tests/test_wave2_brick2c_review.py` | `TestWave2Brick2CReview` | `6` | `55b72a53c8` |
| `tests/test_wave2_brick2d_surface_and_locks.py` | `TestWave2Brick2DSurfaceAndLocks` | `3` | `8abc7ea53e` |
| `tests/test_wave2_brick2e_profiles_and_hardening.py` | `TestWave2Brick2EProfilesAndHardening` | `3` | `4fdb42e4be` |
| `tests/test_wave2_sprint2_hardening.py` | `TestWave2Sprint2Hardening` | `6` | `6c04a3ddfb` |
| `tests/test_wave2_tier_cutoffs_and_matrix.py` | `TestWave2TierCutoffsAndMatrix` | `5` | `96b0329ccf` |
| `tests/test_wave3a_tier_m_multislot_and_review.py` | `TestWave3ATierMMultiSlotAndReview` | `29` | `62f9c09d24` |
| `tests/test_wave3b_bounded_draft.py` | `Wave3BBoundedDraftTests` | `8` | `3be7efb895` |

**Latest Verified Test Receipt (`2026-12-14`, `r1.2.0` + Core-5 `main @ 18ff541`):** `423/423` unittest OK across `53` test files (`40.058s`, rc=0) | `31` prod modules / `17,945` LOC (Core-5 additions: `apprentice/_hook_io.py` `504 L`, `_telemetry_core.py` `342 L`, `_text_safety.py` `256 L`, `hook_cache.py` `230 L`, `hook_fastpath.py` `480 L`, `post_tool_sieve.py` `659 L`, `review_compound.py` `885 L`) | `AGENTS.md` `799/800 B`, `SKILL.md` `2,295/2,300 B` | `[BASELINE SEAL OK]` (`801fc4fc...`) | `check_metrics_drift.py` PASS (`17` files) | `boundary_worktree` `0` findings | `portability` `0/376` | `repo_docs` `0/17`.
**Historical Receipt (`2026-11-29`, `v5.0.0` Wave `3B`):** 189/189 unittest OK @ 5dbdb61 | SBX-20261129_182813-bd8ab7e1 PASS (3/3 controls, 4/4 +faults, 0 host mutations) | live B60 GPU review 18.45s 100% VRF
<!-- AUTO-SOFTWARE-TESTS:END -->


---

## 4. Verified Runtime Benchmarks & Target GPU VRAM Tiers

- **Target Full-VRAM GPU Tiers (User Specification)**: `8 GB`, `12 GB`, `16 GB`, `24 GB`, `32 GB` VRAM (zero CPU layer offloading as primary deployment center; voluntary partial-CPU MoE offloading supported via self-calibrating EMA).
- **Immutable Baseline Benchmark Suite (`benchmarks/`, `v5.0.0` Wave `3B`, `26` Live Vectors x `N=3` Cold Trials)**:
  - **Historical Daily Default (`2026-11-29`, `v5.0.0`/`r1.0.x`, 24 GiB Intel Arc Pro B60 Vulkan) — `gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf` (text-only, `f16` KV)**: `gemma-4-26b-a4b-it-ud@q4_k_xl` (`17.01 GB` / `15.84 GiB` weights, no `mmproj`, preset `Gemma4-26B-UD-Q4_K_XL-B60-Apprentice-Default`, `49,152` ctx, `2` parallel slots, `--gpu max`, `--device Vulkan1`, Flash Attention `on`, **`f16` K/V cache**, `enableThinking: false`, LM Studio Bionic `1.2.3-7` / `llama.cpp-linux-x86_64-vulkan-avx2@2.83.0`): **`15.68 GiB` B60 Vulkan budget (`5.78 GiB` free)**; **graduated `H5-Slim @ 8566fb3`** (`arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl.json`): **`628.01 s`** suite (`+1.5%` faster vs `9d9b1e7`), `pp = 1,284.5 tok/s`, `tg = 56.52 tok/s`, **`+0.8%` (`100.8%` Index) Ops 4-Cat Composite vs `9d9b1e7`**, **`3.04x`** mean 2-slot speedup (`ISO01 2.10x`, `ISO02 7.25x`, `ISO04 1.54x`), **`100.0%` (`9/9`) first-pass drafts**, **`100.0%` review bug recall / clean specificity** (`1,657.3 B` wire), **`98.0%` read recall / `96.8%` VRF**, `0` truncations, `0.0%` reasoning share; **`v5.0.0 @ 9d9b1e7` baseline** (`arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl.json`): **`637.12 s`** suite, `pp = 1,267.2 tok/s`, `tg = 57.31 tok/s`, `98.0%` read recall (`100.0%` conceptual) & `98.0%` VRF (`93.6%` valid-read savings, `1,093.4 B` read wire), `100.0%` review bug recall / clean specificity / VRF (`1,643.1 B` wire), `100.0%` final / `88.9%` first-pass drafts, `2.81x` 2-slot speedup, `0` truncations, `0.0%` reasoning share; H2H Ops 4-Cat Composite **`+18.4%`** vs B60 `Qwen3.6-35B-A3B Q4_K_M`, **`+15.1%`** vs B60 `Gemma 4 26B UD-IQ4_NL`, **`-8.5%`** (`91.5%` Index) vs RX 9070 XT Golden (`7654370`), **`-13.1%`** (`86.9%` Index) vs RX 9070 XT Latest (`e6e81de`).
  - **Sealed `0-GPU` Anchors, `ISO02` / `DR05` Ablation & Clean-Room Endurance Receipts (`2026-11-29`)**:
    - **`0-GPU` CPU Anchors (`arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl.json`)**: `OV01` `12.62 ms` (`1,729 B`, `96.5%`), `OV02` `2.79 ms` (`5,395 B`, `39.6%`), `OV03` `9.03 ms` (`7,688 B`, `83.6%`), `OV03b` `12.8 ms` (`3,262 B`, `2/3` = `66.7%`, `95.2%`), `OV04` `3.64 ms` (`3,750 B`, `72.6%`), `OV07` `9.52 ms` (`9,069 B`, `81.4%`), `OV10a` `7.92 ms` (`598 B`, `96.0%`), `OV10b` `23.42 ms` (`610 B`, `99.2%`), `EXT04` `28.51 ms` (`723 B`, `1/2` = `50.0%`, `99.5%`).
    - **`ISO02` 3-Arm Multi-File Ablation & `DR05` Async Overlap**: `ISO02` B60 `A_pfOFF_1slot` `26.851 s` (`20,296` prompt tok) -> `B_pfON_1slot` `11.546 s` (`8,643` prompt tok) -> `C_pfON_2slot` `3.703 s` (`7.25x`); RX 9070 XT `11.678 s` -> `5.71 s` -> `2.538 s` (`4.60x`); `ISO01` async submit `3.08 ms` (B60) / `2.86 ms` (9070 XT); `DR05` async submit `2.51 ms`, concurrent `0-GPU` read `4.41 ms`, Slot-2 GPU read `3,524.1 ms` (`3.52 s`, `100.0%` VRF).
    - **Endurance Soak & Live Session Telemetry**: `33.29`-min B60 clean-room endurance soak (`10` rounds, `270` events, `99.30%` VRF, `+2.92M` net tok, `0` latches/leaks); `141`-turn live engineering telemetry (`268` events: `254` `0-GPU` = `94.8%` in `18.951 s` CPU + `14` GPU = `5.2%` saving `+7,718,120` net tokens).
  - **Arc Pro B60 Vulkan Contenders (`2026-11-29`, `49,152` ctx / `2` slots / `f16` KV / `--device Vulkan1`)**: (1) `qwen3.6-35b-a3b` (`Q4_K_M`, Tier `L`, `18.61 GiB` B60 budget): `645.74 s`, `pp = 1,322.6`, `tg = 67.94`, `99.2%` read recall/VRF, `2.19x` 2-slot, `100.0%` (`44.4%` 1st) drafts, but failed clean-file review specificity (`71.7%`, `4,523.2 B` review wire); (2) `gemma-4-26b-a4b-it@iq4_nl` (+`mmproj`, Tier `M`, `15.22 GiB` B60 budget): `764.19 s`, `pp = 1,354.0`, `tg = 51.37`, `98.0%` recall / `96.8%` VRF, `100.0%` bugs/spec, `100.0%` (`44.4%` 1st) drafts, `2.53x` 2-slot; (3) `qwen3-coder-30b-a3b-instruct` (`UD-Q4_K_XL`, Tier `L`, `18.84 GiB` B60 budget, pure 48-layer GQA on non-FA ANV Vulkan): `984.67 s`, `pp = 1,313.9`, `tg = 69.08`, `93.0%` recall (`83.3%` conceptual) / `97.8%` VRF, `55.6%` draft pass, `1.70x` 2-slot; (4) `inkling-2-mini` (`UD-Q4_K_XL`, looped MoE): DNF (halted at `30 m`; `24.91 tok/s` raw decode breached `DEGRADED_TG_FLOOR = 25.0` and `63–92%` reasoning bleed because `inkling` is absent from `THINKING_HINT_RE`).
  - **`r1.1.0` Paired Live Cloud E2E v4 & `PUBLISHED_METRICS.json` (`2026-12-07`, supersedes `E2E v3`)**: Single source of truth in `benchmarks/PUBLISHED_METRICS.json` guarded by `scripts/check_metrics_drift.py`. Sealed `26`-vec Tier M (`wave2_combined_26v.json`): `616.69 s`, `1,486.1 tok/s` pp / `68.7 tok/s` tg, `100.0%` VRF, `100.0%` rubric, `100.0%` bugs (`0` FP), `2.47x` `ISO01`, `7.13x` `ISO02`, `DR01`–`DR03` `+2,221` to `+2,732` WTok. Paired Live Cloud E2E v4 (`live_e2e_v4_r1.1.0.json` + `live_e2e_v4_n3_draft_experiment.json`, `8/8` clean OFF controls, `8/8` rubric pass): **Mid-Deep Multi-Turn (`N4`, `3` turns, `gemini-4-neon-medium`)** **`-31.6%`** billed `WTok5x` (`-35.0%` uncached `WTok5x`, `-47.6%` uncached in); **Mid-Deep Bounded Draft (`N3`, `1` `apprentice_draft` call after restoring `apprentice_draft` to `AGENTS.md` at `792 B <= 800 B` under Wave 1 `A1–A5`)** **`-43.0%`** billed `WTok5x` (`-42.1%` uncached `WTok5x`, `-57.2%` uncached in, `-49.6%` total prompt, `77L` `unittest` smoke PASS in `3` cloud steps vs `4` Stock); **Fast `0-GPU` Messy Diff (`H3`, `gemini-4-hydrogen-medium`)** **`-12.6%`** billed `WTok5x` (`-31.0%` prompt, `12.5%` faster, `0` GPU calls). Daily workstation telemetry (`apprentice status`): `498` calls = `+9,787,197` net tokens saved (`95.2%`), `0.01 s` median, `98.3%` anchored.
  - **16 GiB RX 9070 XT Fallback Default (`2026-11-27`) — `gemma-4-26B-A4B-it-UD-IQ3_S.gguf` (`f16` KV)**: `gemma-4-26b-a4b-it-ud` (`11.29 GB` / `10.51 GiB` weights, `49,152` ctx, `2` parallel slots, `--gpu max`, Flash Attention `on`, **`f16` K/V cache**, `enableThinking: false`): **`12.93 GiB` fresh / `13.22–13.67 GiB` warm** on `15.92 GiB` VRAM (`+591 MiB` vs `q8_0` KV because Gemma 4 26B has `25/30` SWA layers; beats `q8_0` KV by `+5.8%` at `16K`, `+14.6%` at `33K`, `+19.7%` at `47K`, and `+16.0%` on 2-slot concurrent decode on ROCm `gfx1201`). Post-Wave-3B root-fixes 26-vector receipt (`exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json` / verified at `9d9b1e7`): **`362.69 s`** suite, `pp = 2,951 tok/s`, `tg = 84.56 tok/s`, **`100.0%` VRF**, **`100.0%` review bug recall (`0` clean FP)**, **`100.0%` first-pass drafts**, `0` truncations, **`2.76x`** 2-slot speedup, **`+4.4%`** 4-category composite (**`[GATE: PASS]`**). *(Historical `r1.0.1` baseline)* Paired Live Cloud E2E v3 (`mode2_live_e2e_paired_results_v3_polished.json`): **Hydrogen `H1–H4`** `-22.1%` WTok5x (`4/4` PASS, `0` GPU calls; matched `H1–H3` **`-30.6%` WTok5x & `8.9s` faster** than Stock); **Neon `N1–N5`** verified Mode-2 GPU opt-in (`N1 -31.4%`, `N4 -2.7%` w/ `[call:run_gpu_1file_critic]`, `N5` Turn-1 pause -> Turn-2 Tier-M GPU activation).
  - **Immutable `q8_0` Golden Baseline (`2026-11-25`) — `gemma-4-26B-A4B-it-UD-IQ3_S.gguf` (`q8_0` KV fallback)**: `12.35 GiB` used / `3.57 GiB` free, `pp = 3,219.1 tok/s`, `tg = 84.3 tok/s`, `373.66 s` suite, `100.0%` VRF, `96.4%` reads (`91.7%` conceptual), `100.0%` bug recall (`0` FP), `9/9` (`100.0%`) first-pass drafts, `1.93x` 2-slot speedup (`golden_v5_wave3b_gemma4_ud_iq3_s.json`, **`PASS`** `+6.4%` Ops Composite vs `UD-IQ4_NL`, `+154.3%` vs `gpt-oss-20b`). Keep `q8_0` KV as fallback when tight VRAM requires reclaiming `~0.6 GiB`.
  - **Prior 4-Bit Reference (`2026-11-25`) — `gemma-4-26B-A4B-it-UD-IQ4_NL.gguf`** (`13.61 GB`, `49,152` ctx / `2` slots / `q8_0` KV): `14.73 GiB` used / `1.19 GiB` free, `pp = 3,902 tok/s`, `tg = 75.9 tok/s`, `412.0 s` suite, `100.0%` VRF, `100.0%` bug recall (`0` FP), `100.0%` draft pass (`66.7%` first-pass), `0` truncations.
  - **Rejected Harmony Contender (`2026-11-25`) — `gpt-oss-20b` (`MXFP4`, `12.11 GB`)**: `12.56 GiB` used / `3.36 GiB` free, `pp = 5,425 tok/s`, `tg = 120.5 tok/s`, but Harmony forced thinking (`reasoning_off=''`) burned `88.5%` completion tokens on reasoning and caused `35` `length` truncations (`1,018.7 s` suite, `28.4%` bug recall, `30.6%` conceptual recall, `85.0%` VRF, `-41.5%` Operational Composite vs `UD-IQ4_NL`).
