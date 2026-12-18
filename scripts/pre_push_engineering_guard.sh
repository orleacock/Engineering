#!/usr/bin/env bash
# Homunculus v2 Universal Git Pre-Push Boundary, Remote-Lock & Author-Identity Gate
# Governed by: 1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed
set -euo pipefail

CALLER_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null || true)"
if [[ -z "$REPO_ROOT" ]]; then
    if [[ "$(basename "$CALLER_DIR")" == "hooks" && "$(basename "$(dirname "$CALLER_DIR")")" == ".git" ]]; then
        REPO_ROOT="$(cd "${CALLER_DIR}/../.." && pwd)"
    else
        REPO_ROOT="$(git -C "$CALLER_DIR" rev-parse --show-toplevel 2>/dev/null || pwd)"
    fi
fi

PYTHON_BIN=""
if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
else
    echo "[BLOCKED] Python 3.10+ is required to run Homunculus pre-push boundary verification." >&2
    exit 1
fi

V2_ROOT=""
for candidate in \
    "${HOMUNCULUS_INSTALLED_ROOT:-${HOME}/.gemini/config/plugins/homunculus}" \
    "${HOMUNCULUS_ROOT:-}" \
    "${HOME}/Projects/Alchemical3D/Homunculus" \
    "${REPO_ROOT}"
do
    if [[ -n "$candidate" && -f "${candidate}/homunculus/__init__.py" && -f "${candidate}/homunculus/safety/__main__.py" ]]; then
        V2_ROOT="$candidate"
        break
    fi
done

if [[ -z "$V2_ROOT" ]]; then
    echo "[BLOCKED] Could not locate Homunculus v2 runtime (homunculus/safety/__main__.py) from ${REPO_ROOT}. Run Homunculus install.sh." >&2
    exit 1
fi

if [[ -z "${HOMUNCULUS_BOUNDARY_CONFIG:-}" ]]; then
    if [[ -f "${REPO_ROOT}/homunculus_safety.json" ]]; then
        export HOMUNCULUS_BOUNDARY_CONFIG="${REPO_ROOT}/homunculus_safety.json"
    elif [[ -f "${HOME}/Projects/Engineering/homunculus_safety.json" ]]; then
        export HOMUNCULUS_BOUNDARY_CONFIG="${HOME}/Projects/Engineering/homunculus_safety.json"
    fi
fi

exec env PYTHONPATH="${V2_ROOT}" "$PYTHON_BIN" -B -m homunculus.safety \
    --repo "$REPO_ROOT" \
    --push-stdin \
    --remote-name "${1:-origin}" \
    --remote-url "${2:-}"
