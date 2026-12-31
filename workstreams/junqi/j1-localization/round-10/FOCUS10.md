# H53 · Realizable structural survivors in every large-tail signature

**PARTIAL for Focus 2.** The structural screens below, including
the tests with arbitrary choices of cuts and deletions, have a
nonempty common complement on each of L0L, L1L, H0L, H1L. We
exhibit twelve proper and four nonbipartite prefixes there. The
[two-sided clock theorem](FOCUS10_CLOCK.md) then excludes all sixteen
for every admissible suffix, uniformly over continuous degree
profiles. It also gives explicit cut-distance balls. This does
not establish existence of an order satisfying the global
stationarity or matching conditions on the remaining intersection.

Use the [R9 frontier](../round-9/J1_FRONTIER_ROUND9.md), with its
[R8](../round-8/J1_FRONTIER_ROUND8.md), [R7 §3](../round-7/FOCUS7.md),
[R6 §5](../round-6/FOCUS2.md) and [R5](../round-5/FOCUS2_CLOSURE.md)
definitions. Here “structural screens” means the thirteen R5
failures and the listed density, degree, profile, ball, tail and
deletion tests for both scopes there and in the subsequent indices.
Optimal-order restrictions, the entire family of arbitrary-rank
variational tests and generic sufficient inequalities without fixed
parameter tests are separate. All masses below are whole-space
unless explicitly relative.

## Sixteen binary prefixes

Set $h=.2401$. Choose $p=.4999$ or $.5001$ to obtain the leading L
or H. Put $b=p+\delta$, $a=1-b$. On each of the three constructions
use $\delta=0$ or $.0002$ and no internal originals for bits 0 or 1.
On B and C also use $\delta=0$ with internal originals for bit 1. The
displayed cut of masses $a,b$ serves as the test cut. Compute the
canonical pivot separately. Each matrix entry is a biregular original
fraction on the indicated rectangle.

### A. A low row and moderately deficient columns

Use
$$
 x=.031,\ d=.251,\ y=.005,\ u=.414,\ z=.008,\ w=.062,\ q=.4405,
 \qquad r=\frac{(a-x-y)p+xd+yu-h}{p-q}-z .
$$
Row masses in order are $a-x-y-r-z,x,y,r,z$.
Column masses are $w,b-w$. Use the matrix
$$
 \begin{pmatrix}
 p/b & p/b\\
 0 & d/(b-w)\\
 u/b & u/b\\
 q/b & q/b\\
 1-(b-q)/w & 1
 \end{pmatrix}.
$$
The row degrees are $p,d,u,q,q$. The low row of mass $x$ misses
the entire first column class. Only the $x$ rows and $w$ columns
need be exceptional in profile A. The mass above the .184 relative
omission threshold is $.031$. Thus [H49](BILATERAL10.md) also
excludes global attainment without using this clock.

### B. Simultaneous concentration beyond the two-sided deletion budget

Set $r=.010,x=.015,m=.300,y=.042,n=.142$. Here $m,n$ are
**absolute** crossing omission degrees. Use rows of masses
$r,x,U=a-r-x$ and columns of masses $y,b-y$. Write $X,Y$ for the
$x,y$ populations. Put $I=0$ in the proper case, $I=x^2/20$ in
the odd one. Define
$$
 s=r(1-p/b),\qquad
 G=ab-h+I-r(b-p)-xm-y(n-x-s).
$$
Use
$$
 \begin{pmatrix}
 p/b & p/b\\
 0 & (b-m)/(b-y)\\
 1-(n-x-s)/U & 1-G/[U(b-y)]
 \end{pmatrix}.
$$
Thus $X$ has degree $b-m+2I/x$, $Y$ has degree $a-n$, and $X\times Y$
is empty. The omission on this intersection is counted only once
in $G$. The two populations are precisely the ones requiring
exceptional caps in profile B. Their combined mass is $.057$.

### C. A nested tail that cannot be absorbed into A or B

