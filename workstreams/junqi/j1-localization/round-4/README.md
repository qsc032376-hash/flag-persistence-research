# LXXVI-J1 · Round IV

The [five-class family](FIVE_CLASS_THEOREM.md) has a strict upper for
all chronological suffixes. [Focus 2](FOCUS2_COMPLETE.md) and J1 remain open.
All numerical score statements concern designated original lifetimes.

* [Results](RESULTS.md) · [Main theorems](MAIN_THEOREMS.md) · [33 assignments](TASK_LEDGER.csv) · [Closure register](CLOSURE_LEDGER.csv)
* [Six routes](FIVE_CLASS_DECOMPOSITION.md) · [Layered incidence](BILATERAL_CONCENTRATION.md) · [Clock proof](SEVEN_REGION_CLOCKS.md) · [Cut neighborhood](FIVE_CLASS_NEIGHBORHOOD.md)
* [Focus 1](FOCUS1_ROUND4.md) · [Focus 2 partition](FOCUS2_PARTITION.md) · [Focus 3](FOCUS3_ROUND4.md) · [Global 66](ROW66_ROUND4.md) · [Whole Focus upper](FOCUSED_HISTORY.md)
* [Edit classification](EDIT_EQUALITY_CLASSIFICATION.md) · [499 inputs](remaining_boxes_v3.csv) · [Global-only supplement](GLOBAL_CANDIDATES.md)
* [Root tests](ROOT_STATIONARITY.md) · [Open lemma](J1_FRONTIER_ROUND4.md) · [Dependencies](PROOF_DEPENDENCIES.md) · [Proof gaps](PROOF_GAPS.md) · [20 checks](LIGHT_RESULTS.md)

## Empty-directory offline replay

Use Python 3.10 or later with the standard library and assertions enabled.
Allow several minutes for the full integer grid computations. The driver
reads the other Junqi directories at this revision. It needs neither
Git history nor network for Round IV. From the repository root run

```sh
set -eu
dest=$(mktemp -d)
git archive HEAD:workstreams/junqi | tar -xf - -C "$dest"
cd "$dest/j1-localization/round-4"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
```

For the distributed offline package, start in the folder containing the zip.

```sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-IV.zip "$dest"
cd "$dest/j1-localization/round-4"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
```

The driver compares the logs byte for byte. It checks the ledger and
[separate light checks](light_replay.py), including the profile
series, 70 multinomial classes, signed controls and variation receipts.
The main [integer certificate](five_class_certificate.py) is standalone.
For its three left-end split inputs use the independent arithmetic of
[profile.py](light_checks/profile.py). The [Focus run](focus2_coverage.py)
also evaluates profile S and the combined 100000-bin bound. The
[global run](global_round4.py) recomputes the 499-row table without
regeneration. Its optional `--write` mode is unnecessary. The additional
[global maximizer check](global_candidates.py) has its own transcript.
All computations use exact integers or fractions. The analytical
inferences about continuous paths and marked laws are for review.

## Optional historical checks

The [parent replay](../round-3/README.md) can be run separately.
The zip also includes a Git bundle for the older production checks
requiring immutable source revisions. From the extracted Round IV
directory, with Git, a C++17 sanitizer toolchain and GNU timeout, run

```sh
git clone --quiet --branch junqi/j1-round4-closure "$dest/Junqi-J1-Round-IV.bundle" "$dest/history"
cd "$dest/history/workstreams/junqi/j1-localization/round-3"
python3 -BS replay.py --parents > "$dest/parents.log"
tail -n 9 "$dest/parents.log" | diff -u replay.log -
```

The bundle contains the review branch and two archival refs so the
production checks can read their pinned Git blobs. The six additional
parent transcripts are checked inside that driver. Budgets in the
task ledger are the requested allocations. They are not elapsed-time
measurements. No central acceptance or Lean verification is implied.
