# Top-Down Historical Overlay: `Gemma-4 r1.1.1` → `UD-IQ4_XS` → `Swift-Qwen4-IQ3_S` (Single-B60 & Dual-GPU)

> [!IMPORTANT]
> **New All-Time Workstation Records (`[CONFIRMED]`, `GATE: PASS`, `100%` Rubric/VRF/Bug Recall, `0` FP, `0.0%` Think Leaks):**
> - **Single-B60 Daily Default (`Swift IQ3_S`, `131K / 2s / f16 / mtp=2`):** **`441.55s`** Official `N=3` 26v (`+12.3%` All-5-Cat / `+14.5%` Op-4-Cat vs `r1.1.1`; `-20.6s` to `-34.1s` faster than `UD-IQ4_XS 65K`), **`30/30`** Tier-L gates (`98.55s`/`116.66s` cold, `76.43s` warm), **`3.85 GiB` B60 free**, RX 9070 XT completely free (`14.49 GiB` free).
> - **Dual-GPU On-Demand (`Swift IQ3_S`, `262K / 3s / f16 / mtp=2`):** **`367.40s`** Official `N=3` 26v (**`-37.5%`** vs `r1.1.1`, **`+20.4%` All-5-Cat / `+18.6%` Op-4-Cat**, **`-16.8%`** vs Single-B60 `Swift IQ3_S`, **`-3.9%`** faster than historical `UD-IQ4_XS` Dual-GPU `382.44s`), **`1,777.8 tok/s` prefill (`+47.8%` vs Single-B60, `+19.4%` faster than Gemma-4!)**, **`107.78 tok/s` decode**, **`20/20`** Tier-L gates (`91.48s` cold, **`67.42s`** warm — `-11.6%` vs historical `76.24s`), **`11.04–11.44 GiB` combined free VRAM**.
> - **Dual-GPU Max (`Swift IQ3_S`, `384K / 1s / f16 / mtp=2`):** Verified **`100%` needle accuracy at `131K` tokens** while holding **`71.2 tok/s` decode** (`-13.7%` decay from `24K` → `131K`), with **`7.02 GiB` combined free VRAM** (`3.51 GiB` per GPU) — and **`512K` (`524,288`) full `f16` KV** empirically booted & passed (`pp24k = 1,416.2`, `tg24k = 76.4`).

---

## 1. Master 6-Profile Top-Down Overlay (All Official Receipts)

