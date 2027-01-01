# LXXVI-J1 · Round XIII

Based exactly on [PR #32](https://github.com/qsc032376-hash/flag-persistence-research/pull/32),
commit `fd150fec62bc01b4c24d8da1a39f2be125edb5af`, branch
`junqi/j1-round12-capacity`. No previous proof or counterexample is
changed. All results concern the designated asymptotic objective.
The global J1 problem remains open.

Read [RESULTS](RESULTS.md), [proof dependencies and review notes](PROOF_DEPENDENCIES.md),
[task ledger](TASK_LEDGER.csv), and the
[Round XIII frontier](J1_FRONTIER_ROUND13.md).

| Task | Main proof | Reader |
|---|---|---|
| H64 | [Actual residual capacities; alignment and old gap](H64.md) | [h64.py](h64.py) |
| H65 | [Recovery envelope and shared blocker budget](H65.md) | [h65.py](h65.py) |
| H66 | [Two exception capacities and multi-witness transport](H66.md) | [h66.py](h66.py) |
| H67 | [Two-sided medium-degree retention](H67.md) | [h67.py](h67.py) |
| H68 | [Six persistent structural boxes; direct retention obstruction](H68.md) | [focus13.py](focus13.py) |

## Offline replay

The exact readers require Python 3.10+, assertions enabled, and
GNU g++ with C++17 and signed 128-bit integer support on Linux.
No numerical optimizer or network access is necessary. From
`j1-localization/round-13`, with all inherited folders present:

~~~sh
set -eu
log=$(mktemp)
python3 -BS replay.py > "$log"
diff -u replay.log "$log"
~~~

The default also runs the full Round XII recursive upstream replay;
use `--local` to check only Round XIII. The reference transcript
is [replay.log](replay.log).

## Full offline ZIP

The delivered archive includes the exact committed repository tree
and a Git bundle for the Round XIII branch, with the upstream branch
history. Extract to an empty directory and compare the root commit
listed in `COMMIT_SHA.txt` with the bundle head. For example:

~~~sh
set -eu
dest=$(mktemp -d)
python3 -m zipfile -e Junqi-J1-Round-XIII.zip "$dest"
git clone -b junqi/j1-round13-bridge "$dest/Junqi-J1-Round-XIII.bundle" "$dest/gitcheck"
test "$(git -C "$dest/gitcheck" rev-parse HEAD)" = "$(cat "$dest/COMMIT_SHA.txt")"
base=fd150fec62bc01b4c24d8da1a39f2be125edb5af
git -C "$dest/gitcheck" diff --check "$base" HEAD
git -C "$dest/gitcheck" diff --name-only "$base" HEAD
diff -qr "$dest/gitcheck/workstreams/junqi/j1-localization/round-13" \
         "$dest/source/workstreams/junqi/j1-localization/round-13"
cd "$dest/source/workstreams/junqi/j1-localization/round-13"
python3 -BS replay.py > "$dest/actual.log"
diff -u replay.log "$dest/actual.log"
~~~

This verifies code, numerical certificates, and scope, not Lean
formalization of the continuous arguments.
