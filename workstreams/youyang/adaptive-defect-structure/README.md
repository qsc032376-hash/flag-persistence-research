# Youyang — adaptive partitions and overlapping defects

Start with [RESULTS.md](RESULTS.md). The follow-up round is in [AFC_DISPROOF.md](AFC_DISPROOF.md) [UNIFIED_NONBIPARTITE.md](UNIFIED_NONBIPARTITE.md) [ACTIVATION_RESPECTING.md](ACTIVATION_RESPECTING.md) [TIGHTNESS_AND_OBSTRUCTIONS.md](TIGHTNESS_AND_OBSTRUCTIONS.md) [TWO_SIDED_CAPACITY.md](TWO_SIDED_CAPACITY.md) [JOINT_CHARGING.md](JOINT_CHARGING.md) [EXCEPTIONAL_DECOMPOSITION.md](EXCEPTIONAL_DECOMPOSITION.md) [SECOND_ORDER_NONBIPARTITE.md](SECOND_ORDER_NONBIPARTITE.md) [UNCONDITIONAL_LOSS_ATTEMPT.md](UNCONDITIONAL_LOSS_ATTEMPT.md) [E5_RESIDUAL_BOXES.md](E5_RESIDUAL_BOXES.md), [BETTI_LOCAL_ENTRY.md](BETTI_LOCAL_ENTRY.md) and [PROOF_CHAIN.md](PROOF_CHAIN.md). The main proof is in [MULTI_RECTANGLE.md](MULTI_RECTANGLE.md), supported by [PATH_REGRET.md](PATH_REGRET.md), [ADAPTIVE_PARTITIONS.md](ADAPTIVE_PARTITIONS.md), [OVERLAP_INEQUALITIES.md](OVERLAP_INEQUALITIES.md) and [COUNTEREXAMPLES_AND_OPEN.md](COUNTEREXAMPLES_AND_OPEN.md).

To reproduce everything, run `sh run_all.sh` (add `--full` for the slow random tests).

| file | role |
|---|---|
| `qstar.cpp` | exact $Q^*(H)$ over all chronologies (subset DP), independent of earlier code |
| `common.py` | shared helpers: the biclique lattice optimum $S^*(p,q)$ and the batch interface |
| `theorem_m_certificate.py` | exact regret DP and 480 interval inequalities for Theorem M |
| `regret_replay.cpp` | independent `__int128` replay of the regret margins |
| `lemma_check.py`, `ledger_check.py` | exact randomised audits of every finite lemma and of the ledger |
| `scan_holes.py`, `scan_caps.py`, `scan_adaptive.py`, `random_adaptive.py` | exact counterexample searches |
| `path_dp.py`, `Fnum.py`, `explore_regret.py` | exploration only (floating point); not part of any certificate |
| `afc_counterexample.cpp`, `afc_check.py`, `afc_continuum_certificate.py` | exact AFC counterexamples (two independent implementations) and the certified infinite family |
| `afc_local_search.cpp` | heuristic search over chronologies for AFC violations by aspect |
| `unified_check.py` | exact audit of the unified nonbipartite identities U1–U3 |
| `qstar_r.cpp`, `theorem_n_check.py` | exact activation-respecting optimum and Theorem N/N′ checks |
| `tight_family_search.cpp` | targeted search on the families where AFC is tight; equality-family replays |
| `two_sided_check.py` | exact audit of the two-sided capacity theorem and its sharpness family |
| `projection_test.cpp`, `payer_witness_check.py` | non-monotone projection search; payer-necessity witness and its independent replay |
| `exceptional_decomposition_check.py`, `exceptional_c_tests.py` | LXXIII: exhaustive decomposition check, budget identity, odd-cycle bounds; exact nonbipartite tests |
| `second_order_nonbipartite.py` | LXXIV: embedding identity, fill–kill game DP, face constants |
| `clone_domination_check.py`, `same_split_test.py` | LXXV: Lemma A rational check; exact finite same-split comparison |
| `e5/` | E5: residual-box ledgers, score certificate, coupled rules, exact witnesses, block capacity; replay `verify_e5.py` |
| `j3/` | J3: inversion-penalty checks, localization table |
| `j4/` | J4: pinned dependency chain + replay checker, interface checks, finite-size ledger |
