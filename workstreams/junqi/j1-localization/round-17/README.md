# LXXVI–J1 · Round XVII

Stacked exactly on [PR #36](https://github.com/qsc032376-hash/flag-persistence-research/pull/36),
commit 61c32038a61cd4e8ed99527208b1d088b38f0a60,
branch junqi/j1-round16-existence. Only additions in round-17.
**PARTIAL; J1 remains open.** Earlier proofs, counterexamples,
other member files and website have not been modified.

Read [results](RESULTS.md), [proof dependencies/review](PROOF_DEPENDENCIES.md),
[remaining frontier](J1_FRONTIER_ROUND17.md) and the
[prior fifteen-round register](../round-15/ROUND_HISTORY.md).

| Task | Proof | Reader |
|---|---|---|
| H84 | [symmetry-free proper-window extraction](H84.md) | [h84.py](h84.py) |
| H85 | [ranked circle invariance and fixed-rank optimum](H85.md) | [h85.py](h85.py) |
| H86 | [robust high-core augmentation](H86.md) | [h86.py](h86.py) |
| H87 | [actual atom orders and one-sixth tie pressure](H87.md) | [h87.py](h87.py) |
| H88 | [joint continuous structural incompatibility](H88.md) | [h88.py](h88.py) |

## Complete recursive replay

Python 3.10+ (assertions enabled), GNU g++ C++17 with signed 128-bit
support, and unchanged upstream tree are needed. Exact rational
and integer controls require no network or numerical optimizer.
From round-17:

~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

Default includes complete recursive Round XVI and all earlier
rounds. Use --local only to skip upstream. The supplied offline
archive contains exact committed source, Git bundle and COMMIT_SHA.txt.
From an empty directory with Junqi-J1-Round-XVII.zip:

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-XVII.zip "$dest"
git clone -b junqi/j1-round17-rank-rigidity "$dest/Junqi-J1-Round-XVII.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=61c32038a61cd4e8ed99527208b1d088b38f0a60
test "$(git -C "$dest/gitcheck" rev-parse HEAD^)" = "$base"
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr --exclude=.git "$dest/gitcheck" "$dest/source"
cd "$dest/source/workstreams/junqi/j1-localization/round-17"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

This verifies exact source, finite controls and scope. Independent
analytic review is separate and finite controls are not continuum
proofs. No Lean formalization claimed.
