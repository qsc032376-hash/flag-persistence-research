#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -BS verify_stability.py
python3 -BS verify_quadratic_cone.py
python3 -BS verify_linear_core.py
python3 -BS verify_cubic_pentagon.py
python3 -BS verify_chronology_stability.py
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 -Wall -Wextra -pedantic -fsanitize=undefined verify_width.cpp -o "$tmp/verify_width"
"$tmp/verify_width"
