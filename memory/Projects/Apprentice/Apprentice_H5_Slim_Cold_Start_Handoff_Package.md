---
title: "Apprentice v5 — H5-Slim Cold-Start Handoff Package & Benchmarking Construct Guide"
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
note_type: "handoff_package"
authoritative: false
status: "READY_FOR_DEPLOYMENT_DISCUSSION"
last_synced: "2026-11-28"
---

# Apprentice v5 (`H5-Slim`) — Complete Workstation Rebuild Cold-Start Handoff Package & Benchmarking Construct Guide

> [!IMPORTANT]
> **Cold-Start Self-Sufficiency Contract**: This document is designed so a **brand-new, clean Antigravity AI session** with zero prior conversation transcript or scratch directory can resume development immediately after a full workstation rebuild. It captures: (1) goals, priority law, and exact repository state, (2) the full chronological engineering archaeology explaining *how* and *why* we arrived at **`H5-Slim`**, (3) the complete verbatim Six-Stage Atomic Deployment Blueprint + `16`-test Red-Team suite (`RT-01`–`RT-22`), (4) our General Construct Guide for all `6` layers of benchmarking, simulation, sandboxing, and endurance testing, and (5) the workstation rebuild backup, re-installation, and copy-paste cold-start kickoff kit.
>
> **Companion Vault Notes (`entity: Alchemical-3D`)**: [`Apprentice.md`](Apprentice.md) · [`Apprentice_Software.md`](Apprentice_Software.md) · [`Apprentice_Lessons_Learned.md`](Apprentice_Lessons_Learned.md) · [`Apprentice_Playbooks.md`](Apprentice_Playbooks.md) · [`Alchemical-3D_Tasks.md`](../../Tasks/Alchemical-3D_Tasks.md)

---

## 1. Mission, Priority Law, Exact Junction State & Hard Guardrails

### 1.1 Governing Goals & Engineering Law (`LL-27`)
- **Apprentice 4 Core Goals** (strict priority order):
  1. **Reduce Cloud Quota Usage** (highest priority: quota efficiency with speed gains — **never** speed at the cost of quota efficiency).
  2. **Provide Accuracy Support** (`<1 ms` deterministic line-anchor & verbatim quote grounding, AST/smoke validation).
  3. **Help Models With Simple Tasks** (`0-GPU` deterministic `extract`/`outline`/`sieve`/`slice`/CPU checks + bounded `30–80 L` drafting).
  4. **Operate in Parallel (Agile-Sprint Architecture)** (non-blocking async overlap so local GPU acts as a co-processor rather than a synchronous stall wall).
- **Priority Law (`LL-27`)**: `1. Accuracy & Truth > 2. Simplicity = Portability > 3. Efficiency > 4. Speed` (Data Safety locked; pure Python `3.10+` stdlib zero-venv drop-in; *"sometimes the best hardening fix is to simply remove the feature"*).

### 1.2 Exact Live Junction State (`2026-11-28`)
- **Live Repository (`<REPO_ROOT>`, `../../Alchemical3D/Apprentice`)**: **100% clean, unmodified baseline** at **`main @ 9d9b1e7`** (tag `v5.0.0`, pushed to `origin/main`; `git status --short` empty; `10,344 / 10,500 L` recursive prod LOC).
- **Current Milestone**: **Phase 0–3 Research, Simulation, Live 3-Arm Hardware A/B, Clean-Room `31.26`-Minute Live GPU Endurance Soak, and Post-Soak Under-Layer Red-Team Hardening are 100% COMPLETE.**
- **Pending Decision / Exact Next Step**: Ready for the **Multi-Step Deployment Discussion** on the **Six-Stage Atomic Rollout (`H5-Slim`)** — confirm alignment, anchor `git tag pre-h5-slim-9d9b1e7`, and review **Stage 1 (`apprentice/sprint.py`)** (or Stages `1–3` together) before making any live edit. **Zero live code has been mutated yet.**

### 1.3 Hard Structural Ceilings & Locked File SHA-256 Manifest (`main @ 9d9b1e7`)

Every stage of `H5-Slim` MUST preserve these hard invariants (`0` exceptions):

| Guardrail / Locked Artifact | Baseline (`9d9b1e7`) | Hardened `H5-Slim` | Hard Ceiling / Rule | Verified SHA-256 (`9d9b1e7`) |
| :--- | :---: | :---: | :--- | :--- |
| **Recursive Prod LOC (`apprentice/` Python modules)** | `10,344 L` | **`10,328 L` (`-16 L`)** | `<= 10,500 L` (`172 L` headroom) | — |
| **MCP Tool Surface** | `4` tools / `24` params | **`4` tools / `24` params** | `<= 4` tools / `<= 26` params | — |
| **Wave 3B Tier-M Inline Contract** | `1,148 B` | **`1,152 B` (`+4 B`)** | `<= 1,180 B` (`28 B` headroom) | — |
| **Multi-Task Aggregate Wire Cap** | `< 9,500 B` | **`8,519 B` (`RT-22`)** | `< 9,500 B` (`per_wire = 7000 // N` locked) | — |
| **`plugin/rules/AGENTS.md`** | `8 L`, `789 B` | **UNTOUCHED (`789 B`)** | `<= 800 B` permanent (`11 B` free) | `e3da8f8fa50017e59b7f9a01c4c8aa9292cdb816db024946d4256483e7d43627` |
| **`plugin/skills/apprentice/SKILL.md`** | `22 L`, `2,296 B` | **UNTOUCHED (`2,296 B`)** | `<= 2,300 B` Wave 3B (`4 B` free) | `1f646066c3cd8e850a99115f5812959a5617f0ec27576eb8ecf2b283c07bd2f9` |
| **`apprentice/tiers/tier_s.py`** | `46 L`, `3,215 B` | **UNTOUCHED (`46 L`)** | Frozen until dedicated Tier-S sprint | `c112741d221ed596dc6460d5b869b0e806727f2d9d99ec3fcdd1b3d3b694fb93` |
| **`apprentice/backends.py`** | `1,008 L`, `50,953 B` | **UNTOUCHED** | Zero SSE / backend-adapter churn | `423d19876a637dda68bfa158d1c77bcd06a73a35632cc48f4bd4beacd27923c5` |
| **`benchmarks/BASELINE_SEAL.json`** | `54 L`, `2,057 B` | **UNTOUCHED** | Immutable baseline (`LL-23`, `11` sealed files) | `8586d62c3a6bbf1015eaf52efffab0364c9a91b45b467410bd341c32520d6317` |
| **`SprintManager.acquire_gpu_batch()`** | `sprint.py#L259-L308` | **UNTOUCHED** | Zero lock-loop timer/LRU modifications | — |
| **Wave 4 (`read.map`, `draft.large`, `deep`)** | `wave_disabled` | **SEALED FAIL-CLOSED** | Remains Wave-4 gated (`0` probes) | — |

---

## 2. How & Why We Are at This Junction (Complete Engineering Archaeology)

Understanding **why** `H5-Slim` took its exact final shape prevents any fresh session from re-litigating dead ends or accidentally re-introducing complexity we already disproved on real hardware.

### Act 1 — Forensic GPU Under-Utilization Audit (`141` Live Turns · `268` Events · `821` Lifetime)
The investigation began with an empirical observation: during long real-world development sessions, `0-GPU` deterministic tools fired heavily, yet the local Tier-M GPU (`gemma-4-26b-a4b-it-ud`, `2` slots) was barely engaged outside benchmarks. Full transcript + telemetry forensics proved:
- Across `141` user turns (`1,789` planner steps; `100` turns with GPU `ON`) and `268` live Apprentice events: **`254` calls (`94.8%`, `18.951s` CPU)** ran `0-GPU` (`194` `slice` = `72.4%`, `52` `extract` = `19.4%`, `5` `outline`/`sieve` = `1.9%`, `1` `review:tests` = `0.4%`), and only **`14` calls (`5.2%`, `123.279s` GPU)** hit the GPU (`10` `review:gpu_multifile`, `3` `read:answer`, `2` `review:gpu_1file`, `1` `read:tasks`, **`0` `apprentice_draft`** despite `29` on-disk `30–80 L` scratch scripts, and **`0` `async_job=True`**) saving **`+7,718,120` net tokens**.
- Across `821` lifetime telemetry events, `async_job=True` had fired **`1` time (`0.12%`)** — inside a benchmark only.
- **Seven Interlocking Root Causes (`RC-1`–`RC-7`)** linked GPU under-utilization directly to Async Scheduling weakness:
  1. **`RC-1` (Sync Blocking Wall)**: GPU tools defaulted to blocking synchronous execution while `0-GPU` tools returned in milliseconds.
  2. **`RC-2` (Wave-3A/3B Prompt Drift)**: Wave 2's async overlap coaching in `tier_m.py` / `tier_l.py` was accidentally dropped in Wave 3A/3B, and `capabilities.py#L370` shrank async guidance to a deterrent (`"async_job=True only when overlapping"`).
  3. **`RC-3` (Intra-Turn Completion Blindspot)**: `hook.py#L451-L454` `[APPRENTICE READY]` only fired on `PreInvocation` (the *next* user message); inside a `10–40`-step autonomous turn, finished background jobs had zero notification channel.
  4. **`RC-4` (Cold Prefill Collision Physics)**: Under `kv_unified=True` on RDNA4 (`gfx1201`), simultaneous `2x17K` cold prefills ran `19.20s` vs `17.23s` serial (`+11.4%` slower) and stalled warm Slot-0 decode `7.5x` (`86 -> 13.2 tok/s`).
  5. **`RC-5` (Async Draft `35.0s` Clamp & Hook Draft Misfires)**: `draft_engine.py#L226-L236` clamped `gpu_slot(timeout_s=...)` to `<= 35.0s` even when `is_async=True` (`180.0s` budget), while `hook.py#L182-L196` `_is_substantial_draft()` had no upper line cap and fired false nudges on `/brain/` scratch scripts.
  6. **`RC-6` (`0-GPU` Counter Wipe & Sync Second-Eyes)**: `apprentice/hook.py#L488` reset `missed_drafts` to `0` whenever ANY `0-GPU` read ran (`delta["apprentice_used"]`), and `apprentice/hook.py#L536` `[APPRENTICE SECOND-EYES]` suggested blocking sync `apprentice_review(focus='gpu')` instead of `async_job=True` alongside tests.
  7. **`RC-7` (`N5` Byte-Blind Sync Batch Trap)**: `apprentice/core.py#L793-L798` checked only `len(gpu_indices) <= eff_slots` (blind to raw bytes), letting `184,800 B` across `2` sync tasks hit the `65.0s` sync timeout (`65.08s` in Mode-2 Neon `N5` -> `427.68s` total wall after `25` fallback slices).

