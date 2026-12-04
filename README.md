# Engineering Workstation Umbrella (`orleacock/Engineering`)

Private personal engineering umbrella repository backing up the Dual-Mode Engineering Memory vault (`memory/`), workstation bootstrap & boundary hooks (`scripts/`), Dual-Account Gmail MCP server (`scripts/gmail_mcp/`), local model database (`scripts/model_db.py`), and enterprise engineering packages (`NEA_v2.2.3/`).

> [!IMPORTANT]
> **Account & Entity Separation (`homunculus_safety.json` 3-Compartment Firewall)**:
> - **Personal Umbrella (`orleacock` — Compartment `private`)**: `/home/orin/Projects/Engineering/` $\rightarrow$ `git@github-orleacock:orleacock/Engineering.git` (author `orleacock@gmail.com`).
> - **Alchemical-3D Organization (`Orin-Alchemical-3D` — Compartment `public`)**: `/home/orin/Projects/Alchemical3D` $\rightarrow$ `git@github-alchemical:Alchemical-3D/{repo_name}.git` (author `109475365+Orin-Alchemical-3D@users.noreply.github.com`).
> - **Clean-Room Framework (`Homunculus` — Compartment `cleanroom`)**: `/home/orin/Projects/Alchemical3D/Homunculus` (strict zero-PII / zero-path / zero-pip gate via `homunculus_audit(mode="portability" | "boundary_worktree")`).
> - Directory-scoped Git identities (`~/.gitconfig` `[includeIf]`) and isolated SSH host aliases (`~/.ssh/config`: `github-orleacock` vs. `github-alchemical`) route commits and pushes automatically by directory.

## Directory Layout

| Path | Scope | Description |
| :--- | :--- | :--- |
| `../Alchemical3D/Homunculus/` | Single-Source Clean-Room AI Engine (`v2`) | Canonical `Homunculus` v2 repository (`git@github-alchemical:Alchemical-3D/Homunculus.git`): pure-stdlib `homunculus/` package (FTS5 dynamic memory, claim verifier, boundary/portability auditors, CoW sandbox, `PreToolUse` CoreGuard, 4-tool MCP server), `skills/core/`, optional `skills/packs/` (`studio`, `hardware`, `learning`, `voice`), and cross-OS `scripts/install.py`. |
| `../Alchemical3D/Apprentice/` | Standalone Local LLM Sidecar Plugin (`1.0.1`) | Pure Python 3.10+ stdlib local inference sidecar (`4` orthogonal MCP tools: `apprentice_read`, `apprentice_draft`, `apprentice_review`, `apprentice_runtime`), loopback auto-discovery (`llama.cpp`, `LM Studio`, `Ollama`), and Antigravity plugin (`scripts/install.py` $\rightarrow$ `~/.gemini/config/plugins/apprentice/`). |
| `memory/` | Dynamic Markdown Memory Vault (`obsidian`) | 100% writable Git-backed Markdown indexed automatically into `.cache/memory_fts.db` (FTS5): per-project dossiers (`Projects/<Project>/`), visual `Directory/` spine, single-writer `Tasks/*.md`, `Standards_and_Specs/`, `Principles/`, `Host_Runtime/`, `Templates/`, and `Diagrams/`. |
| `study_briefs/` | Non-Consumed Study Root | Sibling holding directory for `/teach-me` `Brief+` artifacts (`README.md` tracked; generated briefs quarantined via `.gitignore`, `.geminiignore`, and `.stignore`). |
| `NEA_v2.2.3/` | NetCom Engineering Assistant | Portable `NEA v2.2.3` M365 Copilot 6-Agent Declarative Suite & OpenXML Inspector/Repair Tool. |
| `scripts/` | Workstation Hooks, Bootstrap & MCP | `bootstrap_workstation.sh`, `git_pre_commit_boundary.sh`, `pre_push_engineering_guard.sh`, `model_db.py`, `umbrella_configs/{Projects,Home}.homunculus.json`, and `scripts/gmail_mcp/` (`gmail_mcp_server.py` + workstation-local `gmail-workspace-assistant` skill). |

## Clean-Slate Workstation Restore

```bash
# 1. Clone private umbrella repository via personal SSH alias
git clone git@github-orleacock:orleacock/Engineering.git ~/Projects/Engineering

# 2. Install Homunculus v2 & Apprentice plugins, sync umbrella configs, and wire multi-repo git hooks
~/Projects/Engineering/scripts/bootstrap_workstation.sh --update-obsidian

# 3. Verify workstation setup and dynamic memory health
~/Projects/Engineering/scripts/bootstrap_workstation.sh --check --update-obsidian
PYTHONPATH=~/.gemini/config/plugins/homunculus python3 -B -m homunculus memory --memory-root ~/Projects/Engineering/memory audit
```

## Offline-Only Local Assets (Excluded from Online Git)

- `../Alchemical3D/Homunculus/skills/packs/voice/author-voice-cadence/corpus_inbox/*` (raw Discord export; only `.gitkeep` is tracked online).
- `study_briefs/*` (generated disposable `/teach-me` `Brief+` study notes; only `study_briefs/README.md` is tracked online).
- `memory/.cache/` & `memory/.obsidian/workspace.json` (disposable FTS5 index & volatile UI state).
