# M20 · Unconditional density, variance and structural retests

The [new ledger](remaining_boxes_v3.csv) uses the 499 OPEN or
SPLIT inputs of [Round III](../round-3/remaining_boxes_v2.csv),
retaining the original one-based IDs of the 710 boxes.
The [replay](global_round4.py) checks the parent digest and
compares the full output byte for byte. Run
`python3 -BS global_round4.py` from this directory and compare
[global_round4.log](global_round4.log). The optional `--write`
regenerates the CSV. The code uses exact rational or one-sided
integer arithmetic and imports the two Round III clock modules.
The analytical inputs remain necessary.

| First outcome | Count | Meaning |
|---|---:|---|
| EXCLUDED · HISTORY | 33 | Uniform low-density upper |
| EXCLUDED · PEEL | 23 | Uniform small-variance upper |
| EXCLUDED · TILT | 1 | Dense edit cap plus prior variance theorem |
| INFEASIBLE | 11 | Structural contradictions |
| SPLIT | 288 | At least one strict endpoint improvement |
| OPEN | 143 | Retained outer box unchanged |

Thus 431 outer boxes remain, including 288 with endpoint changes.
The goal of 100 additional whole removals was not achieved.
The 52 global E6 rows and the three focused rows are a separate
chart. No count here subtracts from either. Global use of this
ledger inherits the parent localization hypotheses and excludes
no point beyond the proved tests.

## Score tests

[Degree history](DEGREE_HISTORY.md) gives $V_W\le .043726$
for $h\le.2001$. Apply this first, including equality. A retained
closed lower endpoint $.2001$ only enlarges the remainder.

**Peeling theorem.** Independently, on each of the following
closed slabs $L\le h\le H$, $V=h-4h^2-\sigma\le v$, every
chronological completion has limiting upper in the last column.
The deletion cap $E$ and variance $v$ are displayed in millionths,
$A$ is the normalized smaller-side floor, $d$ is a mean floor in
ten-thousandths and $(n,F,k,j)$ specifies the H17 potential as
in [M16](FOCUS1_ROUND4.md). These are sufficient analytic tests,
independent of the box partition.

| $L$ | $H$ | $10^6 v$ | $10^6 E$ | $A$ | $d$ | $n,F,k,j$ | upper |
|---:|---:|---:|---:|---:|---:|---|---:|
| .21 | .21006 | 1 | 2600 | .496 | 1594 | 80,24,17,16 | .043539182360 |
| .215 | .21506 | 3 | 5550 | .493 | 1390 | 80,24,16,15 | .043618747311 |
| .22 | .22006 | 3 | 4100 | .493 | 1190 | 80,24,15,14 | .043306066700 |
| .2245 | .22456 | 10 | 6900 | .492 | 1004 | 120,40,23,22 | .043717136959 |
| .23 | .23006 | 10 | 6000 | .493 | 785 | 80,24,14,13 | .043579118176 |
| .235 | .23506 | 10 | 6800 | .493 | 580 | 80,24,12,11 | .043601052738 |
| .24 | .24016 | 10 | 4300 | .493 | 382 | 80,24,12,11 | .043368017881 |
| .245 | .24506 | 10 | 3700 | .493 | 185 | 80,24,11,10 | .043287244176 |
| .246 | .24606 | 10 | 3500 | .493 | 145 | 80,24,11,10 | .043267979092 |

Use finite realizations of the marked law, with one fixed full
original graph per history. Delete successively at current
relative degree at most
$$
 m=.00001+\max\{(1-A)(1-k/n),(1-j/n)/2\}>.4 .
$$
If the run reaches deleted mass $E$ in the limit, take the
initial segment ending there. Its full degree sum is at most
$mE+(1/4-m/2)E^2$ since lost edges count once and internal
edges once more, bounded by Mantel. This includes a vanishing
finite correction. Cauchy on the centered indicator gives
$$
 v\ge\frac{E}{1-E}[2L-m-(1/4-m/2)E]^2 ,
$$
where the bracket is positive. The [checker](contact_strips.py)
verifies the reverse strict inequality. Hence the final deleted
mass $e\le E$ and $c=1-e$ survive in the following estimates.
The retained graph is bipartite by the shortest odd cycle
argument since its minimum degree exceeds $.4$ times its order.

Write $cx,c(1-x)$ for the sides, $x\le.5$. Their full degree sums
differ by at most $me$, since retained edges cancel. Project the
degree deviation onto the difference of the indicators. Its
norm bound gives $2hc(1-2x)\le\sqrt v+me$, so $x>A$ by the
checked inequality $4L(1-E)(.5-A)>\sqrt v+mE$.
The choice of $m$ now gives both relative caps. In whole units
the retained edge mass satisfies
$$
 h-me\le H_C\le h-2he+\sqrt{ve}+e^2/4.
$$
The upper uses the original degree sum on the deleted set by
Cauchy and adds its internal mass back once. Thus
$$
 L\le H_C/c^2\le H+(\sqrt{vE}+E^2/4)/(1-E)^2 ,
$$
using $m<L(2-E)$. The relative mean omission belongs to
$[d/10^4,1-4L]$ by division by $x(1-x)\in[A(1-A),1/4]$.
These are independent consequences of a single graph. No variance
deductions are summed.

