# LXXVI-J1 · Round VII

[Results](RESULTS.md) · [Five tasks](TASK_LEDGER.csv) ·
[Audit and regressions](PROOF_DEPENDENCIES.md) ·
[Open problems](J1_FRONTIER_ROUND7.md)

Base [PR 26](https://github.com/qsc032376-hash/flag-persistence-research/pull/26)
at 69b94e65000a7ae2b6cd0967b52dff7f5f698083. This round concerns
the **asymptotic designated** objective. J1 and all four remaining
global Focus 2 signatures are open.

## Reading order

1. [Death ranks](../round-6/DEATH_RANK_DUAL.md) defines the
   baseline. [Optimal rank exchanges](RANK7.md) proves a
   capacity inequality for every window, including the whole chain.
   [Forward balance](RIGHT7.md) applies it at singular deaths.
2. [Signed comparison](CAPACITY7.md) gives positive domains
   and an obstruction. [Block promotion](BLOCK7.md) and
   [proper splits](HOLES7.md) give separate score comparisons.
3. [Late bipartition](ODD7.md), [odd cycles](ODD7_CYCLES.md)
   and [a matching test for moving a block](TERMINAL7.md)
   use one original graph throughout.
4. [Focus 2](FOCUS7.md), [integer bound](FOCUS7_CLOCK.md),
   [directional stopping](STOP7.md) and [realizations](FOCUS7_WITNESSES.md)
   give the [scope of each sufficient test](focus7_domains.csv).
   The table is an index. The full profile conditions in the linked
   proofs are part of the hypotheses.

## Read-only replay

Use Python 3.10+ with assertions enabled and GNU g++ with C++17
and signed 128-bit integers. No network, numerical library or
optimizer is needed. The compiler writes to temporary directories.
Keep the sibling directories of this checkout. In this directory run

~~~sh
set -eu
receipt=$(mktemp)
python3 -BS replay.py > "$receipt"
diff -u replay.log "$receipt"
~~~

For a quick run use `python3 -BS replay.py --local`. This skips
the parent entry and its nested checks. The default checks the
Round VI receipt including Round V, the curvature certificate,
directional cap arithmetic, all ten new programs and the ledgers.
It can take several minutes. The [transcript](replay.log) records
a digest per program. Each individual receipt in `certificates/`
is also compared byte for byte. These programs verify computations,
coverage and finite examples. The continuous arguments require
mathematical review. No Lean verification is claimed.

From a directory holding the distribution zip, the clean-room
procedure is

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-VII.zip "$dest"
cd "$dest/j1-localization/round-7"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

The zip contains the Junqi subtree for replay and a Git bundle
for provenance. To inspect the commit separately one can run

~~~sh
git clone -b junqi/j1-round7-joint-capacity "$dest/Junqi-J1-Round-VII.bundle" "$dest/source"
git -C "$dest/source" diff --check 69b94e65000a7ae2b6cd0967b52dff7f5f698083 HEAD
~~~
