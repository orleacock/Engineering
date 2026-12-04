#!/usr/bin/env bash
# Idempotent workstation bootstrap & verifier for /home/orin/Projects/Engineering (Homunculus v2 + Apprentice + Dynamic Memory)
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROJECTS_DIR="$(dirname "$REPO_ROOT")"
ALCHEMICAL_DIR="${PROJECTS_DIR}/Alchemical3D"
HOMUNCULUS_DIR="${ALCHEMICAL_DIR}/Homunculus"
APPRENTICE_DIR="${ALCHEMICAL_DIR}/Apprentice"
MEMORY_DIR="${REPO_ROOT}/memory"
GEMINI_CFG="${HOME}/.gemini/config"
OBSIDIAN_CFG="${HOME}/.config/obsidian/obsidian.json"

MODE="apply"
UPDATE_OBSIDIAN=0

for arg in "$@"; do
    case "$arg" in
        --check) MODE="check" ;;
        --update-obsidian) UPDATE_OBSIDIAN=1 ;;
        -h|--help)
            echo "Usage: $(basename "$0") [--check] [--update-obsidian]"
            exit 0
            ;;
        *)
            echo "Unknown option: $arg" >&2
            exit 2
            ;;
    esac
done

errors=0

ensure_link() {
    local link_path="$1"
    local link_target="$2"
    local expected_real="$3"

    if [[ "$MODE" == "check" ]]; then
        if [[ ! -L "$link_path" ]] || [[ "$(realpath -m "$link_path")" != "$(realpath -m "$expected_real")" ]]; then
            echo "[FAIL] Symlink mismatch: $link_path (expected -> $expected_real)" >&2
            errors=$((errors + 1))
        else
            echo "[OK]   $link_path -> $(readlink "$link_path")"
        fi
    else
        mkdir -p "$(dirname "$link_path")"
        if [[ -e "$link_path" && ! -L "$link_path" ]]; then
            echo "[SKIP/WARN] Non-symlink already exists at $link_path — refusing to overwrite" >&2
            errors=$((errors + 1))
            return
        fi
        ln -sfn "$link_target" "$link_path"
        echo "[LINK] $link_path -> $link_target"
    fi
}

ensure_managed_hook_link() {
    local link_path="$1"
    local link_target="$2"
    local expected_real="$3"

    if [[ "$MODE" == "check" ]]; then
        if [[ ! -L "$link_path" ]] || [[ ! -x "$link_path" ]] || [[ "$(realpath -m "$link_path")" != "$(realpath -m "$expected_real")" ]]; then
            echo "[FAIL] Managed hook symlink mismatch or non-executable: $link_path (expected -> $expected_real)" >&2
            errors=$((errors + 1))
        else
            echo "[OK]   $link_path -> $(readlink "$link_path")"
        fi
    else
        mkdir -p "$(dirname "$link_path")"
        if [[ -e "$link_path" && ! -L "$link_path" ]]; then
            if head -n 5 "$link_path" 2>/dev/null | grep -qE '^# Homunculus (v2 )?(Universal Git|Non-Blocking Git)'; then
                rm -f "$link_path"
                ln -sfn "$link_target" "$link_path"
                echo "[MIGRATE-LINK] $link_path -> $link_target"
            else
                echo "[SKIP/WARN] Custom non-Homunculus hook exists at $link_path — refusing to overwrite" >&2
                errors=$((errors + 1))
            fi
            return
        fi
        ln -sfn "$link_target" "$link_path"
        echo "[LINK] $link_path -> $link_target"
    fi
}

echo "=== Engineering Workstation Bootstrap (${MODE^^}) ==="
echo "Repo Root: ${REPO_ROOT}"

# 1. Homunculus v2 Plugin (~/.gemini/config/plugins/homunculus)
HOM_PLUGIN_DST="${GEMINI_CFG}/plugins/homunculus"
if [[ -f "${HOMUNCULUS_DIR}/scripts/install.py" ]]; then
    if [[ "$MODE" == "check" ]]; then
        if [[ -f "${HOM_PLUGIN_DST}/.homunculus-manifest.json" ]] && PYTHONPATH="$HOM_PLUGIN_DST" python3 -B -m homunculus status >/dev/null 2>&1; then
            echo "[OK]   $HOM_PLUGIN_DST (Homunculus v2 plugin installed & healthy)"
        else
            echo "[FAIL] Homunculus v2 plugin missing or unhealthy: $HOM_PLUGIN_DST" >&2
            errors=$((errors + 1))
        fi
    else
        python3 -B "${HOMUNCULUS_DIR}/scripts/install.py" --client antigravity --packs all --clean-legacy-symlinks
    fi
