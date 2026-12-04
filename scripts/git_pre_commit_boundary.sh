#!/usr/bin/env bash
# Homunculus v2 Universal Git Pre-Commit Boundary Gate
# Governed by: 1. Accuracy & Truth -> 2. Efficiency -> 3. Data Safety -> 4. Speed
set -euo pipefail

CALLER_DIR="$(cd "$(dirname "$0")" && pwd)"
if [[ "$(basename "$CALLER_DIR")" == "hooks" && "$(basename "$(dirname "$CALLER_DIR")")" == ".git" ]]; then
    REPO_ROOT="$(cd "${CALLER_DIR}/../.." && pwd)"
elif REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)"; then
    :
else
    REPO_ROOT="$(git -C "$CALLER_DIR" rev-parse --show-toplevel)"
fi

PYTHON_BIN=""
if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
else
    echo "[BLOCKED] Python 3.10+ is required to run Homunculus pre-commit boundary verification." >&2
    exit 1
fi

exec "$PYTHON_BIN" -B - "$REPO_ROOT" << 'PY'
import os
import sys
from pathlib import Path

repo = Path(sys.argv[1]).resolve()

# Resolve Homunculus v2 runtime (installed plugin preferred, source repo fallback)
candidates = [
    Path(os.environ.get("HOMUNCULUS_INSTALLED_ROOT", "") or (Path.home() / ".gemini" / "config" / "plugins" / "homunculus")).expanduser().resolve(),
    Path.home() / "Projects" / "Alchemical3D" / "Homunculus",
]
v2_root = next((c for c in candidates if (c / "homunculus" / "__init__.py").is_file()), None)
if v2_root is None:
    print(f"[BLOCKED] Could not locate Homunculus v2 runtime for {repo.name}. Run Homunculus install.sh.", file=sys.stderr)
    sys.exit(1)

if str(v2_root) not in sys.path:
    sys.path.insert(0, str(v2_root))

safety_cfg = os.environ.get("HOMUNCULUS_BOUNDARY_CONFIG", "").strip()
if not safety_cfg:
    for cand in (
        repo / "homunculus_safety.json",
        repo.parent / "homunculus_safety.json",
        Path.home() / "Projects" / "Engineering" / "homunculus_safety.json",
    ):
        if cand.is_file():
            safety_cfg = str(cand.resolve())
            break

from homunculus.safety import scan_staged

bnd = scan_staged(repo, safety_config=safety_cfg or None)
if bnd.get("exit_code", 0) != 0:
    print(f"[BLOCKED] Homunculus v2 pre-commit boundary violation in {repo.name}:", file=sys.stderr)
    for item in bnd.get("findings", []):
        print(f"  - {item}", file=sys.stderr)
    sys.exit(int(bnd.get("exit_code", 1)) or 1)
sys.exit(0)
PY
