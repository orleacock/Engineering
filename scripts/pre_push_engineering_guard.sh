#!/usr/bin/env bash
# Homunculus Universal Git Pre-Push Boundary, Remote-Lock & Author-Identity Gate
# Governed by: 1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed
# Dynamically resolves Homunculus root via .homunculus.json or relative Homunculus/ folder (zero hardcoded paths).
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

# Homunculus v2 Fast-Path (preferred whenever ~/.gemini/config/plugins/homunculus is installed)
V2_PLUGIN="${HOMUNCULUS_INSTALLED_ROOT:-${HOME}/.gemini/config/plugins/homunculus}"
if [[ -f "${V2_PLUGIN}/homunculus/safety/_boundary_engine.py" ]]; then
    if [[ -z "${HOMUNCULUS_BOUNDARY_CONFIG:-}" ]]; then
        if [[ -f "${REPO_ROOT}/homunculus_safety.json" ]]; then
            export HOMUNCULUS_BOUNDARY_CONFIG="${REPO_ROOT}/homunculus_safety.json"
        elif [[ -f "${HOME}/Projects/Engineering/homunculus_safety.json" ]]; then
            export HOMUNCULUS_BOUNDARY_CONFIG="${HOME}/Projects/Engineering/homunculus_safety.json"
        fi
    fi
    exec env PYTHONPATH="${V2_PLUGIN}" "$PYTHON_BIN" -B -c \
        "import sys; from homunculus.safety import _boundary_engine as eng; sys.exit(eng.main(sys.argv[1:]))" \
        --repo "$REPO_ROOT" \
        --push-stdin \
        --remote-name "${1:-origin}" \
        --remote-url "${2:-}"
fi

HOMUNCULUS_ROOT="$("$PYTHON_BIN" - "$REPO_ROOT" << 'PY'
import json, os, sys
from pathlib import Path

repo = Path(sys.argv[1]).resolve()
env_root = os.environ.get("HOMUNCULUS_ROOT", "").strip()
if env_root and Path(env_root).is_dir():
    print(Path(env_root).resolve())
    sys.exit(0)

for d in (repo, *repo.parents):
    cfg = d / ".homunculus.json"
    if cfg.is_file():
        try:
            data = json.loads(cfg.read_text(encoding="utf-8"))
            rel = data.get("homunculus_rel_path", "")
            if rel:
                cand = (d / rel).resolve()
                if (cand / "HOMUNCULUS_START_HERE.md").is_file():
                    print(cand)
                    sys.exit(0)
        except Exception:
            pass
    if (d / "HOMUNCULUS_START_HERE.md").is_file():
        print(d)
        sys.exit(0)
    if (d / "Homunculus" / "HOMUNCULUS_START_HERE.md").is_file():
        print((d / "Homunculus").resolve())
        sys.exit(0)
    if (d / "Alchemical3D" / "Homunculus" / "HOMUNCULUS_START_HERE.md").is_file():
        print((d / "Alchemical3D" / "Homunculus").resolve())
        sys.exit(0)
print("")
PY
)"

if [[ -z "$HOMUNCULUS_ROOT" || ! -f "${HOMUNCULUS_ROOT}/scripts/audit_data_boundary.py" ]]; then
    echo "[BLOCKED] Could not resolve Homunculus root from ${REPO_ROOT}. Set HOMUNCULUS_ROOT or run install.sh." >&2
    exit 1
fi

if [[ -z "${HOMUNCULUS_BOUNDARY_CONFIG:-}" ]]; then
    if [[ -f "${REPO_ROOT}/homunculus_safety.json" ]]; then
        export HOMUNCULUS_BOUNDARY_CONFIG="${REPO_ROOT}/homunculus_safety.json"
    elif [[ -f "${HOMUNCULUS_ROOT}/../homunculus_safety.json" ]]; then
        export HOMUNCULUS_BOUNDARY_CONFIG="$(cd "${HOMUNCULUS_ROOT}/.." && pwd)/homunculus_safety.json"
    elif [[ -f "${HOMUNCULUS_ROOT}/../../Engineering/homunculus_safety.json" ]]; then
        export HOMUNCULUS_BOUNDARY_CONFIG="$(cd "${HOMUNCULUS_ROOT}/../../Engineering" && pwd)/homunculus_safety.json"
    fi
fi

exec "$PYTHON_BIN" "${HOMUNCULUS_ROOT}/scripts/audit_data_boundary.py" \
    --repo "$REPO_ROOT" \
    --push-stdin \
    --remote-name "${1:-origin}" \
    --remote-url "${2:-}"
