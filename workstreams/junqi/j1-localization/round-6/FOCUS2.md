# H32, M44–47 · Focus signatures under both score comparisons

These are results for the asymptotic **designated** envelope. Keep the
[canonical conditions](../../e6-final/domain/README.md) and [all three
pivot definitions](../refinement/FOCUS_JOINT.md). The new estimates
are proved on supersets. Use
$$
 L=.24007\le h\le H=.24013,\qquad
 \sigma_0=.007576368\le\sigma\le\sigma_1=.007636368,
 \qquad E=\{v:f(v)\le.44\},\quad e=|E|.
$$
Here $f$ is full original degree. The final letters S and L of the
[old signatures](../round-5/focus2_remaining.csv) mean $e\le.007$ and
$e>.007$. An atom at .44 belongs to $E$.

* **All Focus rows.** If $e\le.007$ then $C-V_W>.00000013$ by §2.
  This excludes every S signature from the global-maximizer question,
  including positive internal mass. Here $C$ is the unrestricted
  supremum. This alone gives no comparison with $B_*$.
* **All orders.** If the maximum-degree bound $p$ is at most $.501$
  and $e\le.0073$, then $V_W\le .043654550558804$ by [the population
  estimate](MULTIROOT.md). This covers all of L0S and L1S and parts
  of the other signatures.
* **Global maximizers.** At $p\le .5$ the exclusion extends through
  $e=.020$, by §4.
* **All orders.** The H0L stress case and a continuous neighborhood
  are strictly excluded in §3. The rest of H0L remains open here.