In B split $X$ into mass $t=.001$ with crossing degree
$d_1=b-.367$ and mass $x-t=.014$ with crossing degree
$d_2=[x(b-m)-td_1]/(x-t)$. The new two matrix rows have zero
first entry and second entry $d_i/(b-y)$. In the odd variant
use just the $.014$ part for internal edges, putting
$I=(x-t)^2/20$ in the formula for $G$. These changes keep
the crossed total at $h-I$ and the first column degree at
$a-n$. The most deficient rows have total degree below .14.
On any cut qualifying for A or B the minimum total degree
must be at least $.375\cdot.4996>.187$. This rules out both
earlier profiles even on unrelated cuts. Comparing degrees on
the full opposite integration space gives cut distance at least
$.001(.187-.14)>2\cdot10^{-8}$ to every A or B example.
The additional layer is therefore substantive.

### Shared verification

**Realization.** For each matrix take $N$ a common multiple of 20
and all entry denominators. Divide each class into $N$ equal bins.
For an entry $t$, connect row bin $i$ to the $Nt$ consecutive
column bins beginning at $i$ cyclically. This realizes all stated
fractions in both directions. In the odd case add the pairs inside
$X$ (just the $.014$ part in C) whose bin differences modulo $N$ are
$\pm j$ for $9N/20\le j<N/2$. Every bin gets exactly $N/10$
neighbors there. Three such differences cannot form a triangle
because three cyclic gaps each at least $.45N$ cannot sum to $N$.
Neighbors in $X$ have disjoint crossing neighborhoods since
the corresponding second entry is below .45 in both cases. This proves triangle-freeness and verifies
the internal mass $I$. The forced coloring argument below proves
nonbipartiteness when $I>0$. All bin masses are rational, so
finite blow-ups on common multiples also realize these prefixes.
No finite search is used for their scores.

### Pivot, moments and the strict tails

The [exact reader](focus10_examples.py) checks every distribution
and all three sets of relative bounds in the [clock theorem](FOCUS10_CLOCK.md).
For each matrix $T$, column masses $c_j$ and row masses $r_i$, use
degrees $g_j=\sum_i r_i T_{ij}$ and
$f_i=\sum_j c_j T_{ij}+2I\mathbf1_{i=2}/x$ with one-based indices. In C use the smaller-degree $t$ row
last and the $.014$ row second, replacing the denominator
$x$ in the internal term by $x-t$.
The first row achieves $p$ and no other class is larger. Its
neighborhood takes the same fraction $p/b$ of each column class.
Consequently the original mass across this **pivot** cut is
$(h-I)p/b$ and
$$
 D_{\rm chart}=p(1-p-(h-I)/b),\qquad
 I_{\rm chart}=h-(h-I)p/b,\qquad
 \sigma=h-\sum_i r_if_i^2-\sum_j c_jg_j^2.
$$
The [receipt](certificates/focus10_examples.log) gives the exact
quantities. In every case $\min(p,1-p)>15/32$, $p>2h$,
$0<D_{\rm chart}<1/64$,
$0\le I_{\rm chart}<\min(D_{\rm chart}/2,(1-p)D_{\rm chart},(1-p)^2/4)$
and $.007576368<\sigma<.007636368$. The bit records
$I_{\rm chart}>0$, not $I>0$. The actual maximum-degree pivot and
triangle-free graphs supply the other canonical joint conditions
of [focused ID 2](../../e6-final/domain/README.md) with
$P_{\rm chart}=\kappa_{\rm chart}=0$.

The reader checks $\Delta>.000048$, $A_f>.000112$ directly from
the degrees. For the prescribed-cut residual use the same
[R7 bound](../round-7/FOCUS7_WITNESSES.md) from maximum prescribed
crossing at most $\alpha_*p$, giving
$$
 R\ge h-\sigma-4h^2-
 \frac{[.432585(p-2h)]^2}{.432584(1-.432584)}>.001.
$$
Against the pivot neighborhood the second rows miss at least the
fraction $1-f_2/p>.36$. Thus the first five tests fail.
All degree tails at every threshold from $.416$ through $.44$
have mass $x+y$, either $.036$ or $.057$, with no atoms in the
interval. This includes the strict and weak endpoint conventions
and exceeds the bounds in the [R8 index](../round-8/focus8_domains.csv).
The .441 tail contains this population. In particular the last L
is forced, gates 6, 7, 9 and 10 fail, and no later small-tail test
applies. The .10-degree tail is empty. The retained cap required
by gate 8 fails as shown next.

