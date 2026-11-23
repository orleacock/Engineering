---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
telemetry_domain: "software"
local_path: "../../Alchemical3D/Apprentice"
inventory_sha256: "400c55667b58"
last_synced: "2026-11-23"
---

# Apprentice — Software, CLI & Schema Telemetry (`_Software.md`)

> **Authoritative Software Truth Ledger (`sync_software_telemetry`)**: Populated via `sync_memory.py --sync-software --project Apprentice`. Used by `verify_claims.py` as primary software/CLI/schema ground truth for `Apprentice` (`entity: Alchemical-3D`).

---

## 1. Runtime Entrypoints & Module Inventory

<!-- AUTO-SOFTWARE-MODULES:START -->
| Script / Module Path | Language / Runtime | CLI Flags / Public Symbols | Line Count | SHA-256 Prefix |
| :--- | :--- | :--- | :--- | :--- |
| `install.ps1` | `PowerShell` | Executable Script / Source | `41` | `e6e24a758e` |
| `install.sh` | `POSIX Bash` | Executable Script / Source | `47` | `329ff63a6b` |
| `apprentice/__init__.py` | `Python 3.10+` | Module | `6` | `90260c25fb` |
| `apprentice/__main__.py` | `Python 3.10+` | Flags: `--api-url`, `--task`, `--mode`, `--file`, `--repo`, `--include-git-diff`, `--deep`, `--target-file`, `--prompt`, `--context-file`, `--staging-dir`, `--smoke-cmd`, `--no-git-diff`, `--focus` — Symbols: `build_parser()` (`#L14-L56`), `main()` (`#L83-L130`) | `134` | `78242c49df` |
| `apprentice/backends.py` | `Python 3.10+` | Symbols: `ModelProfile()` (`#L58-L93`), `get_effective_slots()` (`#L96-L106`), `resolve_cache_dir()` (`#L109-L118`), `atomic_write_json()` (`#L136-L152`), `http_json()` (`#L173-L191`) | `1014` | `6207bbb770` |
| `apprentice/core.py` | `Python 3.10+` | Symbols: `clear_read_cache()` (`#L205-L207`), `run_read()` (`#L922-L1002`), `run_draft()` (`#L1155-L1171`), `run_review()` (`#L1247-L1268`), `run_runtime()` (`#L1271-L1297`) | `1297` | `2ad5d75cb8` |
| `apprentice/grounding.py` | `Python 3.10+` | Symbols: `redact_secrets()` (`#L50-L54`), `parse_structured_response()` (`#L64-L90`), `verify_grounded_items()` (`#L181-L278`), `extract_fenced_code()` (`#L281-L292`), `validate_staged_file()` (`#L409-L461`), `run_deterministic_review_checks()` (`#L474-L525`) | `525` | `9d0e89902b` |
| `apprentice/hook.py` | `Python 3.10+` | Symbols: `scan_transcript_delta()` (`#L183-L273`), `evaluate_hook_event()` (`#L305-L470`), `run_hook_cli()` (`#L473-L482`) | `482` | `e2117ac192` |
| `apprentice/mcp_stdio.py` | `Python 3.10+` | Symbols: `dispatch_tool_call()` (`#L155-L178`), `handle_jsonrpc_message()` (`#L181-L203`), `serve_stdio()` (`#L215-L250`) | `250` | `8b8874557f` |
| `apprentice/planner.py` | `Python 3.10+` | Symbols: `ContextChunk()` (`#L24-L32`), `ExecutionPlan()` (`#L36-L48`), `estimate_tokens()` (`#L51-L56`), `build_code_outline()` (`#L118-L192`), `sieve_log_text()` (`#L195-L249`), `build_execution_plan()` (`#L546-L673`) | `673` | `007bc37a6b` |
| `apprentice/safety.py` | `Python 3.10+` | Symbols: `strip_dot_slash()` (`#L49-L54`), `SafetyFirewallError()` (`#L57-L58`), `validate_loopback_url()` (`#L61-L74`), `is_path_within()` (`#L77-L83`), `load_forbidden_segments()` (`#L86-L112`), `inspect_path_security()` (`#L115-L149`), `parse_context_spec()` (`#L152-L162`), `resolve_context_items()` (`#L165-L209`), `resolve_staging_dir()` (`#L224-L274`), `env_int()` (`#L277-L284`), `env_float()` (`#L287-L296`), `safe_subprocess_cwd()` (`#L299-L308`) | `308` | `645c164cd1` |
| `apprentice/sprint.py` | `Python 3.10+` | Symbols: `SprintJob()` (`#L30-L40`), `read_live_active_jobs()` (`#L51-L93`), `SprintManager()` (`#L96-L486`), `get_sprint_manager()` (`#L492-L493`), `parse_utc_iso()` (`#L500-L505`), `record_telemetry_event()` (`#L508-L523`), `summarize_goal_metrics()` (`#L537-L649`), `format_conversation_ledger()` (`#L665-L686`), `format_ledger_status_line()` (`#L689-L703`) | `703` | `2a2ef7bb33` |
| `tests/test_backends_and_planner.py` | `Python 3.10+` | Symbols: `TestBackendsAndPlanner()` (`#L113-L1470`) | `1474` | `dbbbb6b626` |
| `tests/test_grounding.py` | `Python 3.10+` | Symbols: `TestGroundingAndOracles()` (`#L16-L347`) | `351` | `d04c582175` |
| `tests/test_mcp_and_hook.py` | `Python 3.10+` | Symbols: `TestMcpAndHook()` (`#L23-L660`) | `664` | `8ede5ca52e` |
| `tests/test_safety.py` | `Python 3.10+` | Symbols: `TestSafetyFirewalls()` (`#L20-L146`) | `150` | `ccb7bb2895` |
| `tests/test_sprint_and_core.py` | `Python 3.10+` | Symbols: `TestSprintAndCore()` (`#L128-L1789`) | `1793` | `cc7d92a7ab` |
<!-- AUTO-SOFTWARE-MODULES:END -->