### Act 2 — Solving the Container (`43.5%` / `43.8%`) vs Real-World (`5.2%` / `0%` / `0.68%`) Gap
Before designing any fix, we audited why container tests (`Day2Day R2: 10/23 = 43.5%`, `Suite A: 7/16 = 43.8%`) picked up Tier-M GPU cleanly while live sessions and Mode-2 Neon (`1/43 = 2.3%`) collapsed:
1. **Cause #1 — Mode 1 (`ask_first`) vs Mode 2 (`0-GPU` Turn-1 Satisficing)**: Container benchmarks that hit `43.5%`/`43.8%` ran Mode 1 (`action="on"` delivered the full GPU contract on Turn 1). Under Mode 2, `0-GPU` Turn-1 signatures let hosts finish `N2` (Draft+Review) and `N4` (Dirty PR) without pausing to ask `"Engage local GPU?"`.
2. **Cause #2 — Live-Only Context Compaction (`/compact`) Contract Amnesia (CRITICAL DISCOVERY)**: Container tests ran `3–10` turns and never hit `/compact` (`CHECKPOINT`). Live sessions hit `10` checkpoints between `T65–T141`. Immediately after `/compact` at `T97`, **`E3` (`T96–T125`) dropped to `0 / 0` (`0.0%`) MCP calls for `30` straight turns** (`176` native reads), and after Mode 2 installed + `/compact` at `T125`, **`E4` (`T126–T141`) restored `147` `0-GPU` calls yet GPU collapsed to `1 / 148` (`0.68%`)** — because `apprentice/hook.py#L526-L527` `[COMPACTION RE-SYNC]` emitted zero tool signatures and zero async coaching!
3. **Cause #3 — Cold Unfamiliar Repo Audits vs Hot Iterative Editing**: Containers started cold on unfamiliar codebases (`<=80 L` new tests); live work was iterative editing (`194` `slice` reads = `72.4%`, `>95 L` files, `29` out-of-repo scratch scripts).
4. **Cause #4 — Sync Blocking Wall**: Without non-blocking async scheduling first, asking hosts to engage GPU synchronously regresses speed. **Strategic lock: Async Engine FIRST, Hook/Compaction SECOND, Mode-2 opt-in calibration LAST (data-gated).**

All `10 / 10` defects (`REPRO_01`–`REPRO_10`) were independently reproduced on unmodified `9d9b1e7` (`0.02 ms` concurrent slot entry, `119 L` zero-caller dead code `submit_batch` `105 L` + `try_acquire_gpu_slot` `14 L`, `35.0s` async draft clamp, fresh per-file multi-file review `t0` reset, `184,800 B` sync `N5` partial, `101` retained collected `_jobs`, `false_positive_brain_450L=True`, `missed_drafts 1 -> 0` wipe).

### Act 3 — Simplicity-First Cross-Cut: 10-Stage Plan (`M2`) × Simplistic Open-Slot (`M1`) -> `H5` Middle Ground
After building a verified 10-stage plan (`18 / 18` isolated/cumulative CoW PASS, `2,934 / 2,934` unittest runs, `10,335 L` / `-9 L`), the user challenged whether the design was over-engineered compared to a radically simple model:
> **`M1` Simplistic Principle**: *"Is this task GPU efficient? (Yes) -> Does the GPU have an open slot? (Yes) -> Offload to GPU."*

We sandboxed **8 architectures (`M0, M1, M2, H1–H5`) across 12 workloads (`W01–W12`, including 60-turn and 140-turn sessions with `/compact`, drift, and busy bursts)**:
- **Where Simple (`M1`) Beat Detailed (`M2`)**: When both GPU slots were occupied by async background jobs and a foreground targeted `mode="auto"` read arrived (`W04`), `M2` **blocked `15.0s`** and returned an empty `status="busy"` error (`18,500` wasted cloud fallback tokens). Checking `mgr.open_slots()` first (`M1`) answered in **`0.003s`** via `0-GPU extract` with **`0` wasted tokens**!
- **Where Detailed (`M2`) Beat Simple (`M1`)**: Pure `M1` suffered `5` failures and **`1,623,761` wasted cloud tokens** across `W09`/`W10` because it lacked `/compact` contract recovery, `>80 KB` sync batch protection (`46,200` tok), guarded busy fallback (naive `M1` downgraded untargeted conceptual reads to bare outlines [`14,000` tok] and leaked empty extracts on vocab mismatches `RT-04b`), and Track-A concurrency fixes.
- **Middle Ground (`H5-OpenSlot-Adaptive`)**: Combined `M1`'s hardened Open-Slot Fastpath + Zero-Loss Busy Fallback with `M2`'s lean async core & `/compact` recap (`0` failures, `0` wasted tokens, `180 / 180` CoW PASS).

### Act 4 — Live RX 9070 XT 3-Arm Hardware A/B Breakthrough: Why `WarmLRU` AND `ColdCap` Were Permanently Deleted (`H5` -> `H5-Slim`)
During an initial 30-minute soak, we noticed `cold_core_py` taking `~30s` under `H5`'s cold single-call `chunk_workers=1` cap (`ColdCap`). We ran a controlled **Live RX 9070 XT 3-Arm Hardware A/B** directly on real cold & warm `apprentice/core.py` (`92,727 B`) (`gemma-4-26b-a4b-it-ud`, `Tier M`, `f16` KV, `49,152` ctx, `2` slots):

| Live Silicon Arm | Prod LOC | `cold_core_p0` | `warm_core_p0_q2` | `cold_core_p4` | Combined `3`-Probe Total | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`ArmA_H5_ColdCap`** (`_recent_heavy_keys` `chunk_workers=1`) | `10,338 L` | `31.44s` | `25.64s` | `31.1s` | `88.18s` | **REJECTED** (serialized decode hurt!) |
| **`ArmB_H5_Slim_NoColdCap`** (**Pure 2-slot parallel, `0` prefill state**) | **`10,317 L`** | **`21.86s`** | **`18.08s`** | **`23.9s`** | **`63.84s`** | **WINNER (`-27.6%` vs `ArmA`, `-29.1%` vs `ArmC`)** |
| **`ArmC_M2_WarmLRU`** (`Option 2A-WarmLRU` prefill stagger) | `10,335 L` | `33.71s` | `26.52s` | `29.8s` | `90.03s` | **REJECTED** (stagger hurt decode!) |

**Root-Cause Physics Discovery**: Synthetic short-output `220`-token probes were prefill-dominated (`19.20s` vs `17.23s`), so the simulator favored serializing/staggering prefills. **Real multi-chunk Arch-C span extraction on `core.py` (`92,727 B`) is DECODE-HEAVY (`15–23` cited anchors across chunks)**, so running both GPU slots in parallel (`chunk_workers=2`) drastically beats serializing or staggering! Applying the user's principle (*"sometimes the best hardening fix is to simply remove the feature"*), we **permanently deleted BOTH `Option 2A-WarmLRU` AND `H5 ColdCap` (`_recent_heavy_keys`)**, eliminating ALL stateful prefill-throttle heuristics and keeping `acquire_gpu_batch()` and `backends.py` 100% untouched.