## Uniform obstruction to alternative cuts and deletions

These arguments allow fractional cuts and deletions on common
atomless pullbacks.

1. **Coloring.** After any deletion of mass at most .060 all
   remaining column pairs share positive row mass up to null sets,
   since $2\min g_j-a>.060$. Every remaining row still has a
   column neighbor. A proper coloring must therefore agree with
   the displayed split up to reversal, if it exists. Indeed,
   pairs in distinct color classes cannot share positive neighbor
   mass by Fubini. This also rules out propriety of the undeleted
   odd examples. A test cut with both caps below .5 forces
   propriety by the same common-neighbor bound and triangle-freeness.
   Through .0011 deletion the smaller normalized mass exceeds .48.
   Thus the earlier T, N, B and S profiles in gates 11–13, the
   R5 oriented bands, the R6 bilateral test and the proper H24
   profiles fail by aspect. H27 B needs a side of whole mass
   .53, too large. H27 A fails on this density chart by
   [the R5 estimate](../round-5/FOCUS2_CLOSURE.md). The
   [R8 proper profile](../round-8/HOLES8.md) fails already at
   the $x$ rows. The complete-core tests of R8 and R9 require
   at least $.432\cdot.567>h$ originals. All three displayed splits
   have a macroscopic empty rectangle, so the small-rectangle
   argument for the full split of the R7 Mixed examples is
   unavailable.

2. **A after deletion.** For a cap at most .40 on both parts
   through .027 deletion, $d<.60(b-.027)$ forces deletion of
   every $x$ row. This exceeds the allowance. The same holds
   for the .445 cap through .020, since $d<.555(b-.020)$.
   These bounds cover the R4 .026 test, R6 small and .025 tests,
   R7 Mixed, Sparse and directional stopping, and R8 OneCohort.
   With cap .12 through .047 deletion the $x$ rows again all go,
   yet each has retained degree at least $d-(.047-x)>.230$,
   too large for the remaining R6 test. For cap .10 through .055,
   the $x$ rows must go first in this counting argument and then
   the $y$ rows too by $u<.90(b-(.055-x))$. Let $v$ denote
   deleted column mass. At least $r-(.055-x-y)+v>v$ of the
   $r$ rows remain. Each has lost at least $.90b-q+.10v$ of
   its missing neighbors, but the total removed omissions from
   these rows are at most $r(1-q/b)v$ by column regularity.
   This is impossible since $r(1-q/b)<.90b-q$, also when $v=0$.
   Hence neither the R5 .10 tests nor H27 C applies.

3. **B and C after deletion.** Write $b-m$ here for the
   maximum $X$ crossing degree (use $d_2$ for C). Even the .20 caps of [H49](BILATERAL10.md)
   through .050 deletion force deletion of all of $X,Y$ since
   $\max(b-m,a-n)<.80(\min(a,b)-.050)$. This is impossible.
   The same holds at .12 through .055. These inequalities
   cover the R5 .10, H27 C, R6 mixed and R7 Mixed tests.
   The weaker cap .445 through .027 still forces removal of $X$
   since its crossing degree is below $.555(b-.027)$, which
   rules out R7 Sparse since $x=.015>.010$. After that removal the larger
   part must contain the surviving $Y$, because
   $b-(.027-x)>a-x$. The mass $y$ exceeds .027 and those
   retained columns violate the .04 cap by $a-n<.96(a-.027)$.
   This defeats the oriented R4 .026, R7 directional and R8
   OneCohort deletions. In particular the obstruction to H49
   persists even when both the cut and the two deletion stages
   are optimized.

