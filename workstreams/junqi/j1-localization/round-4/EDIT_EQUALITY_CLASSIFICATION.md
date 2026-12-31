# M19 · Exact equality in the prescribed edit ceiling

Let $W$ be a triangle-free probability kernel, $f$ its degree,
$h=\int f/2$, $V=\int f^2-4h^2$. Let $a=\alpha_*$, $b=1-a$,
$z=ab$ and $s$ the minimum unordered edit to a spanning biclique
of prescribed smaller size $a$ on an atomless extension. Put
$$
 r_*=b/(2a),\quad h_c=r_*(1-r_*),\quad s_0=h+z-4ah,
 \quad M=(h+z-s)/2,\quad t=M-2ah.
$$
$M$ is the supremal crossing mass. By
[Round III M10](../round-3/GLOBAL_RECERTIFICATION.md), $t\ge0$
for $h\ge h_c$.

**Classification.** For $h\ge h_c$, equality $s=s_0$ holds
exactly for the following kernels up to common pullback.

* A balanced bipartite kernel of constant **degree** $2h$.
* At $h=h_c$ only, the complete biclique of masses $r_*,1-r_*$.

For example, on two equal parts each split in half, put cross
probabilities $4h+\epsilon$ on matching halves and $4h-\epsilon$
elsewhere in the cross rectangle. Every $0<\epsilon\le1-4h$
gives a nonconstant example with equality. Sufficiency follows
from the degree sum of a target and its attainability in either
independent side. In the complete endpoint case the target
crossing is convex in its overlap with the smaller original side,
with maximum $b(1-r_*)=2ah_c$ as in M10.

**Stability.** If $h\ge h_c$ and $0\le t\le .0002$, one has
either $t\ge .94(h-h_c)$ via the large-degree alternative below,
or $V\le2ht/a$. Consequently
$$
 h\ge .226\quad\Longrightarrow\quad
 s\le s_0-\min\{.0004,aV/h\}.                                  \tag{1}
$$
In particular the [TILT](../refinement/TILT.md) exclusions on
$V$ apply to close approaches to the ceiling. This implication
holds without assuming the small-$S$ hypothesis of the dense
moment theorem.

## Keeping slack through M10

Use the same finite peeling at $m=10/29$ times the current order
and pass to limits, retaining a single coloring. M10's terminal
bipartiteness argument uses the strict Jin homomorphism threshold
and its template density comparison. Write $e$ for the removed
mass, $p\le q$ for the retained sides in whole units, $T$ for the
internal mass of the retained graph, $A,B$ for masses from deleted
labels to those sides, $F$ for internal mass of the deleted set.
Then $e\le.1712$ and
$$
 T+A+B+F=h,\quad A+B+F\le m e(1-e/2),\quad F\le e^2/4 .
$$
Use the M10 crossing constructions. The routine `strict` in
[global_round4.py](global_round4.py) rechecks the four shortfall
uppers of its continuous arithmetic with three details.

1. Keep the signed maximum, with no clipping by zero. The bound
   is strictly below $-.00064$ on all 1712 closed slabs of width
   $.0001$. The outward radius uses mesh $10^{-12}$. An empty
   majority interval imposes no test.
2. Use the $.61$ cap only for the overflow bound. Treat $q\ge.61$
   separately below.
3. In the majority case $p<a\le q<b$, $y=(b-q)/e\ge1/2$, the
   independent mass-$a$ cut inside $q$ gives
   $T+B\le q(2h+t/a)$. Hence in M10 (4) the shortfall may
   increase by at most $(2y-1)qt/a\le .61t/a$. This comes
   from substituting $A+F\ge h(2ey-(1-2a))-qt/a$ into that
   calculation. The other three uppers have no increase.

In all four cases the actual best shortfall $-t$ would therefore
be at most $-.00064+.61t/a$, impossible for $t\le.0002$.
The case $e=0$, $p<a$ has $q>b$ and needs no majority fraction.

If $q\ge .61$, let $d$ be a limiting maximum full degree.
M10's independent-neighborhood argument gives $d>b$ and
$$
 M\ge b(2h/d-1+d)\ge b(1-r_h),\qquad
 r_h=(1+\sqrt{1-4h})/2\le r_* .
$$
The middle quantity is strictly decreasing up to $r_h$ since
$2h_c>r_*^2$. Now
$t\ge2a(1-r_h)(r_*-r_h)\ge.94(h-h_c)$ by
$h-h_c=(r_*-r_h)(r_*+r_h-1)$ and the checked constants.
Thus this case is impossible for $h\ge.226$, $t\le.0002$.
At equality $t=0$ it requires $h=h_c$, $d=r_h$, and
$h=d(1-d)$. The complement of the independent neighborhood
has degree sum $h+I\le d(1-d)$ for internal mass $I$, forcing
$I=0$ and a full cross rectangle.

## A degree-weighted selector on each surviving side

It remains that $p\ge a$. The removed degree sum is at most
$me+(1/4-m/2)e^2$. Either surviving side of mass $u$ has
full degree sum $T_u\le uM/a$ by uniform selection. Summing gives
$$
 [2h-m-(1/4-m/2)e]e\le(1-e)t/a.
$$
In particular $e<.0051$, and every removed degree is at most
$m+(1-m)e<2h$, by its own deletion time. Also
$$
 u\ge\frac{h-me}{2h+t/a}>.494,\qquad
 a(1-u)<h-me\le T_u .
$$
The script checks the adverse endpoints, using monotonicity in
$h$ of the displayed ratio. Because that side is independent its
full degrees are bounded by $1-u$. Select on it with weights
$af/T_u\le1$. This crosses exactly $a\int_u f^2/T_u$, implying
$\int_u f^2\le (M/a)T_u$. The same inequality on the removed set
follows from its pointwise bound $f\le2h$. Summing over disjoint
sets gives $V\le2ht/a$ and proves (1).

For $t=0$ one gets $e=0$, $V=0$ and a proper bipartition.
Constant nonzero degree gives equal side masses by comparing degree
sums. This completes necessity. All counts may be taken first on
finite triangle-free samples. At zero limiting deletion the
partitions converge along a subsequence on a common pullback
with the pivot or peeled colors as in
[Round III](../round-3/GRAM_RESIDUAL.md). Equivalently, transfer
side indicators to a common representation, take a weak-* limit
in $[0,1]$, and realize it by an extra uniform variable. Pair masses
pass by approximation of the fixed limiting kernel by finite sums
of rectangle indicators, since the cut error is uniform.
No attainment of a maximum degree in the limiting kernel is needed.
These are edit results independent of chronological or Betti scores.