### Act 5 — Clean-Room `31.26`-Minute Endurance Soak & Post-Soak Deep Red-Teaming (`RT-19`–`RT-22`)
To prove zero preserved-context masking and zero removed-feature scaffolding, we applied standalone **`H5-Slim`** directly onto unmodified `main @ 9d9b1e7` (`10,316 L`, `-28 L`) and ran a **`31.26`-minute (`1,875.77s`) unmasked live RX 9070 XT soak** (`19` rounds, `482` events):
- **Key Unmasked Proof**: Fresh KV-busting comment salt on `core.py` every round; upfront-asserted real dirty-PR defects on `safety.py#L79` + `planner.py#L74` driving real GPU reviews both async (`19/19`, `3.9586s` avg, exact `2` defects, `0` FP) and sync (`19/19`, `3.2052s` avg, `3.6475s` max); real `<=4KB` mixed `3`-task fanout with `tier_s.py` (`3,215 B`, `7.3659s`, `['slice', 'answer', 'answer']`); live `W3` saturation `19/19` + `RT-04a` fastpath `19/19` (`0.0353s`); `RT-04b` vocab mismatch -> GPU `19/19` (`13.342s`); `RT-02` `git_diff` -> GPU `19/19` (`4.0374s`); `W4 N5 >80 KB` guard (`0.0025s`) -> async (`6.7031s`, `76/76`); `W5b` alternating odd fastpath (`10/10`, `0.0151s`) & even untargeted conceptual `RT-03` (`9/9` GPU `answer`, `22.367s` = `4.777s` wait + `17.591s` GPU, `72/72`, `18/18` inline `ready_jobs`); `W6` `RT-18` & `/compact` hook `19/19`; `W7` faults & leak checks `19/19`.
- **Headline Soak Receipts**: **`57.2%` GPU share** (`199` GPU calls / `1,771.3s` vs `149` `0-GPU`), **`98.58%` grounding** (`836 / 848` verified, `12` flagged — all `12` in multi-chunk `core.py` [`9`] & `sync_mixed_3task_tiers` [`3`]; `100%` on reviews, `N5`, `W5b`, `RT-02`), **`+5,294,742` net tokens saved**, **`0` anomalies**, flat RSS **`1071.1 MB`** (`0.0 MB` drift), `_jobs <= 64`, `0` slot leaks, matched `6`-round thermal cycles `R01–R06: 95.82s`, `R07–R12: 95.78s`, `R13–R18: 99.0s` (`W4 N5: 6.71s -> 6.75s -> 6.67s`).
- **Post-Soak Line-by-Line Under-Layer Red-Teaming (`4` Real Edge-Case Catches — `RT-19`–`RT-22`)**:
  1. **`RT-19` (`sprint.py`, Stage 3)**: `pop_ready_notifications()` mutated `notified_inline=True` on all completed jobs before returning `ready[:4]`, permanently dropping `#5+` in a burst -> added `if len(ready) >= 4: break` *before* mutation (`paged 4+2=6/6, 0 dropped`).
  2. **`RT-20` (`mcp_stdio.py`, Stage 3)**: Removing redundant `if not (name == "apprentice_runtime" and act == "collect"):` (`-1 L` simpler!) lets partial `collect(job_ids=[j1])` immediately surface unrelated finished `j2` in `ready_jobs` with `0` duplicate on `j1`.
  3. **`RT-21` (`review_critic.py`, Stage 2)**: Sync `run_gpu_multifile_critic` floored `rem_b=max(12.0,...)` without `<10.0s` skip or `gate_wait_s` clamp, risking past-`65.0s` overrun; existing unit tests (`test_wave3a_tier_m_multislot_and_review.py#L1331`, `#L1466`) pass `t0=0.0` -> normalized `batch_t0 = t0 if t0 > 0.0 else gpu_t0`, return clean `status="timeout"` (`partial` aggregate) when `not is_async and rem_raw < 10.0`, and clamp sync `eff_gw = min(gate_wait_s, max(5.0, rem_b - 8.0))` (`is_async=True` unconstrained).
  4. **`RT-22` (`core.py`, Stage 4)**: Forwarded `max_wire_chars=(max_hunk_budget if max_hunk_budget < 4800 else None)` inside both Open-Slot Fastpath and `_busy_zero_loss()` so `tasks=[...]` sub-tasks preserve `per_wire = 7000 // N` (`max_wire_chars=[3500, 3500]`, measured wire **`8,519 B < 9,500 B`**).
- **Final Hardened Clean-Room CoW Verification**: **`179 / 179` PASS** (`163 / 163` existing unit tests in `16.782s` / `17.04s` total + `16 / 16` Red-Team & invariant checks), **`10,328 L` (`-16 L` net negative, `172 L` headroom to `10,500 L`)**, `contract_3b_m = 1,152 B <= 1,180 B`, all `5` locked SHAs unchanged.

### 2.6 Graveyard of Abandoned Approaches (DO NOT RE-INVENT)

| Rejected Concept / Mistake | Empirical Disproof Receipt | Permanent Rule |
| :--- | :--- | :--- |
| **`Option 2A-WarmLRU`** (prefill stagger / `_warm_prefixes`) | Live RX 9070 XT 3-Arm A/B: `90.03s` (`+42 L` in `acquire_gpu_batch`) vs `H5-Slim` `63.84s` (`-29.1%`). | **Never re-add.** Real multi-chunk Arch-C is decode-heavy. |
| **`H5 ColdCap`** (`_recent_heavy_keys` `chunk_workers=1`) | Live RX 9070 XT 3-Arm A/B: `88.18s` (`10,338 L`) vs `H5-Slim` `63.84s` (`-27.6%`). | **Never re-add.** Keep unthrottled 2-slot parallel decode. |
| **`Option 2C` SSE `stream=True` TTFT Gate** | High 4-backend complexity (`backends.py` churn); buys `0.00s` on 8/9 scenarios (`1.60s` partial-KV edge). | **Keep deferred** unless live post-deploy data proves a real bottleneck. |
| **`Option 3B` Silent Sync->Async Promotion** | Mutates sync return schema (`results`/`blocks` -> `submitted`), breaking callers. | **Forbidden.** Always fail closed (`handoff_to_cloud` steering `async_job=True`). |
| **`Option 3C` Raising `per_wire` (`4500`)** | Failed `test_wave3a_tier_m_multislot_and_review.py#L1573` (`9,841 B >= 9,500 B`). | **Locked.** Keep `per_wire = max(1800, 7000 // len(prepared))`. |
| **Global `_gate_waiters` LPT Sorting** | Caused `deep=True` jump-ahead starvation (`+59.1%` FG wait in `S7`). | **Locked.** Keep LPT strictly **per-batch**; global gate stays `(priority, seq)` FIFO. |
| **Static Slot Reserve on 2-Slot Tier M** | Forced all async batches to 1 slot (`+11.8%` to `+16.1%` slower than `Dynamic Yield`). | **Never use** static reserve on `<= 2`-slot tiers. |
| **Using `tier_m.py` (`4,659 B`) as `<= 4 KB` Fixture** | Exceeds `MIN_READ_FLOOR_BYTES = 4096` -> routes to GPU, not `0-GPU slice`. | Use **`apprentice/tiers/tier_s.py`** (`3,215 B <= 4,096 B`) for `<= 4 KB` fixtures. |
| **Harmony `gpt-oss-20b` (`reasoning_off=''`)** | Burned `88.5%` completion tokens on reasoning (`35` truncations, `28.4%` recall, `1,018.7s`). | Reject forced-thinking models lacking working `reasoning_off_value`. |

---

## 3. Complete Verbatim Six-Stage Atomic Deployment Blueprint (`H5-Slim`)

### 3.1 Final `H5-Slim` Architecture Flow

```mermaid
flowchart TD
    Req["Incoming Read / Review / Draft Request"] --> Gate{"GPU Eligible & Engaged?"}
    Gate -- "No (<=4KB, exact, log, 0-GPU)" --> CPU0["0-GPU Path (<5ms, 0 GPU slots)"]
    Gate -- "Yes (GPU Eligible)" --> Batch{"Sync tasks>=2 & raw > 80,000 B?"}
    Batch -- "Yes" --> Handoff["Fail-Closed Handoff -> Steer async_job=True"]
    Batch -- "No" --> Mode{"Sync Targeted mode='auto' & No Git Diff?"}
    Mode -- "Yes" --> Open{"open_slots(slot_cap or eff_slots) > 0?"}
    Open -- "No (All Slots Occupied)" --> TryCPU["Try 0-GPU Extract (max_wire_chars=per_wire)"]
    TryCPU -- "Non-Empty Blocks" --> FastWin["Return Verbatim Blocks (gpu_busy_0gpu_fastpath)"]
    TryCPU -- "0 Matches (RT-04b Vocab Miss)" --> GPULane["Fall Through to Priority-0 GPU Queue"]
    Open -- "Yes (Slot Open)" --> GPULane
    Mode -- "No (Async, Conceptual, Explicit Answer, Git Diff)" --> GPULane
    GPULane --> LPT["Per-Batch Descending LPT Dispatch (Global Gate Stays Priority-FIFO)"]
    LPT --> Par2["Unthrottled Multi-Slot Decode (2 Slots Tier M, 0 Prefill Throttle)"]
    Par2 --> Busy{"Busy on mode='auto' & No Git Diff?"}
    Busy -- "Yes (Serial early_resp OR Parallel 0 Done)" --> ZLoss["_busy_zero_loss (extract/outline + per_wire)"]
    Busy -- "No (OK)" --> Beacon["Post-Slim 1-Shot ready_jobs Beacon (<=4/call, RT-18/19/20)"]
```

### 3.2 Atomic Rollout & Clean Rollback Protocol
1. **Anchor Clean Rollback Tag First** (after verifying `git status --short` is empty at `9d9b1e7`):
   ```bash
   git -C <REPO_ROOT> tag pre-h5-slim-9d9b1e7
   ```
2. **One Atomic Commit Per Stage (`Stages 1–6`)**:
   - Review diff with user -> apply exact stage hunks -> port that stage's `RT-*` assertions into `tests/` -> run `python3 -B -m unittest discover -s tests -p "test_*.py"` (`>= 163` tests PASS) -> verify locked file SHAs & LOC ceiling -> commit cleanly (`git revert <sha>` reverses any single stage cleanly with zero cascade!).
   - **Never `git push`** or mutate remotes without explicit current-turn user approval.
   - Run `pre-commit-gate` (`audit_data_boundary.py`, `audit_portability.py`, `audit_memory_hygiene.py`, `sync_memory.py --audit`, `bash install.sh --client antigravity` plugin sync) after Stage 6 before release sealing.

### 3.3 Exact Verbatim File-by-File Hunks (All `6` Stages · `-16 L` Net Negative -> `10,328 L`)