| Metric | `Gemma-4 r1.1.1` Single-B60 (`48K/2s`) | `UD-IQ4_XS` Single-B60 (`65K/2s`, `LL-HOST-005`/`006`) | `UD-IQ4_XS` Dual-GPU (`262K/3s`, `LL-HOST-006`) | **`Swift IQ3_S` Single-B60 (`131K/2s`, Active Default)** | **`Swift IQ3_S` Dual-GPU (`262K/3s`, Static)** | **`Swift IQ3_S` Dual-Max (`384K/1s`, Static)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Context (`f16` KV) / Slots** | `49K / 2s` | `65K / 2s` | `262K / 3s` | **`131K / 2s`** *(up to `196K`)* | **`262K / 3s`** | **`384K / 1s`** *(boots `512K`)* |
| **B60 VRAM Used (Free)** | `17.84G` (`6.07G`) | `21.75–21.96G` (`1.95G`) | `~19.5G` (`~4.4G`) | **`20.06G` (`3.85G`)** | **`16.75–16.93G` (`6.98–7.16G`)** | **`19.81–20.40G` (`3.51–4.10G`)** |
| **RX 9070 XT VRAM (Free)** | Free | Free | Loaded | **Free (`1.43G` / `14.49G` free)** | `11.64–11.86G` (`4.06–4.28G`) | `12.04–12.41G` (`3.51–3.88G`) |
| **Official `N=3` 26v Total** | `588.20s` *(0.0%)* | `462.1s` / `475.64s` | `382.44s` | **`441.55s`** (`-24.9%`) | **`367.40s`** (**`-37.5%`**) | *N/A (1 slot)* |
| **26v Index vs `r1.1.1`** | `0.0%` / `0.0%` | `+10.9%` / `+12.7%` | *PASS* | **`+12.3%` All-5 / `+14.5%` Op-4** | **`+20.4%` All-5 / `+18.6%` Op-4** | *N/A* |
| **26v Cal `pp` / `tg` (tok/s)** | `1,489.3` / `68.75` | `~1,208` / `101.6` | *+45.2% pp* | `1,202.5` / `96.68` | **`1,777.8`** / **`107.78`** | `1,425.6` *(24K)* / `82.5` *(24K)* |
| **26v Reads (`S1`) GeoMean** | `4.60s` | `3.65s` | — | **`2.40s`** (`+91.4%` vs `r1.1.1`) | **`2.10s`** (`+118.7%` vs `r1.1.1`) | *N/A* |
| **26v Reviews (`S2`) GeoMean** | `2.59s` | `1.93s` | — | **`1.90s`** (`+36.3%`) | **`1.74s`** (`+48.7%`) | *N/A* |
| **26v Drafts (`S4`, `DR01-03`)** | `10.54s` (`9/9`) | `8.56s` (`9/9`) | — | **`8.06s`** (`9/9` 1st-pass) | **`7.68s`** (`9/9` 1st-pass) | *N/A* |
| **Accuracy / Recall / FP / Leaks** | `100% / 100% / 0 / 0%` | `100% / 100% / 0 / 0%` | `100% / 100% / 0 / 0%` | **`100% / 100% / 0 / 0%`** | **`100% / 100% / 0 / 0%`** | **`100%` needle @ `131K` / `0%`** |
| **Tier-L `10g` Suite** | *Tier M* | `115.94s` (`10/10`) | `76.24s` (`10/10`) | **`98.55s`/`116.66s` cold · `76.43s` warm (`30/30`)** | **`91.48s` cold · `67.42s` warm (`20/20`)** | *N/A (1 slot)* |
| **24.7K Prefill / Decode** | — | `954.1` / `71.1` | — | `939.6` / `64.8` | **`1,488.0`** / **`75.8`** *(mtp3: `1,512` / `90.0`)* | `1,425.6` / **`82.5`** |
| **Pi `24K` Code Audit (`high`)** | — | `84.7s` (`942 pp`, `58 tg`, `3,436 tok`) | — | `61.2s` (`926 pp`, `61 tg`, `2,132 tok`) | **`47.7s`** (`1,473 pp`, `71 tg`, `2,212 tok`) | `56.7s` (`1,401 pp`, `72 tg`, `2,834 tok`) |

