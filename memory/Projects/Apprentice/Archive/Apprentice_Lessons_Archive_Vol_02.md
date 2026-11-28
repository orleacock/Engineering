---
project: "Apprentice"
parent_note: "Apprentice_Lessons_Learned"
entity: "Alchemical-3D"
compartment: "public"
note_type: "lessons_archive"
authoritative: false
volume: 2
last_synced: "2026-11-27"
---
# Apprentice Archive — Volume 02

> **Paginated Continuation of [`Apprentice_Lessons_Learned.md`](../Apprentice_Lessons_Learned.md)**: Overflow book page (`<= 22 KB` / `<= 18` entries per page).

---

## 1. Archived Full-Context Post-Mortems (`TIER3`–`TIER5`)

### `LL-18` [TIER3] [TRADE-OFF] — Light host models (Hydrogen, Haiku, Sonnet, Flash) saw marginal savings and latency overhead with... (`2026-11-23`)
- **Scope:** `apprentice:v4_mid_deep_gate`
- **Decision Context & Options:** Light host models (Hydrogen, Haiku, Sonnet, Flash) saw marginal savings and latency overhead with always-on Apprentice hooks, while implicit .homunculus.json and sibling Homunculus probes broke standalone portability
- **Why Chosen Path Won (& Cost Paid):** Unconditional hook activation ran GPU probes across light models, 1,790B always-on AGENTS.md inflated baseline prompts, and implicit Homunculus coupling persisted inside Apprentice modules
- **Transferable Rule & Invalidation Boundary:** Graduated to v4.0.0: default OFF per-session control in sessions/<sid>.json (1-shot offer on Mid-Deep Neon/Carbon/Argon/Opus/Fable; auto-pause on light downgrade), split >=4KB 0-GPU vs >=10KB single-file GPU floor, shrink AGENTS.md <=800B, decouple .homunculus.json and sibling probes, keep <=26 MCP params, and treat ~5400L LOC as soft advisory (`apprentice/hook.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `apprentice/core.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `apprentice/mcp_stdio.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `apprentice/safety.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)) (`4b327d6, SBX-20261123_111026-256ba869, VRF-ad60631037b1`)).

### `LL-19` [TIER3] [WIN] — v5.0 Wave 0 R3 Run 1 beat OFF on uncached tokens (-7.9%) and 0 dup re-reads but failed wall-clock (+40.9%)... (`2026-11-23`)
- **Scope:** `apprentice:v5_wave0_0gpu`
- **Bottleneck / Challenge:** v5.0 Wave 0 R3 Run 1 beat OFF on uncached tokens (-7.9%) and 0 dup re-reads but failed wall-clock (+40.9%) and 4-10KB Markdown compression (1.16-1.20x wire/raw) due to hair-trigger want_all table dumping, unweighted OR-matching on ubiquitous doc words, 681-1360B wire metadata/dup-items bloat, Turn-1 Step-8 duplicate hook injection, P12 ambiguous outline totals, and review checked_files=0 coupling.
- **Mechanism & Measured Gain:** extractors.py want_all regex matched everyday words (bom/specs/parameters/settings) dumping entire tables, unweighted row matching expanded ubiquitous doc words, mcp_stdio echoed full telemetry metrics + mirror items + dual ledgers on wire, hook.py re-injected WAVE 0 immediately after action=on inline contract, and core.py skipped discover_changed_files when include_git_diff=False.
- **Reusable Pattern & Integration Blueprint:** Keep Wave 0 0-GPU floor at >=4KB (all <4KB single files uniformly native; >=10KB floor strictly for Wave 1+ GPU), explicit full-dump-only want_all + upfront IDF stopword pruning + rare-term (df<=3) recall + -s/-es/-ed/-ing stemming in extractors.py, unambiguous N/M public outline summaries, boundary wire slimming in mcp_stdio._slim_wire_dict (preserving internal dicts & Wave 1+ GPU grounding), Turn-1 on_contract_seen hook dedup, decoupled changed-file discovery + lean tests/validators diff in core.py/validators.py, and dynamic Wave x Tier CAPABILITY_MATRIX (ENABLED_WAVE=0: 3 tools/10 params, 5388L prod, AGENTS 759B, SKILL 1789B). (`apprentice/capabilities.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `apprentice/extractors.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `apprentice/validators.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)), `apprentice/mcp_stdio.py` ([`Apprentice_Software.md`](../Apprentice_Software.md)) (`bdbfb8b, SBX-20261123_184228-6eb80f32 (3/3 ctrl, 6/6 +faults, 0 host mutations), 61/61 unittest, R2 24/24 (0.0s GPU, 2.38ms med), R3 Run 2 10/10 (-35.2% uncached, -7.6% prompt, -9.3% time, 0 dup)`)).

### `LL-24` [TIER3] [TRADE-OFF] — gpt-oss-20b MXFP4 ran faster raw silicon (+39.0% pp, +58.8% tg, 12.56 GiB VRAM) than Gemma 4 UD-IQ4_NL... (`2026-11-25`)
- **Scope:** `apprentice:tier_m_model_selection`
- **Decision Context & Options:** gpt-oss-20b MXFP4 ran faster raw silicon (+39.0% pp, +58.8% tg, 12.56 GiB VRAM) than Gemma 4 UD-IQ4_NL (14.73 GiB) yet lost -41.5% Operational Composite (1019s vs 412s, 28.4% bug recall, 35 truncations); meanwhile freshly added Gemma 4 UD-IQ3_S initially consumed 14.80 GiB VRAM under LM Studio default FP16 KV cache
- **Why Chosen Path Won (& Cost Paid):** LM Studio exposes no reasoning-off toggle for gpt-oss-20b Harmony format (reasoning_off=''), causing 88.5% completion token burn on hidden thinking and max_tokens truncations (Empty-Truncation False-Compression Trap); newly added GGUFs without a per-model user-concrete-model-default-config JSON default to FP16 KV cache (2x KV VRAM vs q8_0)
- **Transferable Rule & Invalidation Boundary:** Standardize Tier-M daily default on unsloth/gemma-4-26B-A4B-it-UD-IQ3_S.gguf (LM Studio key gemma-4-26b-a4b-it-ud, 11.29 GB / 10.51 GiB weights, vision=false) paired with per-model user-concrete-model-default-config enforcing 49,152 ctx, 2 parallel slots, max GPU offload, Flash Attention ON, q8_0 K/V cache, and enableThinking=false. Verified on sealed 26-vector Wave 3B baseline: 12.35 GiB used / 3.57 GiB free (+2.38 GiB free vs UD-IQ4_NL, 0.21 GiB leaner than gpt-oss-20b), 373.7s full suite (+10.3% speed vs UD-IQ4_NL, +172.6% vs gpt-oss-20b), tg=84.3 tok/s (+11.1%), 100.0% VRF, 100.0% bug recall (0 FP), 9/9 (100.0%) first-pass drafts, 0 truncations (+6.4% Ops Composite vs UD-IQ4_NL; +154.3% vs gpt-oss-20b). Never evaluate a new local model on wire bytes alone without checking VRF, rubric recall, and truncation count. (benchmarks/README.md, benchmarks/BASELINE_SEAL.json, apprentice/backends.py).