---

## 2. Configuration Schemas & Data Contracts

<!-- AUTO-SOFTWARE-SCHEMAS:START -->
| Schema / Config File | Format | Top-Level Keys / Contract Version | SHA-256 Prefix |
| :--- | :--- | :--- | :--- |
| `plugin/plugin.json` | `JSON` | `name`, `version`, `author`, `homepage`, `repository` | `4c7c598a6f` |
<!-- AUTO-SOFTWARE-SCHEMAS:END -->

---

## 3. Deterministic Test & Verification Receipts

<!-- AUTO-SOFTWARE-TESTS:START -->
| Test File | Test Classes | AST test_* Count | SHA-256 Prefix |
| :--- | :--- | :---: | :---: |
| `tests/test_backends_and_planner.py` | `_MockBackendServer`, `TestBackendsAndPlanner` | `20` | `dbbbb6b626` |
| `tests/test_grounding.py` | `TestGroundingAndOracles` | `7` | `d04c582175` |
| `tests/test_mcp_and_hook.py` | `TestMcpAndHook` | `10` | `8ede5ca52e` |
| `tests/test_safety.py` | `TestSafetyFirewalls` | `7` | `ccb7bb2895` |
| `tests/test_sprint_and_core.py` | `_EndToEndMockLLM`, `TestSprintAndCore` | `22` | `cc7d92a7ab` |
<!-- AUTO-SOFTWARE-TESTS:END -->


---

## 4. Verified Runtime Benchmarks & Target GPU VRAM Tiers

- **Target Full-VRAM GPU Tiers (User Specification)**: `8 GB`, `12 GB`, `16 GB`, `24 GB`, `32 GB` VRAM (zero CPU layer offloading as primary deployment center; voluntary partial-CPU MoE offloading supported via self-calibrating EMA).
- **Verified `16 GB` VRAM Preset (`2026-11-22`, 24-Vector Post-Fix Suite)**: `gemma-4-26b-a4b-it` (`UD-IQ4_NL`, `49,152` ctx, Flash Attention `on`, `q8_0` K/V cache, `--parallel 2`, `numCpuExpertLayersRatio: 0`) — `24/24 ok`, `100` verified / `110` total items (`90.9%` micro-anchored), `190,289` effective tokens saved out of `225,791` native baseline (`84.3%` eff quota saved, `207,707` raw net saved = `92.0%`), `232.70s` across 23 standard ops (`295.74s` total incl. `63.04s` `deep=True` `EF-4`), `14.850 GiB` peak VRAM, `0` KV errors (`SBX-20261122_122006-6484b573` + `SBX-20261122_123942-a94bd1c8` + `SBX-20261122_125935-d35cb027` + `SBX-20261122_134955-03f87063` + `SBX-20261122_140443-8849ba44`).