*Authoritative receipts:*
- Dual-GPU vs `r1.1.1`: [compare_swift_dualgpu_vs_r111/metrics_ledger.txt](file:///home/orin/.gemini/antigravity-cli/brain/4e0a8d92-e783-4083-90cb-0a3ce6afbcae/scratch/compare_swift_dualgpu_vs_r111/metrics_ledger.txt)
- Dual-GPU vs Single-B60 H2H: [compare_swift_dualgpu_vs_single_b60/metrics_ledger.txt](file:///home/orin/.gemini/antigravity-cli/brain/4e0a8d92-e783-4083-90cb-0a3ce6afbcae/scratch/compare_swift_dualgpu_vs_single_b60/metrics_ledger.txt)
- Single-B60 vs `r1.1.1`: [compare_swift_iq3s_n3_vs_r111/metrics_ledger.txt](file:///home/orin/.gemini/antigravity-cli/brain/4e0a8d92-e783-4083-90cb-0a3ce6afbcae/scratch/compare_swift_iq3s_n3_vs_r111/metrics_ledger.txt)
- Dual-GPU Full Overlay JSON: [dualgpu_full_overlay_summary.json](file:///home/orin/.gemini/antigravity-cli/brain/4e0a8d92-e783-4083-90cb-0a3ce6afbcae/scratch/dualgpu_full_overlay_summary.json)

---

## 2. Direct H2H: `Swift IQ3_S Dual-GPU (262K/3s)` vs. `Swift IQ3_S Single-B60 (131K/2s)`

From [compare_swift_dualgpu_vs_single_b60/metrics_ledger.txt](file:///home/orin/.gemini/antigravity-cli/brain/4e0a8d92-e783-4083-90cb-0a3ce6afbcae/scratch/compare_swift_dualgpu_vs_single_b60/metrics_ledger.txt) (`GATE: PASS`):

| Category / Metric | `Swift Single-B60 (131K/2s)` | `Swift Dual-GPU (262K/3s)` | H2H Delta |
| :--- | :---: | :---: | :---: |
| **Overall All-5-Cat / Op-4-Cat** | `100.0%` / `100.0%` | **`+7.5%`** / **`+2.8%`** | Dual-GPU wins overall |
| **Raw Silicon & VRAM** | `100.0%` | **`+26.4%`** | `pp +47.8%`, `tg +11.5%`, B60 free `+86.0%` |
| **Wall-Clock Speed (Total 26v)** | `441.55s` | **`367.40s`** | **`-16.8%` wall (`+20.2%` faster)** |
| **Reads (`S1`) / Reviews (`S2`) / Drafts (`S4`)** | `2.40s` / `1.90s` / `8.06s` | **`2.10s` / `1.74s` / `7.68s`** | **`+14.2%` / `+9.1%` / `+4.8%`** |
| **Multi-Slot Scaling (`S3`)** | `ISO01 9.11s (2.56x)` · `ISO04 6.87s (1.14x)` | `ISO01 12.83s (1.41x)` · `ISO04 8.04s (0.88x)` | **Single-B60 `2s` beats Dual-GPU `3s` on small-batch concurrency** |
| **1-Turn `tasks=[3]` Sync Read** | *Requires 2 turns (`2 slots`)* | **`49.25s` in 1 turn (`slots_used=3`, `+27,647` net tok saved)** | Unlocks 3-way parallel read |

### Why Dual-GPU Multi-Slot (`3s`) Trailed Single-B60 (`2s`) in `S3`
- In Phase 1 controlled scaling on `Swift Dual-GPU`, **2 concurrent slots hit `ISO04 = 5.97s` (`1.12x`)** (fastest `ISO04` ever recorded on this workstation!), while **3 concurrent slots regressed to `6.72s` (`0.99x`, and `8.04s` under full 26v)** because `llama.cpp` pipeline-parallel layer splitting (`--tensor-split 8.5,11.5`) still executes sequentially layer-by-layer across RX 9070 XT → PCIe → Arc Pro B60.
- **MTP A/B on Dual-GPU (`262K/3s`):** `mtp=2` beat `mtp=3` on `tg1s` (`74.5` vs `72.4`), `par3s` (`71.7` vs `67.6`, `+6.1%`), `ISO04_2s` (`5.97s` vs `6.25s`), and acceptance (`52.3%` vs `43.8%`), while `mtp=3` edged `tg24k` (`90.0` vs `75.8`) and `par2s` (`80.8` vs `72.1`). Keeping `mtp=2` remains best for 3-slot stability.

---

## 3. Dual-GPU Max (`384K / 1s`) Long-Context Decay & `512K` `f16` Ceiling

| Context Bucket / Config (`Swift IQ3_S`, `f16` KV, `mtp=2`) | Actual Prompt Tokens | Prefill (`pp`) | Decode (`tg`) | Wall Time | Needle Recall | B60 / 9070 XT Free VRAM |
| :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| **`dualgpu-max` (`384K / 1s`) — 24K** | `24,745` | `1,425.6 tok/s` | **`82.5 tok/s`** | `17.8s` | **`100%`** (`final_verifier`) | `3.51G` / `3.51G` *(post-128K)* |
| **`dualgpu-max` (`384K / 1s`) — 64K** | `65,312` | `923.5 tok/s` | **`72.9 tok/s`** | `71.5s` | **`100%`** (`validate_epoch_64k`) | `3.51G` / `3.51G` |
| **`dualgpu-max` (`384K / 1s`) — 128K** | `130,973` | `578.4 tok/s` | **`71.2 tok/s`** | `227.7s` | **`100%`** (`audit_ring_128k`) | `3.51G` / `3.51G` |
| **`512K` Ceiling Probe (`524,288 / 1s`, `7.5,12.5`)** | `24,745` | `1,416.2 tok/s` | **`76.4 tok/s`** | — | **`100%`** (`final_verifier`) | **`0.58G` B60 / `1.95G` 9070XT** |

- **Hybrid Gated DeltaNet + QSA retention at `131K`:** Decode dropped only **`-13.7%`** (`82.5 → 71.2 tok/s`) from `24K` to `131K` tokens, with `27/30` (`90%`) MTP acceptance and `0` think leaks.
- **`512K` (`524,288`) full `f16` KV works** on the dual-GPU pair, though B60 free VRAM (`0.58 GiB`) dips below Apprentice's `1.0 GiB` guard at `--tensor-split 7.5,12.5` — so keeping `dualgpu-max` at **`384K`** (`3.51 GiB` free on each GPU) is the clean default unless you add a standalone Pi `512K` profile rebalanced to `--tensor-split 8.5,11.5`.

---

## 4. Untruncated Pi Coding Agent (`reasoning_effort="high"`, `max_tokens=16384`)

| Profile | `pi_lock_race` | `pi_algo_edge` | `pi_long_ctx_refactor` (`24.2K` prompt) | 3-Task Total |
| :--- | :--- | :--- | :--- | :--- |
| `UD-IQ4_XS` Single-B60 (`65K`) | `157.9s` (`9,590 tok`, `61.0 tg`) | `34.9s` (`2,458 tok`, `71.3 tg`) | `84.7s` (`3,436 tok`, `942 pp`, `58.3 tg`) | `277.5s` (`15,484 tok`) |
| **`Swift IQ3_S` Single-B60 (`131K`)** | **`57.4s`** (`4,031 tok`, `71.0 tg`) | `53.5s` (`3,938 tok`, `74.1 tg`) | `61.2s` (`2,132 tok`, `926 pp`, `61.0 tg`) | **`172.0s` (`10,101 tok`)** |
| **`Swift IQ3_S` Dual-GPU (`262K/3s`)** | `151.6s` (`9,328 tok`, `61.7 tg`) | **`31.8s`** (`2,443 tok`, **`77.9 tg`**) | **`47.7s`** (`2,212 tok`, **`1,473 pp`**, **`70.8 tg`**) | `231.1s` (`13,983 tok`) |
| **`Swift IQ3_S` Dual-Max (`384K/1s`)** | `114.3s` (`7,676 tok`, `67.9 tg`) | `44.2s` (`3,579 tok`, **`81.7 tg`**) | `56.7s` (`2,834 tok`, **`1,401 pp`**, **`72.0 tg`**) | `215.2s` (`14,089 tok`) |

*Note:* Because `temp=1.0` produces stochastic thinking-chain length on `pi_lock_race`, hardware throughput scaling is best read from `pi_long_ctx_refactor` (`~2,200` tokens on both Swift profiles): Dual-GPU cut wall time **`-22.1%`** vs Single-B60 (`47.7s` vs `61.2s`) and **`-43.7%`** vs `UD-IQ4_XS` (`84.7s`) via `+59%` prefill (`1,473` vs `926 tok/s`) and `+16%` decode (`70.8` vs `61.0 tok/s`).
