# LXXVI–J1 · Round XVI

Stacked exactly on [PR #35](https://github.com/qsc032376-hash/flag-persistence-research/pull/35),
commit 5d8ffa07e7524af16200c5bc61f56f11e46a57a2,
branch junqi/j1-round15-certification. Only new additions in
round-16. **PARTIAL; J1 remains open.** No previous result,
counterexample, other workstream, or website has been modified.

Read [RESULTS](RESULTS.md), [proof dependencies and review](PROOF_DEPENDENCIES.md),
[Round XVI frontier](J1_FRONTIER_ROUND16.md), and the prior
[fifteen-round history](../round-15/ROUND_HISTORY.md).

| Task | Evidence | Exact reader |
|---|---|---|
| H79 | [shared-anchor core Hall](H79.md) | [h79.py](h79.py) |
| H80 | [measured path iff and depth cover](H80.md) | [h80.py](h80.py) |
| H81 | [actual spatial rooted law](H81.md) | [h81.py](h81.py) |
| H82 | [rank-symmetry neutral-window extraction](H82.md) | [h82.py](h82.py) |
| H83 | [arbitrary retention obstruction](H83.md), [actual prefix controls](H83_ESCAPE.md) | [h83.py](h83.py), [focus16.py](focus16.py) |

## Exact recursive replay

Requires Python 3.10+ assertions enabled, GNU g++ C++17 signed
128-bit support, and unchanged upstream repository tree.
The verification uses exact rational/integer arithmetic and no
network solver. From round-16:

~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

The default includes complete recursive Round XV replay (and all
earlier rounds), use --local only for local readers. The offline
revalidation package contains exact committed source, Git bundle
and COMMIT_SHA.txt. From an empty directory containing the ZIP:

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-XVI.zip "$dest"
git clone -b junqi/j1-round16-existence "$dest/Junqi-J1-Round-XVI.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=5d8ffa07e7524af16200c5bc61f56f11e46a57a2
test "$(git -C "$dest/gitcheck" rev-parse HEAD^)" = "$base"
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr --exclude=.git "$dest/gitcheck" "$dest/source"
cd "$dest/source/workstreams/junqi/j1-localization/round-16"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

This checks source, finite mathematical controls and scope.
Independent analytic review is separate from those controls.
No Lean formalization is claimed.
