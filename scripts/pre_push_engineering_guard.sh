#!/usr/bin/env bash
# Homunculus v2 Universal Git Pre-Push Boundary, Remote-Lock & Author-Identity Gate
# Governed by: 1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed
set -euo pipefail

if ! REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)"; then
    CALLER_DIR="$(dirname "$0")"
    REPO_ROOT="$(git -C "${CALLER_DIR}/../.." rev-parse --show-toplevel 2>/dev/null || git -C "$CALLER_DIR" rev-parse --show-toplevel)"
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

V2_ROOT="${HOMUNCULUS_INSTALLED_ROOT:-${HOME}/.gemini/config/plugins/homunculus}"
if [[ ! -f "${V2_ROOT}/homunculus/safety/_boundary_engine.py" ]]; then
    V2_ROOT="${HOME}/Projects/Alchemical3D/Homunculus"
fi

if [[ ! -f "${V2_ROOT}/homunculus/safety/_boundary_engine.py" ]]; then
    echo "[BLOCKED] Could not locate Homunculus v2 runtime from ${REPO_ROOT}. Run Homunculus install.sh." >&2
    exit 1
fi

if [[ -z "${HOMUNCULUS_BOUNDARY_CONFIG:-}" ]]; then
    if [[ -f "${REPO_ROOT}/homunculus_safety.json" ]]; then
        export HOMUNCULUS_BOUNDARY_CONFIG="${REPO_ROOT}/homunculus_safety.json"
    elif [[ -f "${HOME}/Projects/Engineering/homunculus_safety.json" ]]; then
        export HOMUNCULUS_BOUNDARY_CONFIG="${HOME}/Projects/Engineering/homunculus_safety.json"
    fi
fi

exec env PYTHONPATH="${V2_ROOT}" "$PYTHON_BIN" -B -c \
    "import sys; from homunculus.safety import _boundary_engine as eng; sys.exit(eng.main(sys.argv[1:]))" \
    --repo "$REPO_ROOT" \
    --push-stdin \
    --remote-name "${1:-origin}" \
    --remote-url "${2:-}"