| Stage | Target File(s) | Exact LOC Delta | Hardened Invariants Locked |
| :---: | :--- | :---: | :--- |
| **1** | `apprentice/sprint.py` | `-77 L` *(w/ Stage 3)* | Retire `submit_batch` + `try_acquire_gpu_slot` + `FIRST_COMPLETED`; unify `submit()` over `submit_gpu_managed()`; cap collected `_jobs <= 64`; add race-safe `open_slots()` (`RT-17`) & `queue_depth`. |
| **2** | `apprentice/draft_engine.py`, `apprentice/review_critic.py` | `+1 L`, `+10 L` | Async draft `slot_wait_s = min(300.0, rem_budget)` (`RT-09`); multi-file review `batch_t0`, clean `<10.0s` sync skip (`partial`), sync `eff_gw` clamp (`RT-21`). |
| **3** | `apprentice/sprint.py`, `apprentice/mcp_stdio.py` | *(in S1)*, `+3 L` | `notified_inline` + `pop_ready_notifications(exclude_job_id=...)` with pre-mutation `>= 4` break (`RT-18`, `RT-19`); post-slim unconditional `ready_jobs` attach (`RT-20`, partial `collect` support). |
| **4** | `apprentice/core.py` | `+30 L` *(w/ Stage 5)* | Hardened Open-Slot Fastpath (`RT-04a/b`, `RT-15`, `RT-22`) + unified `_busy_zero_loss()` on serial `early_resp` & parallel busy (`RT-02`, `RT-03`, `RT-05`, `RT-22`). |
| **5** | `apprentice/core.py` | *(in S4)* | Per-batch descending LPT in `_exec_arch_c_chunk_batch` & `_run_read_tasks_fanout`; fail-closed `> 80,000 B` sync multi-task guard (`RT-10`). |
| **6** | `apprentice/hook.py`, `apprentice/tiers/tier_m.py`, `apprentice/tiers/tier_l.py`, `apprentice/capabilities.py` | `+15 L`, `+1 L`, `+1 L`, `+0 L` | `_is_substantial_draft` `<= 95 L` & exclude `/.gemini/`/`/brain/`; separate `delta["draft_used"]`; async `SECOND-EYES`; DRY `_build_compaction_recap()`; Wave-3B async coaching (`contract_3b_m = 1,152 B`). *(Optional `+0 L` note: check `hook.py#L454` & `#L548` `newly_done[:4]` burst parity during Stage 6 review.)* |

#### Stage 1 & Stage 3 Exact Hunks — `apprentice/sprint.py`
1. **Line `5` (drop unused `FIRST_COMPLETED`)**:
   ```python
   # BEFORE (apprentice/sprint.py#L5):
   from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
   # AFTER:
   from concurrent.futures import Future, ThreadPoolExecutor, wait
   ```
2. **Lines `25–26` (`SprintJob`, Stage 3 field)**:
   ```python
   # BEFORE:
       status: str = "running"  # queued | running | done | error
       collected: bool = False
   # AFTER:
       status: str = "running"  # queued | running | done | error
       collected: bool = False
       notified_inline: bool = False
   ```
3. **After `active_slots()` (add race-safe `open_slots()` — `RT-17` intentionally ignores `_proc_lock_acquiring`)**:
   ```python
       def active_slots(self) -> int:
           with self._gate_cond:
               return 1 if self._deep_active else self._active_slots

       def open_slots(self, max_slots: int = 1) -> int:
           """Non-blocking open GPU slot count (<0.01ms): 0 when deep or all slots occupied."""
           cap = max(1, int(max_slots))
           with self._gate_cond:
               return 0 if self._deep_active else max(0, cap - self._active_slots)
   ```
4. **`apprentice/sprint.py#L310-L323`**: Delete dead `def try_acquire_gpu_slot(...)` (`14 L`, `0` callers).
5. **Lines `363–496`**: Replace `def submit_batch(...)` (`105 L`, `0` callers) + `def submit(...)` + `def submit_gpu_managed(...)` up to `def submit_cpu(` with unified `submit()` + `submit_gpu_managed()`:
   ```python
       def submit(
           self, kind: str, fn: Callable[[], dict[str, Any]], *, max_slots: int = 2, exclusive: bool = False, gate_timeout_s: float = 300.0,
       ) -> dict[str, Any]:
           """Compatibility wrapper over submit_gpu_managed() with per-call gpu_slot permit & busy telemetry."""
           def _guarded() -> dict[str, Any]:
               with self.gpu_slot(priority=1, is_deep=exclusive, timeout_s=gate_timeout_s, max_slots=max_slots) as (ok, owner):
                   if not ok:
                       record_telemetry_event({"tool": kind.split("[", 1)[0], "status": "busy", "deep": exclusive})
                       return {"status": "busy", "error": f"GPU gate busy ({owner})", "retry_hint": "Retry when GPU is idle or collect active jobs."}
                   return fn()

           res = self.submit_gpu_managed(kind, _guarded, max_slots=(1 if exclusive else max_slots))
           res["exclusive"] = bool(exclusive)
           return res

       def submit_gpu_managed(
           self, kind: str, fn: Callable[[], dict[str, Any]], *, max_slots: int = 1,
       ) -> dict[str, Any]:
           """Submit an async GPU job whose body acquires `gpu_slot()` per chunk while tracked for lifecycle safety."""
           jid = f"SPR-{uuid.uuid4().hex[:8]}"
           jb = SprintJob(job_id=jid, kind=kind, submitted_at=time.time(), future=Future(), status="queued")
           with self._lock:
               q_depth = sum(1 for j in self._jobs.values() if not j.collected and j.status in {"queued", "running"})
               self._jobs[jid] = jb
           self._sync_active_jobs_file()

           def _worker() -> None:
               with self.track_gpu_job():
                   jb.status = "running"
                   self._sync_active_jobs_file()
                   res = self._run_body(jb, fn)
                   self._sync_active_jobs_file()
               if jb.future is not None and not jb.future.done():
                   jb.future.set_result(res)

           self._pool.submit(_worker)
           cap = max(1, int(max_slots))
           return {
               "status": "submitted", "job_id": jid, "kind": kind, "exclusive": False,
               "max_slots": cap, "queue_depth": q_depth, "open_slots": self.open_slots(cap),
           }
   ```
6. **End of `collect()` (Stage 1 `_jobs <= 64` cap + Stage 3 `RT-19` bounded `pop_ready_notifications()`)**:
   ```python
           with self._lock:
               done_ids = [jid for jid, jb in self._jobs.items() if jb.collected]
               if len(done_ids) > 64:
                   done_ids.sort(key=lambda jid: self._jobs[jid].submitted_at)
                   for old_id in done_ids[:-64]:
                       self._jobs.pop(old_id, None)
           self._sync_active_jobs_file()
           return {"completed_count": len(completed), "pending_count": len(pending), "pending_job_ids": pending, "missing_job_ids": missing, "results": completed}

       def pop_ready_notifications(self, *, exclude_job_id: str | None = None) -> list[dict[str, str]]:
           """1-shot intra-turn completion beacons for newly finished uncollected async jobs (<0.1ms; max 4/call, never drops #5+)."""
           ready: list[dict[str, str]] = []
           with self._lock:
               for jb in self._jobs.values():
                   if len(ready) >= 4:
                       break
                   if exclude_job_id and jb.job_id == exclude_job_id:
                       continue
                   if (not jb.collected) and (not jb.notified_inline) and jb.status in {"done", "error"}:
                       jb.notified_inline = True
                       ready.append({"job_id": jb.job_id, "kind": jb.kind, "status": jb.status})
           return ready
   ```

#### Stage 2 Exact Hunks — `apprentice/draft_engine.py` & `apprentice/review_critic.py`
1. **`apprentice/draft_engine.py#L236` (`RT-09`)**:
   ```python
   # BEFORE:
           with mgr.gpu_slot(priority=(1 if is_async else 0), is_deep=need_excl, timeout_s=min(gate_wait_s, rem_budget), max_slots=eff_slots) as (acq, owner):
   # AFTER:
           slot_wait_s = min(300.0, rem_budget) if is_async else min(gate_wait_s, rem_budget)
           with mgr.gpu_slot(priority=(1 if is_async else 0), is_deep=need_excl, timeout_s=slot_wait_s, max_slots=eff_slots) as (acq, owner):
   ```
2. **`apprentice/review_critic.py#L422-L431` (`RT-21`, preserving `t0=0.0` test compat)**:
   ```python
       def _run_one(item: tuple[str, Path, list[str], int, set[int]]) -> dict[str, Any]:
           rel, fpath, d_lines, d_bytes, chg = item
           batch_t0 = t0 if t0 > 0.0 else gpu_t0
           rem_raw = sync_budget_s - (time.perf_counter() - batch_t0)
           if not is_async and rem_raw < 10.0:
               return {
                   "status": "timeout", "wave": wave, "tier": prof.tier, "model_id": prof.model_id,
                   "all_passed": bool(cpu_checks.get("ok")), "cpu_checks": cpu_checks,
                   "gpu_review": {"status": "timeout", "file": rel, "error": f"Sync review budget ({sync_budget_s:.0f}s) exhausted before `{rel}`.", "findings": []},
               }
           rem_b = max(12.0, rem_raw)
           eff_gw = min(gate_wait_s, max(5.0, rem_b - 8.0)) if not is_async else gate_wait_s
           return run_gpu_1file_critic(
               prof=prof, repo_root=repo_root, target_path=fpath, target_rel=rel,
               diff_lines=d_lines, diff_bytes=d_bytes, changed_lines=chg,
               cpu_checks=cpu_checks, alerts=alerts, wave=wave, is_async=is_async,
               t0=batch_t0, sync_budget_s=rem_b, error_only=error_only,
               chat_fn=chat_fn, mgr=mgr, gate_wait_s=eff_gw,
               max_slots=slots, workers=slots, emit_telemetry=False,
           )
   ```

