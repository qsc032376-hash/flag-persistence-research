# LXXVI-J1 · Round XII

Based on [PR 31](https://github.com/qsc032376-hash/flag-persistence-research/pull/31)
at 93a380f329482931bd6e5333b45c4b92c0ce244a.

Read the [results](RESULTS.md), [dependency register](PROOF_DEPENDENCIES.md),
[task ledger](TASK_LEDGER.csv), [Focus 2 index](focus12_domains.csv)
and [remaining problems](J1_FRONTIER_ROUND12.md). J1 is open.

| Task | Main proof | Additional results |
|---|---|---|
| H59 | [Shared diagonal capacity](DIAGONALS12.md) | [Midpoint obstruction](COLLISION12.md) |
| H60 | [Six pair budgets](SIX12.md) | [Guarded matching](BRIDGE12.md), [actual time](RECOVERY12.md) |
| H61 | [Root entropy](PRESSURE12.md) | [Rank occupancy](PRESSURE12_WINDOWS.md), [localized bounds](PRESSURE12_DIAGONALS.md) |
| H62 | [Two passage thresholds](PASSAGE12.md) | [All-order extensions](EXTENDED12.md) |
| H63 | [Four families](FOCUS12.md) | [Retention by overlap](FOCUS12_RETENTION.md) |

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

The default compares all seven new readers byte for byte with the
certificates and recursively checks the parent transcript. To
limit the run to Round XII, use the following commands.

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
python3 -m zipfile -e Junqi-J1-Round-XII.zip "$dest"
cd "$dest/j1-localization/round-12"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
git clone -b junqi/j1-round12-capacity "$dest/Junqi-J1-Round-XII.bundle" "$dest/source"
base=93a380f329482931bd6e5333b45c4b92c0ce244a
git -C "$dest/source" diff --check "$base" HEAD
git -C "$dest/source" diff --name-only "$base" HEAD
diff -qr "$dest/source/workstreams/junqi/j1-localization/round-12" "$PWD"
~~~