fi

# 2. Local Workstation-Only MCP Skill (gmail-workspace-assistant)
GMAIL_SKILL_DIR="${REPO_ROOT}/scripts/gmail_mcp/gmail-workspace-assistant"
if [[ -f "${GMAIL_SKILL_DIR}/SKILL.md" ]]; then
    ensure_link "${GEMINI_CFG}/skills/gmail-workspace-assistant" "../../../Projects/Engineering/scripts/gmail_mcp/gmail-workspace-assistant" "$GMAIL_SKILL_DIR"
fi

# 3. Apprentice Sidecar Plugin (~/.gemini/config/plugins/apprentice)
APP_PLUGIN_DST="${GEMINI_CFG}/plugins/apprentice"
if [[ -f "${APPRENTICE_DIR}/scripts/install.py" ]]; then
    if [[ "$MODE" == "check" ]]; then
        if [[ -f "${APP_PLUGIN_DST}/.apprentice-manifest.json" ]]; then
            echo "[OK]   $APP_PLUGIN_DST (Apprentice plugin installed)"
        else
            echo "[FAIL] Apprentice plugin missing: $APP_PLUGIN_DST" >&2
            errors=$((errors + 1))
        fi
    else
        python3 -B "${APPRENTICE_DIR}/scripts/install.py" --client antigravity
    fi
fi

# 4. Private Engineering Repo Git Hooks (.git/hooks/*)
if [[ -d "${REPO_ROOT}/.git/hooks" ]]; then
    if [[ -f "${REPO_ROOT}/scripts/git_pre_commit_boundary.sh" ]]; then
        ensure_link "${REPO_ROOT}/.git/hooks/pre-commit" "../../scripts/git_pre_commit_boundary.sh" "${REPO_ROOT}/scripts/git_pre_commit_boundary.sh"
    fi
    if [[ -f "${REPO_ROOT}/scripts/pre_push_engineering_guard.sh" ]]; then
        ensure_link "${REPO_ROOT}/.git/hooks/pre-push" "../../scripts/pre_push_engineering_guard.sh" "${REPO_ROOT}/scripts/pre_push_engineering_guard.sh"
    fi
    if [[ -f "${HOMUNCULUS_DIR}/templates/hooks/post-worktree-sync.sh" ]]; then
        for wt_hook in post-checkout post-merge post-rewrite; do
            ensure_link "${REPO_ROOT}/.git/hooks/${wt_hook}" "../../../Alchemical3D/Homunculus/templates/hooks/post-worktree-sync.sh" "${HOMUNCULUS_DIR}/templates/hooks/post-worktree-sync.sh"
        done
    fi
fi

# 5. Public / Org Alchemical-3D Multi-Repo Boundary Hooks
if [[ -f "${REPO_ROOT}/scripts/git_pre_commit_boundary.sh" && -f "${REPO_ROOT}/scripts/pre_push_engineering_guard.sh" ]]; then
    shopt -s nullglob dotglob
    for alch_repo in "${ALCHEMICAL_DIR}/"*; do
        repo_base="$(basename "$alch_repo")"
        [[ "$repo_base" == "." || "$repo_base" == ".." ]] && continue
        [[ -d "${alch_repo}/.git/hooks" ]] || continue
        ensure_managed_hook_link "${alch_repo}/.git/hooks/pre-commit" "../../../../Engineering/scripts/git_pre_commit_boundary.sh" "${REPO_ROOT}/scripts/git_pre_commit_boundary.sh"
        ensure_managed_hook_link "${alch_repo}/.git/hooks/pre-push" "../../../../Engineering/scripts/pre_push_engineering_guard.sh" "${REPO_ROOT}/scripts/pre_push_engineering_guard.sh"
        if [[ -f "${HOMUNCULUS_DIR}/templates/hooks/post-worktree-sync.sh" ]]; then
            if [[ "$repo_base" == "Homunculus" ]]; then
                wt_rel_target="../../templates/hooks/post-worktree-sync.sh"
            else
                wt_rel_target="../../../Homunculus/templates/hooks/post-worktree-sync.sh"
            fi
            for wt_hook in post-checkout post-merge post-rewrite; do
                ensure_managed_hook_link "${alch_repo}/.git/hooks/${wt_hook}" "$wt_rel_target" "${HOMUNCULUS_DIR}/templates/hooks/post-worktree-sync.sh"
            done
        fi
    done
    shopt -u nullglob dotglob