#### Stage 3 Exact Hunk — `apprentice/mcp_stdio.py#L119-L121` (`RT-18` & `RT-20`)
```python
    if completed_work and "ledger" not in out:
        out["ledger"] = _inline_conv_ledger(sid)
    ready_jobs = get_sprint_manager().pop_ready_notifications(exclude_job_id=out.get("job_id"))
    if ready_jobs:
        out["ready_jobs"] = ready_jobs
    return {"session_id": sid, **out} if "session_id" not in out else out
```

#### Stage 4 & Stage 5 Exact Hunks — `apprentice/core.py`
1. **`apprentice/core.py#L340-L341` (Stage 5 — Per-Batch Descending LPT in `_exec_arch_c_chunk_batch`)**:
   ```python
           lpt_order = sorted(enumerate(active_chunks), key=lambda pair: -int(pair[1].est_tokens))
           with ThreadPoolExecutor(max_workers=chunk_workers, thread_name_prefix="apprentice-ch") as pool:
               by_idx = dict(pool.map(lambda pair: (pair[0], _run_single_chunk(pair[0], pair[1])), lpt_order))
           chunk_results = [by_idx[i] for i in range(len(active_chunks))]
   ```
2. **Lines `518–528` (Stage 4 — Unified `_busy_zero_loss()` guarding serial `early_resp` & parallel busy + `RT-22` `max_wire_chars`)**:
   ```python
       def _busy_zero_loss(owner: Any) -> dict[str, Any] | None:
           if routed_from != "auto" or diff_lines_all:
               return None
           fb_m = "extract" if has_targets else "outline"
           fb_w = max_hunk_budget if max_hunk_budget < 4800 else None
           fb_r = _execute_wave0_read(eff_mode=fb_m, task=("" if fb_m == "outline" else task), context_items=context_items, repo_root=repo_root, emit_telemetry=emit_telemetry, max_wire_chars=fb_w)
           if fb_r.get("status") != "ok":
               return None
           return {**fb_r, "routed_from": "auto", "fallback_from": "answer", "route_reason": "gpu_busy_zero_loss_fallback", "busy_owner": owner}

       if "early_resp" in batch:
           er = batch["early_resp"]
           return (zfb if (er.get("status") == "busy" and (zfb := _busy_zero_loss(er.get("owner"))) is not None) else er)

       elapsed_s = round(time.perf_counter() - t0, 4)
       gpu_elapsed_s = round(min(batch["gpu_elapsed_s"], elapsed_s) if use_parallel else batch["gpu_elapsed_s"], 3)
       if batch["chunks_done"] == 0 and batch["chunks_failed"] > 0:
           if batch["busy_owner"] is not None and not batch["had_timeout"]:
               if (zfb := _busy_zero_loss(batch["busy_owner"])) is not None:
                   return zfb
               return {
                   "status": "busy", "mode": "answer", "wave": wave, "tier": prof.tier, "owner": batch["busy_owner"],
                   "reason": f"Local GPU gate busy ({batch['busy_owner']}); retry shortly or read natively.",
               }
   ```
3. **Lines `699–700` (Stage 4 — Hardened Open-Slot Fastpath with `RT-04b`, `RT-15`, `RT-22`)**:
   ```python
       if (not async_job) and (not is_async_context) and routed_from == "auto" and (not include_git_diff) and has_targets and mgr.open_slots(slot_cap or eff_slots) == 0:
           fp_w = max_hunk_budget if max_hunk_budget < 4800 else None
           fp_resp = _execute_wave0_read(eff_mode="extract", task=task, context_items=context_items, repo_root=repo_root, emit_telemetry=emit_telemetry, max_wire_chars=fp_w)
           if fp_resp.get("status") == "ok" and fp_resp.get("blocks"):
               return {**fp_resp, "routed_from": "auto", "fallback_from": "answer", "route_reason": "gpu_busy_0gpu_fastpath", "tier_attempted": spec.tier}

       # D-2a (2a-Arch-D): Inference-unit (per-chunk) GPU slot + adaptive 1-chunk sync floor + lifecycle job tracking!
       gate_wait_s = _estimate_gate_wait_s(prof, max((c.est_tokens for c in active_chunks), default=2000), out_tokens=350.0)
   ```
4. **Lines `793–798` (Stage 5 — Fail-Closed `> 80,000 B` Sync Multi-Task Guard `RT-10`)**:
   ```python
           if not async_job and len(gpu_indices) >= 2:
               tot_gpu_b = sum(p_f.stat().st_size for gi in gpu_indices for p_f, sl in prepared[gi]["context_items"] if sl is None and p_f.is_file())
               if tot_gpu_b > 80_000:
                   return {
                       "status": "handoff_to_cloud", "capability": "read.tasks", "mode": "tasks", "wave": wave, "tier": prof.tier,
                       "gpu_tasks": len(gpu_indices), "raw_input_bytes": tot_gpu_b,
                       "reason": f"Sync multi-task GPU batch ({tot_gpu_b:,} B > 80KB) risks 65s sync timeout; pass async_job=True or narrow files/#L slices.",
                   }
   ```
5. **`apprentice/core.py#L855-L858` (Stage 5 — Per-Batch Descending LPT in `_run_read_tasks_fanout`)**:
   ```python
                       if gpu_workers > 1:
                           lpt_jobs = sorted(gpu_jobs, key=lambda it: -sum((pf.stat().st_size if pf.is_file() else 0) for pf, _ in it["context_items"]))
                           with ThreadPoolExecutor(max_workers=gpu_workers, thread_name_prefix="apprentice-gpu-t") as gpool:
                               for item, r_gpu in zip(lpt_jobs, gpool.map(_exec_gpu, lpt_jobs)):
                                   results[item["idx"]] = r_gpu
   ```

#### Stage 6 Exact Hunks — `hook.py`, `tier_m.py`, `tier_l.py`, `capabilities.py`
1. **`apprentice/hook.py`**:
   - Import `build_inline_contract` alongside `build_tier_routing_hint` from `.capabilities`.
   - In `_is_substantial_draft()` (`#L182-L196`): exclude `"/.gemini/" in norm or "/brain/" in norm` alongside `"/memory/"`, and enforce `and lns <= 95` on both content and on-disk line checks.
   - In `scan_transcript_delta()`: add `"draft_used": False` to `out`, set `out["draft_used"] = True` when `"draft" in tname`, and change `#L488` `missed_drafts` reset from `delta["apprentice_used"]` to `delta["draft_used"]`.
   - Add DRY `_build_compaction_recap(prof, *, wave)`:
     ```python
     def _build_compaction_recap(prof: ModelProfile | None, *, wave: str) -> str:
         base = _build_routing_hint(prof, wave=wave)
         if wave == "0" or prof is None or prof.state != "ONLINE_READY" or prof.vram_regime == "degraded_offload":
             return base
         tools = build_inline_contract(wave=wave, tier=prof.tier, vram_regime=prof.vram_regime).get("tools") or {}
         sigs = " | ".join(f"{k}: {v}" for k, v in tools.items() if k != "apprentice_runtime")
         return f"{base}\n[CONTRACT RECAP] {sigs} | collect: apprentice_runtime(action='collect')"
     ```
   - At `#L527` (`elif compacted:`): call `_build_compaction_recap(prof, wave=wave)` instead of `_build_routing_hint(prof, wave=wave)`.
   - At `#L536` (`[APPRENTICE SECOND-EYES]`): change `Launch \`apprentice_review(repo=..., focus='gpu')\` before committing.` -> `Launch \`apprentice_review(repo=..., focus='gpu', async_job=True)\` while finishing tests/edits.`
   - *(Optional `+0 L` discussion item during Stage 6)*: Pre-existing v5 `hook.py#L454` and `#L548` update `announced_done` over all `newly_done` even though only `newly_done[:4]` is displayed (`RT-19` sibling pattern); changing `newly_done` -> `newly_done[:4]` at both lines is a `+0 L` clean fix if approved.
2. **`apprentice/tiers/tier_m.py` & `apprentice/tiers/tier_l.py`** (after `if wave in {"3B", "4"}: parts.append("bounded 30-80L \`apprentice_draft\`")`):
   ```python
           parts.append("overlap heavy/multi-file GPU calls via `async_job=True` (collect on `ready_jobs`)")
   ```
3. **`apprentice/capabilities.py#L370`** (keeps `build_inline_contract("3B", "M") = 1,152 B <= 1,180 B`):
   ```python
               "Never double-call one file (no outline/extract+auto) or chase omitted tails. Trust returned blocks & passing draft.validation.smoke without re-reading; overlap heavy/multi-file GPU via async_job=True & collect on ready_jobs.",
   ```

### 3.4 Required Permanent Red-Team & Invariant Assertions (`16` Vectors -> Port to `tests/`)

Port every verified assertion below alongside its stage commit so `H5-Slim` invariants stay permanently regression-locked:

| Check ID | Target Stage | Exact Behavioral Assertion Verified (`16 / 16 PASS`) |
| :--- | :---: | :--- |
| **`RT-01`** | Stage 1/5 | `SprintManager()` has `0` removed-feature attrs/methods (`_recent_heavy_keys`, `_warm_prefixes`, `submit_batch`, `try_acquire_gpu_slot`). |
| **`RT-02`** | Stage 4 | Under full 2-slot saturation, `run_read(..., mode="auto", include_git_diff=True)` NEVER hits `gpu_busy_0gpu_fastpath` or `gpu_busy_zero_loss_fallback` (`status="busy"` on timeout). |
| **`RT-03`** | Stage 4 | Untargeted conceptual `mode="auto"` under saturation skips fastpath and hits `_busy_zero_loss(outline)` on BOTH single-chunk serial `early_resp` (`safety.py`) and multi-chunk parallel (`core.py`). |
| **`RT-04a/b`** | Stage 4 | Targeted `mode="auto"` under saturation hits `gpu_busy_0gpu_fastpath` (`<50 ms`, non-empty `blocks`); vocab mismatch (`xylophone_quantum_flux_budget`) NEVER returns empty fastpath (`falls through`). |
| **`RT-05`** | Stage 4 | Explicit `mode="answer"` under saturation NEVER downgrades to `0-GPU` fastpath or zero-loss fallback (`status="busy", mode="answer"`). |
| **`RT-06/17`** | Stage 1 | `open_slots(2)` returns `1` when `_active_slots=1` AND `_proc_lock_acquiring=True` (ignores `0.2 ms` flock race), and `0` when `_deep_active=True`. |
| **`RT-07/08`** | Stage 1 | Unified `submit(..., exclusive=True)` returns `queue_depth` + `open_slots` + `exclusive=True`; collecting `120` instant jobs retains exactly `64` in `mgr._jobs`. |
| **`RT-09`** | Stage 2 | `execute_bounded_draft(is_async=True, turn_budget_s=240.0)` passes `timeout_s > 180.0` (`240.0s`) to `gpu_slot()`, not the old `35.0s` sync clamp. |
| **`RT-10/15`** | Stage 4/5 | Sync `2`-task `> 80,000 B` returns `handoff_to_cloud` steering `async_job=True`; `2` sibling `<= 80 KB` tasks on idle 2-slot GPU BOTH execute as `["answer", "answer"]` (`open_slots(slot_cap or eff_slots)`). |
| **`RT-12`** | Stage 6 | `build_inline_contract("3B", "M") <= 1,180 B` (`1,152 B`); `_is_substantial_draft` rejects `/.gemini/`/`/brain/` and `120 L`, accepts `70 L` `tests/test_ok.py`; `_build_compaction_recap` contains `[CONTRACT RECAP]`, `async_job=True`, `apprentice_draft:`. |
| **`RT-18`** | Stage 3 | `async_job=True` instant job NEVER includes `ready_jobs` on its own `submitted` reply; next MCP call receives 1-shot beacon; subsequent call receives `0` duplicates. |
| **`RT-19`** | Stage 3 | `6` simultaneously finished uncollected jobs page cleanly across `pop_ready_notifications()` (`4 + 2 = 6/6`, `0` dropped, 3rd call empty). |
| **`RT-20`** | Stage 3 | Partial `collect(job_ids=[j1])` immediately attaches `ready_jobs` for already-finished `j2` with `0` duplicate on `j1`; collecting `[j2]` emits `0` `ready_jobs`. |
| **`RT-21`** | Stage 2 | Sync `run_gpu_multifile_critic` with `rem_raw < 10.0s` makes `0` GPU calls (`status="timeout"`); tight sync (`~18s`) clamps `gate_wait_s <= 11.0s`; `is_async=True` ignores sync skip and runs all files with full `35.0s` wait. |
| **`RT-22`** | Stage 4 | `tasks=[2]` under full saturation forwards `max_wire_chars=[3500, 3500]` through fastpath & zero-loss fallback, holding aggregate wire `< 9,500 B` (`8,519 B`). |
| **`INV_Schema`** | All | `get_tool_definitions()` stays locked at `4` tools and `24` params (`0` drift). |

### 3.5 Post-Deployment Roadmap (Strictly Sequenced After Stages `1–6`)
1. **Optional Stage 7 — Data-Gated Refinement Lab**: Only after Stages `1–6` are committed and sealed via `pre-commit-gate`, run paired E2E (`Day2Day W1–W5` + `Mode-2 Neon N1–N5` + mid-session `/compact`) to verify whether Mode-2 cold GPU opt-in (`N2`/`N4`) needs any adjustment under the strict acceptance rule (*must improve or preserve BOTH `WTok(5x)` quota AND wall-clock time*).
2. **Next Major Sprint (`Alchemical-3D_Tasks.md`)**: Dedicated **Tier S (`gemma-4-e4b-it`)** Wave-3B & Mode-2 validation + `D-09` cleanup (`tier_s.py` `46 L` remains frozen until that sprint opens).
3. **Future Major**: **Wave 4 (`Tier L` Only)** — `read.map`, `draft.large` (`80–130 L`), `deep=True`.

---

## 4. General Construct Guide: Benchmarking, Simulation, Sandboxing & Endurance Procedures

Apprentice relies on a **6-Tier Verification Stack**. Never rely on a single tier alone: offline unit tests miss silicon physics, simulators miss decode-heavy prompt dynamics (our `WarmLRU`/`ColdCap` lesson!), and short benchmarks miss long-session leaks and `/compact` amnesia.

### Tier 0 — Offline Deterministic Unit, Security & Rollback Suite (`tests/`)
- **Purpose**: Fast (`~17s`), `0`-GPU regression lock covering safety firewalls, AST stdlib purity, `AGENTS.md`/`SKILL.md`/inline-contract byte ceilings, Wave `0`/`1`/`2`/`3A`/`3B` rollback contracts, grounding, extractors, and scheduler invariants (`163` baseline tests).
- **Canonical Command** (always isolate `APPRENTICE_CACHE_DIR` and `TMPDIR` so tests never pollute live user cache):
  ```bash
  APPRENTICE_CACHE_DIR="$(mktemp -d)" TMPDIR="$(mktemp -d)" \
    python3 -B -m unittest discover -s tests -p "test_*.py"
  ```
- **When to Run**: After **every** stage edit before committing.

### Tier 1 — Immutable SHA-256 Sealed 26-Vector Baseline Benchmark (`benchmarks/`, `PB-01`, `LL-23`)
- **Immutability Contract**: `benchmarks/benchmark_suite.py`, `benchmarks/compare_runs.py`, and all `9` files in `benchmarks/fixtures/` (`11` total) are SHA-256 sealed in `benchmarks/BASELINE_SEAL.json` (`manifest_sha256: 27dd77e018597b3d40979fd0f62f6dcfd2a3445b1c6165e62f2f4cdb6ceffc83`). **NEVER edit without express user instructions for special circumstances.**
- **What the `26` Vectors Measure** (`N=3` cold-cache trials, non-invasive `BenchmarkSpy` wrapping HTTP JSON with `0` edits to production code):
  - **Section 0 (`1` calibration + warmup)**: VRAM used/free, quantization & reasoning capabilities, salted `pp tok/s` & `tg tok/s`, `bytes_per_token`.
  - **Section 1 (`10` reads & diff-reads)**: `OV01` exact symbols, `OV02` hardware BOM/print tables, `OV03`/`OV03b` conceptual & zero-keyword code, `OV04` conceptual prose, `OV07` 2-task parallel vs serial, `OV09`/`OV10a`/`OV10b`/`EXT04` small-to-`158 KB` diffs.
  - **Section 2 (`6` diff critics & noisy PRs)**: `OV11` 12-file PR (`5` bugs/`5` clean/`2` triage), `REV_REAL` 29 KB 4-file PR, `OV12` 170 KB doc + 1 KB Python bug, `EXT02_mega` 720 KB lockfile/SVG/binary + 2 bugs, `EXT02_500docs`, `ISO04_inj` prompt-injection defense.
  - **Section 3 (`4` multi-slot scaling)**: `ISO01` 4-GPU async 1-slot vs 2-slot, `ISO02` 3-arm prefilter/slot ablation, `ISO04` 8-file review 1-slot vs 2-slot, `EXT05` concurrent Slot-2 review during Slot-1 read.
  - **Section 4 (`6` bounded drafts)**: `DR01` unittest + smoke, `DR02` standalone CLI + `--self-test`, `DR03` JSON fixture, `DR04` anti-overwrite guard, `DR05` async draft + concurrent reads + unload-busy lock, `DR06` overflow fail-closed guard.
- **Canonical Operator Commands** (keep IDE Apprentice GPU `OFF` during run to eliminate external slot contention):
  ```bash
  # 1. Mandatory seal verification (exit 0 required; exit 2 = seal breach)
  python3 -B benchmarks/benchmark_suite.py verify-seal

  # 2. Single-run regression gate against pinned golden baseline
  python3 -B benchmarks/benchmark_suite.py run \
    --baseline benchmarks/results/exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json \
    --charts --fail-on-regression

  # 3. Two-model / two-commit / two-quant Head-to-Head comparison
  python3 -B benchmarks/benchmark_suite.py run --no-compare --no-update-latest --out benchmarks/results/run_A.json
  python3 -B benchmarks/benchmark_suite.py run --no-compare --no-update-latest --out benchmarks/results/run_B.json
  python3 -B benchmarks/benchmark_suite.py compare benchmarks/results/run_A.json benchmarks/results/run_B.json \
    --charts --out-dir benchmarks/results/h2h_A_vs_B
  ```
