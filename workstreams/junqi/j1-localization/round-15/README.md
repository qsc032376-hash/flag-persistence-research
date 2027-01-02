# LXXVI–J1 · Round XV

Exact stacked base: [PR #34](https://github.com/qsc032376-hash/flag-persistence-research/pull/34),
commit 92e49ec8c12cd0cc4ad42a0807c51f3896e05902, branch
junqi/j1-round14-integration. The only changes are additions in
Round XV. Old counterexamples, other members, and website unchanged.

**Research status: PARTIAL. J1 is open.** This round expands the
actual signed direction and residual matching characterization; it
does not prove universal availability of a closing trial.

Start with [RESULTS](RESULTS.md), [fifteen-round historical register](ROUND_HISTORY.md),
[proof dependencies](PROOF_DEPENDENCIES.md) and [remaining frontier](J1_FRONTIER_ROUND15.md).

| Task | Proof | Reader |
|---|---|---|
| H74 | [signed directional gain](H74.md) | [h74.py](h74.py) |
| H75 | [independent Hall, repair covers, actual augmentation](H75.md) | [h75.py](h75.py) |
| H76 | [strict recovery and actual atom ties](H76.md) | [h76.py](h76.py) |
| H77 | [integrated interval and open implication](H77.md) | [h77.py](h77.py) |
| H78 | [retained caps and partial deletion](H78.md), [escape control](H78_ESCAPE.md) | [h78.py](h78.py), [focus15.py](focus15.py) |

## Revalidation

Requires Python 3.10+ (assertions enabled), GNU g++ C++17 with signed
128-bit integer support, and unchanged upstream tree.
All included numerical controls are exact rational/integer arithmetic;
no optimizer or network needed. From round-15:

~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

The default includes the entire recursive Round XIV replay, not merely
R14's local controls. Use --local to skip upstream replays.
The delivered offline package contains the exact committed source,
Git bundle and COMMIT_SHA.txt. In an empty working directory containing
Junqi-J1-Round-XV.zip:

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-XV.zip "$dest"
git clone -b junqi/j1-round15-certification "$dest/Junqi-J1-Round-XV.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=92e49ec8c12cd0cc4ad42a0807c51f3896e05902
test "$(git -C "$dest/gitcheck" rev-parse HEAD^)" = "$base"
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr --exclude=.git "$dest/gitcheck" "$dest/source"
cd "$dest/source/workstreams/junqi/j1-localization/round-15"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

This verifies exact artifacts and regression transcripts. Independent
mathematical checks are separate from finite control programs;
no new Lean formalization is claimed.
