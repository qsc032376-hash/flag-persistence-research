# LXXVI-J1 · Round III

**Open.** The main results are the exact density threshold for a prescribed
edit bound, 211 structurally impossible parent boxes, and joint
attachment and chronology estimates on specified subregions.
No complete Focus row is claimed.

* [Results](RESULTS.md) · [25 assignments](TASK_LEDGER.csv) · [Dependencies](PROOF_DEPENDENCIES.md)
* [Attachment accounting](JOINT_ATTACHMENT.md) · [Nonuniform holes](GENERAL_HOLE_RIGIDITY.md) · [Dense extension](CORE_HOLE_BRIDGE.md)
* [Clock layers](CONSISTENT_CLOCKS.md) · [Row 66](ROW66_EXCLUSION.md) · [Focus 2](FOCUS2_CLOSURE.md) · [Remaining cases](focus2_remaining.csv)
* [Projection](MULTI_PROJECTION.md) · [Sharp threshold](GLOBAL_RECERTIFICATION.md) · [710 certificates](remaining_boxes_v2.csv)
* [Light checks](LIGHT_RESULTS.md) · [Approximation](FINITE_TYPE_REDUCTION.md) · [Open proposition](FRONTIER.md)

## Offline replay

Use Python 3.10 or later with assertions enabled. The default replay
uses the standard library and the files in this branch. It writes
no evidence files, and compares the two generated 710-row tables
and the seven individual logs byte for byte. The Python programs
check arithmetic and regressions. Analytical proofs require review.

From the repository root in a clean checkout, one may export the
Junqi subtree and work in an empty temporary directory.

```sh
dest=$(mktemp -d)
git archive HEAD:workstreams/junqi | tar -xf - -C "$dest"
cd "$dest/j1-localization/round-3"
python3 -BS replay.py > "$dest/current.log"
diff -u replay.log "$dest/current.log"
```

For the distributed subtree zip, extract to an empty folder and use
the last three commands with `dest` set to the extraction directory.
To check an individual table use `python3 -BS global_replay.py`
or `python3 -BS multi_projection.py`. Their optional `--write`
mode regenerates tables and is not used in replay. The slowest
default check is the comparison on continuous Focus 2 cells.

In a Git checkout with the frozen parent history and both production
objects available, `python3 -BS replay.py --parents` also checks the
six older transcripts. This optional path requires a C++17 compiler,
the sanitizer toolchain, GNU timeout and Git objects 994566d1 and
7127342f. Its output begins with six additional lines. The archive
alone suffices for the entire default replay. See
[the recorded output](replay.log).

The parent is PR 22 at b3634cc. All new files are in this directory.
Task budgets in the ledger are the assigned estimates, not measured
runtime. Only the designated original lifetime is optimized here.
