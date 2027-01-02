# LXXVI–J1 · Round XVIII

Stacked exactly on [PR #37](https://github.com/qsc032376-hash/flag-persistence-research/pull/37),
commit 2c29705e58f49d2816cc29bc5722f5113d6bec44, branch
junqi/j1-round17-rank-rigidity. All changes are additions within
round-18. **PARTIAL; J1 remains open.** Earlier counterexamples,
other workstreams, and website unchanged.

Read [results](RESULTS.md), [proof dependencies/review](PROOF_DEPENDENCIES.md),
[new frontier](J1_FRONTIER_ROUND18.md) and the prior
[fifteen-round register](../round-15/ROUND_HISTORY.md).

| Task | Proof | Exact reader |
|---|---|---|
| H89 | [minimal actual reverse requests and tail cutoff](H89.md) | [h89.py](h89.py) |
| H90 | [initial cutoff-cap and threshold plateau](H90.md) | [h90.py](h90.py) |
| H91 | [inhomogeneous key pressure and actual chronological improvement](H91.md) | [h91.py](h91.py) |
| H92 | [nonproper guarded window extraction](H92.md) | [h92.py](h92.py) |
| H93 | [mixed retained cut and exact H49 exclusion](H93.md) | [h93.py](h93.py) |

## Complete recursive replay

Requires Python 3.10+ (assertions enabled), GNU g++ C++17 with signed
128-bit support, immutable upstream tree. Numerical controls use
exact rational/integer arithmetic, not a network optimizer.

From round-18:
~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

The default includes complete recursive Round XVII replay and all
earlier rounds. Use --local only to skip upstream. The offline
archive contains exact committed source, Git bundle and COMMIT_SHA.txt.

From an empty directory with Junqi-J1-Round-XVIII.zip:
~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-XVIII.zip "$dest"
git clone -b junqi/j1-round18-cutoff-pressure "$dest/Junqi-J1-Round-XVIII.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=2c29705e58f49d2816cc29bc5722f5113d6bec44
test "$(git -C "$dest/gitcheck" rev-parse HEAD^)" = "$base"
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr --exclude=.git "$dest/gitcheck" "$dest/source"
cd "$dest/source/workstreams/junqi/j1-localization/round-18"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

This verifies exact source, conditional finite controls and scope.
Independent analytic review is separate. No Lean formalization.
