# Workstation Local-LLM & Pi Runtime Config Backup (`Orin_Workstation`)

Zero-secret backup of active systemd user units, `llama-server` readiness helper, and Pi Coding Agent model/default profiles (snapshot `2026-12-14`, `LL-HOST-007`).

## Active Stack Summary
- **Pinned `llama.cpp`:** `~/.local/opt/llama.cpp/current -> b13146` (`b12900` and `b13171` kept side-by-side)
- **Daily Default (`enabled`):** `llama-qwen4-apprentice.service` — `Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S`, single Intel Arc Pro B60 (`131K / 2s / f16 / mtp=2`, `20.09/23.91 GiB`, RX 9070 XT idle)
- **On-Demand Dual-GPU (`static`):** `llama-qwen4-dualgpu.service` (`262K / 3s / f16 / mtp=2`), `llama-qwen4-dualgpu-max.service` (`384K / 1s / f16 / mtp=2`)
- **Pi Default (`~/.pi/agent/`):** `local-8080 -> swift-qwen4-35b-a3b-gsq-rco-iq3-s` (`131K`, `thinking: high`)

## Restore Steps
```bash
mkdir -p ~/.config/systemd/user ~/.local/opt/llama.cpp ~/.pi/agent
cp systemd_user/*.service ~/.config/systemd/user/
cp llama_cpp/wait_ready.py ~/.local/opt/llama.cpp/
cp pi_agent/models.json ~/.pi/agent/models.json
# Merge pi_agent/settings.json defaults into ~/.pi/agent/settings.json (never store auth.json in Git)
systemctl --user daemon-reload
systemctl --user enable --now llama-qwen4-apprentice.service
```
