# H37 · Sixteen binary witnesses and explicit gate failures

This checks nonvacuity on actual triangle-free prefixes using realized
moments. We use the [named R6 remainder](../round-6/FOCUS2.md)
with the [R5 gate definitions](../round-5/FOCUS2_CLOSURE.md).
The test list is fixed. Feasibility of every variational
necessary condition is **not** asserted.

## Construction

Choose $p=.4999$ for L or $.5001$ for H, and $b=p$ for bit
zero or $b=p+.0002$ for bit one. Set $a=1-b$,
$q=.4405,\ w=.065,\ h=.2401$. Independently choose a row below.

| type | $x$ | $d$ | $y$ | $u$ | $z$ | $e=x+y$ |
|---|---:|---:|---:|---:|---:|---:|
| Mixed | .019 | .192 | .002 | .320 | .018 | .021 |
| Sparse | .0052 | .113 | .0348 | .311 | .002 | .040 |
| Selective | .0115 | .192 | .0255 | .311 | .002 | .037 |
| Correlated | .0115 | .225 | .0229 | .280 | .002 | .0344 |

On the row side of mass $a$ put $X=xd+yu$ and
$$
 r=\frac{(a-e)p+X-h}{p-q}-z .
$$
Give the five classes of masses $a-e-r-z,x,y,r,z$ the degrees
$p,d,u,q,q$. Columns have total mass $b$, of which $w$ are
special. For the first four classes take uniform column selections
of respective fractions $p/b,d/b,u/b,q/b$ on both column classes.
In the last row class omit a fraction $(b-q)/w$ on the special
columns only. There are no within-side originals.

For each family let $N$ be $10^6$ times the least common multiple of
the five denominators. Divide each row population into $N$ equal
bins. For the first three families use the product of uniform choices on each column class
of subsets of the required integer sizes, with atomless fibers.
Join each selected bin in its entirety, using the complementary
subset for the omissions on the last class. This is the
[R6 construction](../round-6/FOCUS_REALIZATIONS.md) with two
different low-degree populations. For Correlated partition each column
class into $N$ equal bins indexed cyclically, and join consecutive
row bins starting at the column index for each required count,
with the same start for both low populations. Use the required
number of *neighbors* in the last group, all bins on ordinary
columns. The degrees on every row and column class are unchanged
relative to uniform subset choices with these parameters.
The kernel is binary with
rational type masses, so finite blow-ups on common multiples
realize the designated prefixes.

Column degrees are $f_+=h/b+z(1-q/b)$ and
$f_-=f_+-z(b-q)/w$ on ordinary and special columns. The
[exact check](focus7_witness.py) gives
$$
 .10<d<u<.416<.44<q<f_-<f_+<p.
$$
In particular the maximum degree is actually attained in the
first population, with a neighborhood taking the same $p/b$
fraction of each column class. Hence for this pivot
$$
 D=p(1-p-h/b),\qquad I=h(1-p/b).
$$
The bit is the sign indicator of $I$, even though the examples
all admit a proper bipartition. Both upper and lower chart bounds
on $D,I,\sigma$ hold with the prescribed equality at $I=0$ on
bit zero. The other canonical joint conditions apply to the
[actual graph constructions](../../e6-final/domain/README.md).
See [the transcript](certificates/focus7_witness.log).
All the tested low tails at .416, .430 and .440 have mass $e$,
with no endpoint atoms.

## Why the previous structural tests fail

The same inequalities work on every common pullback, including
fractional deletions. Here are details for the distinct gates.

1. Compute $\sigma$ by the degree squares of the five row and
   two column populations. The script checks $\Delta>.000048$ and
   bounds $A_f$ from below by just the first two row classes.
   The maximal prescribed crossing is at most $p\alpha_*$ by
   degree sum, so
   $R\ge V-[.432585(p-2h)]^2/[.432584(1-.432584)]>.001$.
   These rule out the first three R5 gates. Against the pivot
   neighborhood the $d$ rows miss relatively at least $1-d/p>.54$,
   failing gates 4 and 5.
2. All tails from .416 through .44 have mass $e>.020$. This
   defeats gates 6, 7, 9 and 10 and the later small-tail gates,
   including the .441 upper-tail allowance by inclusion. The
   exact tail integral $2eh-X$ exceeds .0008. The .10 tail is
   empty but gate 8 still requires a .10 proper retained cap,
   impossible below. The R6 .007, .0073 and low-pivot .020
   tests all fail.
3. After removal of at most .055, every pair of retained columns
   still has common row neighbors since $2f_--a>.055$. Thus
   almost all surviving columns are on one side in any proper
   coloring. Every retained row still has neighbors by $d>.055$,
   forcing the opposite side. Indeed pairs across color classes
   cannot share positive neighbor mass by Fubini. Caps below .5
   on a test cut also force propriety by the same common-neighbor
   argument within each side. The forced normalized smaller side
   exceeds .48 for deletions through .0011. This rules out gates
   11–13, the oriented bands, the R6 bilateral profile, and the
   original proper-cut H24 profiles. For the H24 distance ball,
   every reference has at most .015 mass at degrees below .44.
   Testing the surplus low rows against the whole space gives
   discrepancy at least $(e-.015)(.44-u)>.0006$ on each coupling.
   H27 B would require a retained side of whole mass .53, larger
   than either original side. H27 A fails throughout this chart
   by the R5 density comparison.
