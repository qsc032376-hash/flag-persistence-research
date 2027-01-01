# LXXVI-J1 · Round XI

Based on [PR 30](https://github.com/qsc032376-hash/flag-persistence-research/pull/30)
at 255c9019f762e2986f492b5ca361b41c771992b4.

Read the [results](RESULTS.md), [review register](PROOF_DEPENDENCIES.md)
and [remaining implication](J1_FRONTIER_ROUND11.md).
J1 and all four residual Focus 2 signatures are open.

| Task | Main proof | Companion material |
|---|---|---|
| H54 | [Signed dual and pressure](DUAL11.md) | [Odd test with prescribed ranks](SHADOW11.md) |
| H55 | [Neutral windows](NEUTRAL11.md) | [Uniform density obstruction](DENSITY11.md) |
| H56 | [Concentrated core](COMPLETION11.md) | [Advance price](COMPLETION11_CLOCK.md), [exterior payment](COMPLETION11_SPOKES.md) |
| H57 | [Two-sided removal](LAYERS11.md) | [Equal moments and interval family](LAYERS11_EXAMPLES.md) |
| H58 | [First passage and score tests](FOCUS11_CLOCK.md) | [Realizable earlier survivors](FOCUS11.md) |

[Task ledger](TASK_LEDGER.csv) · [Focus domains](focus11_domains.csv) ·
[Reference transcript](replay.log)

## Offline replay

Use Python 3.10 or newer with assertions enabled and GNU g++ with
C++17 and signed 128-bit integers on Linux. Use the Junqi subtree
at this commit, including earlier rounds. The readers compile
temporary executables and require no network or numerical optimizer.
Run from this directory.

~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

The default compares all six new readers byte for byte with the
certificates and recursively checks the parent transcript. To
limit the run to Round XI, use the following commands.

~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py --local > "$log"
tail -n +2 replay.log | diff -u - "$log"
~~~

These checks do not formalize the continuous arguments. See the
review register for dependencies and counterexample scope.

## From the delivered zip

The archive includes a Git bundle with this branch and two
archival references inherited from earlier work. Starting in
the folder holding the zip, use an empty temporary directory.

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-XI.zip "$dest"
cd "$dest/j1-localization/round-11"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
git clone -b junqi/j1-round11-matching "$dest/Junqi-J1-Round-XI.bundle" "$dest/source"
base=255c9019f762e2986f492b5ca361b41c771992b4
git -C "$dest/source" diff --check "$base" HEAD
git -C "$dest/source" diff --name-only "$base" HEAD
diff -qr "$dest/source/workstreams/junqi/j1-localization/round-11" "$PWD"
~~~