4. **Exterior and ball tests.** Every R8 Odd profile through .060
   deletion has retained cap at most .025. This forces all $y$
   labels out, yet they retain degree at least $u-.060>.269$
   in A or $a-n-.060>.269$ in B and C, violating the exterior cap
   even in whole-space units. For the R5 H24 ball, the reference
   has at most .015 mass below .44. On every coupling the
   additional low labels tested against the whole space give
   discrepancy at least $(x+y-.015)(.44-.416)>.0005$.
   The four R8 Correlated centers have degrees .225, .280 or
   above .44. At the second row labels the distance to every such
   degree exceeds .018. One sign has mass at least
   $.014/2$, giving discrepancy above $.018\cdot.014/2>5\cdot10^{-8}$.

5. **Arbitrary placements, including nonproper cuts.** Allow
   removal of up to .0004 and a test cut on the rest with both
   normalized masses at least .497. A column missing at most
   .05 of the new rows has crossing degree in whole units above
   $.95\cdot.497(1-.0004)>.471$. Thus it cannot be in either
   the $x$ or the first column population of the displayed split.
   The other labels have originals only into the opposite original
   part. Good columns from both parts are impossible since the
   new row mass is at most $.503<2\cdot.471$. Hence the mass
   of good columns is at most $\max(a-x,b-w)$, using $w=y$
   in B and C. This leaves **more** than .0004 bad columns in whole
   units. It rules out the R8 narrow, broad, extended and
   extreme-tail profiles, every test in the [R9 index](../round-9/focus9_domains.csv)
   and the exceptional-column corollary of JOINT9. It also
   defeats the two new unlayered [H51 boxes](MATCH10_BOXES.md).
   This argument does not assume the pivot realizes the cut.

On the twelve proper examples $I=0$. Taking the unreserved
clock before the fee sharpens the A upper to $.043529757685042$,
the B upper to $.043668623736736$
and the C upper to $.043615816938650$. Do not apply this
specialization to the four odd examples.

## Unrestricted neighborhoods of the sixteen examples

For any triangle-free kernel within rectangle cut distance
$2\cdot10^{-8}$ of a displayed example, take a common pullback
of norm difference below $\epsilon=2.05\cdot10^{-8}$. Relative to
the example's displayed split discard vertices on each side at
which relative crossing omission has risen by more than $.0017$.
The two discarded sets against their respective opposite sides
are rectangles. Thus discarded mass is at most
$2\epsilon/(.0017\cdot.4996)<.00005$.
Write $e$ for that mass and $c=1-e$. After normalization,
the smaller mass is at least $(.4997-e)/c$. The density lies in
$$
 [(h-\epsilon/2-e)/c^2,(h+\epsilon/2)/c^2]\subset[.24007,.24013]
$$
by monotonicity through $e=.00005$. For an old relative omission
$t$ against an opposite part of mass $v$ the new bound is
$(t+.0017)v/(v-.00005)$. An old exceptional mass $m$ within a
part of mass $s$ occupies at most $m/(s-.00005)$ in that part.
The [reader](focus10_examples.py) checks these bounds for every
ordinary and exceptional class. Thus each retained kernel satisfies
its corresponding profile, with internal originals permitted.
By [the four-label cap](../round-4/FOUR_LABEL.md) and monotonicity
of retained lives on restriction,
$$
 V_W\le c^4 U+(1-c^4)/12 < .043716 < B_*,
$$
using $c\ge.99995$ and even the weaker unreserved ceilings
$U=.043663$, $.043708$ and $.043648$. Thus the sixteen closed balls are
**CLOSED-LOCAL** without any degree or coloring premise on the
perturbed prefix.

## Remaining question

In each signature retain the R9 residual with all its original
endpoints. Remove any new clock profile or any of these balls
in the all-order question, and apply the [H51 boxes](MATCH10_BOXES.md)
as well. For global attainment additionally remove the full
[H49 deletion domains](BILATERAL10.md) and apply [H51](MATCH10.md)
and [H52](EXCHANGE10.md) with a single admissible chronology.
When several lower bounds concern one matching use their maximum
unless disjointness has been proved. None of the examples provides
a maximizing history satisfying these time conditions. Existence
of a remaining global competitor is open. One specific obstruction
is to pay for strips with no low ordinary cap on *either* part
when more than .050 deletion is needed. Our arguments cannot
deduce the layer hypotheses from the Focus moments. No Focus
signature or row is marked closed.
