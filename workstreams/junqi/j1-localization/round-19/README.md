# LXXVI–J1 · Round XIX

Stacked exactly on [PR #38](https://github.com/qsc032376-hash/flag-persistence-research/pull/38),
commit 3f226def035faa8a17874b14df6994f74366c381, branch
junqi/j1-round18-cutoff-pressure. All changes are additions within
round-19. **PARTIAL; J1 remains open.** Earlier counterexamples,
other workstreams, and website unchanged.

Read [results](RESULTS.md), [proof dependencies/review](PROOF_DEPENDENCIES.md),
[new frontier](J1_FRONTIER_ROUND19.md) and the prior
[fifteen-round register](../round-15/ROUND_HISTORY.md).

| Task | Proof | Exact reader |
|---|---|---|
| H94 | [tail cutoff calculus and strict recovery](H94.md) | [h94.py](h94.py) |
| H95 | [coupled initial/tail budget and forced cumulative onset](H95.md) | [h95.py](h95.py) |
| H96 | [second-order spatial root and joint perturbation](H96.md) | [h96.py](h96.py) |
| H97 | [nonproper guards and no-source control](H97.md) | [h97.py](h97.py) |
| H98 | [retained-width refinement and nonuniform bad-tail trim](H98.md) | [h98.py](h98.py) |

## Complete recursive replay

Requires Python 3.10+ (assertions enabled), GNU g++ C++17 with signed
128-bit support, immutable upstream tree. Numerical controls use
exact rational/integer arithmetic, not a network optimizer.

From round-19:
~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

The default includes complete recursive Round XVIII replay and all
earlier rounds. Use --local only to skip upstream. The offline
archive contains exact committed source, Git bundle and COMMIT_SHA.txt.

From an empty directory with Junqi-J1-Round-XIX.zip:
~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-XIX.zip "$dest"
git clone -b junqi/j1-round19-cutoff-rigidity "$dest/Junqi-J1-Round-XIX.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=3f226def035faa8a17874b14df6994f74366c381
test "$(git -C "$dest/gitcheck" rev-parse HEAD^)" = "$base"
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr --exclude=.git "$dest/gitcheck" "$dest/source"
cd "$dest/source/workstreams/junqi/j1-localization/round-19"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

This verifies exact source, conditional finite controls and scope.
Independent analytic review is separate. No Lean formalization.
