---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
note_type: "procedural_playbooks"
authoritative: false
last_synced: "2026-11-28"
---

# Apprentice — Procedural Engineering Playbooks (`PB-xx`)

> **Portable Procedural Memory (`entity: Alchemical-3D` | `authoritative: false`)**: Stores verified, multi-step **"How to Execute"** engineering workflows (`Trigger / Task Pattern -> Ordered Execution Steps -> Verification Gate`) for `Apprentice` and its `Alchemical-3D` ecosystem companions. Playbooks are indexed as 1-line `[PLAYBOOK]` radar capsules in `<Entity>_memory_index.json` (`0` Turn-1 token overhead) and expanded on demand via `sync_memory.py --project Apprentice --playbook-id <PB-xx>`. Quantitative hardware/software specifications must still be verified against primary repository sources via `verify_claims.py`.

---

## 1. Procedural Playbooks Ledger (`Trigger -> Ordered Procedure -> Verification Gate`)

| ID | Tier | Date | Trigger / Task Pattern | Verification Gate | Target Files / Anchor |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `PB-01` | `TIER2` | `2026-11-27` | Evaluating Apprentice code/routing changes, new local models, or quant swaps for regressions or... | verify-seal PASS + regression_gate PASS (VRF >=99%, bug recall/specificity/draft pass within 5pp, 0 new truncations... | `benchmarks/README.md` ([`Apprentice.md`](Apprentice.md)), `benchmarks/benchmark_suite.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `benchmarks/compare_runs.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `benchmarks/BASELINE_SEAL.json` ([`Apprentice_Software.md`](Apprentice_Software.md)) |
| `PB-02` | `TIER2` | `2026-11-28` | Validating Apprentice scheduling, routing, concurrency, hook, or backend changes before live deployment or... | 0 unit/red-team failures, 0 soak anomalies, 0 slot leaks, flat RSS, _jobs<=64, live repo git status clean... | `benchmarks/benchmark_suite.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/core.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/sprint.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/hook.py` ([`Apprentice_Software.md`](Apprentice_Software.md)) |

### `PB-01` [TIER2] — Evaluating Apprentice code/routing changes, new local models, or quant swaps for regressions or... (`2026-11-27`)
- **Scope:** `apprentice:baseline_benchmark`
- **Trigger / Task Pattern:** Evaluating Apprentice code/routing changes, new local models, or quant swaps for regressions or head-to-head performance
- **Ordered Execution Procedure:** 1. Verify seal integrity: python3 -B benchmarks/benchmark_suite.py verify-seal (NEVER edit benchmarks/ scripts or fixtures without express user approval). 2. Confirm LM Studio has target model loaded at 49,152 ctx, 2 parallel slots, max GPU offload, Flash Attention ON, f16 K/V cache (q8_0 fallback only if tight VRAM requires ~0.6 GiB headroom), enableThinking=false, with Apprentice GPU OFF to avoid slot contention. 3. Single-run regression: run python3 -B benchmarks/benchmark_suite.py run --charts (auto-compares against previous.json, or pass --baseline <golden.json> --fail-on-regression). 4. Two-model H2H: run --no-compare --no-update-latest --out results/runA.json for Model A and results/runB.json for Model B, then python3 -B benchmarks/benchmark_suite.py compare results/runA.json results/runB.json --charts. 5. Visually inspect rendered 2400px PNG charts and review regression_gate status + flat % relative performance.
- **Verification Gate:** verify-seal PASS + regression_gate PASS (VRF >=99%, bug recall/specificity/draft pass within 5pp, 0 new truncations, ISO04/DR04/DR06 safety gates PASS, Operational 4-Cat Composite >= -10%) (benchmarks/README.md, benchmarks/benchmark_suite.py, benchmarks/compare_runs.py, benchmarks/BASELINE_SEAL.json). (`benchmarks/README.md` ([`Apprentice.md`](Apprentice.md)), `benchmarks/benchmark_suite.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `benchmarks/compare_runs.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `benchmarks/BASELINE_SEAL.json` ([`Apprentice_Software.md`](Apprentice_Software.md))).

### `PB-02` [TIER2] — 6-Tier Verification, CoW Sandboxing, Live HW A/B & 30-Min Clean-Room Endurance Soak (`2026-11-28`)
- **Scope:** `apprentice:verification_soak`
- **Trigger / Task Pattern:** Validating Apprentice scheduling, routing, concurrency, hook, or backend changes before live deployment or after workstation rebuild
- **Ordered Execution Procedure:** 1. Tier 0 Offline Unit Suite: run isolated APPRENTICE_CACHE_DIR & TMPDIR python3 -B -m unittest discover -s tests -p test_*.py (>=163 tests OK). 2. Tier 1 Sealed Baseline: verify-seal then run benchmarks/benchmark_suite.py run --baseline <golden.json> --charts --fail-on-regression with IDE GPU OFF (PB-01). 3. Tier 2 Isolated CoW + Faults: run sandbox_runner.py --mode dry-run --faults or standalone /tmp CoW patch harness applying exact hunks directly onto clean HEAD with 0 removed-feature residue, checking locked SHAs, LOC <=10500L, contract <=1180B, full unit suite & adversarial RT-* assertions. 4. Tier 3 Physics Simulator: calibrate against live probes (<=6% error) to cross-cut extended 60/140-turn quota & latency, NEVER trusting simulator concurrency throttling without silicon proof. 5. Tier 4 Live HW Multi-Arm A/B & Paired Cold-Agent E2E: run back-to-back CoW arms on live GPU for decode-heavy prompts, or agy -p Stock vs Plugin zero-coaching runs measuring WTok(5x) & rubrics. 6. Tier 5 >=30-Min Clean-Room Soak: execute W1-W7 waves with per-round KV salt, upfront-asserted dirty-PR defects, <=4KB tier_s.py mixed fanout, live 2-slot saturation, /compact hook storm, fault injection, thermal cycle buckets & unconditional /tmp cleanup.
- **Verification Gate:** 0 unit/red-team failures, 0 soak anomalies, 0 slot leaks, flat RSS, _jobs<=64, live repo git status clean, verify_claims.py 0 unbacked claims, audit_data_boundary.py BOUNDARY_CLEAN, audit_portability.py 0 violations (`benchmarks/benchmark_suite.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/core.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/sprint.py` ([`Apprentice_Software.md`](Apprentice_Software.md)), `apprentice/hook.py` ([`Apprentice_Software.md`](Apprentice_Software.md))).
