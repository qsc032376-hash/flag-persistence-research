# LXXVI-J1 · Round VIII

[Results](RESULTS.md) · [Task ledger](TASK_LEDGER.csv) ·
[Proof dependencies](PROOF_DEPENDENCIES.md) ·
[Focus domains](focus8_domains.csv) · [Open problems](J1_FRONTIER_ROUND8.md)

Base [PR 27](https://github.com/qsc032376-hash/flag-persistence-research/pull/27)
at 51c59c671956247861b4e64ecd6321d19247454f. This round studies
the asymptotic designated-prefix objective. **J1 remains open.**

* H39 gives a [joint exchange](DOUBLE8.md) and an [obstruction
  to removing double witnesses](DOUBLE8_EXAMPLE.md).
* H40 extends [the exact bipartite calculation](HOLES8.md).
  Read the [failure of the enhanced comparison](HOLES8_BOUNDARY.md)
  together with the [alternative completion](HOLES8_REPAIR.md).
* H41 develops [global witness pricing](ODD8.md) and a separate
  [all-order theorem](ODD8_ATTACHMENT.md).
* H42 proves [a strict upper for each Correlated prefix and its
  neighborhood](CORRELATED8.md) and a [selective deletion test](COHORT8.md).
* H43 gives [five global tests](TAIL8.md). The [one-sided row
  theorem](ROWTAIL8.md) joins H42 and H43 on a different domain.

## Offline verification

Use Python 3.10 or later with assertions enabled and GNU g++ with
C++17 and signed 128-bit integers. Use the sibling directories at
the same commit. No optimizer, network, Python package or credentials
are required. The compiler writes to temporary directories.

~~~sh
python3 -BS replay.py > /tmp/j1-r8.log
diff -u replay.log /tmp/j1-r8.log
~~~

For new programs alone run `python3 -BS replay.py --local`, which
omits the parent line. For the optional second calculation of every
large H42 grid, allow several additional minutes.

~~~sh
python3 -BS joint8.py --full > /tmp/j1-r8-full.log
diff -u certificates/joint8_full.log /tmp/j1-r8-full.log
~~~

From the directory holding the distribution zip, a clean replay is

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-VIII.zip "$dest"
cd "$dest/j1-localization/round-8"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

The zip includes the Junqi subtree and a self-contained Git bundle.
To inspect provenance after extraction, run

~~~sh
git clone -b junqi/j1-round8-time-and-tails "$dest/Junqi-J1-Round-VIII.bundle" "$dest/source"
git -C "$dest/source" diff --check 51c59c671956247861b4e64ecd6321d19247454f HEAD
~~~

The programs certify arithmetic, cell coverage and finite controls.
The continuous arguments are in the proof files.
