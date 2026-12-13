# J1 — Midscale defect structure

**Checklist:** degree-moment/edit comparison proved in the stated neighborhood, and concrete obstructions identified. General classification of near-maximal prefixes outside the local radius is not complete. All scores in this packet are designated-original lifetime, not finite Betti optimization.

## 1. Structure: new necessary conditions and excluded cases

- SHARP_MAXCUT_INTERNAL.md: as \(h\to h_*\) and \(\sigma\to0\), the internal original mass of any maximum cut is at most \((2/(3\sqrt3h_*)+o(1))\sigma^{3/2}\). A weighted pentagon family attains the coefficient, even with \(h=h_*\).
- DEGREE_DETECTOR.md: a single eighth-degree polynomial in the normalized original degree, plus \(h\), detects a necessary obstruction to a small maximum-hole bipartite core. If \(q\ge B_*-.13D_*^2\), a specified exceptional set has mass at least \(.01D_*^2\).
- MOMENT_SCORE_BAND.md: arbitrary-order band using degree variance and target edit; strengthens nearby score exclusion by retaining the neighborhood-cut density/omission correlation. SUPERLINEAR_GATE.md and OPTIMIZED_GATE.md give a separate \(7/4\)-power entrance criterion for smaller \(\sigma\).
- EXTREMAL_STRUCTURE.md: weighted reweighting excludes the two-patch prefix left in Junqi's latest E6 residual, and an explicit broader strip, from **global near-optimality**. Its bound is relative to the unrestricted \(C_*\); it does not assert the arbitrary-order score is below \(B_*\).

## 2. Degree moments and exact edit

SHARP_MOMENT_CONTROL.md proves the exact global lower identity and an explicit local upper (no score assumption). For \(c=1-2\alpha_*\), \(\Delta=h-h_*\), \(\rho=|\Delta|+\sigma\le .0015\),
\[
D_*\le \frac{|\Delta|+2\sigma}{\sqrt{c^2-10\rho}} .
\]
EXACT_MOMENT_ENVELOPE.md further gives the exact sharp upper envelope for \(h\ge h_*\) in this neighborhood, attained by a biclique plus isolated vertices. The \(|\Delta|\) and \(\sigma\) linear coefficients are sharp. At \(h=h_*\), the sharp first-order interval is \(\sigma/c\le D_*\le 2\sigma/c+O(\sigma^2)\). The exact identity also retains an internal-edge term and a squared degree-mismatch term; scalar bounds drop that information.

## 3. Sharp obstructions

- MOMENT_OBSTRUCTION.md: literal equality of degree distributions at the same \(h,\sigma,V\), but different exact edits (difference \(2e^2/25\)); near-benchmark quadratic scores agree to leading order. The two graphs differ in bipartiteness.
- CONNECTED_OBSTRUCTION.md: within connected graphs one can match *every degree moment, exact \(D_*\), and maximum-cut internal mass* while changing the quadratic score. The \(C_9\) examples with equal-sized incidence blocks even match each class's core degree; exact leading score gap \(a_*^2 e^2/27\). The difference is a fill–kill incidence pattern not encoded by scalar budgets.
- LINEAR_COLLISION.md and checker (when present): whole-degree-law collisions can change edit at first order; one construction sits at the realized central E6 moment point. These are obstructions to identifying edit from moments, not to the existence of useful moment bounds.

## Reproduce

Run ./run_all.sh with Python 3. Dependencies from prior E6 and C (the 2% cap theorem, its activity estimates, and the fixed strictly partial-root score expansion) are included for reference, not relabeled as J1 discoveries. In Junqi's repository the upstream checkpoint is PR #9 at 7c808e7b14b8a871d38a402dc5da35abd0d16cc6. Rational scripts check constants, extremal cut assignments, moment collisions, and selected subset DPs. They do not certify a global score bound.