* Each of the eight original structural complements has a binary
  witness by [M45](FOCUS_REALIZATIONS.md). All eight exhibited points
  satisfy the second test above. See [the ledger](FOCUS2_SIGNATURES.csv).
  Four further low-tail masses of $.021$ in the L-ending signatures
  are covered by [the larger exterior estimates](MULTIROOT.md#two-larger-exterior-populations).
  Membership in a signature does not imply membership in its smaller
  new remainder.

## 1. Shared signed-clock certificate

Use a proper bipartite core normalized to unit mass with smaller
side $\alpha$, $z=\alpha(1-\alpha)$ and relative mean crossing
omission $\kappa$. Use $n,F$ for the radius and fill grids.
The [R5 extension](../round-5/EXTREME_LOW_ROW.md) of the
[three-clock comparison](../round-4/SEVEN_REGION_CLOCKS.md) supplies
an exact terminal rational $\Psi$ for an entire set of inputs.
In [focus6.py](focus6.py) the function signed imports that calculation
unchanged. On $l\le\alpha\le r$, $\kappa_-\le\kappa\le\kappa_+$ the
normalized upper used is
$$
 F_{\rm split}(l)_{\rm up}
 -[l(1-l)\kappa_-]^2/2+\max(l(1-l)\Psi,r(1-r)\Psi).
$$
The split profile decreases here, with a directed series upper
from [the profile calculation](../round-4/light_checks/profile.py).
The degree inputs are relative missing maxima $k,j$, ordinary
caps $k_0,j_0$, and upper fractions $e_A,e_B$ of the two high
populations. Each column misses at most $\tau$ of **all** rows
within the high rows. The script receives these seven parameters
scaled by $n$, and $\alpha,\kappa$ endpoints by $10^4$. In every use
the cut is proper and $k,j<1/2$. Without high sets take
$k_0=k,j_0=j$, $e_A=e_B=1/n$, $\tau=j$, admitting empty high sets.

The import retains each original, nested side installations, active
label sets and crossing holes on one timeline. State bounds apply
to actual snapshots. Signed edge increments dominate all incident
cells and the trilinear interpolation compares every increasing path,
including simultaneous clocks. All directed rounding is inside $\Psi$.
For finite samples the normalized self-credit correction vanishes.
Use the colored marked transfer of [the clock proof](../round-4/SEVEN_REGION_CLOCKS.md).
One may extract the marked retained history and apply the closed
inequalities directly to its law. No exchange of coloring or endpoint
sets within a history is required.

## 2. All S signatures are excluded from global maximization

Delete precisely $E$ and write $c=1-e$. The retained original mass
in whole units is $H_K$, the normalized density $\lambda=H_K/c^2$
and the original mass inside $E$ is $I_E\le e^2/4$. The retained
relative minimum degree is at least $(.44-.007)/.993>.4$. The
shortest-odd-cycle argument and colored sampling in
[R5 M24](../round-5/LOW_TAILS.md) give a bipartition. Retain the
deletion indicators themselves when sampling, since a degree atom
may lie at the cutoff. This new coloring need not agree with the pivot.
We have
$$
 L\le \frac{h-.44e}{c^2}\le\lambda\le H/.993^2<.24360 .
$$
When $\lambda\le.24093=H+.0008$, the retained **score** part of
[R5 M24](../round-5/LOW_TAILS.md#extracting-the-retained-score) applies.
Its five GLOBAL bands require only these density bounds, the minimum
degree above, and $\alpha>.4500$ as proved there by centered Cauchy
using $H_K\ge h-.44e$. The tail moment test there was sufficient
to obtain the upper endpoint on $\lambda$. It can be dropped once
that endpoint itself holds. This gives a retained loss of at least
$.000042685986$.

Higher $\lambda$ forces a larger minimum $\alpha$.
Use $\int_K f=h+H_K-I_E$. The between-set deviation is
$$
 \int_K(f-2h)=c^2(\lambda-h)+e^2h-I_E .
$$
The degree sum on the smaller retained side exceeds its prediction
from the conditional mean on $K$ by at least
$(1-\alpha)c^2\lambda-\alpha h$, since every core edge touches
that side. The centered indicator of that side within $K$ is
orthogonal to the centered indicator of $K$ in the full space.
For $\lambda\ge u>H$, $\alpha\le l$ and $e>0$, this gives
$$
 .0019592124\ \ge\ h-4h^2-\sigma
 \ \ge\
 \frac{[.993^2(u-H)-.007^2/4]_+^2}{.007}
  +4[(1-l).993^2u-lH]_+^2 .                                  \tag{1}
$$
Here $ec\le.007$ and $c\alpha(1-\alpha)\le1/4$. The case $e=0$
cannot have $\lambda>H$.

|$10^4 l,10^4 r$|$10^5 u,10^5 u'$|$n,F$|$nk,nj$|$10^4\kappa_-,10^4\kappa_+$|
|---|---|---|---|---|
|4520,4547|24093,24150|160,48|33,7|250,284|
|4547,4590|24150,24210|144,44|29,8|235,298|
|4590,4653|24210,24270|148,48|29,10|226,317|
|4653,4769|24270,24340|140,48|26,12|216,343|
|4769,5000|24340,24360|120,36|20,16|235,363|

For each line the checker obtains a strict contradiction in (1).
Thus $\alpha>.4520$. On **any** aspect band $[l,r]$,
$\lambda\le u'$ by the **next** line of (1), or by the universal
endpoint on the last band. The current line's $u$ need not be
a lower bound on density there. Use $.24093$ throughout as
the lower density endpoint. Hence
$$
 1-\frac{u'}{l(1-l)}\le\kappa\le 1-\frac{.24093}{r(1-r)} .
$$
The caps are rounded up from $1-(.433/.993)/(1-l)$ and
$1-(.433/.993)/r$. All five signed comparisons in
[the receipt](certificates/focus6.log) give
$Q_K\le U=B_+-.000016$, with
$B_-=.04372729422144104836<B_*<B_+=.04372729422144104837$.

Take the exterior multiplier $v=1.1$. By [the deletion
inequality](../round-5/UNIFORM_DELETION.md) discarding its positive
prefix term,
$$
 C-V_W\ge
 \frac{[v-(1+(v-1)e)^4] B_--(v-1)(1-e)^4U}{v}
 >.00000013 .
$$
The coefficient of $C$ is positive and the bound decreases in
$e$ since $B_->U$. The script checks it at $.007$. This includes
$e=0$, where the retained bound alone suffices.

## 3. A uniform bilateral exclusion in H0L

**Theorem.** Assume a proper bipartition with
$\alpha\in[.4699,.4701]$, $\kappa\in[.0361,.0362]$, with high
row and column sets satisfying the componentwise condition
$$
 (k,j,k_0,j_0,e_A,e_B,\tau)
  \ \le\ (74,37,4,3,5,14,3)/160 .
$$
Then $V_W\le .043723562578726$. No cyclic placement or regularity
is required. Indeed the first signed comparison in the receipt gives
this ceiling with $n=160,F=40$. The high-row population contributes
through the stated caps on its size and its incidence in each column.
The high-column population is present simultaneously.

For the [R5 bilateral construction](../round-5/FOCUS2_CLOSURE.md)
write $a=.47,b=.53$, full row mass $r=.01$, high masses
$t=.013,w=.045$, and omissions $m=.244,n'=.106$ respectively.
Set $u=a-r-t$, $v=b-w$. Use the three stated biregular bands of
masses $tm,wn',.009-tm-wn'$ and no other omissions. The seven
inputs above are exactly
$$
 \left(\frac m b,\frac{n'}a,\frac{.009-tm}{ub},
 \frac{.009-wn'}{va},\frac t a,\frac w b,\frac{tm}{va}\right).
$$
In particular no column misses the full mass $t$. The last bound
uses biregularity on the high-row by ordinary-column block. The
checker verifies the defect $329855057/43359000000$ independently
by the degree squares. It then varies all five parameters
$(r,t,w,m,n')$ independently by up to $.00005$ in both directions,
keeping $a,b$ and total omissions fixed. All rectangle capacities
are verified with the adverse endpoints, as are all seven bounds.
Thus this whole family is covered. Its inclusion in a given Focus
chart is unnecessary for the estimate.

## 4. A two-percent exclusion at low pivot

**Theorem.** At $p\le.5$ and $e\le.020$ one has $C-V_W>.00000004$.
This test works in either low-pivot branch of Focus 2 and also
on the low-pivot side of Focus 3. It admits arbitrary internal
originals under the chart hypotheses.

Use the degree-tail proof in [M43](MULTIROOT.md) now with
$p_0=.5$. Write $t=.44$. It gives
$\int_E f\le te-\delta$ with $\delta=.0020888016$. Hence
$\lambda\ge L+\delta$. The retained relative minimum degree
is at least $3/7$, so the core is still bipartite. Its smaller
side has relative size
$$
 \alpha\ge\frac{L-te+\delta}{p_0c}>.4762
$$
by the maximum degree, with the least lower bound at $e=.020$.
By the between-set variance term alone in §2,
$$
 c^2(\lambda-h)\le \sqrt{ecV}+e^2(1/4-h).
$$
Taking $ec\le .020\cdot.980$ gives $\lambda<.2466$ and
$.011<\kappa<.0318$. If $\kappa\le.020$ then the smaller-side
degree sum also gives
$$
 \alpha\ge c\lambda/p_0\ge .980\cdot.4762\cdot.5238\cdot.980/p_0>.478.
$$

Use $n=132,F=44$ with no high populations. The following are
the **enclosing** intervals for the signed computation.

|$10^4l,10^4r$|$10^4\kappa_-,10^4\kappa_+$|$nk,nj$|
|---|---|---|
|4780,4840|110,200|24,16|
|4760,4840|200,318|24,16|
|4840,5000|110,210|23,19|
|4840,5000|210,318|23,19|

All caps are rounded up from opposite-side mass using the **actual**
lower aspect bound $.4762$ on the second line. Only after imposing
the caps do we relax the aspect interval downward to $.4760$ there.
This covers every possibility, including shared endpoints. The
[computation](focus6_deletion.py) and [exact log](certificates/focus6_deletion.log)
give $Q_K<B_+-.000118$ throughout. The same argument as §2 with
$v=1.01$, $e_{\max}=.020$ proves the stated gap.

## 5. Remainder under the tests here

Intersect [R5's exact remainder](../round-5/FOCUS2_CLOSURE.md)
with the complements of the new tests. In particular the new
global-maximizer question requires $e>.007$. In either comparison
a remaining point must have $e>.0073$ or $p>.501$, and admit no
cut satisfying §3. It must also admit no colored partition meeting
any of [the three mixed-population tests](MULTIROOT.md). Thus the low-$p$ S signatures are closed in both
senses and the high-$p$ S signatures are closed here for global
maximizers. For L0L and L1L one needs $e>.0073$ in the all-order question
and $e>.020$ for the global question. For H0L and H1L
retain the whole disjunction. For Focus 1 the same S exclusion
applies with $p$ in its original orientation. For Focus 3 it applies
with the original larger omission interval. Neither requires
$p\le.501$. These results do not settle the high-tail case, or give
a universal all-order gap on the Focus rows. The extraction in (1)
loses strength when the retained minimum-degree cap deteriorates,
and the stopping-rank payment cannot yet treat unrestricted mean
attachments on such cores.