For this normalized retained graph use H17's signed three-clock
potential as specified in [M16](FOCUS1_ROUND4.md). The replay
computes each potential by the exact directed recurrence, on the
full indicated rectangle of aspect and mean. In that code a positive
terminal potential is multiplied by the larger available area and
a negative one by the smaller. Apply M16 (1) to pay for deleted
labels. The resulting ceilings are rounded up at $10^{-12}$.
All core events stay in their original order. The projection and
peeling inequalities are valid on the same finite realizations
before passing to limits. Marked sampling as in M16, vanishing
finite overlap errors and the strict scalar comparisons permit
the closed limiting hypotheses above. The ledger uses the common
weaker upper $.043727<B_*$ over these nine rows.

## Structural tests and order of application

Use $a_\pm=.43258404247009,.43258404247010$ and
$z_\pm=a_\pm(1-a_\pm)$ from the
[split certificate](../../effective-local-radius/curvature_certificate.json).
Put $s_0^-(h)=(1-4a_+)h+z_-$,
$s_0^+(h)=(1-4a_-)h+z_+$. All input boxes are
$[l,u]\times[L,U]\times(d,D]$ in $s,h,\sigma$.
The original $10^{-3412}$ lower face stays strictly positive
as an exact rational, above $10^{-3704}$. No grid absorbs it.

By [the target projection](../round-3/GRAM_RESIDUAL.md),
$$
 \sigma\le g(h)=h-4h^2-[(s_0^-(h)-u)_+]^2/(4z_+).
$$
This is decreasing since the derivative is at most
$1-8(.1997)+(4a_+-1)/2<0$. If $d\ge g(U)$, 22 rational bisections
give a closed upper on $h$, always keeping the rejected high
endpoint. With this updated $U$, apply PEEL if the entire density
interval is in a listed slab and $L-4L^2-d\le v$. Otherwise
replace $D$ by $\min(D,g(L))$. Also increase $l$ by taking
the maximum with
$$
 d,\quad z_- - U,\quad L-z_+,\quad s_0^-(L)-2\sqrt{z_+(L-4L^2-d)} .
$$
Here $s\ge\sigma$ by the [triple edit bound](../LOCALIZATION.md),
$s\ge|h-a(1-a)|$ by edge counts, and the final expression
is the lower edit projection evaluated at $L$. It increases
with density since $h-4h^2-d\le1/16$ and
$z_+(8\cdot.1997-1)^2>(4a_+-1)^2/16$. All square roots used
in this step round up on mesh $10^{-12}$.

For each of 32 equal closed density cells $[P,Q]\subset[L,U]$
take the least available upper on $s$. Then take the largest
cell upper and intersect with $u$.

* [PIVOT](../refinement/PIVOT.md) gives
  $.147588-1.6(P-.1997)$. [STRATA](../refinement/STRATA25.md)
  gives $2\sqrt D$ on the surviving competitive region.
* For $P\ge.226$ [STABILITY](EDIT_EQUALITY_CLASSIFICATION.md)
  gives $s_0^+(P)-\min(.0004,a_-(Q-4Q^2-D)_+/Q)$.
* For $P\ge.24$ the [low](../low-S/README.md) and
  [high](../envelope/DENSE.md) moment theorems combine as follows.
  Write $S=1-\sigma/h$, $S_-=1-D/P$. A common upper is
  $$
  Q+z_+-\min\left\{
   a_-(S_-+\sqrt{(S_-^2-4Q)_+}),
   2(1-a_+)(1/2-\sqrt{1/4-P})
  \right\}.
  $$
  In the low branch the added square root vanishes. In the high
  branch $S p_0=h/(1-p_0)\ge1/2-\sqrt{1/4-h}$ since
  $p_0(1-p_0)=h/S\ge h$ with $p_0\le1/2$. The first radical
  rounds down, the second up, on mesh $10^{-12}$. For all
  $h\ge.24$ this also gives the simpler bound $s\le h+z-aS$:
  the high branch has $2bSp_0\ge.8b>aS$.

INFEASIBLE uses strict separation of lower and upper bounds
and only structural inputs on the eliminated rows. For one
additional row, ID 355, apply [TILT](../refinement/TILT.md).
If $V\le v=.00000325$ the stated $.043675$ upper holds.
Otherwise the simpler dense estimate yields both
$$
 s\le h+z_+-a_-(1-D/h),\qquad
 s\le s_0^+(h)-a_-v/h .
$$
The first increases and the second decreases by the checked
derivative signs. They meet at the larger root of
$h-4h^2=D+v$. Clip this root to $[L,U]$, rounding it up before
clipping, and evaluate the first formula. This upper is strictly
below the retained lower edit endpoint on that box.

The retained boxes are outer bounds. A displayed closed face may
still be disallowed by a strict parent inequality. For disjoint
bookkeeping assign a shared point to the smallest parent ID
containing it, keeping all pointwise inequalities. The tests use
the entire closed slabs for upper bounds, so shared faces cannot
be lost. A SPLIT records the union of applied tests in the
rules field, with the new endpoints given exactly. There is
no claim that optimizing labels, moments or cellwise rates can
be attained simultaneously. These are designated chronology
results and structural facts, with no transfer to arbitrary
Betti extensions.
