# H58 · Which Focus 2 intersections are realizable?

**Partial for the row.** Each of L0L, L1L, H0L and H1L has real
prefixes surviving the **indexed structural screens through R10**.
Here the tests are the ones in the
[R10 frontier](../round-10/J1_FRONTIER_ROUND10.md) and its
[R9](../round-9/J1_FRONTIER_ROUND9.md),
[R8](../round-8/J1_FRONTIER_ROUND8.md),
[R7 §3](../round-7/FOCUS7.md), [R6 §5](../round-6/FOCUS2.md)
and [R5](../round-5/FOCUS2_CLOSURE.md) residual definitions.
The assertion concerns the named chart, degree, cut, retention,
parameter and ball tests, in the sense of
[R10's structural audit](../round-10/FOCUS10.md). A failed
sufficient test means only that its stated inputs do not hold.
General variational inequalities, arbitrary-rank price tests
and order conditions are separate.

We give **sixteen proper and eight odd examples**. For D, E, F and G,
[the new clocks](FOCUS11_CLOCK.md) prove $V_W<B_*$ for arbitrary
suffix orders. For the wider test T, the same notes
prove **CLOSED-GLOBAL** by an independent reweighting of the side
that reaches a specified installed mass first. In particular,
meeting the R10 structural conditions does not ensure an order with
score at least $B_*$ and root stationarity. This incompatibility
uses only a subset of the time conditions. Hence no order on
these examples can meet the full system including H51 and H52.
We do not know if that full system is feasible elsewhere.

## The four families

Use $h=.2401$, $r=.010$, $y=.042$, $n=.142$ and
$p\in\{.4999,.5001\}$. Write $b=p+\delta$, $a=1-b$.
The proper variants have $\delta=0$ or $.0002$.
The odd variants have $\delta=0$ and the internal edges below.
Each row of the table supplies six examples.

| Family | $t$ | $x$ | $m$ | $m_1$ | group for internal originals in odd case |
|---|---:|---:|---:|---:|---|
| D | .00175 | .0150 | .300 | .390 | $X_2$ |
| E | .00530 | .0138 | .303 | .398 | $X_1$ |
| F | .00570 | .0133 | .308 | .398 | $X_1$ |
| G | .00630 | .0132 | .311 | .390 | $X_1$ |

Take rows of masses $r,t,x-t,U=a-r-x$ and columns of masses
$y,b-y$, calling the two low row groups $X_1,X_2$, their union
$X$ and the low column group $Y$. For proper examples put $I=0$.
For odd examples put $I=w^2/40$ where $w$ is the mass of the
indicated group. Set
$$
 \begin{aligned}
 d_1&=b-m_1,\qquad d_2=[x(b-m)-td_1]/(x-t),\\
 s&=r(1-p/b),\qquad
 K=ab-h+I-r(b-p)-xm-y(n-x-s).
 \end{aligned}
$$
Use biregular original fractions
$$
 \begin{pmatrix}
 p/b & p/b\\
 0 & d_1/(b-y)\\
 0 & d_2/(b-y)\\
 1-(n-x-s)/U & 1-K/[U(b-y)]
 \end{pmatrix}.
$$
This has crossing degrees $p,d_1,d_2$ on the first three row groups
and $u=a-n$ on $Y$. The crossed mass is $h-I$, charging the
rectangle $X\times Y$ only once. All entries are in $[0,1]$ by
[exact rational verification](focus11_examples.py).
For a binary realization divide each group into $N$ equal bins for
a common multiple of 40 and all entry denominators. An entry $v$
connects bin $i$ to $Nv$ consecutive bins beginning at $i$ modulo
$N$. In the odd group add pairs between bins at differences
$\pm j$ for $19N/40\le j<N/2$. The internal degree is $w/20$ and
mass $I$. Three mutually adjacent bins would have three cyclic
gaps each at least $19N/40$, impossible. The second entry of the
affected group is below $19/40$, so adjacent bins have disjoint
crossing neighborhoods. This proves triangle-freeness. The coloring
argument below proves genuine nonbipartiteness when $I>0$.
All bin masses are rational, also giving finite blow-ups on common
multiples, with no assertion of finite exact persistence.

## Pivot and signature

Only the first group attains $p$, and each of its vertices sees
the same fraction $p/b$ of both column classes. This fixes the
canonical orientation with independent neighborhood of mass $p$.
Since column degrees are constant within groups, its crossing mass
is $(h-I)p/b$. Thus the chart coordinates are
$$
 D_{\rm chart}=p(1-p-(h-I)/b),\qquad
 I_{\rm chart}=h-(h-I)p/b,\qquad
 \sigma=h-\int f^2 .
$$
The [receipt](certificates/focus11_examples.log) records the
rationals for every case. In particular $2h<p$,
$15/32<\min(p,1-p)$, $0<D_{\rm chart}<1/64$,
$$
 0\le I_{\rm chart}
 <\min(D_{\rm chart}/2,(1-p)D_{\rm chart},(1-p)^2/4),
 \qquad .007576368<\sigma<.007636368 .
$$
This actual maximum-degree pivot of a triangle-free prefix supplies
the remaining [canonical constraints](../../e6-final/domain/README.md)
for focused ID 2 with $P_{\rm chart}=\kappa_{\rm chart}=0$.
The leading letter is L at $.4999$ and H at $.5001$.
The bit is positive precisely when $\delta>0$ or $I>0$.
The terminal L follows since the mass below every degree in
$[.416,.44]$ equals $x+y>.035$ and there are no atoms in the
interval. These populations also lie below $.441$.
Consequently the indexed small-tail tests fail, including the
weak endpoint at $.44$. The tail below $.10$ is empty.
The reader checks the R5 thresholds $\Delta>.000048$ and
$A_f>.000112$ from the degree distribution and
$$
 R\ge h-\sigma-4h^2-
 \frac{[.432585(p-2h)]^2}{.432584(1-.432584)}>.001
$$
by [R7's prescribed crossing bound](../round-7/FOCUS7_WITNESSES.md).
The full degree on $X_2$ is below $.64p$, defeating both
pivot cap tests with that one group.

## Scope of the cut and deletion checks

The following checks use arbitrary cuts and deletions on a common
atomless pullback whenever the indicated structural test permits
them. Details identify where the R10 B and C argument changes.

1. After deletion up to $.060$, remaining column pairs still share
   positive row mass since $2\min g_j-a>.060$ for the two original
   column degrees $g_j$. Every row still has a column neighbor.
   Hence every proper coloring agrees with the displayed one up to
   swap by Fubini. In particular the undeleted odd graph has no
   proper coloring. Two caps below $.5$ themselves force propriety
   by common neighbors and triangle-freeness. Through $.0011$
   deletion the smaller normalized side would exceed $.48$.
   This defeats gates 11–13, the R5 bands, R6 bilateral and H24
   proper tests by aspect. The original sides are smaller than
   $.53$ for H27 B. H27 A fails by the density bound of R5.
   The extreme row also prevents the R8 proper profile. The
   R8–R10 complete or nearly complete core tests need at least
   $.432\cdot.567(1-10^{-5})>h$ original mass.
2. With both retained caps at most $.20$ after up to $.050$
   deletion all $X,Y$ must go because
   $\max(d_2,u)<.80(\min(a,b)-.050)$. The relevant degree is
   the crossing degree since a proper retained coloring is forced.
   But $x+y>.055$. The same obstruction holds at cap $.12$
   through $.055$ deletion. This defeats R5 gate 8, the .10
   tests, H27 C, R6 mixed, R7 Mixed and all seven retained
   [H49](../round-10/BILATERAL10.md) bands. It includes optimized
   placement of both deletion stages.
3. With both caps at most $.445$ through $.027$ deletion all $X$
   must go by $d_2<.555(b-.027)$. This exceeds the R7 Sparse
   mass allowance. Through $.026$ deletion we have
   $b-(.026-x)>a-x$. The larger retained part then contains
   surviving $Y$ since $y>.027$, with $u<.96(a-.027)$.
   This rules out the oriented [.026](../round-4/GLOBAL_VARIATIONAL_RIGIDITY.md)
   and [OneCohort](../round-8/COHORT8.md) tests. The argument
   extends through $.027$ for D and E. For F and G at that allowance
   the orientation need not persist. Instead, the deleted $X_2$
   vertices each retain degree at least $d_2-.027>.225$
   into the retained set, violating even the largest degree cap
   of [directional stopping](../round-7/STOP7.md).
4. In the R8 Odd tests a retained cap $.025$ through $.060$
   deletion forces all $Y$ out. Their retained degree is at
   least $u-.060>.269$, too high. In the R5 H24 cut ball test
   the center has at most $.015$ mass below $.44$. Against the
   whole space every coupling gives discrepancy at least
   $(x+y-.015)(.44-.416)>.0005$. Every R8 Correlated center
   has degrees $.225,.280$ or above $.44$, differing by more
   than $.011$ on $X_2$. One sign has mass at least $(x-t)/2$,
   giving discrepancy above $5\cdot10^{-8}$.
5. After any removal up to $.0004$, test a cut with both normalized
   masses at least $.497$. A column of relative omission at most
   $.05$ has crossing degree above $.95\cdot.497(1-.0004)>.471$
   in original units. Such good columns avoid $X\cup Y$ and have
   originals only across the displayed split. They cannot come
   from both displayed parts since the new row mass would then
   exceed $2\cdot.471>.503$. Thus their mass is at most
   $\max(a-x,b-y)<.497(1-.0004)-.0004$. This rules out the
   R8 narrow, broad, extended and extreme-tail profiles, the
   [indexed R9 tests](../round-9/focus9_domains.csv) including
   exceptional columns, and R10 J and K, even for nonproper cuts.
6. On every cut qualifying for any R10 A, B or C profile, total
   degrees must be at least $.25\cdot.4996$. All of $X_1$ has
   degree below $.111$. This also gives cut distance at least
   $t(.25\cdot.4996-.111)>2\cdot10^{-8}$ to each R10 center
   by testing against the full opposite integration space.
   In particular the D, E, F and G inputs escape the entire
   [R10 index](../round-10/focus10_domains.csv).

## What the same chronology permits

The reader verifies the relative caps of [D, E, F, G, T](FOCUS11_CLOCK.md)
on the corresponding displayed splits. Thus D, E, F and G give new
arbitrary-suffix exclusions in every signature. D and E also meet
the [H57 pivot criterion](LAYERS11_EXAMPLES.md) independently.
The second member of the matched H57 pair meets P, which excludes
it even though its two side moments exactly match those of another
graph with different retention behavior.

F uses the finer $400$ grid for the .49 cutoff and .0125 tail.
In contrast the $360$ grid at that tail can round it up to $5/360$.

G illustrates the use of a time condition. On any cut qualifying
for D, E or F all of $X_1$ would have to lie on the high-cap row side
and exceed the extra omission threshold by total degree alone.
But $.0063>.0125\cdot.5004$. P fails by the same minimum-degree
obstruction. Only $.0132$ mass has degree at most $.28$, too little
for the tagged version [H57 (1)](LAYERS11.md) for any placement.
This observation leaves its alternative observed-tail test untouched.
T applies even without the more precise ordinary caps of profile G.
If $q\ge.04372629$, on the first side reaching squared radius
$.16$ the directional derivative of (2) of the clock proof exceeds
$.0008$. Hence root stationarity fails on that very history.
This uses neither an assumed terminal coloring nor any shortage
of an algorithmic matching. The stronger ordinary column bound $.0175$,
the $.48$ intermediate cap outside probability $.015$, and the
other hypotheses of profile G allow the separate all-order proof.
Thus this last family tests both arguments on the same inputs.
We have no all-order proof on general T.

**Residual question.** Retain the indexed R10 complement with
its original endpoints in each signature. For benchmark competition
also remove D, E, F, G and P wherever the hypotheses hold. For global
attainment additionally remove T and the H57 domain. Require all
remaining time conditions on the same order, including H51 and
H52 with their original guards and the other R11 conditions on
their own domains. We have no proof that every structural survivor
has a cut with these joint layer bounds. In particular the
stationarity argument still needs an upper on the live strips
of that one cut throughout the suffix. Feasibility of the full
intersection beyond the new exclusions and complete closure
of Focus 2 remain open.
