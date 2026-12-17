---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
note_type: "procedural_playbooks"
authoritative: false
last_synced: "2026-12-17"
---

# Apprentice — Procedural Engineering Playbooks (`PB-xx`)

> **Portable Procedural Memory (`entity: Alchemical-3D` | `authoritative: false`)**: Stores verified, multi-step **"How to Execute"** engineering workflows (`Trigger / Task Pattern -> Ordered Execution Steps -> Verification Gate`) for `Apprentice` and its `Alchemical-3D` ecosystem companions. Indexed automatically via `homunculus_memory` FTS5. Quantitative hardware/software specifications must still be verified against primary repository sources via `homunculus_verify`.

---

## 1. Procedural Playbooks Ledger (`Trigger -> Ordered Procedure -> Verification Gate`)

| ID | Status | Date | Trigger / Task Pattern | Verification Gate | Target Files / Anchor |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `PB-01` | `active` | `2026-12-17` | Evaluating Apprentice code/routing changes, new local models, or quant swaps for regressions or... | verify-seal PASS + regression_gate PASS (VRF >=99%, bug recall/specificity/draft pass within 5pp, 0 new truncations... | `benchmarks/README.md` ([`Apprentice.md`](Apprentice.md)), `benchmarks/benchmark_suite.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `benchmarks/compare_runs.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `benchmarks/BASELINE_SEAL.json` ([`Apprentice_Software.md`](Apprentice_Software.md)) |
| `PB-02` | `active` | `2026-12-17` | Validating Apprentice scheduling, routing, concurrency, hook, or backend changes before live deployment or... | 0 unit/red-team failures, 0 soak anomalies, 0 slot leaks, flat RSS, _jobs<=64, live repo git status clean... | `benchmarks/benchmark_suite.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/core.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/sprint.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/hook.py` ([`Apprentice_Software.md`](Apprentice_Software.md)) |
| `PB-03` | `active` | `2026-12-17` | Cutting a release (`rX.Y.Z`), graduating a wave/feature, or updating published benchmark/quota metrics | `verify-seal` PASS + `check_metrics_drift.py` PASS (`0` stale tokens) + full `unittest` PASS + PyPI CI green + all layers stamped in `Apprentice_Release_Sync_Ledger.md` | [`Apprentice_Release_Sync_Ledger.md`](Apprentice_Release_Sync_Ledger.md), `benchmarks/PUBLISHED_METRICS.json`, `scripts/check_metrics_drift.py`, `plugin/plugin.json`, `server.json` |

### `PB-01` [active] — Evaluating Apprentice code/routing changes, new local models, or quant swaps (`2026-12-17`)
- **Scope:** `apprentice:baseline_benchmark`
- **Trigger / Task Pattern:** Evaluating Apprentice code/routing changes, new local models, or quant swaps for regressions or head-to-head performance
- **Ordered Execution Procedure:** 1. Verify seal integrity: `python3 -B benchmarks/benchmark_suite.py verify-seal` (NEVER edit `benchmarks/` scripts or fixtures without express user approval). 2. Confirm local backend (`llama-server` on `:8080` default — e.g., `swift-qwen4-35b-a3b-gsq-rco-iq3-s` at `131,072` ctx / `2` parallel slots for Tier L — or target tier profile) has full GPU offload, Flash Attention ON, `f16` K/V cache (`q8_0` fallback only if tight VRAM requires headroom), thinking OFF, with IDE Apprentice GPU OFF to avoid slot contention. 3. Single-run regression: `python3 -B benchmarks/benchmark_suite.py run --charts` (auto-compares against `previous.json`, or pass `--baseline <golden.json> --fail-on-regression`). 4. Two-model H2H: run `--no-compare --no-update-latest --out results/runA.json` and `results/runB.json`, then `python3 -B benchmarks/benchmark_suite.py compare results/runA.json results/runB.json --charts`. 5. Visually inspect rendered `2400px` PNG charts and review `regression_gate` status + flat % relative performance.
- **Verification Gate:** verify-seal PASS + regression_gate PASS (VRF >=99%, bug recall/specificity/draft pass within 5pp, 0 new truncations, ISO04/DR04/DR06 safety gates PASS, Operational 4-Cat Composite >= -10%) (`benchmarks/README.md`, `benchmarks/benchmark_suite.py`, `benchmarks/compare_runs.py`, `benchmarks/BASELINE_SEAL.json`).

### `PB-02` [active] — 6-Tier Verification, CoW Sandboxing, Live HW A/B & Clean-Room Endurance Soak (`2026-12-17`)
- **Scope:** `apprentice:verification_soak`
- **Trigger / Task Pattern:** Validating Apprentice scheduling, routing, concurrency, hook, or backend changes before live deployment or after workstation rebuild
- **Ordered Execution Procedure:** 1. Tier 0 Offline Unit Suite: run isolated `APPRENTICE_CACHE_DIR` & `TMPDIR` `python3 -B -m unittest discover -s tests -p test_*.py` (`>=488` tests OK). 2. Tier 1 Sealed Baseline: `verify-seal` then run `benchmarks/benchmark_suite.py run --baseline <golden.json> --charts --fail-on-regression` (and `benchmarks/tier_l_benchmark.py` for Tier L changes) with IDE GPU OFF (`PB-01`). 3. Tier 2 Isolated CoW + Faults: run `homunculus_sandbox` (dry-run + faults) checking `AGENTS.md <=800 B`, `SKILL.md <=2300 B`, `<=8,800 B` wire cap, full unit suite & adversarial assertions. 4. Tier 3 Physics Simulator: calibrate against live probes (`<=6%` error) to cross-cut extended 60/140-turn quota & latency, NEVER trusting simulator concurrency throttling without silicon proof. 5. Tier 4 Live HW Multi-Arm A/B & Paired Cold-Agent E2E: run back-to-back CoW arms on live GPU for decode-heavy prompts, or `agy -p` Stock vs Plugin zero-coaching runs measuring `WTok(5x)` & rubrics. 6. Tier 5 `>=30`-Min Clean-Room Soak: execute W1-W7 waves with per-round KV salt, upfront-asserted dirty-PR defects, `<=4KB` `tier_s.py` mixed fanout, live 2-slot saturation, `/compact` hook storm, fault injection, thermal cycle buckets & unconditional `/tmp` cleanup.
- **Verification Gate:** 0 unit/red-team failures, 0 soak anomalies, 0 slot leaks, flat RSS, `_jobs<=64`, live repo git status clean, `homunculus_verify` 0 unbacked claims, `homunculus_audit(boundary_worktree)` 0 findings, `homunculus_audit(portability)` 0 violations.

### `PB-03` [active] — Release Graduation, Metric Parity & Multi-Surface Sync (`2026-12-17`)
- **Scope:** `apprentice:release_graduation_sync`
- **Trigger / Task Pattern:** Cutting an Apprentice release (`rX.Y.Z`), graduating a wave/feature, updating published benchmark or quota numbers, or syncing external distribution surfaces
- **Ordered Execution Procedure:**
  1. **Consult Ledger First**: Read [`Apprentice_Release_Sync_Ledger.md`](Apprentice_Release_Sync_Ledger.md) so zero internal, memory, or external surfaces are missed.
  2. **Version & Packaging Parity**: Bump canonical version in `plugin/plugin.json` (and `_FALLBACK_VERSION` in `apprentice/__init__.py`), keep `pyproject.toml` dynamic, sync `server.json` (`version` + `packages[0].version`), update `SKILL.md` header (`<=2300 B`), `AGENTS.md` (`<=800 B`), and `CHANGELOG.md` (`Upgrade Impact` table).
  3. **Metrics & Anti-Drift Gate**: Update `benchmarks/PUBLISHED_METRICS.json` (moving retired numbers into `superseded_stale_tokens`), refresh `README.md`, `APPRENTICE_START_HERE.md`, `APPRENTICE_GPU_OPTIMIZATION_GUIDE.md`, `docs/*.md`, `benchmarks/README.md`, and baked `docs/images/*.svg` (+ re-render `apprentice_hero_card.png` via `rsvg-convert` if KPIs changed).
  4. **Local Verification & Client Sync**: Run `python3 -B benchmarks/benchmark_suite.py verify-seal`, `python3 -B scripts/check_metrics_drift.py`, full offline `unittest` suite (`>=488` tests), and `python3 -B scripts/install.py --sync-installed`.
  5. **Publish & Distribute**: Push `main` and publish GitHub Release `rX.Y.Z` (auto-triggers `.github/workflows/publish-pypi.yml` PyPI Trusted Publisher OIDC workflow — zero local tokens). Refresh GitHub About/Topics/Social Preview PNG if KPIs changed, and update external registry/directory layers (`server.json` → Official MCP Registry, Smithery, Glama, PulseMCP, Awesome Lists, Discord/social exports) per the ledger.
  6. **Memory Closure**: Update [`Apprentice_Software.md`](Apprentice_Software.md) (explicitly tagging superseded baselines `(Historical rX.Y.Z)`), stamp **Last Synced** dates across all 3 tables in [`Apprentice_Release_Sync_Ledger.md`](Apprentice_Release_Sync_Ledger.md), and verify FTS5 re-index via `homunculus_memory`.
- **Verification Gate:** `verify-seal` PASS + `check_metrics_drift.py` PASS (`0` stale tokens across all tracked docs/SVGs) + full offline `unittest` PASS + `install.py --sync-installed` OK + PyPI Trusted Publisher CI green + `Apprentice_Release_Sync_Ledger.md` stamped (`0` stale external/memory pointers).
