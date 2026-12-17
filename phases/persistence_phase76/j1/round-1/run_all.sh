#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -BS verify_internal_scale.py
python3 -BS verify_moment_bands.py
python3 -BS verify_degree_detector.py
python3 -BS verify_superlinear_gate.py
python3 -BS verify_optimized_gate.py
python3 -BS verify_max_holes.py
python3 -BS verify_moment_obstruction.py
python3 -BS verify_connected_obstruction.py
python3 -BS check_linear_collision.py
python3 -BS - <<'PY'
from pathlib import Path
s=Path('EXTREMAL_STRUCTURE.md').read_text()
exec(s.split(chr(96)*3+'python\n',1)[1].split(chr(96)*3,1)[0])
PY
