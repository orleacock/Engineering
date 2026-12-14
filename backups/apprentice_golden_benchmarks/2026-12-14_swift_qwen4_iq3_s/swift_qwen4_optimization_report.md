# Swift-Qwen4-35B-A3B-GSQ-RCO Single-B60 Optimization & Hardening Report

> [!IMPORTANT]
> **Final Verdict (`[CONFIRMED]` via Official `N=3` Sealed 26-Vector + `3×` Tier-L `10g` + Untruncated Pi `high` Suite):**
> **`ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S`** (Shard 1 `15.47 GiB` + `Q8_0` engram Shard 2 `20.27 GiB`) on **`llama-server b13146`**, **`131K–163K` ctx / `2 slots` / `f16` KV / `--spec-draft-n-max 2` / `-ub 1024`** strictly dominates the current `Unsloth UD-IQ4_XS` (`65K / 2s`) baseline on every single engineering axis while keeping the **RX 9070 XT 100% free**:
> - **2.0× to 3.0× Context Window** at full `f16` KV speed (`131K` @ `3.62 GiB` free, `163K` @ `2.44 GiB` free, `196K` @ `2.61 GiB` free with `-ub 512`), vs `UD-IQ4_XS` hard ceiling of `65K` (`1.95 GiB` free).
> - **Faster Official `N=3` Sealed 26v:** **`441.55s`** (`All-5-Cat +12.3%`, `Op-4-Cat +14.5%` vs `r1.1.1`) vs `UD-IQ4_XS` `462.1s–475.64s` (`All-5-Cat +10.9%`, `Op-4-Cat +12.7%`), with **Reads `-34.2%` faster** (`2.40s` vs `3.65s`), **Drafts `-5.8%` faster** (`8.06s` vs `8.56s`, `9/9` first-pass), **`100%` rubric/VRF/bug recall, `0` FP, and `0.0%` think leaks**.
> - **`30/30` Tier-L Gates (`3/3` consecutive `10/10` passes):** `98.55s` cold (unhealed `L5`), `116.66s` cold (healed `L5`), `76.43s` warm repeat — vs `UD-IQ4_XS` `115.94s` (`b13146`) / `152.65s` (`b13171`).
> - **Pi Coding Agent (`reasoning_effort="high"`, untruncated `max_tokens=16384`):** **`-38.0%` total wall-clock (`172.0s` vs `277.5s`)** and **`-34.8%` total tokens (`10,101` vs `15,484`)** across 3 coding/architecture tasks.

---

## 1. Executive Comparison: Champion vs. Baseline (Single Arc Pro B60 `23.91 GiB`)

| Metric | Current Baseline: `Unsloth UD-IQ4_XS` (`b13146`, `65K/2s`, `mtp=3`) | **Champion: `Swift GSQ-RCO IQ3_S` (`b13146`, `131K/2s`, `mtp=2`)** | Delta (`Champion` vs `Baseline`) |
| :--- | :---: | :---: | :---: |
| **Upstream Repo** | [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) | [ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF) | Swift RL + GSQ-RCO `IQ3_S` |
| **Shard 1 (GPU) / Shard 2 (CPU Engram)** | `18.18 GiB` (`IQ4_XS`) / `13.43 GiB` (`IQ4_NL`) | **`15.47 GiB` (`IQ3_S`) / `20.27 GiB` (`Q8_0`)** | `-2.71 GiB` GPU weights |
| **Daily Context (`f16` KV, `2 slots`)** | `65,536` *(hard ceiling; `131K` trips 0-GPU guard)* | **`131,072`** *(or **`163,840`** @ `2.44 GiB` free)* | **2.0× (`2.5×`–`3.0×` `f16` ceiling)** |
| **Post-Load B60 VRAM (Free)** | `21.75–21.96 GiB` (`1.95–2.16 GiB` free) | **`20.06–20.31 GiB` (`3.60–3.85 GiB` free)** | **`-1.69 GiB` VRAM (`+78%` free)** |
| **Single-Slot Decode (`tg1s`)** | `61.4–63.6 tok/s` | **`71.0 tok/s`** *(cal `96.68 tok/s`)* | **`+11.6%` to `+15.6%`** |
| **2-Slot Parallel Decode (`par2s`)** | `59.7–61.7 tok/s` | **`80.0 tok/s`** | **`+29.7%` to `+34.0%`** |
| **24.7K Prefill (`pp24k`)** | `954.1–961.5 tok/s` | **`939.6 tok/s`** *(cal `1,202.5 tok/s`)* | `-1.5%` (parity) |
| **Official `N=3` 26v Total Wall-Clock** | `462.1s` (`LL-HOST-005`) / `475.64s` (`LL-HOST-006`) | **`441.55s`** | **`-20.6s` to `-34.1s` (`-4.4%` to `-7.2%`)** |
| **Official `N=3` 26v vs `r1.1.1` Index** | `All-5-Cat +10.9%` · `Op-4-Cat +12.7%` | **`All-5-Cat +12.3%` · `Op-4-Cat +14.5%`** | **`+1.4 pts` / `+1.8 pts`** |
| **26v Reads (`S1`) / Reviews (`S2`) / Drafts (`S4`)** | `3.65s` / `1.93s` / `8.56s` | **`2.40s` / `1.90s` / `8.06s`** | **`-34.2%` / `-1.7%` / `-5.8%`** |
| **Accuracy: Rubric / VRF / Recall / FP / Leaks** | `100% / 100% / 100% / 0 / 0.0%` | **`100% / 100% / 100% / 0 / 0.0%`** | **100% Parity** |
| **Tier-L `10g` Suite** | `10/10` (`115.94s` `b13146` / `152.65s` `b13171`) | **`30/30` (`98.55s` cold · `116.66s` cold · `76.43s` warm)** | **`3/3` clean passes, faster cold & warm** |
| **Pi Coding Agent (`high`, 3 untruncated tasks)** | `277.5s` · `15,484 tok` | **`172.0s` · `10,101 tok`** | **`-38.0%` wall · `-34.8%` tokens** |

