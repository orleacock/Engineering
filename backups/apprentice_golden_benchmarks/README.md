# Apprentice v5.0.0 Golden Benchmark Receipts Backup (`main @ 9d9b1e7`)

These two files are gitignored inside the public `Apprentice` repository (`benchmarks/results/`) and are backed up here in the private `Engineering` repository to survive workstation rebuilds.

## Backed-Up Files (`SHA256SUMS.txt`)
- `exp_f16_kv_49k_waves_abc_final_gemma4_ud_iq3_s.json` — Active Tier-M `f16` KV golden baseline (`gemma-4-26B-A4B-it-UD-IQ3_S.gguf`, `49,152` ctx, `2` slots, `362.69 s`, `100.0%` VRF / recall / drafts, `2.76x` 2-slot speedup, `+4.4%` 4-cat composite `[GATE: PASS]`).
- `golden_v5_wave3b_gemma4_ud_iq3_s.json` — Immutable Tier-M `q8_0` KV golden fallback baseline (`373.66 s`, `100.0%` VRF / recall / drafts).

## Post-Rebuild Restore Command
```bash
# Verify integrity first:
(cd backups/apprentice_golden_benchmarks && sha256sum -c SHA256SUMS.txt)

# Restore into Apprentice/benchmarks/results/:
cp -p backups/apprentice_golden_benchmarks/*.json ../Alchemical3D/Apprentice/benchmarks/results/
```
