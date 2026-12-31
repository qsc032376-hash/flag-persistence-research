# H26 · Focus 2 coverage and actual remainder

**PARTIAL.** The unconditional designated upper on the whole remaining
row is still [.044925594230780495](../round-4/FOCUSED_HISTORY.md).
Neither exclusion question for the entire row is settled here. All
the inequalities below use the same original and one actual history.
Tests can overlap. For accounting take the first applicable one and
then its exact complement.

## Original domain and the thirteen failures

Retain [the source ledger](../../e6-chain/ledger.csv), focused ID 2,
indices $(15,16,0,0,0,0)$, all [canonical conditions §3](../../e6-final/domain/README.md)
and the original fixed maximum-degree pivot with independent neighborhood
$N$ of mass $p$. In particular
$$
 \begin{gathered}
 x=\min(p,1-p)\in[15/32,1/2],\quad y=1-x\in[1/2,17/32],\\
 h\in[.24007,.24013],\qquad \sigma\in[.007576368,.007636368],\\
 D\in[0,1/64],\quad 0\le I=h+D-p(1-p)
 \le\min(D/2,(1-p)D,(1-p)^2/4),\\
 P_{\rm chart}=\kappa_{\rm chart}=0,\quad
 f\le p,\quad 2h\le p,\quad h-\sigma\le2ph .
 \end{gathered}
$$
Preserve both orientations, assigning $p=.5$ once. The case $D=0$
forces $I=0$, hence $\sigma=0$ and is absent. Use
$E(r)=|\{f<r\}|$ in the inherited gates and $e=|\{f\le.44\}|$
in M24. These conventions need not agree on atoms. Use
$\Delta=2ph-h+\sigma$, $A_f=\int f|f-(h-\sigma)/(2h)|/2$,
and $R$ of [M24](LOW_TAILS.md). Let $k,l$ denote the two relative
omission maxima on the original pivot. The old complement requires
**all** of the following, in [the original order](../round-4/focus2_domains.csv).

1. $\Delta>.000048$.
2. $R>2\cdot10^{-8}$.
3. $A_f>.000112$.
4. $\max(k,l)>.20$.
5. $\max(k,l)>.36$ or $\min(k,l)>.04$.
6. $E(.439)>.00035$.
7. $E(.4315)>.00010$.
8. $E(.10)>.006$ or original mass from this low set to its complement
   exceeds .0002 or there is no cut of the retained set with normalized
   smaller side at least .467 and both relative caps at most .10.
9. $E(.439)>.00060$.
10. $E(.4315)>.000175$.
11. No deletion of mass at most .0011 retains T.
12. No deletion of mass at most .00036 retains N or B.
13. No deletion of mass at most .00028 retains S.

T, N and B denote the [Round IV profiles](../round-4/FIVE_CLASS_THEOREM.md)
including the special T density. S is the [oriented profile](../round-4/FOCUS2_COMPLETE.md).
Every existence test may use a common atomless pullback, including
fractional deletions, with normalized retained quantities. At a closed
mass allowance the negation means no admissible deletion exists.
An infimum alone need not be attained.

## New arbitrary-order tests

In addition to [H24 X, Y, Z and the closed cut ball](EXTREME_LOW_ROW.md)
and the explicit H24 test in [H27 B](MULTIROOT_ATTACHMENT.md), impose:

* [M24 ALL](LOW_TAILS.md) excludes $e\le.00090$. [The other
  tail bound](FOCUS1_ROUND5.md) excludes $E(.43925)\le.0013$
  when the total mass of original edges incident to this latter
  set is at least $.27E(.43925)$, or $E(.43925)\le.00115$
  with $R\le.00005$. Use also the full density alternative (1)
  there. With $u=E(.441)$, $P$ unordered original mass incident to
  that latter tail, exclude $u\le.00205$ and $.27u\le P\le.38u$,
  or $u\le.0015$ and either $P\ge.19u$ or $R\le.00005$.
* [H27 C](MULTIROOT_ATTACHMENT.md) excludes any deletion of mass
  at most .047 with both relative retained caps at most .099 and
  exterior degrees into the core at most $.16c$. Its upper is
  .043714114722951 even with exterior internal originals. See the
  nonbipartite realization there. H27 A cannot trigger on this chart:
  the retained density after deletion of mass $u\le.047$ is at least
  $(.24007-(17/32)u)/(1-u)^2>.945/4$ by monotonicity, whereas A
  requires density at most $.945/4$.
* **Oriented proper cuts independent of the pivot.** Use **any** proper
  coloring, relative omissions and high-row set as in M23. The four
  bands below have $V_W<.043715$. In the first three only a row
  high set is needed, and each column misses at most $4/160$ of all
  rows inside that set. In the fourth there are two high sets and no
  extra intersection condition. $n$ is a radius grid size. Entries for
  degree caps and population fractions in the last columns are numerators
  over $n$. A zero population uses ordinary cap equal to the maximum.

|$10^4 a$|$n,F_0$|$nk,nl$|$nk_0,nl_0$|$n\epsilon_A,n\epsilon_B$|
|---|---|---|---|---|
|4535–4580|160,48|51,7|4,7|12,0|
|4580–4610|160,48|51,7|4,7|12,0|
|4610–4687|160,48|51,7|4,7|12,0|
|4687–4750|300,72|96,108|7,7|20,18|