- **Flat `%` Relative Performance Polarity & Hard Regression Gate (`compare_runs.py`)**:
  - Baseline = `100.0%` index (`0.0%` delta); `+` ALWAYS means Candidate beats Baseline (higher-is-better: `(Cand/Base - 1) * 100`; lower-is-better: `(Base/Cand - 1) * 100`).
  - **Hard `FAIL` triggers (`--fail-on-regression` exit `1`)**: Read `VRF` drops `> 1.0 pp` (or `< 99.0%`), review bug recall drops `> 5.0 pp`, clean-file specificity drops `> 5.0 pp`, draft pass rate drops `> 5.0 pp`, any new `finish_reason="length"` truncation, any safety gate failure (`ISO04`/`DR04`/`DR06`), or Operational 4-Category Composite `< -10.0%`.
  - **Reference Tier-M `f16` KV Golden Receipt (`exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json`)**: `362.69 s` suite, `pp = 2,951 tok/s`, `tg = 84.56 tok/s`, `100.0%` VRF, `100.0%` bug recall (`0` FP), `100.0%` first-pass drafts, `0` truncations, `2.76x` 2-slot speedup, `+4.4%` 4-category composite (`[GATE: PASS]`).

### Tier 2 — Isolated Copy-on-Write (CoW) & Adversarial `+faults` Sandboxing
- **Two Complementary Patterns**:
  1. **Homunculus OS Dry-Run + `+faults` (`engineering-sandbox` / `sandbox_runner.py`)**: Uses Linux `bwrap` (`Bubblewrap`) read-only rootfs + `--reflink=auto` CoW workspace + `--unshare-all --new-session --clearenv --tmpfs <HOME>` (APFS `cp -c` on macOS; isolated `tempfile` tree on Windows), verifying pre/post host SHA-256 (`Live Host Mutations: 0`) and emitting a `SBX-<timestamp>-<8hex>` receipt:
     ```bash
     python3 <HOMUNCULUS_ROOT>/skills/engineering-sandbox/scripts/sandbox_runner.py \
       --mode dry-run --target-dir <REPO_ROOT> --spec /path/to/sandbox_spec.json --faults
     ```
  2. **Standalone Clean-Room Python CoW Patch Harness (our `H5-Slim` `179 / 179` Pattern)**:
     - Copies live `<REPO_ROOT>` into an isolated temporary `/tmp/` CoW directory (ignoring `.git`, `__pycache__`) inside a `try ... finally: shutil.rmtree(...)` block.
     - Records baseline recursive prod LOC and SHA-256 of all `5` locked files BEFORE patching.
     - Applies exact `_replace_exact()` hunks directly onto unmodified baseline (`0` residue from rejected prototypes!).
     - Runs the full `tests/` subprocess with isolated `APPRENTICE_CACHE_DIR` & `TMPDIR`, imports the patched CoW modules cleanly (`sys.path.insert(0, str(cow_repo))`), executes every adversarial `RT-*` & schema assertion, checks `git status --short == ""` on live repo, and emits a structured JSON receipt.
     - **Rule**: Standard Sandbox (`BypassSandbox: false`) isolates loopback `:1234` cleanly — all Tier 0 & Tier 2 CoW unit/red-team harnesses run `100%` offline inside Standard Sandbox.

### Tier 3 — Calibrated Discrete-Event Physics & Extended-Usage Overlay Simulators
- **Purpose**: Rapidly cross-cut competing scheduling architectures (`M0..M2, H1..H5`) across `60`-turn and `140`-turn multi-session workloads (`W01–W12`) including `/compact` checkpoints, `pp_tok_s` thermal/quant drift, busy-slot contention, and `120`-job memory endurance in seconds before writing production code.
- **Calibration Protocol**:
  1. Measure live silicon micro-probes (`1`-slot cold, `2`-slot cold collision, `OV03b` cold/warm, concurrent decode stall) -> derive `PP_COLD_TOK_S = 2650.0`, `PP_WARM_TOK_S = 18000.0`, `TG_UNCONTENDED = 86.0`, `TG_STALLED = 13.2`, `KV_OVERHEAD_2SLOT_S = 0.65`.
  2. Verify simulator error against measured hardware stays within `<= 6%` (ours verified at `+1.4%`, `+5.8%`, `-5.8%`, `+4.0%`).
  3. Score every candidate architecture on **both** Quota Waste (extra cloud fallback tokens burned, failures/drops) and Blocking Latency (never speed alone!).
- **Golden Anti-Illusion Rule (Learned From `ArmA`/`ArmC` vs `ArmB`)**: Simulators calibrate to the prompt/output ratio of their calibration probes. If a real workload has `3x–5x` longer decode output than the calibration probe (like multi-chunk `core.py` span JSON vs `220`-token micro-probes), simulator predictions on concurrency throttling can invert! **ALWAYS validate any concurrency/throttling hypothesis with a Tier 4 Live Hardware A/B before shipping.**

### Tier 4 — Live Hardware Multi-Arm A/B Probes & Paired Cold-Agent Cloud E2E (`Day2Day` & `Mode-2`)
- **Part A — Controlled Multi-Arm Live Hardware A/B**:
  - Patch `2–3` candidate arms independently in isolated `/tmp/` CoW directories directly on clean `HEAD`, clear `APPRENTICE_CACHE_DIR` & read cache between arms, run identical cold/warm real-repo prompts (`core.py` `92,727 B`, seeded dirty-PR burst, mixed `3`-task fanout) back-to-back on the live local GPU, and compare wall time, grounding counts, and LOC delta.
- **Part B — Paired Cold-Agent Cloud E2E (`Day2Day W1–W6` & `Mode-2 H1–H4 / N1–N5`)**:
  - Drives real headless Antigravity CLI sessions via `agy -p "<prompt>" --model <model> --output-format json --add-dir <workdir> --dangerously-skip-permissions [--conversation <cid>]`.
  - **Strict Scientific Anti-Bias Protocol**:
    1. **Pure Stock Arm (`STOCK`)**: Disable plugin (`agy plugin disable apprentice`; ALWAYS re-enable in `finally:`), `0` Apprentice rules/hooks/MCP tools.
    2. **Natural Plugin Arm**: Enable installed plugin (`agy plugin enable apprentice`), isolated `APPRENTICE_CACHE_DIR` per workflow, **ZERO mention of Apprentice or tool names in any user prompt**.
    3. **Real Human Offer-Response Loop**: Detect natural GPU offer questions via regex; reply only `"Yes, go ahead."` (zero tool/mode coaching) and include `100%` of handshake tokens & wall time in the plugin arm's totals.
    4. **Honest Quota Accounting (`WTok(5x)`)**: Extract exact cached/uncached input + output tokens from session transcripts, score factual correctness against objective code/doc rubrics, and require parity or improvement in **both** quota efficiency and rubric accuracy.

### Tier 5 — Unmasked Extended Clean-Room Live GPU Endurance Soak (`>= 30 min`, `W1–W7`)
- **Purpose**: Catch slow leaks, thermal throttling, slot contention races, real dirty-PR recall degradation, context-compaction hook regressions, and hidden masking that short benchmarks never trigger.
- **Canonical `7`-Wave Clean-Room Soak Construct** (apply standalone target patch directly on clean `HEAD` in `/tmp/`, run `while elapsed < 1830.0s` — `>= 30.5 min` — with unconditional `finally:` `/tmp` cleanup):
  - **`W1` Cold KV-Salted Multi-Chunk Exploration**: Prepend a unique per-round comment salt (`# CLEANROOM_KV_SALT_R<n>_<ts>`) to `core.py` (`92,727 B`), clear read cache, run rotating architectural prompts, restore `core.py` in `finally:`; also rotate cold reads across `backends.py`, `sprint.py`, `hook.py`, `review_critic.py`, `capabilities.py`, `draft_engine.py` + `0-GPU extract`.
  - **`W2` Warm Repeat Different Question**: Ask a *different* conceptual question on the exact same salted `core.py` before restoring, measuring true KV-prefix reuse without read-cache hits.
  - **`W3` Real Dirty-PR Saturation Burst + Live `RT-04a`/`RT-04b`/`RT-02` + `ready_jobs`**: Seed **upfront-asserted real code defects** in the CoW git worktree (`safety.py#L79` `LOOPBACK_HOSTS` + `planner.py#L74` budget bug -> assert `git diff` non-empty before loop!). Launch `apprentice_review(focus="gpu", async_job=True)` + `apprentice_draft(..., smoke_cmd=..., async_job=True)` simultaneously -> poll `mgr.open_slots(2) == 0` to verify true 2-slot GPU saturation -> fire live `RT-04a` (targeted sync `mode="auto"` -> assert `gpu_busy_0gpu_fastpath`), `RT-04b` (vocab mismatch -> assert no empty fastpath), `RT-02` (`include_git_diff=True` -> assert GPU `answer`, never fastpath) -> overlap `0-GPU` log sieves tracking 1-shot `ready_jobs` beacons (`0` duplicates, `0` self-notifies) -> `collect` and assert exact `2` defects + `smoke.ok == True`.
  - **`W4` Heavy `N5 > 80 KB` Guard + Async Recovery + Real Mixed `3`-Task Fanout**: Fire sync `2`-task `> 80 KB` batch (assert `< 1s` `handoff_to_cloud` steering `async_job=True`) -> resubmit with `async_job=True` while overlapping CPU `review(focus="tests:...")` -> collect (`2/2 ok`). Then run sync mixed `3`-task fanout using `tier_s.py` (`3,215 B <= 4 KB`) + `capabilities.py` + `review_critic.py` -> assert `['slice', 'answer', 'answer']`.
  - **`W5` Real Sync Multi-File GPU Review + Alternating `3`-Way Contention**: Run sync `apprentice_review(focus="gpu", async_job=False)` (assert exact `2` defects, `<= 70s`). Then saturate both slots with async `tasks` + async `draft` and alternate foreground reads: **odd rounds** = targeted query (`RT-04a` instant fastpath), **even rounds** = untargeted conceptual query (`RT-03` clean FG preemption -> GPU `answer`, never premature outline).
  - **`W6` Live `RT-18` Instant Anti-Self-Notify & `/compact` Hook Storm**: Verify `async_job=True` `0-GPU` slice never self-notifies, fires 1-shot on next call, `0` dup on 3rd; append synthetic `write_file` (`450 L` `/brain/`, `180 L` `tests/`, `70 L` `tests/`) + `0-GPU` `slice` + `CHECKPOINT` to a CoW transcript and assert `[CONTRACT RECAP]`, `async_job=True`, `apprentice_draft:`, and non-wiped `missed_drafts`.
  - **`W7` Mid-Soak Fault Injection & Endurance Health Invariants**: Dispatch binary file + missing file (catch `MISSING_FILE` `SafetyFirewallError`), collect `15` instant jobs, and assert every round: `mgr.active_slots() == 0`, `mgr.open_slots(2) == 2`, `len(mgr._jobs) <= 64`, `discover_backend().state == "ONLINE_READY"`, plus log RSS (`resource.getrusage`) and analyze matched `6`-round thermal cycles (`R01–R06`, `R07–R12`, `R13–R18`) for zero drift.

