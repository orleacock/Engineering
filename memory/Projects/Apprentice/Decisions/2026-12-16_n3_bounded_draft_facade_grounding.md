---
project: Apprentice
entity: Alchemical-3D
compartment: public
vrf_receipt: "VRF-c994f02fe8bb"
---

### `PS-20261216` [active] [TRADE-OFF] — Bounded Draft Re-Export Facade Grounding & Fail-Closed Public-Import Gate (`5935669`)

- **Chosen:** `S1_slim` (`SBX-20261215_200057-486ffa4b`, committed locally at `5935669`) | **Regressions:** `0` (`482/482` unit tests PASS in `45.103` s, `BASELINE_SEAL` OK, `0` boundary findings, `0/436` portability violations)
- **Root Cause & Binding Tension:** Phase 1–2 modular decomposition moved shared primitives into Layer-0/1 leaves re-exported through `15+` public facades (`safety.py`, `grounding.py`, `hook.py`, `core.py`, `validators.py`, `backends.py`). `apprentice_draft` only loaded the literal facade text, leaving local `swift-qwen4` blind to re-exported function signatures/bodies and encouraging private `._*` origin imports (`from apprentice._fs_io import strip_dot_slash, is_path_within`). In Test 8 paired cloud E2E, `N3_bounded_draft` regressed to `+32.0%` billed `WTok5x` due to a 4-turn cloud rewrite (`+1,807` output tokens), and baseline sandbox reproduction scored `0/3` 1st-pass clean (`1/3` public imports, `SIB1` `needs_review` failure).
- **Implemented Solution (`S1_slim`, `209` net prod lines across `3` files + `110` test lines):**
  1. `apprentice/draft_validation.py`: Single-pass `<=2`-hop AST resolver (`resolve_facade_reexports`) returning both prompt-matched symbol bodies and `(origin_mod, origin_sym) -> (pub_mod, exported)` map under strict `has_symlink_component`, `is_path_within`, and `inspect_path_security` gates; fail-closed `check_facade_import_leaks` gate; and stdlib-filtered `extract_draft_import_summary` (`sys.stdlib_module_names`).
  2. `apprentice/draft_engine.py`: Dynamic KV-safe headroom sizing (`in_tok` honest), wiring `facade_import_leaks` into deterministic validation/self-heal, and prepending `imports:` to `resp["outline"]`.
  3. `apprentice/tiers/base.py`: Clarified Rule 1/2 in `DEFAULT_DRAFT_TASK_RULES` to import from the public context module while keeping `DRAFT_MANDATORY_RULES` sealed.
  4. `tests/test_facade_draft_grounding.py`: Added 1-hop/2-hop, leak-gate, explicit-private allowance, adversarial path-traversal/symlink, and import-summary tests.
- **Why Losing Angles Were Retired:**
  - **Option A** (1-hop context + prompt rule only): Passed `3/3` smoke/public but remained stochastic without a deterministic AST import-leak gate and omitted re-export tokens from `in_tok`.
  - **Option B** (fail-closed AST gate + heal-only origin lookup): Eliminated silent leaks (`3/3` smoke/public) but forced `heal=True` on `3/3` cases (`0/3` 1st-pass clean, `97.62` s wall).
  - **Option C** (2-hop `extractors.py` resolver + KV budget + receipt `imports:`): Fast (`24.41` s for `N3`+`SIB2`, `2/2` 1st-pass clean) but lacked Option B's fail-closed AST gate; initial `S1` duplicated the AST walker across `extractors.py` and `draft_validation.py` (`408` prod LOC), which `S1_slim` eliminated (`-49%` prod LOC, `0` duplication).
- **Empirical Verification:** Live paired cloud E2E `N3_bounded_draft` (`e2e_n3_s1_slim.json`) flipped from `+32.0%` regression to **`-27.0%` billed `WTok5x`** (`47,461.6 -> 34,656.6`), **`-41.2%` uncached input**, **`-42.6%` total prompt**, `4` cloud turns vs. `5` Stock, `1`st-pass clean (`healed=False`, `12.5` s), `0` private leaks, `7/7` passing tests.
- **Independent Crack Deferred:** `apprentice/draft_engine.py:273-274` redacts synthetic AWS/OpenAI test strings inside test files written to test `redact_secrets` itself; logged separately to avoid weakening the outbound secret firewall.
