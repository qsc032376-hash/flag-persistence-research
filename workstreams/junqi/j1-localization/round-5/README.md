# LXXVI-J1 · Round V

[Results](RESULTS.md) · [Main theorems](MAIN_THEOREMS.md) · [15 assignments](TASK_LEDGER.csv) · [Logical audit](PROOF_DEPENDENCIES.md) · [Open steps](PROOF_GAPS.md)

**J1 remains open.** We obtain the sharp optimum and explicit stability
for histories admitting vertex horizons, close global E6 row 5 for
arbitrary suffixes, and exclude the fourth-round extreme-row example.
The benchmark concerns designated original lifetimes. See the
[remaining question](J1_FRONTIER_ROUND5.md) and
[counterexamples](COUNTEREXAMPLES.md) before using the restrictions.

## Review routes

* [Global windows, reconstruction and the ranked optimum](ZERO_DEFECT.md) · [Diagonal pair obstruction](PAIR_BOUND.md) · [Optimized deletion](UNIFORM_DELETION.md)
* [H24](EXTREME_LOW_ROW.md) · [Multiple roots](MULTIROOT_ATTACHMENT.md) · [Full rows](FULL_ROWS.md) · [Joint degree bands](LOW_TAILS.md)
* [Focus 1](FOCUS1_ROUND5.md) · [Focus 2](FOCUS2_CLOSURE.md) · [Focus 3](FOCUS3_ROUND5.md) · [Global 66](ROW66_ROUND5.md)
* [Whole cell 5](ROW5_ALL.md) · [1,161 leaves](certificates/row5_leaves.csv) · [Independent-set estimates](INDEPENDENT_PRICING.md) · [E6 register](certificates/e6_round5.csv)
* [Outer boxes](GLOBAL_RECERTIFICATION.md) · [v4 table](remaining_boxes_v4.csv) · [Focus signatures](focus2_remaining.csv)

## Empty-directory replay

Use Python 3.10 or later, standard library, assertions enabled.
All paths used by the driver resolve relative to the script. Allow
several minutes for the exact integer grids. From a clean checkout
at the review commit use

```sh
set -eu
dest=$(mktemp -d)
git archive HEAD:workstreams/junqi | tar -xf - -C "$dest"
cd "$dest/j1-localization/round-5"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
```

For the distributed archive start in its containing directory instead.

```sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-V.zip "$dest"
cd "$dest/j1-localization/round-5"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
```

The [driver](replay.py) compares every Round V numerical transcript
byte for byte, regenerates the two-scope candidate table and checks
the exact signed leaf receipts without writing to them. To inspect
just the independent tiling and price checks run
`python3 -BS verify_row5.py`. It reads the 30 slab prices as inputs
and does not invoke the generating procedure. The full driver also
recomputes those prices. Zero additional rounding and window entries
mean the upper already includes all errors. The replay does not
formalize the analytical claims.

## Upstream replay

The [parent receipt](certificates/parents.log) lists the executed
parent checks. After the zip extraction above, the following commands
also reproduce historical checks requiring pinned Git objects.
Use Git, GNU timeout, and a C++17 compiler with sanitizer support.

```sh
set -eu
git clone -q --branch junqi/j1-round5-closure-offensive "$dest/Junqi-J1-Round-V.bundle" "$dest/history"
cd "$dest/history/workstreams/junqi"
python3 -BS certify_constant.py
python3 -BS verify_bipartite.py
python3 -BS effective-local-radius/verify_curvature.py
python3 -BS verify_betti_bridge.py > "$dest/bridge"
diff -u betti_bridge_replay.log "$dest/bridge"
python3 -BS verify_finite_sampling.py > "$dest/edit"
diff -u finite_sampling_replay.log "$dest/edit"
cd j1-localization/round-4
python3 -BS replay.py > "$dest/four"
diff -u replay.log "$dest/four"
cd ../round-3
python3 -BS replay.py --parents > "$dest/three"
tail -n 9 "$dest/three" | diff -u replay.log -
```

The other six transcripts are checked internally in the last
driver, including contact, refinement, E6 and historical production
verifiers. The bundle includes archival refs for those objects.
Budgets in the ledger are allocations supplied in the assignment.
No merge, independent central acceptance or Lean verification is claimed.
