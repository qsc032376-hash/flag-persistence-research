# LXXVI-J1 · Round XIV

Based exactly on [PR #33](https://github.com/qsc032376-hash/flag-persistence-research/pull/33),
commit 854a88fce82e182aa9e27636650133f4e099ee8e, branch
junqi/j1-round13-bridge. All changes are additions within this
Round XIV directory. No other workstream, website, or previous
counterexample is modified. **J1 stays open.**

Read the [results](RESULTS.md), [dependency and review register](PROOF_DEPENDENCIES.md),
[task ledger](TASK_LEDGER.csv), and
[remaining frontier](J1_FRONTIER_ROUND14.md).

| Task | Research | Exact readers |
|---|---|---|
| H69 | [Floor-aware precommitment and Hall gap](H69.md) | [h69.py](h69.py) |
| H70 | [Exact surplus and coupled exception cones](H70.md) | [h70.py](h70.py) |
| H71 | [Shared normalized recovery and actual root pressure](H71.md) | [h71.py](h71.py) |
| H72 | [Integrated directional obstruction and certificate ledger](H72.md) | [h72.py](h72.py) |
| H73 | [Asymmetric retained clock](H73.md), [new escape family](H73_ESCAPE.md) | [h73.py](h73.py), [focus14.py](focus14.py) |

## Replay and offline verification

Require Python 3.10+ (assertions enabled), GNU g++ C++17 with signed
128-bit integer support, and the unchanged upstream repository tree.
The verification uses exact rational/integer arithmetic and no
network or numerical optimizer. From round-14:

~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

The default checks every new reader and the full recursive upstream
Round XIII transcript. Use --local to check only this round.
The delivered offline archive contains the exact committed source
tree, its branch history in the Git bundle, and COMMIT_SHA.txt.
From an empty folder containing Junqi-J1-Round-XIV.zip:

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-XIV.zip "$dest"
git clone -b junqi/j1-round14-integration "$dest/Junqi-J1-Round-XIV.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=854a88fce82e182aa9e27636650133f4e099ee8e
test "$(git -C "$dest/gitcheck" rev-parse HEAD^)" = "$base"
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr --exclude=.git "$dest/gitcheck" "$dest/source"
cd "$dest/source/workstreams/junqi/j1-localization/round-14"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

This checks exact source, numerical certificates, and scope.
The continuous arguments require mathematical review; no new
Lean formalization is claimed.
