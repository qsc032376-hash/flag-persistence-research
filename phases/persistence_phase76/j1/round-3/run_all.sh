#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -BS verify_grade_tests.py
python3 -BS verify_low_degree_mass.py
python3 -BS verify_prefix_surgery.py
(cd cert && python3 -BS verify_snapshot_restart.py)
(cd profile && python3 -BS verify_support.py)
(cd structure && python3 -BS verify_moment_wedge.py)
(cd variation && python3 -B verify_root_tail.py)
(cd support && python3 -BS verify_cubic_profile.py)
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
c++ -std=c++17 -O3 -Wall -Wextra -pedantic -fsanitize=undefined -fno-sanitize-recover focus/verify_three.cpp -o "$tmp/three"
"$tmp/three"