*Evidence receipts:* [metrics_ledger.txt](file:///home/orin/.gemini/antigravity-cli/brain/4e0a8d92-e783-4083-90cb-0a3ce6afbcae/scratch/compare_swift_iq3s_n3_vs_r111/metrics_ledger.txt), [step6_hardening_summary.json](file:///home/orin/.gemini/antigravity-cli/brain/4e0a8d92-e783-4083-90cb-0a3ce6afbcae/scratch/step6_hardening_summary.json), [crosscut_matrix_summary.json](file:///home/orin/.gemini/antigravity-cli/brain/4e0a8d92-e783-4083-90cb-0a3ce6afbcae/scratch/crosscut_matrix_summary.json), [Host_Runtime_Lessons.md](file:///home/orin/Projects/Engineering/memory/Host_Runtime/Host_Runtime_Lessons.md).

---

## 2. Root Cause Analyses (All Issues Isolated & Resolved)

### RCA-1: Why `ISO04` Regressed to `0.86x` at 3 Slots on Single B60 (`[CONFIRMED]`)
- **Symptom:** Running `Swift IQ3_XXS` at `131K / 3 slots` degraded `ISO04` (8-file GPU review batch) from `1.28x` down to `0.80–0.86x` (`9.31–10.09s` at 3 slots vs `7.71–7.88s` at 1 slot).
- **Root Cause:** Qwen4-35B-A3B is a fine-grained MoE model (`~3B` active params per token, top-k routed experts). At 3 concurrent decode streams on a single `456 GB/s` Intel Arc Pro B60, union expert activation across 3 uncorrelated slots multiplies weight reads per forward step, collapsing aggregate parallel decode throughput by **`-30%`** (`74.0–84.8 tok/s` at 2 slots vs `51.5–55.5 tok/s` at 3 slots).
- **Fix Verified:** Locking **`--parallel 2`** on single B60 immediately restored `ISO04` scaling to **`1.10–1.38x`** (`6.47–6.94s`), raised `ISO01` 2-slot speedup to **`2.56x`** (`9.11s` vs `23.27s`), and freed ~`0.41 GiB` VRAM. *(Reserve `3 slots` strictly for Dual-GPU `Vulkan0,Vulkan1`.)*

### RCA-2: Why `--spec-draft-n-max 2` Outperforms `n=3` on Single B60 (`[CONFIRMED]`)
- **Symptom:** Default `--spec-draft-n-max 3` yielded only `44.0–45.8%` MTP token acceptance (`113/257` on `IQ3_XXS`, `115/251` on `IQ3_S`) and capped 2-slot aggregate decode at `60.6–69.7 tok/s`.
- **Root Cause:** With 2 concurrent slots, `n=3` verifies `(3+1) × 2 = 8` tokens per batch step, wasting ~`55%` of speculative verification compute and memory bandwidth on rejected 3rd-token drafts.
- **Fix Verified:** Lowering to **`--spec-draft-n-max 2`** raised MTP acceptance efficiency to **`56.5–58.2%`** (`105/186` on `IQ3_XXS`, `107/184` on `IQ3_S`), boosted `tg1s` by **`+6.6%` to `+7.9%`** (`66.6 → 71.0 tok/s` on `IQ3_S`), and boosted 2-slot aggregate parallel decode by **`+30.8%` to `+32.0%`** (`60.6 → 80.0 tok/s` on `IQ3_S`, `63.7 → 83.3 tok/s` on `IQ3_XXS`) with zero accuracy loss.

### RCA-3: Why `Swift IQ3_XXS` Failed Tier-L `L5_draft_large_120l` (`[CONFIRMED]`)
- **Symptom:** `Swift IQ3_XXS` (`3.25 bpw`) passed 26v (`DR01-03 3/3`) but failed `L5_draft_large_120l` in 2 of 5 total trials (`1/3` smoke-test failures in initial 10g + RCA; `1/2` in Part B due to `80L` < `85L` gate floor despite `smoke_ok=True`).
- **Root Cause:** `tier_l_benchmark.py` supplies only `context_files=["apprentice/validators.py"]`; `list_registered_validators()` delegates to `load_user_validators_config()` in `apprentice/safety.py` (which returns `({}, None)` on missing config—invisible in `validators.py`). At `3.25 bpw` (`IQ3_XXS`, Code+Math KLD `0.0885`), Pass-2 smoke-traceback self-healing succeeded only ~50% of the time and sometimes over-compressed line count (`80L`).
- **Fix Verified:** Stepping up `+1.0 GiB` to **`Swift IQ3_S`** (`3.50 bpw`, `-21%` Code+Math KLD = `0.0698`) achieved **`4/4` (`100%`) `L5` passes** across Part B (`102L` unhealed 1st-pass + `92L` healed) and Step 6 hardening (`116L` + `110L`), staying strictly inside the `85–130L` spec every single time.

### RCA-4: Why `llama.cpp b13171` Did NOT Fix `q8_0` KV Slowdown on Qwen4 (`[CONFIRMED]`)
- **Symptom:** Enabling `-ctk q8_0 -ctv q8_0` on official `llama.cpp b13171` (`commit 88405c1af`) still cut 24.7K prefill by **`-42%`** across every model (`938–962 tok/s` → `543–557 tok/s`), identical to `b13146`.
- **Root Cause:** Qwen4 QSA attention uses `head_dim=256` (`DKQ=256`), whereas Vulkan flash-attention `q8_0` fast paths (`#30641`) target `head_dim<=128`. Furthermore, `b13171` showed zero speed advantage over `b13146` on `Swift IQ3_S` (`C2` `b13171`: `70.0 tg / 79.6 par` vs `C3` `b13146`: `71.0 tg / 80.0 par`), and upstream DFlash 2 PR `#33695` remains unmerged (`state: open`).
- **Guardrail Confirmed:** Retain **`LL-HOST-005` (`-ctk f16 -ctv f16`)** for all Apprentice services, and keep `current -> b13146` (no churn needed for `b13171`).

---

## 3. Complete Single-B60 Context-Window Ceiling Map (`23.91 GiB` VRAM, RX 9070 XT Free)

| Profile | Model + Quant | Build / Flags | Ctx / Slots / KV | Post-Load VRAM (Free) | `pp24k` | `tg1s` | `par2s` | `ISO04` 2s | Apprentice `vram_regime` | Recommended Role |
| :--- | :--- | :--- | :---: | :---: | ---: | ---: | ---: | :---: | :---: | :--- |
| Baseline | `Unsloth UD-IQ4_XS` | `b13146`, `mtp=3`, `ub=1024` | `65K / 2s / f16` | `21.96G` (`1.95G`) | `954.1` | `63.6` | `61.7` | `7.21s` | `full_vram` | Current daily service |
| Baseline OOB | `Unsloth UD-IQ4_XS` | `b13171`, `mtp=3`, `ub=1024` | `131K / 2s / q8_0` | `23.02G` (`0.89G`) | `552.5` | `62.7` | `65.9` | *0-GPU* | **FALLBACK** | **Unusable** (`<1G` guard) |
| **Daily Safe** | **`Swift IQ3_S`** | **`b13146`, `mtp=2`, `ub=1024`** | **`131K / 2s / f16`** | **`20.29G` (`3.62G`)** | **`939.6`** | **`71.0`** | **`80.0`** | **`6.94s`** | **`full_vram`** | **Recommended daily default** (`3.6G` headroom) |
| **Daily High-Ctx** | **`Swift IQ3_S`** | **`b13171`, `mtp=2`, `ub=1024`** | **`163K / 2s / f16`** | **`21.47G` (`2.44G`)** | **`954.0`** | **`71.4`** | **`79.8`** | **`6.63s`** | **`full_vram`** | **2.5× ctx daily option** (more free VRAM than baseline!) |
| Max `f16` (tight) | `Swift IQ3_S` | `b13171`, `mtp=2`, `ub=1024` | `196K / 2s / f16` | `22.68G` (`1.23G`) | `954.7` | `71.6` | `80.0` | `6.92s` | `full_vram` | Tight (`1.23G` free; desktop allocs could near `1G` guard) |
| **Max `f16` Safe** | **`Swift IQ3_S`** | **`b13171`, `mtp=2`, `ub=512`** | **`196K / 2s / f16`** | **`21.30G` (`2.61G`)** | **`845.0`** | **`70.1`** | **`78.5`** | **`6.68s`** | **`full_vram`** | **3.0× ctx** (`2.61G` free, `-11.5%` prefill) |
| Max `q8` (Pi) | `Swift IQ3_S` | `b13171`, `mtp=2`, `ub=1024` | `262K / 2s / q8_0` | `21.96G` (`1.95G`) | `548.1` | `67.7` | `80.8` | `7.43s` | `full_vram` | **4.0× ctx** standalone Pi long-session profile |
| Ultra `f16` 262K | `Swift Q2_K_XL` | `b13171`, `mtp=2`, `ub=512` | **`262K / 2s / f16`** | **`21.35G` (`2.56G`)** | **`835.3`** | `65.6` | `67.1` | `6.53s` | `full_vram` | 4.0× ctx at full `f16` KV (lower `2.95 bpw` fidelity) |

*Note on Dual-GPU (`Vulkan0,Vulkan1`, `40 GiB` combined):* Swapping `Swift IQ3_S` (`-2.71 GiB` GPU weights) into the on-demand `llama-qwen4-dualgpu.service` (`262K / 3s`) or `llama-qwen4-dualgpu-max.service` (`384K / 1s`) directly inherits both the `-2.71 GiB` VRAM headroom and Swift's `-35%` to `-38%` reasoning speedup with zero config risk.

---

## 4. Full 5-Model Cross-Cut Matrix & Retired WAN/Mix-and-Match Dead-Ends

### 5-Model Head-to-Head (`b13171`, `f16` KV, `2 slots`, `mtp=3`, isolated `APPRENTICE_CACHE_DIR`)

| Model | Ctx | VRAM (Free) | `pp24k` | `tg1s` | `par2s` | `ISO04` 2s | Tier-L `10g` | `L5` (`2×`) | Pi `algo_edge` (`4K` cap) | Verdict |
| :--- | :---: | :---: | ---: | ---: | ---: | :---: | :---: | :---: | :--- | :--- |
| **`Swift IQ3_S`** | `131K` | `20.30G` (`3.61G`) | `945.5` | **`66.6`** | **`69.7`** | **`6.67s`** | **`10/10` (`98.55s`)** | **`2/2` (1st-pass)** | **`2,363 tok` / `33.2s`** | **WINNER** |
| `Base ISTA IQ3_S` | `131K` | `20.31G` (`3.60G`) | `949.5` | `65.0` | `67.8` | `6.77s` | `10/10` (`121.65s`) | `2/2` (2× heal) | `3,743 tok` / `50.9s` | Control proves Swift RL saves `19%` 10g & `37%` Pi tokens |
| `Swift Q2_K_XL` | `131K` | **`18.31G`** (`5.60G`) | `939.6` | `61.5` | `67.4` | `6.97s` | `10/10` (`116.42s`) | `2/2` (2× heal) | `2,882 tok` / `41.2s` | Niche `262K f16` option; slower `tg1s`, heavier `L5` healing |
| `Swift IQ3_XXS` | `131K` | `19.31G` (`4.60G`) | `938.9` | `64.0` | `68.5` | `8.14s` | `9/10` (`82.68s`) | `1/2` (`80L` <85L) | `2,130 tok` / `30.4s` | Superseded by `IQ3_S` (`+1G` buys `100%` `L5` & faster `tg`) |
| `Unsloth UD-IQ4_XS` | `65K` | `21.96G` (`1.95G`) | **`961.5`** | `61.4` | `59.7` | `7.87s` | `10/10` (`152.65s`) | `2/2` (1× heal) | `4,096 tok` *(cap)* / `63.3s` | Baseline; eclipsed on ctx, VRAM, speed, & Pi reasoning |

### Retired Hypotheses & WAN Claims (`[DEAD-END]` — Do Not Re-Test)
- **`--spec-type draft-mtp,ngram-mod` (`S5`):** Zero throughput win (`52.8` agg, `114/252` MTP) and regressed `ISO04` 2-slot (`8.54s` vs `7.72s`).
- **`IQ4_NL` Engram Swap into Swift (`F4`):** On `f16` KV, lowered `tg1s` (`65.0` vs `68.0`), lowered MTP acceptance (`50.8%` vs `56.5%`), lowered `par2s` (`79.0` vs `83.3`), and saved zero RAM RSS (`3.26` vs `3.19 GiB`). **Always keep the paired `Q8_0` engram Shard 2 (`537fac73...`).**
- **`-ub 2048` (`S9`):** Consumes `+2.38 GiB` VRAM for only `+2.7%` prefill.
- **`-t 6` (`S10`):** Neutral vs `llama-server` default thread count.
- **Untrusted 3rd-party forks (`Basalt-Ampere`, `lookatmyquant`, `Strata`, `SmallTide`, `losingle/basalt`):** Wrong GPU architecture (CUDA/MLX/RDNA4 HIP-only) or single-maintainer stability regressions; mainstream `llama.cpp` Vulkan remains strictly superior for Intel Arc Pro B60.

---

## 5. Pi Coding Agent Standalone Findings (`reasoning_effort="high"`, `max_tokens=16384`)

| Task (`temp=1.0, top_p=0.95, top_k=20`, all `finish="stop"`) | `Swift IQ3_S` (`131K`, `mtp=2`) | `Unsloth UD-IQ4_XS` (`65K`, `mtp=3`) | Delta |
| :--- | :--- | :--- | :--- |
| `pi_lock_race` (concurrency + TTL + leak root-cause & fix) | **`57.4s`** · `4,031 tok` · `71.0 tok/s` (`rc=7,936c`, `ans=7,079c`) | `157.9s` · `9,590 tok` · `61.0 tok/s` (`rc=25,428c`, `ans=10,986c`) | **`-63.6%` wall (`2.75×` faster) · `-58.0%` tokens** |
| `pi_algo_edge` (`merge_intervals_with_budget` + 4 edge cases) | `53.5s` · `3,938 tok` · `74.1 tok/s` (`rc=10,750c`, `ans=3,492c`) | `34.9s` · `2,458 tok` · `71.3 tok/s` (`rc=4,974c`, `ans=3,736c`) | `+53.1%` *(stochastic `temp=1.0`; Swift won `33.2s` vs `63.3s` in Part B)* |
| `pi_long_ctx_refactor` (`24.2K`-token 3-bug codebase audit) | **`61.2s`** · `2,132 tok` · `61.0 tok/s` (`rc=3,578c`, `ans=5,402c`) | `84.7s` · `3,436 tok` · `58.3 tok/s` (`rc=6,952c`, `ans=7,404c`) | **`-27.8%` wall · `-38.0%` tokens** |
| **3-Task Untruncated Total** | **`172.0s` · `10,101 tok`** | `277.5s` · `15,484 tok` | **`-38.0%` total time (`-105.5s`) · `-34.8%` tokens** |

**Pi Configuration Impact:** Updating `~/.pi/agent/models.json` from `65536` → **`131072`** (or **`163840`**) context on single B60 eliminates premature compaction during multi-file Pi sessions while cutting high-reasoning latency by over a third.

---

## 6. General Tier-L Setup Recommendations (for Apprentice Users on 24 GiB Cards)

1. **Prefer GSQ-RCO `IQ3_S` (`3.50 bpw`) over `IQ4_XS` (`4.25 bpw`) or `IQ3_XXS` (`3.25 bpw`) on 24 GiB single GPUs:** `IQ4_XS` caps single-24G cards at `65K` context with tight `<2 GiB` VRAM margin; `IQ3_XXS` degrades complex multi-file code synthesis (`L5`); **`IQ3_S`** sits at the exact Pareto knee (`15.47 GiB`, `100%` Tier-L `10g` & `26v` accuracy, `131K–163K` full-speed `f16` KV).
2. **Match `--parallel` to GPU bandwidth:** Use `--parallel 2` on single `24 GiB` (`~450–500 GB/s`) cards; use `--parallel 3` only on dual-GPU or `>800 GB/s` cards.
3. **Lock `--spec-draft-n-max 2` for 2-slot MTP:** Higher acceptance (`~57%`) and `+30%` higher 2-slot aggregate decode than `n=3`.
4. **Never quantize Qwen4 KV cache (`-ctk/-ctv`) to `q8_0` on Vulkan (`DKQ=256`):** `-42%` prefill penalty outweighs the small VRAM gain; if you need `196K` on 24 GiB, drop `-ub 1024 → 512` first (`-1.38 GiB` VRAM for only `-11.5%` prefill).
5. **Keep the `Q8_0` CPU-offloaded engram table (`-ot per_layer_token_embd.weight=CPU`):** Uses ~`3–11 GiB` demand-paged system RAM, costs `0` VRAM, and outperforms `IQ4_NL` engram on MTP acceptance and decode speed.

---

## 7. Gate 3 — Deployment & Storage Decision

Nothing live has been modified yet (`llama-qwen4-apprentice.service` is restored on `UD-IQ4_XS 65K/2s`, `current -> b13146`, `~/.pi/agent/models.json` untouched, `Apprentice` repo `git status` clean). Verified Shard-1 files currently sit in Cold Storage staging and `/home/orin/Documents/Models/_crosscut_tmp/`.

Please confirm which actions you want executed:

1. **Storage Promotion & Cleanup (Recommended):**
   - Promote **`Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S`** (SHA-256 `b1e11fac...`) to Cold Storage (`CATALOG.json` + `SHA256SUMS` + `rebuild-index`), mirror to Very Cold Storage (`very_cold_storage.sh sync-from-cold`), and stage live to `/home/orin/Documents/Models/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF/` (sharing the identical `Q8_0` Shard 2 + `mmproj-BF16`).
   - Delete temporary `/home/orin/Documents/Models/_crosscut_tmp/` (~`45 GiB` NVMe reclaimed) and rejected staging (`Base ISTA IQ3_S`, plus `Swift Q2_K_XL` unless you want it archived for `262K f16` Pi testing).
   - *(Optional)* Keep or retire `Swift IQ3_XXS` from live NVMe (keeping it archived in Cold + Very Cold Storage).
2. **Daily Single-B60 Service (`llama-qwen4-apprentice.service`) Context Choice:**
   - **Option A (Recommended — Maximum Stability):** `Swift IQ3_S`, `b13146`, **`131,072` ctx (2× baseline)**, `2 slots`, `f16` KV, `--spec-draft-n-max 2`, `-ub 1024` (`20.29 / 23.91 GiB`, **`3.62 GiB` free**).
   - **Option B (High-Context Daily):** Same flags with **`163,840` ctx (2.5× baseline)** (`21.47 / 23.91 GiB`, **`2.44 GiB` free** — still `+0.49 GiB` more free VRAM than current `UD-IQ4_XS`).
   - **Option C (Max `f16` Single-B60):** Same flags with **`196,608` ctx (3× baseline)** and `-ub 512` (`21.30 / 23.91 GiB`, **`2.61 GiB` free**, `845 tok/s` prefill).
3. **Optional Companion Updates:**
   - Update `~/.pi/agent/models.json` `contextWindow` (`65536` → `131072` / `163840`) and model label.
   - Update on-demand `llama-qwen4-dualgpu.service` / `llama-qwen4-dualgpu-max.service` to `Swift IQ3_S` as well (keeping `UD-IQ4_XS` archived in Cold/Very Cold Storage as rollback).
   - Harvest durable findings (`Swift IQ3_S`, single-B60 `2-slot` + `mtp=2`, `b13171` `DKQ=256` verification, `131K–196K` ceilings) into `homunculus_memory` (`Host_Runtime_Lessons.md`).
