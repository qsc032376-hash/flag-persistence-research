# LXXVI-J1 · Round X

Based on [PR 29](https://github.com/qsc032376-hash/flag-persistence-research/pull/29)
at ab508ead2aafc7def30e91340a4e15fc90191729.

**J1 is open.** Start with [results](RESULTS.md), the
[ten-round guide](TEN_ROUNDS.md) and [remaining implication](J1_FRONTIER_ROUND10.md).
The objective is the asymptotic score for designated originals.
The [proof register](PROOF_DEPENDENCIES.md) distinguishes
fixed-prefix guarantees, global restrictions and finite lifting.

| Task | Main proof | Additional details |
|---|---|---|
| H49 | [Bilateral deletion](BILATERAL10.md) | [Retained clocks and deletion fees](certificates/bilateral10.log) |
| H50 | [Incomplete core](COMPLETION10.md) | [Inverse clocks](CLOCK10.md), [spoke payments](SPOKES10.md) |
| H51 | [Residual matching](MATCH10.md) | [Protected deadlines and applications](MATCH10_BOXES.md) |
| H52 | [Guarded exchange](EXCHANGE10.md) | [Tilted matching and its obstruction](EXCHANGE10_TERMINAL.md) |
| H53 | [Three layered regions](FOCUS10_CLOCK.md) | [Constructions, prior screens and cut balls](FOCUS10.md) |

[Task ledger](TASK_LEDGER.csv) · [Focus index](focus10_domains.csv)
· [Replay receipt](replay.log)

## Reproduce

Use Python 3.10 or newer with assertions enabled, GNU g++ supporting
C++17 and signed 128-bit integers, and the Junqi subtree at this
commit. The readers use the standard library, temporary compiler
outputs and fixed certificates. No solver or network is needed.

~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

The default runs all Round X readers and the default Round IX
chain. It compares every new reader's stdout byte for byte with
its log, including reverse propagation for 23 full signed grids.
The ledger and proof links are checked as well. For Round X
only, skip the parent line in the reference transcript.

~~~sh
python3 -BS replay.py --local > "$log"
tail -n +2 replay.log | diff -u - "$log"
~~~

The optional slower Python implementation for the full H53 grids
is available with python3 -BS focus10.py --full. The claimed
Python comparison is for the 24 smaller grids. The full grids
use two integer C++ propagations. The mathematical implications
are for independent analytical review. There is no Lean claim.

## From the offline archive

Use an empty extraction directory. The zip also includes a
self-contained Git bundle with the research branch and two
archival refs inherited from earlier rounds.

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-X.zip "$dest"
cd "$dest/j1-localization/round-10"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
git clone -b junqi/j1-round10-joint-rigidity "$dest/Junqi-J1-Round-X.bundle" "$dest/source"
base=ab508ead2aafc7def30e91340a4e15fc90191729
git -C "$dest/source" diff --check "$base" HEAD
git -C "$dest/source" diff --name-only "$base" HEAD
diff -qr "$dest/source/workstreams/junqi/j1-localization/round-10" "$PWD"
~~~