fi

# 6. Parent Projects & Home Umbrella Configs
UMBRELLA_HOMUNCULUS_SRC="${REPO_ROOT}/scripts/umbrella_configs/Projects.homunculus.json"
HOME_HOMUNCULUS_SRC="${REPO_ROOT}/scripts/umbrella_configs/Home.homunculus.json"
HOME_HOMUNCULUS_DST="${HOMUNCULUS_HOME_CFG_DST:-${HOME}/.homunculus.json}"
UMBRELLA_GEMINIIGNORE_SRC="${REPO_ROOT}/.geminiignore"
if [[ -d "$PROJECTS_DIR" && -f "$UMBRELLA_HOMUNCULUS_SRC" && -f "$HOME_HOMUNCULUS_SRC" && -f "$UMBRELLA_GEMINIIGNORE_SRC" ]]; then
    for pair in "${UMBRELLA_HOMUNCULUS_SRC}:${PROJECTS_DIR}/.homunculus.json" "${HOME_HOMUNCULUS_SRC}:${HOME_HOMUNCULUS_DST}" "${UMBRELLA_GEMINIIGNORE_SRC}:${PROJECTS_DIR}/.geminiignore"; do
        src_cfg="${pair%%:*}"
        dst_cfg="${pair##*:}"
        if [[ "$MODE" == "check" ]]; then
            if [[ ! -f "$dst_cfg" ]] || ! cmp -s "$src_cfg" "$dst_cfg"; then
                echo "[FAIL] Umbrella config missing or out of sync: $dst_cfg (expected parity with $src_cfg)" >&2
                errors=$((errors + 1))
            else
                echo "[OK]   $dst_cfg (in sync)"
            fi
        else
            cp -f "$src_cfg" "$dst_cfg"
            echo "[SYNC] $dst_cfg <- $src_cfg"
        fi
    done
fi

# 7. Retired Workspace .agents Guard & Dangling Symlink Check
if [[ -e "${REPO_ROOT}/.agents" || -L "${REPO_ROOT}/.agents" ]]; then
    if [[ "$MODE" == "check" ]]; then
        echo "[FAIL] Retired duplicate .agents directory exists: ${REPO_ROOT}/.agents" >&2
        errors=$((errors + 1))
    else
        rm -rf "${REPO_ROOT}/.agents"
        echo "[PRUNE] Removed retired duplicate directory: ${REPO_ROOT}/.agents"
    fi
fi

for scan_dir in "${GEMINI_CFG}/rules" "${GEMINI_CFG}/skills" "${HOME}/.agents/rules" "${HOME}/.agents/skills"; do
    [[ -d "$scan_dir" ]] || continue
    shopt -s nullglob dotglob
    for entry in "${scan_dir}/"*; do
        if [[ -L "$entry" && ! -e "$entry" ]]; then
            dead_target="$(readlink "$entry" || true)"
            if [[ "$MODE" == "check" ]]; then
                echo "[FAIL] Dangling symlink: $entry -> $dead_target"
                errors=$((errors + 1))
            else
                rm -f "$entry"
                echo "[PRUNE] Removed dangling symlink: $entry -> $dead_target"
            fi
        fi
    done
    shopt -u nullglob dotglob
done

# 8. Optional Obsidian Vault Registry Check
if [[ "$UPDATE_OBSIDIAN" -eq 1 && -f "$OBSIDIAN_CFG" ]]; then
    python3 -B - "$OBSIDIAN_CFG" "$MEMORY_DIR" << 'PY' || errors=$((errors + 1))
import json, sys
cfg_path, vault_dir = sys.argv[1], sys.argv[2]
data = json.loads(open(cfg_path, encoding="utf-8").read())
paths = [v.get("path") for v in data.get("vaults", {}).values()]
if vault_dir in paths:
    print(f"[OK]   Obsidian vault registered at {vault_dir}")
else:
    print(f"[FAIL] Obsidian vault path {vault_dir} not found in {cfg_path}: {paths}", file=sys.stderr)
    sys.exit(1)
PY
fi

if [[ "$errors" -gt 0 ]]; then
    echo "Bootstrap finished with ${errors} error(s)." >&2
    exit 1
fi
echo "Bootstrap ${MODE} completed cleanly (0 errors)."
