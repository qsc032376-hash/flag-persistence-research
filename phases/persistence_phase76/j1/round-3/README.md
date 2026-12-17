# J1 — Midscale attack, round 3

Six independent routes and accompanying exact replays. The all-midscale near-optimal classification remains open. The packet contains J1 only. All scores concern designated-original lifetime. A claim relative to \(C_*\) is not an upper below \(B_*\).

## Two direct arbitrary-order exclusions, below \(B_*\)

* profile/SUPPORT_CAP.md: a density-free support-cap comparison, in five ranges of part size and opposite degree cap. It retains the square loss between positive support and prefix weight. Both equal-degree, different-edit Focus center examples from round 1 have score at most .043467675320, strictly below the biclique benchmark. Twenty-one pinned integer grids independently replayed.
* focus/THREE.md: on an oriented cut \(a\in[.495,.520]\), total \(h\le.24013\), B-to-A original degree at least \(.96a\) and A-internal degree at most \(.04a\) (automatic on a maximum cut), every suffix has \(q\le.04371937385646875<B_*\). No row minimum, rectangle-size, or \(\sigma\) hypothesis. Three clocks (both internal counts and actual cross fills) use one start order, keeping upper credit valid even within unfinished blocks.

## Sharp structured profiles

* support/SHARP_CUBIC_PROFILE.md: for \(a\in[.42,.47]\), two-sided \(K=.02\) original omission caps, retain \(ab^3\int\min(t,.5)^2d^\downarrow(t)\,dt/2\) beyond the square loss. At mean omission at most .01 the sharp mass-only score loss is \(D^2/2+D^3/[6(aK)^2]\); a capped profile attaining it is exhibited. Arbitrary interleaving is covered. The full-bipartite-support weighted analogue and MIXED_SUPPORT.md preserve additional distribution or mixed quadratic terms under their stated scopes.
* structure/ and variation/: widened near-\(C_*\) moment-face exclusion, cut-free degree quantiles for the local cone, and an orientation-free quantitative restriction on exception mass and imbalance. These are necessary conditions, not all-domain score upper bounds.

## New common-order and extremality constraints

* PREFIX_SURGERY_GATE.md and cert/SNAPSHOT_RESTART.md: restart from a real snapshot, keeping its nontriangular edges, and use either a randomly relabeled optimal template or the snapshot remainder's maximum cut. At exact \(C_*\), total nontriangular mass decays from the original density with slope at least .5380317. The whole history of original deaths enters the exact condition; on any initial interval of a bipartite order, a true global optimum cannot keep the internal-event fraction bounded strictly below one half from time zero. Finite replay does not assume an asymptotic equality.
* LOW_DEGREE_MASS.md: spending a set of isolated vertices on its own optimal graph gives a global cubic lower-tail law for original degrees. FOUR_POINT_CAP.md and GRADE_THREE_WITNESS.md: exact universal cap of two successes on four distinct labels, plus a cubic debit for three-exception comparisons. QUARTIC_REWEIGHT.md: first derivative, second derivative, and endpoint checks are not enough to certify no improvement by a block reweighting.

## Replay

Run ./run_all.sh (Python 3 with SymPy, C++17). The profile verifier's default mode checks exact interpolation and the narrowed collision without rebuilding the 21 grids. For the full grid replay run the same checker with --full in profile/. The supplied replay records that full run. The arithmetic replays certify the individual tests and do not constitute a proof of global closure.
