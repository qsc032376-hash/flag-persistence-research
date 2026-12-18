#!/bin/sh
# Replay every computation of this workstream.  Standard library Python 3 and a
# C++17 compiler; networkx is used only to enumerate the graph atlas (n<=7).
set -e
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o qstar qstar.cpp
g++ -O2 -std=c++17 -o regret_replay regret_replay.cpp
g++ -O2 -std=c++17 -o afc_ce afc_counterexample.cpp
g++ -O2 -std=c++17 -o afc_ls afc_local_search.cpp
g++ -O2 -std=c++17 -o qstar_r qstar_r.cpp
g++ -O2 -std=c++17 -o tight_search tight_family_search.cpp
g++ -O2 -std=c++17 -o projection_test projection_test.cpp
echo "== Theorem M certificate (exact rationals / integers)"; python3 -B theorem_m_certificate.py 300
echo "== independent regret replay (C++ __int128)"; ./regret_replay 300
echo "== lemma audit"; python3 -B lemma_check.py 20000 1; python3 -B lemma_check.py 20000 2
echo "== ledger replay"; python3 -B ledger_check.py 400 7
echo "== capped hole scans"; for a in "4 5 1 1 4" "5 5 1 1 3" "4 5 2 2 3" "4 6 1 1 3"; do python3 -B scan_caps.py $a | grep "^#"; done
echo "== hole scans"; for a in "3 3 4" "3 4 6" "2 5 5" "3 5 5" "4 4 6"; do python3 -B scan_holes.py $a | grep "^#"; done
echo "== adaptive cut rules, exhaustive"; for n in 5 6 7; do python3 -B scan_adaptive.py $n; done
echo "== AFC counterexamples (exact)"; ./afc_ce 1 1 4 7; ./afc_ce 10 5 40 75; python3 -B afc_check.py 1 1 4 7; python3 -B afc_continuum_certificate.py
echo "== AFC local search (heuristic)"; ./afc_ls 50 11 5000 12 20 0.38 0.5 | tail -1
echo "== unified nonbipartite comparison"; python3 -B unified_check.py 3000 1; python3 -B unified_check.py 3000 2
echo "== Theorem N (activation-respecting)"; python3 -B theorem_n_check.py
echo "== equality family (exact, fill-first only)"; for n in 20 36 52; do p=$(python3 -c "print(round(0.4326*$n))"); ./tight_search 1 $n $((p-1)) 2 0 1; ./tight_search 1 $n $((p-1)) 3 0 1; done
echo "== two-sided capacity (TC1-TC3)"; python3 -B two_sided_check.py 20000 1
echo "== joint charging: necessity witnesses"; python3 -B payer_witness_check.py; ./projection_test 10 1 0.38 0.5 1500 10 14
./projection_test 8 3 0.38 0.5 800 10 12 payer free
echo "== LXXIII exceptional decomposition"; python3 -B exceptional_decomposition_check.py
echo "== LXXIV second-order nonbipartite"; python3 -B second_order_nonbipartite.py
echo "== LXXV clone domination"; python3 -B clone_domination_check.py
echo "== E5 residual boxes"; (cd e5 && python3 -B verify_e5.py | tail -n 3)
echo "== J3 inversion penalty"; (cd j3 && python3 -B inversion_penalty_check.py | tail -n 1)
echo "== J4 interface and chain"; (cd j4 && python3 -B interface_check.py | tail -n 1 && python3 -B check_chain.py | tail -n 1)
if [ "$1" = "--full" ]; then
  echo "== LXXV same-split test (slow)"; python3 -B same_split_test.py
  echo "== LXXIII-C exact tests (slow)"; python3 -B exceptional_c_tests.py 40 1
  echo "== adaptive cut rule, random (slow)"; for n in 8 9 10; do python3 -B random_adaptive.py $n 150 $n; done
fi
echo "== ALL PASS"