### 4.7 Mandatory Truth, Safety & Pre-Commit Gates (Before Any Commit or Report)
1. **Deterministic Claim Verification (`verify_claims.py`, `<= 2` passes, `0` unbacked claims, never inspect validator source)**:
   - Render raw JSON soak/benchmark metrics into a unit-formatted deterministic Markdown receipt first, then run:
     ```bash
     python3 <HOMUNCULUS_ROOT>/skills/claim-verification/scripts/verify_claims.py \
       --target <deliverable.md> \
       --sources <REPO_ROOT> <MEMORY_ROOT>/Projects/Apprentice/Apprentice_Software.md <primary_receipt.md> \
       --project-dir <MEMORY_ROOT>/Projects/Apprentice
     ```
2. **Compartment & Portability Firewalls**:
   ```bash
   python3 <HOMUNCULUS_ROOT>/scripts/audit_data_boundary.py --repo <REPO_ROOT> --worktree
   python3 <HOMUNCULUS_ROOT>/scripts/audit_portability.py --repo <REPO_ROOT>
   ```
3. **Engineering Memory Hygiene & Audit**:
   ```bash
   python3 <HOMUNCULUS_ROOT>/skills/memory-hygiene/scripts/audit_memory_hygiene.py \
     --memory-root <MEMORY_ROOT> --project Apprentice --check-commit
   python3 <HOMUNCULUS_ROOT>/skills/project-memory/scripts/sync_memory.py \
     --memory-root <MEMORY_ROOT> --audit --verify-checkpoints
   ```

---

## 5. Workstation Rebuild Survival, Re-Installation & Cold-Start Bootstrap Kit

### 5.1 Reference Workstation Hardware & Software Environment
- **Host Hardware**: `AMD Ryzen 9 5900X` (`12`-Core / `24`-Thread), `62 GiB` RAM, `AMD Radeon RX 9070 XT` (`Navi 48`, RDNA4 `gfx1201`, `15.92 GiB` VRAM).
- **OS & Tooling**: Linux (`CachyOS` / kernel `7.3.6-1-cachyos`), Python `3.10+` stdlib only (verified on `Python 3.14.10`, zero venv/pip dependencies), optional `rsvg-convert` (`librsvg`) for 2400 px benchmark PNG charts, `bwrap` (`bubblewrap`) for Linux CoW sandboxes.

### 5.2 Exact LM Studio / Tier-M Local Model Configuration (`LL-26`, `PB-01`)
Configure LM Studio (or compatible loopback server at `http://127.0.0.1:1234/v1`) identically after rebuild:
- **Model Weights**: `unsloth/gemma-4-26B-A4B-it-GGUF` -> **`gemma-4-26B-A4B-it-UD-IQ3_S.gguf`** (`11.29 GB` / `10.51 GiB` weights; LM Studio key `gemma-4-26b-a4b-it-ud`).
- **Context Length**: **`49,152`** tokens.
- **Parallel Slots**: **`2`** (`--parallel 2`).
- **GPU Offload**: **`max`** (`100%` VRAM, `0` CPU layer offload).
- **Flash Attention**: **`ON`** (`true`).
- **K/V Cache Quantization**: **`f16`** (`12.93 GiB` fresh / `13.22–13.67 GiB` warm on `15.92 GiB` VRAM — beats `q8_0` KV by `+14.6-19.7%` at `33K-47K` ctx because Gemma 4 26B uses `25/30` Sliding Window Attention layers; use `q8_0` KV `12.35 GiB` only as fallback if tight VRAM requires `~0.6 GiB` headroom).
- **Thinking Toggle**: **`enableThinking: false`** (verified non-empty `reasoning_off_value`).

### 5.3 Pre-Wipe Backup Checklist (Verify BEFORE Formatting / Rebuilding!)
1. **Apprentice Git Repository (`Alchemical3D/Apprentice`)**: Already clean on `main @ 9d9b1e7` (tag `v5.0.0`) and pushed to `origin`.
2. **Gitignored Golden Benchmark Receipts (`<REPO_ROOT>/benchmarks/results/`)**: **NOT tracked in Git!** Back up at minimum:
   - `benchmarks/results/exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json` (active `f16` KV golden gate baseline)
   - `benchmarks/results/golden_v5_wave3b_gemma4_ud_iq3_s.json` (immutable `q8_0` KV golden baseline)
3. **Engineering Memory Vault (`<MEMORY_ROOT>`)**: Commit and push all pending vault changes (including this handoff package, updated `Apprentice.md` `SESSION-HANDOFF`, `LL-28`, and `PB-02`) to your private vault backup remote before wiping.
4. **Local Workstation Configs & Credentials (NEVER commit to public repos)**:
   - Workspace root Homunculus configuration file (pointing to memory & framework directories)
   - `~/.config/homunculus/` (sudo turnkey store, OpenSSH seal signing keys, local config)
   - `~/.config/apprentice/validators.json` (if custom user validators registered)
   - `~/.ssh/` SSH keys & host aliases + LM Studio GGUF model cache (`gemma-4-26B-A4B-it-UD-IQ3_S.gguf` saves re-downloading `11.29 GB`).
5. **Optional**: Archive the current Antigravity brain directory if you wish to keep raw historical soak `.jsonl` event logs (everything required to deploy and re-verify `H5-Slim` is already embedded verbatim in Sections `1–4` above).

### 5.4 Post-Rebuild Fresh Workstation Restoration & Smoke Sequence
```bash
# 1. Restore repos & memory vault, then verify Apprentice clean baseline
git -C <REPO_ROOT> log -n 1 --oneline          # Expect: 9d9b1e7 (HEAD -> main, tag: v5.0.0)
git -C <REPO_ROOT> status --short              # Expect: empty

# 2. Re-install Homunculus adapters & Apprentice Antigravity plugin
bash <REPO_ROOT>/install.sh --client antigravity

# 3. Re-anchor Engineering Memory (use --rebind-station if root path changed)
python3 <HOMUNCULUS_ROOT>/skills/project-memory/scripts/sync_memory.py \
  --memory-root <MEMORY_ROOT> --project Apprentice --kickstart

# 4. Run Tier 0 offline unit suite & Tier 1 benchmark seal verification
APPRENTICE_CACHE_DIR="$(mktemp -d)" TMPDIR="$(mktemp -d)" \
  python3 -B -m unittest discover -s <REPO_ROOT>/tests -p "test_*.py"   # Expect: 163 tests OK
python3 -B <REPO_ROOT>/benchmarks/benchmark_suite.py verify-seal       # Expect: [BASELINE SEAL OK]

# 5. Load gemma-4-26B-A4B-it-UD-IQ3_S in LM Studio (49,152 ctx, 2 slots, f16 KV, Flash Attn ON, thinking OFF)
#    and verify live Tier-M auto-discovery:
python3 -B -m apprentice runtime --action status
```

### 5.5 Copy-Paste Cold-Start Prompt for a Fresh Antigravity Session

If resuming in a completely fresh AI session after rebuilding the workstation, paste the block below as Turn 1:

```text
We are resuming Apprentice v5.0.0 (main @ 9d9b1e7) after a workstation rebuild.
Do NOT edit any live repository files yet.

1. Run `sync_memory.py --project Apprentice --kickstart` against our Engineering Memory vault.
2. Read the Apprentice project hub dossier and the H5-Slim Cold-Start Handoff Package in Engineering Memory (plus `PB-01`, `PB-02`, and `LL-27`/`LL-28`).
3. Verify `git status --short` is clean at `9d9b1e7`, `verify-seal` passes, and our 163 offline unit tests pass.
4. Confirm alignment on the finalized Six-Stage Atomic Deployment Plan for hardened `H5-Slim`
   (`-16 L` net negative -> 10,328 L, 179/179 CoW, 31.26-min clean-room soak, 0 WarmLRU/ColdCap residue, RT-19..RT-22 included),
   and ask whether we should anchor `git tag pre-h5-slim-9d9b1e7` and review Stage 1 (`apprentice/sprint.py`) alone or Stages 1-3 together.
```
