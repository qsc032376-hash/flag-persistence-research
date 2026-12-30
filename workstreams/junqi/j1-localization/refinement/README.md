# LXXVI-J1 · Core, contact and moment refinements

**J1 remains open.** This branch submits fourteen assignments for
central review. Its parent is Junqi's low-degree attachment branch
at eed5398. Only the refinement directory changes.

* [Results and constants](RESULTS.md) · [Task ledger](TASK_LEDGER.csv)
  · [Dependencies and review order](PROOF_DEPENDENCIES.md)
* [Focus gates](FOCUS_JOINT.md) · [Three clocks](THREE_CLOCK.md)
  · [Exact coverage](focus_subregions.csv) · [Obstacles](focus_obstacle_matrix.csv)
* [Nonuniform contact](NONUNIFORM_CONTACT.md) · [Directional proof](asymmetric_caps.md)
  · [Original proof failures](contact_cap_scan.csv)
* [Joint moment-edit restrictions](JOINT_MOMENT_EDIT.md)
  · [Quarter criterion](STRATA25.md) · [Pivot](PIVOT.md)
  · [Boundary audit](boundary_audit.md) · [Outer boxes](remaining_boxes.csv)
* [Staged deletion](CORE_OPTIMIZATION.md) · [Second pass](EXTENSION.md)
  · [Threshold scans](threshold_sensitivity.csv) · [Families](core_extremizers.md)
* [Pentagon ball](PENTAGON.md) · [Repair sharpness](repair_constant.md)
  · [Remaining proposition](J1_REMAINING_FRONTIER.md)

All reported score exclusions are for triangle-free designated originals
and arbitrary chronological suffixes. The separate necessary condition
on actual Betti orders concerns their full free graphs. The calculations
do not establish unrestricted optimality or any new whole E6 row.

## Offline replay

Use Python 3.10+ with its standard library and assertions enabled.
From an empty directory containing the supplied archive, run

~~~sh
unzip Junqi-J1-refinement.zip
cd j1-localization/refinement
python3 -BS replay.py > actual.log
diff -u replay.log actual.log
~~~

In a checkout start in workstreams/junqi/j1-localization/refinement
and use just the last two commands. The archive contains the Junqi
subtree including unchanged relative dependencies. No network access,
numerical library, search engine or compiler is required for this
replay. [replay.py](replay.py) reruns seven inherited entry points
and fourteen new scripts, requiring exact transcript equality and
checking the tables. It also checks the 14 task records and local
document links. Compare [the SHA-256 transcript](replay.log).
The budget column records the assigned time allowance in minutes.

For example, to check the two largest new continuous certificates
separately use

~~~sh
python3 -BS three_clock.py > three.actual
diff -u three_clock.log three.actual
python3 -BS strata25.py > quarter.actual
diff -u strata25.log quarter.actual
~~~

Grid values are directed bounds. The proofs explain why those
bounds hold between grid points. The scripts cannot certify those
analytical steps by themselves. The older [whole E6 verification](../../e6-chain/README.md)
is separate and also requires C++17. No Lean kernel acceptance
is claimed.