**Proof of the bands.** On $a\in[l,r]$ take
$\kappa\in[1-.24013/(l(1-l)),1-.24007/(r(1-r))]$ rounded
outward in units .0001. The [signed comparison](EXTREME_LOW_ROW.md)
uses precisely the same state bounds, trilinear interpolation and
finite or marked normalization. For the fourth band, (1) there
applies with the *maximum* column cap, even if the columns themselves
have a smaller ordinary cap. The layer calculation on both sides is
[Round IV (1)–(4)](../round-4/BILATERAL_CONCENTRATION.md). Both
positive-population bounds are needed in that calculation. In the
first three use one grid unit as the harmless upper on the empty
column exception. [The verifier](focused5.py) and [receipt](certificates/focused5.log)
give each terminal rational and upper including all directed rounding.
Only existence of a qualifying cut is needed. The case
$(e,d,b)=(.02,.382,.54007)$ in the circular family of
[M24](LOW_TAILS.md) satisfies band two on its proper cut.
[Its moments](certificates/tails5.log) have $I>0$ on the canonical
pivot, so applying a low pivot cap there would have been unjustified.

## A bilateral enlargement and a stress case

On sides .47 and .53 use .01 full rows, high row mass $t$,
ordinary remainder $u=.46-t$, high column mass $w$ and ordinary
remainder $v=.53-w$. Delete biregular cyclic bands of masses
$tm,wn,.009-tm-wn$ on high-by-ordinary, ordinary-by-high and
ordinary-by-ordinary rectangles, respectively. Thus
$$
 h=.2401,\qquad
 \sigma=.009-tm^2-wn^2-(.009-tm)^2/u-(.009-wn)^2/v .
$$
These have actual maximum pivot .53, $D=.009$ and $I=0$. Independent
rows of largest degree realize the target crossing upper by degree
sum. The script checks positivity, capacities, both moments,
$A_f,\Delta,R$ and tail obstructions. Rational cyclic subdivisions
realize these data on finite multiples.

* At $(t,w,m,n)=(.03,.03,.1472,.1472)$ band four applies. Even after
  .0011 arbitrary deletion the retained columns have a common row
  pairwise, and every retained row has neighbors. The coloring is
  forced up to swap. The high column mass remaining exceeds
  $.045\cdot.53$, with relative omission above .20. This exceeds
  the old N, B, T exceptional allowances, and S also fails. Both
  original pivot caps exceed .20 and neither reaches the .04
  requirement. Thus this is a realized extension beyond the thirteen
  tests, along with continuous data satisfying the same strict signs.
* At $(.013,.045,.244,.106)$ one gets
  $\sigma=329855057/43359000000$. The same inherited gates fail.
  These two tails fail all four new proper bands and H24 X,Y,Z
  (large column cap), both new degree-tail tests and H27 B (no
  original degree at most .25). They also obstruct the small-cap
  deletion tests through .055. Indeed even after .055 deletion
  every pair of retained columns shares neighbors and all retained rows
  have neighbors. A .10 cut would be proper and hence forced, but
  neither high type can remain since $m-.055>.10(.53)$ and
  $n-.055>.10(.47)$, while their total mass is .058.
  This example certifies failure of the **listed structural tests**.
  It does not show that every perturbation or possible order evades
  a strict upper. The H24 ball test also fails. Every member of the
  reference family has all but at most .015 mass at degree
  $>.44$ (ordinary cap and column degree), whereas this example
  has .058 at degree at most .364. Testing the unmatched low set
  against the entire space bounds cut distance below by
  $(.058-.015)(.44-.364)$ on every coupling.

## Remaining index and missing statement

Let $\mathcal R$ be the above full chart intersected with all thirteen
failures, with the union of the new arbitrary-order tests removed.
For the **global maximizer** ledger also remove the [M24 GLOBAL
region](LOW_TAILS.md), the [.10 deletion tests through .055](UNIFORM_DELETION.md)
including (2) with the actual split and contact loss, and the
[previous .026 deletion gate](../round-4/GLOBAL_VARIATIONAL_RIGIDITY.md).
For that last gate the stress case cannot retain the column cap .03,
since at least .019 high columns survive and their omission remains
at least $.106-.026$ on the original row side. Orientation stays
fixed since the side gap exceeds the deletion. These definitions
record specific tests. Other variational necessary conditions remain
available on their complements.

For each ledger split first by $p\le.5$ or $p>.5$, then by $I=0$
or $I>0$, then by $e\le.007$ or $e>.007$. The [indexed residual
ledger](focus2_remaining.csv) uses disjoint codes, with equality
included on the lower branch. No assertion that all eight signatures
are realizable is needed. The stress case witnesses H0L in the
specified structural complement. Every candidate must also satisfy
the simultaneous projection and moment inequalities in M24 and the
canonical joint restrictions. The [.953 retained core](../round-3/CORE_HOLE_BRIDGE.md)
only guarantees relative minimum degree .278. In particular its
strongest guaranteed omissions are insufficient for H27 C.

One sufficient missing comparison for the **whole row** is a
population attachment estimate on these complements which couples the
two retained sides with exterior contacts even above the caps of
H27. In the [four-role decomposition](MULTIROOT_ATTACHMENT.md)
it would suffice to bound the joint one-root and multi-root
terms less the actual shared loss by a constant strictly below
$B_- - c^4 U$ for a *separately certified* retained chronology
upper $U$ in each subcase. This is a target, not an established
inequality. For the maximizer question alone it would suffice
to force a retained score loss satisfying [H25 (2)](UNIFORM_DELETION.md)
for one deletion at each remaining input, or to break a necessary
optimality condition. No automatic gap from mere positive variance
is used.