4. A .12 cap on both retained sides forces deletion of **all**
   $d,u$ rows because $u<.88(b-.055)$. This also covers .10
   and .099 caps. For the two larger-population R6 tests this is
   impossible, since then deleted $u$ rows have degree into the
   retained set at least $u-.047>.23$ even in whole units.
   The R6 small-population test with caps $23/140,19/140$
   is also impossible since even its weaker cap forces deletion
   of all the low rows by $u<(1-23/140)(b-.0073)$.
5. To rule out even the .10 tests **without** exterior constraints
   through .055 deletion, use the $r$ population. Let $v$ be the
   column deletion and $r'$ the retained mass of that population.
   Then $r'\ge r-(.055-e)+v>v$. Every such retained row must
   have lost at least $.90b-q+.10v$ in omissions toward the removed
   columns. Yet by column regularity of this population the total
   removed omission mass from it is at most $r(1-q/b)v$. This is
   impossible since $r(1-q/b)<.90b-q$, also at $v=0$. This proof
   covers fractional deletion and cyclic selection.
6. In the [.026 test](../round-4/GLOBAL_VARIATIONAL_RIGIDITY.md)
   even the weaker .34 cap forces deletion of all $d$ rows.
   For Sparse, Selective and Correlated it also forces deletion of all $u$
   rows since $u<.66(b-.026)$, contradicting $e>.026$.
   For Mixed a .03 row cap contradicts step 5, whose argument
   requires only that both low populations be removed, forced by
   the .03 row cap. If the .03 cap is on columns, some special
   columns must survive. Each still misses at least
   $a-f_- -x(1-d/b)-(.026-x)>.03a$ in whole units.
   This subtracts only the mandatory $d$ deletion explicitly,
   allowing the remaining deletions to target arbitrary holes.

## Outcomes under the new tests

For Mixed remove all low rows. The retained aspect, relative
mean and column cap are
$$
 (a-e)/(1-e),\qquad 1-\frac{h-X}{(a-e)b},\qquad
 1-\frac{f_--X/b}{a-e}.
$$
Use row cap $1-q/b$. Both normalized exterior degrees and the
high fraction $y/e$ satisfy [§2 Mixed](FOCUS7.md). For Sparse
remove only the $x$ rows, replacing $e,X,q$ in these formulas
and the row cap by $x,xd,u$. Its single deleted degree in
retained units is $d/(1-x)<.14$. All four variants meet §2
Sparse. In particular the new arbitrary-order bounds apply on
both pivot orientations and both internal-mass signs.

For Selective all four tail hypotheses fail. Mixed would require
deleting all .037 low rows in an allowance of .025 by step 4.
Sparse would require removing all .0115 of the lowest rows since
$d<(1-80/208)(b-.010)$. The [directional stop theorem](STOP7.md)
excludes these examples on **every** suffix by deleting just
the $.0115$ population.

An independent check for the first three families uses
[the block theorem](BLOCK7.md) with the proper split and no exterior.
If a row set has mass greater than $10^{-8}$, it meets more than
a fraction $10^{-8}$ of the bins in at least one group, hence at
least 1000 bins there since $N\ge10^{11}$. Every column class
selects at least a .07 fraction of this row group, uniformly
without replacement. The probability of avoiding the specified bins
is at most $.93^{1000}<10^{-8}$ by successive conditioning.
Hence any empty rectangle has one dimension at most $10^{-8}$.
Using the full split as changed-prefix upper proves
$V_W\le F(\min(a,b))-(ab-h)^2/2+10^{-8}/2<B_*-.0000489$.
The same follows from [the subset test](HOLES7.md) with all holes.
This independent argument uses the actual hole distribution. The
earlier stop bounds remain applicable to arrangements with large
empty rectangles and the same block degrees.

For Correlated, $e=.0344$ exceeds all four tail thresholds. Any
retained coloring in a stop test here is forced by step 3. Each
retained low row would have degree at most $.280<.60(b-.027)$.
Thus both low populations must be deleted even at the loosest
.40 cap, exceeding .027. This rules out all five tests of H37 §2
and STOP7. For the proper split there is an empty rectangle of
mass dimensions at least $.0034$ and $.15$. Indeed use the first
tenth of both low populations and the column indices from $N/10$
through $N-Nu/b-1$ inclusive. Their runs of up to $Nu/b$ bins
end before wraparound. Those columns have mass $.90b-u>.15$. This also defeats the preceding
small-rectangle test on the full split.

Thus each signature has a realization of the R6 structural remainder
and the additional H37 residual tests. No claim of meeting *every*
possible block promotion, conditional price test or global
stationarity is made. The logged entries for Selective and Correlated use the deletion of both
low populations for diagnosis only. The actual successful Selective
deletion is recorded separately in [stop7.log](certificates/stop7.log).
