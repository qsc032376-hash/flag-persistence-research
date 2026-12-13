#!/usr/bin/env bash
# From any directory, run "bash workstreams/junqi/replay_e5_e6.sh".
set -euo pipefail
cd "$(dirname "$0")"
directory=$(mktemp -d)
trap 'rm -rf -- "$directory"' EXIT
compile() {
  g++ -std=c++17 -Wall -Wextra -Werror -O3 -fsanitize=undefined \
    -fno-sanitize-recover=all "$1" -o "$directory/program"
}
printf '%s\n' 'Maximum cuts and entry'
(cd e5-cut
 python3 -BS verify.py | diff - replay.log
 python3 -BS verify_entry.py | diff - entry.log)
printf '%s\n' 'Biregular neighborhood'
(cd e5-biregular
 compile verify_middle.cpp
 (python3 -BS verify_bounds.py && "$directory/program") | diff - replay.log)
printf '%s\n' 'Two rectangle profiles and mixed cuts'
(cd e5-profile
 compile verify_profile.cpp
 (python3 -BS verify_witnesses.py && "$directory/program") | diff - replay.log)
printf '%s\n' 'Weighted three-clock estimates and interpolation'
(cd e5-cap
 python3 -BS verify_cap.py | diff - replay.log
 python3 -BS verify_aspect.py | diff - aspect.log
 compile focused_cap.cpp
 "$directory/program" tilt | diff - ../e6-joint/tilt.log)
printf '%s\n' 'Repaired joint ledgers and witnesses'
(cd e6-joint
 (python3 -BS verify.py && python3 -BS check_cases.py) | diff - replay.log)
printf '%s\n' 'E5 and E6 certificates matched.'
