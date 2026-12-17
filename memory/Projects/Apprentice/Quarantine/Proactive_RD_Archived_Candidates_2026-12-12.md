---
project: "Apprentice"
entity: "Alchemical-3D"
compartment: "public"
quarantine: true
authoritative: false
status: "unverified_quarantine"
archive_scope: "proactive_rd_2026_12_12_deferred_and_retired"
baseline_sha: "c522991"
stage3_snapshot_sha: "33792f9"
last_synced: "2026-12-17"
---

# `[QUARANTINED — NON-AUTHORITATIVE — FUTURE INVESTIGATION ONLY]`
# Apprentice Proactive R&D Archive — Deferred & Retired Candidates (`2026-12-12`)

> [!CAUTION]
> **STRICT QUARANTINE & NON-AUTHORITATIVE CONTAINMENT (`quarantine: true`, `authoritative: false`):**
> - **DO NOT CITE AS RUNTIME FACT.** Nothing in this document is deployed in production Apprentice (`r1.3.0`, `b1dd204` / `e5b4998`).
> - **ZERO FTS5 POISONING:** This file lives strictly inside `Projects/Apprentice/Quarantine/` so `homunculus_memory` excludes it from active runtime recall and preflight checks.
> - **PURPOSE:** Preserve full empirical context, root-cause discoveries, cross-tier benchmark data, and revisit triggers for the **deferred & retired tracks** (`C01`, `C06a`, `C06b`, `C07` Preset Catalog, `C08b`, `C09`, `C10`, `C11`, `C12`, `C13`, `C14`) so any future investigation starts from verified engineering artifacts rather than ground zero. *(Local workstation Stage-1/Stage-2 `.patch` files live in gitignored `problem_solve/Apprentice/2026-12-12_proactive_campaign/patches/`.)*
> - **ACTIVE DEPLOYMENT SPLIT:** Kept for phased Core-5 live deployment: **`C03`** (Fast-Path), **`C04`** (`<=8,800 B` Wire Cap), **`C02`** (`PostToolUse` Auto-Sieve + `_text_safety.py`), **`C08a`** (Dir/Glob 0-GPU Read), **`C05`** (Compound Review + `C07`'s `~40 L` `validators.py` fail-closed & bounded JSON config fix), plus **Baseline Security Fixes `BL-01..06`**. Everything below was intentionally archived under **`Truth & Accuracy > Efficiency > Data Safety & Portability > Speed`**.

---

## 1. Preserved Patch & Candidate Inventory (`problem_solve/Apprentice/2026-12-12_proactive_campaign/patches/`)

Local gitignored Stage-1/Stage-2 `git apply`-verified patches (against `c522991`) and candidate dispositions are recorded below:

| Track | Disposition | Prototype Module Name | Local Gitignored Patch (vs `c522991`) | Prototype Tests | Isolated LOC |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **`C01`** | Archived (Fragility / Low ROI) | `post_tool_edit_guard.py` | `patches/C01_stage2.patch` | `test_s1_c01_posttool_edit_guard.py`, `test_s2_c01_hardening.py` | `+1,241 L` |
| **`C06a`** | Archived (Mid-Tier Deferred) | `auto_collect.py` | `patches/C06a_stage2.patch` | `test_s1_c06a_inline_autocollect.py`, `test_s2_c06a_hardening.py` | `+878 L` |
| **`C06b`** | Archived (Fragility / `0` Eff ROI) | `hook_stop.py` | `patches/C06b_stage2.patch` | `test_s1_c06b_stop_hook.py`, `test_s2_c06b_hardening.py` | `+1,204 L` |
| **`C07` Catalog** | Archived (Split — `~40 L` security fix kept) | `validator_presets.py` | `patches/C07_stage2.patch` | `test_s1_c07_validators_init.py`, `test_s2_c07_hardening.py` | `+1,237 L` |
| **`C08b`** | Archived (Speculative T0 Tax / Git Surface) | `workspace_digest.py` | `patches/C08b_stage2.patch` | `test_s1_c08b_turn1_digest.py`, `test_s2_c08b_hardening.py` | `+764 L` |
| **`C09`** | **PERMANENT `DEAD-END`** | *(inline in patch)* | `patches/C09_stage1.patch` | *(inside `C09_stage1.patch`)* | `+990 L` |
| **`C10`** | Archived (Heavy LOC / Overlaps `C08a`) | `map_engine.py` | `patches/C10_stage2.patch` | `test_s1_c10_read_map.py`, `test_s2_c10_hardening.py` | `+1,767 L` |
| **`C11`** | Archived (Rare Event / Transcript Coupling) | `compaction_brief.py` | `patches/C11_stage2.patch` | `test_s1_c11_compaction_brief.py`, `test_s2_c11_hardening.py` | `+1,093 L` |
| **`C12` (`#5`)** | Deferred (`2026-12-16`, Paper Only — pairs w/ `C06a`) | *(design note only; pairs w/ `C06a` `auto_collect.py`)* | *(none yet; reuses `C06a` patch)* | *(none yet)* | `~5 L` (`hook.py`) + `C06a` |
| **`C13` (`#3B`)** | **KILLED `DEAD-END`** (`2026-12-16` Sandboxed Red-Team) | *(rejected before prod)* | *(none — killed in sandbox)* | *(sandbox red-team only)* | `0 L` (prod) |
| **`C14` (`#4`)** | **KILLED `DEAD-END`** (`2026-12-16` Sandboxed Red-Team) | *(rejected before prod)* | *(none — killed in sandbox)* | *(sandbox red-team only)* | `0 L` (prod) |

---

## 2. Per-Track Detailed Context, Empirical Metrics, RCAs & Revisit Triggers

### A. `C01` — `PostToolUse` Edit Guard (L1) & Detached Background Auto-Review (L2)
- **Concept & Architecture:**
  - **Layer 1 (0-GPU, `~0.54–0.67 ms` in-proc):** On `PostToolUse` for `edit_file`/`write_file` (Antigravity) or `Edit`/`Write`/`MultiEdit` (Claude), inspects regular non-symlink non-FIFO edited files (`O_NOFOLLOW | O_NONBLOCK`) for Python `ast.parse` syntax errors, JSON/TOML parse errors, and accidental hardcoded secret leaks. Returns `{}` (`0 B`) on clean edits; returns `overwriteResult` (Antigravity) or `hookSpecificOutput.additionalContext` (Claude) ONLY on error.
  - **Layer 2 (Opt-In `APPRENTICE_AUTO_REVIEW=1`, `>=2`-slot M/L only):** Tracks unreviewed edited code files in `hook_state` under cross-OS file locking (`fcntl`/`msvcrt`), debounces bursts, hashes edit generation, probes `:8080`, and spawns a detached subprocess (`start_new_session` / `CREATE_NEW_PROCESS_GROUP`) running `apprentice_review(focus="gpu")` into `auto_reviews/ARV-*.json`, delivering `[APPRENTICE AUTO-REVIEW READY]` (`~287–288 B`) on the next `PreInvocation`. Hard-blocked on Tier S (`effective_slots < 2`).
- **Empirical Findings (Stages 1–3):**
  - Live Tier L (`2.41s`) & Tier M (`3.61s`) detached workers caught `2/2` real bugs with `0` FP; Tier S blocked L2 cleanly (`0` jobs).
  - **Key RCAs Solved in Preserved Code:** `BUG-S1-02` (`_summarize_review_result` must read canonical `gpu_review.findings`, pass explicit `gpu_allowed=True`, and use repo-relative file paths), `BUG-RT-03` (lagging transcript delta re-dirtied cutoffs unless applied *after* delta reconciliation), `BUG-RT-05` (extended URI/Bearer/PEM redaction + ANSI/BiDi stripping), `BUG-RT-12` (Windows backslash & drive-letter case mismatch in cutoffs).
- **Why Archived:** Layer 2 (`~950 L`) was the #1 complexity/bug magnet in Stages 1–3 (detached daemon lifecycle, locks, separate job directory, transcript races, opt-in only, disabled on 0-GPU & Tier S) with near-zero cloud token ROI and GPU slot-contention hazard mid-refactor.
- **Revisit Trigger:** Only reconsider a **stateless `~150 L` Layer-1-only** syntax/secret check if repeated syntax-error edit-retry loops appear in real cloud transcripts; do NOT re-add Layer 2 detached hook daemons without an explicit MCP daemon/broker architecture.

---

### B. `C06a` — Inline Auto-Collect of Completed Async Jobs (`<= 2,048 B`)
- **Concept & Architecture:** When an `async_job=True` read/review/draft completes and writes a bounded result snapshot (`job_results/<job_id>.json`), `PreInvocation` (Antigravity `injectSteps`) or `UserPromptSubmit`/`PreToolUse` (Claude) atomically claims it via `O_CREAT | O_EXCL` (`job_claims/<job_id>.lock`) and injects a sanitized `<=2,048 B` inline digest (`[APPRENTICE READY — AUTO-COLLECTED]`), eliminating the manual `apprentice_runtime(action="collect")` turn.
- **Empirical Findings (Stages 1–3):**
  - Live verified across all 3 tiers (`Tier L: 1.09s / 163–766 B`, `Tier M: 1.99s / 163–732 B`, `Tier S: 3.76s / 163–552 B`, `0` double-delivery across 6-thread barrier races and sequential turns).
  - **Key RCAs Solved in Preserved Code:** `BUG-S1-01` (Antigravity `injectSteps` vs Claude `systemMessage`, cross-conversation fallback leak `exclude_session_ids`, shared-MCP-process mid-turn ownership drop, offline disk snapshot delivery), 6-thread TOCTOU unlink race via `is_job_collected_on_disk(jid)` (`job_claims/*.lock`), `BUG-RT-06` (mid-line forged hook header neutralization), and `C03` x `C06a` O(1) `os.scandir(active_jobs)` check on Claude `PreToolUse`.
- **Why Archived:** Real `-1` cloud turn savings ONLY when `async_job=True` is actively used (Tier L `deep=True` or Tier S 1-slot overlap), while adding `878 L` of atomic claim-lock & cross-process session-ownership machinery. Deferred to keep the initial deployment strictly lean.
- **Revisit Trigger:** Re-evaluate cleanly from `patches/C06a_stage2.patch` + `modules/auto_collect.py` once `async_job=True` / `deep=True` usage exceeds ~10–15% of daily Apprentice calls.

---

### C. `C06b` — `Stop` Safety Net Hook (`hook_stop.py`)
- **Concept & Architecture:** Zero-heavy-import `Stop` hook (`19.7 ms` idle) that prevents the host agent from halting with `>=2` unreviewed edited code files (excluding docs, configs, `/brain/`, `memory/`) or active completed async jobs. Uses `continuationActive` (Antigravity `{"decision": "continue"}`) and `stop_hook_active` (Claude `{"decision": "block"}`) plus `STOP_MAX_CONTINUATIONS_PER_CONV = 2` loop caps.
- **Empirical Findings (Stages 1–3):**
  - Proved `>=2` unreviewed edits optimal (`F1=0.941`, `0%` FPR on synthetic edit traces).
  - **Key RCAs Solved in Preserved Code:** Same-turn chronological `Edit + review/commit` replay (`replay_code_edit_timeline`), multi-repo isolation, live deleted/reverted file filtering, `BUG-RT-02` (fail-closed inspection of `TOOL_RESULT` so `gpu_reviewed=False`/`degraded`/`skipped_0gpu` never clears unreviewed files), `BUG-RT-09` (secret-bearing filename redaction), `BUG-RT-12` (Windows drive-case normalization), and `C05` `+`-delimited compound focus parsing.
- **Why Archived:** **Zero or negative cloud-token efficiency ROI** (firing `continue`/`block` spends an extra cloud turn; baseline `c522991` already has zero-extra-turn `[APPRENTICE SECOND-EYES]` nudges) combined with **high fragility** from parsing undocumented internal Antigravity (`PLANNER_RESPONSE`/`TOOL_RESULT`) and Claude (`assistant`/`user` `tool_result`) transcript JSONL schemas (`1,065 L`). Zero value on MCP-only hosts.
- **Revisit Trigger:** Only revisit if hosts expose a **documented, versioned Stop-hook state API** (eliminating raw JSONL transcript reverse-engineering) AND missed unreviewed-code bugs become a measured issue.

---

### D. `C07` Preset Catalog — Portable Validators CLI Bootstrapper (`validator_presets.py`)
- **Concept & Architecture:** `1,099 L` declarative preset detector & CLI (`python3 -m apprentice validators list|detect|check|init [--write]`) that inspects a repo (depth `<=2` monorepo scan) and writes user-owned `~/.config/apprentice/validators.json` (`0` repo-file command execution trust, `INV:16`). Includes realpath PATH walker blocking chained symlinks into the repo (`~/.local/bin/pytest -> <repo>/evil.sh`) and Windows `.cmd`/`.bat`/NTFS ADS hijacks.
- **Split Decision:**
  - **KEPT in Active Lean-6 (`~40 L`):** The two core security bugfixes discovered during `C07` (`validators.py` fail-closed when explicit `focus="validators:<unknown>"` is passed against an empty/missing registry, and `_hook_io.py` `read_bounded_json_file` `<=256 KB` non-symlink config reader).
  - **ARCHIVED (`1,099 L`):** The `validator_presets.py` auto-detection catalog and CLI subcommand.
- **Why Archived:** Zero recurring per-turn efficiency gain once `~/.config/apprentice/validators.json` is configured once on a workstation, while carrying `1,099 L` of cross-OS PATH/executable-extension maintenance.
- **Revisit Trigger:** Re-open if Apprentice ships a guided multi-language onboarding wizard for external public users.

---

### E. `C09` — Speculative Turn-0 KV Warmup (**PERMANENT `DEAD-END`**)
- **Concept Tested:** On Turn 0, speculatively prefill likely target files into `llama-server` KV cache using a `Context`-first prompt layout so subsequent `apprentice_read` calls hit warm KV prefixes.
- **Empirical Failure (Stage 1 Live 3-Tier Sweep — Hard Veto):**
  - **Tier M (`gemma-4-26b-a4b-it-ud`):** Flipping `Task`-first to `Context`-first **collapsed recall `3/3 -> 1/3` (`-66.7%`, Priority Law #1 Hard Veto)** while adding `+16.2%` total GPU wall time (`18.86s` vs `16.23s`).
  - **Tier L (`qwen4-35b-a3b-ud-iq4-xs`):** Saved **`0%` cloud tokens** while spending `+0.24s` extra total GPU work (`11.83s` vs `11.59s`) and creating `LL-26`/`LL-28` KV-slot eviction risk.
  - **Tier S:** Properly refused (`tier_s_disallowed`).
- **Why Permanently Retired:** Violated Priority Law #1 (Truth & Accuracy) on Tier M and produced `0%` cloud efficiency on Tier L. **DO NOT REVISIT** unless local inference servers support lossless prefix-independent KV injection without `Context`-first prompt reordering AND cloud token savings are demonstrated.

---

### F. `C10` — Graduate `apprentice_read(mode="map")` (`map_engine.py`)
- **Concept & Architecture:** Structural codebase map producing deterministic AST (Python) + polyglot regex (JS/TS/Rust/Go/Shell/Markdown/JSON/TOML) symbol anchors, import/call edges, dependency ordering, and optional GPU architectural synthesis (`<=7,800 B` / `<=8,800 B` wire cap).
- **Empirical Findings (Stages 1–3):**
  - **Tier S (`gemma-4-E4B`):** Stage 1 GPU synthesis produced **`44.4%` VRF (`5` hallucinations)** -> locked `map_gpu_synthesis=False` in `tier_s.py` (`0.035–0.044s`, `0gpu_backbone`, `0` hallucinations, `4/4` rubric).
  - **Tier M & Tier L:** Stage 3 live `read.map` on 4 Apprentice core modules succeeded (`Tier L: 9.71s, 7,494 B, 0 VRF drops`; `Tier M: 26.84s, 7,528 B, 0 VRF drops`; Stage 2 Tier L had `80%` VRF with 2 flagged dropped fail-closed).
  - **Key RCAs Solved in Preserved Code:** Fixed non-monotonic Pass-5 wire-cap cliff (`4 -> 32` symbols `+700%`), `BUG-S3-01` (`_GENERIC_SYM_RE` capturing-group shift), and `BUG-RT-10` (50-file map M5 `imports`/`dependency_order` wire-cap safety valve).
- **Why Archived:** Largest single LOC addition (`+1,767 L` across `map_engine.py`, `5` tier files, `capabilities.py`, `core.py`, `extractors.py`, `tier_l_benchmark.py`) for a low-frequency repo-onboarding action where **`C08a` dir/glob 0-GPU `outline`** already delivers ~80% of the orientation savings in `9–20 ms` with `0` GPU latency and `0` tier-split complexity.
- **Revisit Trigger:** Revisit cleanly as a dedicated Wave 4.1 release if users specifically need deterministic cross-file AST import/call dependency graphs beyond `C08a` directory outlines.

---

### G. `C11` — Pre-Compaction Continuity Brief (`>=200K` / Claude `PreCompact`, `compaction_brief.py`)
- **Concept & Architecture:** Tail-scans large transcripts (`50 MB` in `0.70 ms`), extracts active modified files, failing commands, and pending tasks, and writes a verified `<=2,500 B` brief (`0o600`) when Antigravity hits `>=200K` tokens or Claude fires `PreCompact` (deterministic 0-GPU on `0-GPU`/Tier S; background GPU synthesis on `>=2`-slot M/L with strict file-citation verification). Injects a `<=180 B` `[COMPACTION RE-SYNC]` pointer post-compaction.
- **Empirical Findings (Stages 1–3):**
  - Live verified across all 3 tiers (`4/4` Stage-2 / `2/2` Stage-3 verified citations, `0` hallucinations; Tier L GPU `2.71s / 543 B`, Tier M GPU `3.21s / 430 B`, Tier S 1-slot gate `gpu_skipped=True`, 0-GPU `1 ms / 414 B`).
  - **Key RCAs Solved in Preserved Code:** Strict path citation verification (`verify_brief_file_citations`), `BUG-RT-08` (ANSI/BiDi/secret/injection path rejection), `C03` x `C11` epoch-aware `>=200K` fast-path bypass, fake `[COMPACTION RE-SYNC]` header neutralization, and lazy GPU imports (`0` heavy imports on fast path).
- **Why Archived:** Low-frequency edge event (fires once every few hours) already covered natively by Antigravity `<CONTEXT_SUMMARY>` compaction + Homunculus `session-handoff` / dynamic memory, while adding `962 L` of host-transcript JSONL parsing and compaction-epoch state coupling (`0` automatic value on MCP-only hosts).
### H. `C08b` — Turn-1 Workspace Digest & Gated Contract Recap (`workspace_digest.py`)
- **Concept & Architecture:** On Turn 0 (or deferred first coding turn), reads `.git/HEAD` directly and runs a `50 ms`-capped `git status --porcelain` to inject a compact `<=350 B` `[WORKSPACE DIGEST]` + `[CONTRACT RECAP]` into `PreInvocation` / `UserPromptSubmit`. Gated (`TD-01` resolved) so non-repo general Q&A injects `0 B`.
- **Empirical Cold-Start A/B Findings (Stages 1–3 + Lean-6 A/B):**
  - Coding repo Turn 0: added **`+296 B` (`+74 tok`)** on 0-GPU/Tier S and **`+409–419 B` (`+102–105 tok`)** on Tier M/L (`-79.9%` to `-90.6%` smaller vs `4,489 B` manual Turn-1 ceremony *if* the agent would have run `git status`/`ls`). Non-repo general Q&A: **`+0 B` (`0.0%`)**.
  - **Key RCAs Solved in Preserved Code:** `BUG-RT-07` (branch/dirty-filename secret & BiDi scrubbing), `BUG-S3-02` (unified `workspaceRoots`/`workspacePaths`/`workspaceFolders`/`cwd` extraction in `_hook_io.py`), `L6-05` (full C-octal UTF-8 path decoder in `_unquote_porcelain_path`, BiDi-stripped `.\u202eenv` check in `_is_sensitive_entry`, and `-c core.fsmonitor=false -c core.hooksPath=/dev/null` git RCE flags), symlink `.git/HEAD` & malicious worktree `gitdir:` blocking.
- **Why Archived:** Unlike `C02`/`C04`/`C05`/`C08a` (all strictly on-demand with `0 B` speculative overhead), `C08b` taxes every coding session Turn 0 by `+74–105 tok` speculatively even when the user already named the target file, provides `0%` value on MCP-only hosts, and carries `691 L` of git-porcelain / security-sanitization surface (`workspace_digest.py`) when IDE hosts already pass workspace roots and `C08a` already offers `8 ms` on-demand directory outlines.
- **Revisit Trigger:** Only revisit if real cloud transcripts show frequent unprompted Turn-1 `git status` shell calls that `C08a` + host IDE context fail to prevent.

---

### I. `C12` (`#5`) — Compound `[APPRENTICE SECOND-EYES]` Nudge + `C06a` Async Auto-Collect Pairing (`2026-12-16` Deferred Candidate)
- **Concept & Architecture (Two-Part Turn Collapse):**
  - **Part A — Compound Nudge (`~5 LOC` in `apprentice/hook.py#L746`):** Currently `[APPRENTICE SECOND-EYES]` recommends bare `apprentice_review(repo=..., focus='gpu', async_job=True)` even when tests have not run since the last edit (`missed_tests > 0` or stale test state), splitting review and test execution across two nudges / two cloud turns. Upgrading the nudge to emit `C05` compound syntax (`focus='gpu+tests:<path>'`) overlaps CPU tests + GPU diff critique concurrently in a single turn.
  - **Part B — Paired Inline Auto-Collect (reuses archived `C06a`):** Currently `[APPRENTICE READY]` (`apprentice/hook.py#L443`, `L739`) only announces completion of `async_job=True` jobs, forcing a dedicated `apprentice_runtime(action='collect')` cloud turn. Pairing Part A with archived `C06a` (`modules/auto_collect.py`, `<=2,048 B` inline digest on `PreInvocation`) collapses an async review + test + collect cycle from 2–3 cloud turns down to 1 overlapped turn.
- **Expected Efficiency & Accuracy Impact:**
  - `-1` cloud turn from compound `gpu+tests` execution (`C05` already deployed in `review_compound.py`).
  - `-1` additional cloud turn per async job if paired with `C06a` (already live-verified across Tier S/M/L with `0` double-delivery races).
  - `0 B` overhead when idle; `0` new MCP tools or parameters (`LL-27` compliant).
- **Why Deferred (`2026-12-16`):** Intentionally parked in the future-investigation archive alongside `C06a` while higher-priority accuracy/drift upgrades (`#1` intent-aware `focus` forwarding, `#2` Tier-L `deep=True` cross-file diff review, `#3A` 0-GPU command retry loop breaker) were evaluated and promoted (`e5b4998`).
- **Revisit Trigger:** Re-open together with `C06a` (`patches/C06a_stage2.patch`) once `async_job=True` / `deep=True` review volume rises (~10–15%+ of Apprentice calls) or real cloud transcripts show split `gpu` + `tests` turns following `[APPRENTICE SECOND-EYES]`.

---

### J. `C13` (`#3B`) — File Edit Thrash Circuit Breaker (**KILLED `DEAD-END`**, `2026-12-16`)
- **Concept Tested:** Trigger a `PreInvocation` / `PostToolUse` warning when the host agent edits the same file `>= 3`–`4` times without a passing test or review between edits.
- **Empirical Failure (Sandbox Red-Team — High False-Positive Veto):**
  - Produced **`66.7%–100%` false-positive rate** on legitimate iterative engineering workflows (normal multi-hunk incremental edits, TDD red-green-refactor cycles, and sequential edit passes across the same file).
  - Unlike **`#3A` (Command Retry Loop Breaker — PROMOTED in `e5b4998`)**, which matches identical normalized failing command + error-shape hashes, edit count on a file path has no deterministic signal distinguishing stuck thrashing from deliberate multi-step construction.
- **Why Permanently Retired:** Noisy false alarms waste cloud tokens and erode trust in hook alerts; `#3A` already captures true stuck failure loops with `0%` FP on shrinking-count progressive debugging. **DO NOT REVISIT** unless a host exposes semantic AST-diff oscillation detection (literal A -> B -> A revert cycles).

---

### K. `C14` (`#4`) — Micro-Charter Compaction Anchor (**KILLED `DEAD-END`**, `2026-12-16`)
- **Concept Tested:** Capture and persist a short user goal / micro-charter from Turn 0 inside Apprentice hook state and re-inject it automatically after context compaction to prevent long-horizon goal drift.
- **Empirical Failure (Sandbox Red-Team — Triple Veto: Accuracy + Privacy + Engine Boundary):**
  1. **Stale-Pivot Poisoning (Truth & Accuracy Regression):** When a user legitimately pivots direction mid-session, re-injecting a frozen Turn-0 prompt actively pulls the agent backward toward obsolete goals.
  2. **Privacy / Data-Safety Regression:** Persisting raw user prompt prose on disk inside Apprentice hook state breaks Apprentice's opaque-hash-only state hygiene and introduces secret/PII retention risk.
  3. **Engine-Boundary Violation:** Goal governance, cross-compaction continuity, and handoff anchoring belong strictly to **Homunculus** (`session-handoff` + dynamic memory) and host `<CONTEXT_SUMMARY>`, NOT **Apprentice** (which owns strictly local Efficiency & Speed).
- **Why Permanently Retired:** Violated Accuracy, Data Safety, and strict Apprentice/Homunculus engine independence simultaneously. **DO NOT REVISIT** inside Apprentice; intent-scoped per-call verification is handled cleanly on-demand via promoted **`#1` (`focus="gpu:<constraint>"`)** without storing persistent prompt prose.


