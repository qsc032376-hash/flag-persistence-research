# LXXVI-J1 · Round IX

[Findings](RESULTS.md) · [Task ledger](TASK_LEDGER.csv) ·
[Domain index](focus9_domains.csv) · [Dependencies](PROOF_DEPENDENCIES.md) ·
[Remaining questions](J1_FRONTIER_ROUND9.md)

Based on [PR 28](https://github.com/qsc032376-hash/flag-persistence-research/pull/28)
at 84cb41bb34fc2f7fd5f24f5b73edae50a1e27618. All results concern
the designated objective. **J1 remains open.**

* H44 retains [the full order loss](HALL9.md) and determines the
  second-order loss for the connected thin attachments.
* H45 proves a [linear exterior budget](COMPLETION9.md) via
  [actual spoke deadlines](SPOKES9.md). See [lifting](LIFT9.md)
  for finite normalization and weighted attachments.
* H46 combines [terminal routing and matching](ODD9.md) and
  separately gives [four all-order estimates](ODD9_GRID.md).
* H47 uses [a common column price](TAIL9.md). The
  [combined H46–H47 result](JOINT9.md) allows internal originals,
  uncapped rows and a small arbitrary exceptional set.
* H48 gives [exchange constraints from root stationarity](SWAP9.md).

## Offline replay

Use Python 3.10+ with assertions enabled, GNU g++ with C++17 and
signed 128-bit integers, and the sibling directories from this
commit. No network, external Python packages or solver is needed.
Compilers use temporary directories. From this directory run

~~~sh
python3 -BS replay.py > /tmp/r9.log
diff -u replay.log /tmp/r9.log
python3 -BS independent9.py > /tmp/reverse.log
diff -u certificates/independent9.log /tmp/reverse.log
~~~

The first command recomputes the primary certificates, runs the
curvature reader and recursively replays R8 and its upstream chain.
The second recomputes all 27 positive grid certificates from the
opposite direction. For this round alone, replay.py --local skips
the parent line. With --deep it additionally invokes independent9.py
and appends one digest to the standard transcript.
For a slower Python-only cross-check of the first four terminal
potentials use

~~~sh
python3 -BS independent9.py --python 4 > /tmp/python4.log
diff -u certificates/python4.log /tmp/python4.log
~~~

The optional --python 27 computes the Python version on all cases.
Only the four-case Python receipt is claimed. The two full checks
are the forward integer and backward integer programs. The reverse
build uses signed overflow instrumentation. Continuous inequalities
and graph limit arguments are in the proof notes.

## From the distribution archive

From the directory containing the zip, use an empty destination.

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-IX.zip "$dest"
cd "$dest/j1-localization/round-9"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
python3 -BS independent9.py > "$dest/backward.log"
diff -u certificates/independent9.log "$dest/backward.log"
~~~

The zip contains the Junqi subtree and an offline Git bundle.
For provenance and a check of the changed paths run

~~~sh
git clone -b junqi/j1-round9-completion-and-pricing "$dest/Junqi-J1-Round-IX.bundle" "$dest/source"
base=84cb41bb34fc2f7fd5f24f5b73edae50a1e27618
git -C "$dest/source" diff --check "$base" HEAD
git -C "$dest/source" diff --name-only "$base" HEAD
~~~
