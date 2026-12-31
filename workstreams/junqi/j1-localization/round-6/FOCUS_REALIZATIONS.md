# M45 · Binary witnesses for all eight previous complements

**Theorem.** All eight signatures in the [R5 ledger](../round-5/focus2_remaining.csv)
are nonempty as prefix classes, even with all the named **structural**
exclusions for the global question removed as in that ledger. The
objects below are not claimed to maximize. In fact the new
[all-order estimate](MULTIROOT.md) excludes all eight examples.

## One construction with three independent choices

Use two sides $A,B$ with masses $a=1-b,b$ and the following parameters.

|letter or bit|first alternative|second alternative|
|---|---|---|
|L or H|$p=.4999$|$p=.5001$|
|0 or 1|$b=p$|$b=p+.0002$|
|S or L|$e=.0066,\ d=.006$|$e=.0073,\ d=.028$|

Set $q=.4405$, $z=.042$, $w=.063$, $h=.2401$,
$$
 r=\frac{(a-e)p+ed-h}{p-q}-z .
$$
Split $A$ into four classes of masses $a-e-r-z,e,r,z$ in order.
Give the first three constant full degrees $p,d,q$ respectively,
each meeting the same fraction of every column population.
The final class has degree $q$ too, but all of its holes lie in
the special column population of mass $w$. All other pairs across
that last class are original. Use no within-side originals.

Here is a binary realization with a useful bound against fractional
deletions. Take $N$ to be $10^6$ times the least common multiple
of the denominators of $p/b,d/b,q/b,(b-q)/w$. Split each row class
into $N$ equal bins. Within each of the two column classes choose a
uniform subset of the $N$ bins for each of the first three classes,
of cardinalities $Np/b,Nd/b,Nq/b$ respectively. For the last row
class use all bins on ordinary columns and omit a uniform subset
of cardinality $N(b-q)/w$ on special columns. Use product uniform
measure and atomless fibers. A chosen bin is connected in its
entirety. This is a finite rational step kernel even though its
type count is large. Equal subdivisions realize it exactly for
finite multiples. No individual low-degree vertex is isolated.

On the ordinary and special columns the degrees are
$$
 f_+=h/b+z(1-q/b),\qquad f_-=f_+-z(b-q)/w .
$$
Directly $d<.44<q<f_-<f_+<p$, and $r>.064$. A maximum-degree
row has an independent neighborhood of mass $p$, meeting each
column class in the fraction $p/b$. Its original pivot omission
and complementary internal mass are
$$
 D=p(1-p-h/b),\qquad I=h(1-p/b).
$$
Thus the middle bit really distinguishes zero from positive internal
mass, even though the underlying prefixes admit proper bipartitions.
The other canonical conditions hold by the [actual graph
construction](../../e6-final/domain/README.md). The exact script
[focus6_realizations.py](focus6_realizations.py) checks the chart
intervals, moments, signs and endpoints for each choice. See
[the eight rows](FOCUS2_SIGNATURES.csv).

## Checking the old gates, including arbitrary retained colorings

Refer to the numbering of [the R5 complement](../round-5/FOCUS2_CLOSURE.md).
The script checks the strict pivot gap and bounds $A_f$ below using
only the highest and lowest row populations. For target residual $R$,
the maximal prescribed crossing is at most $p\alpha_*$ by degree sum.
With $g(t)=t(1-t)$ use
$$
 R\ge h-4h^2-\sigma-\frac{[.432585(p-2h)]^2}{g(.432584)}>.001 .
$$
This handles 1–3. On the pivot cut the low rows miss at least
$1-d/p>.90$ relatively across the cut, defeating 4–5. The tails
through .43925 all have mass at least $e>.006$, including the
tail below .10. Thus 6–10 and the later small-tail allowances
fail. The .44 deletion has $\int_E(2h-f)=e(2h-d)>.0008$, so
the M24 GLOBAL gate also fails, including its exact-integral option.
The .441 tail is larger still.

After deletion of any mass at most .055, every pair of retained
columns shares row neighbors by $2f_--a>.055$. Thus in every proper
coloring almost all retained columns lie on the same side. Otherwise
a pair across the color classes would share neighbors on a positive
set of triples. Every retained row of degree at least $q$ still has
neighbors and must be opposite. This remains true on every common
pullback. If isolates are present they cannot meet any proper
two-sided cap strictly below one. For any removal at most .0011
the low rows also retain neighbors and the normalized aspect exceeds
.48. In particular the old 11–13 tests and the oriented bands cannot
apply. Without deletion the same aspect eliminates X, Y, Z and
the later proper profiles. H27 B needs mass at least .011 at
degree at most .25, which is absent. H27 A is impossible throughout
Focus 2 by R5's density comparison. For the all-order H24 ball gate,
each reference family has at least .011 mass at degree at most .25.
In any coupling at least $.011-e$ of this is paired with degrees
at least $q$. Test that set against the whole space. Its discrepancy
is at least $(.011-e)(q-.25)>.0006$.

For the .10 retained tests the following uniformity argument is
important. Consider the third row population, of mass $r$. Write
$u_i\in[0,1]$ for its retained fraction in bin $i$. For an originally
uniform column the retained neighbor mass from this population is
$$
 Y=\frac rN\sum_i u_i 1_{\{i\ \mathrm{chosen}\}}.
$$
The selection indicators of distinct bins have nonpositive covariance
by fixed-size sampling without replacement. Hence
$\operatorname{Var}(Y)\le r^2/(4N)$ and its mean is $q/b$ times the
retained population mass. Restricting to any surviving column set
can change its integral from this constant prediction by at most
$b r/(2\sqrt N)$ by Cauchy. This holds for arbitrary fractional
column selections too. The checker verifies
$$
 (r-.055)(b-.055)(.90-q/b)>br/2000 .
$$
Consequently some positive mass of these rows must miss more than
.10 of the retained columns. This excludes all smaller-cap tests
through .055 deletion, including H27 C and the .10 global gates.
For the old .026 deletion gate, a .03 cap on the row side fails
by the same calculation. A .03 cap on the column side also fails
because some special columns survive and each still misses absolute mass
at least $a-f_--.026>.03a$. The caps in these tests force the
coloring to be proper. This rules out either orientation.

All realizations are statements about the named input gates.
In particular the argument does not supply a realization of any
universal stationarity requirement, or of a remaining case after
applying the new exclusion that covers these very witnesses.

## Four larger-tail realizations

Keep both choices for each of $p,b$ in the construction, and
now take
$$
 e=.021,\quad d=.202,\quad z=.018,\quad w=.065.
$$
Use the same $q,h$ and formulas for $r,f_+,f_-,D,I$ and the
subset sizes. These are four additional witnesses for L0L, L1L,
H0L and H1L in the R5 complement. They all lie above the $.020$
additional deletion threshold and are excluded in **all orders**
by the [larger exterior theorem](MULTIROOT.md#two-larger-exterior-populations).

Here are the changes to the previous verification. Again $d<.44$
and $q<f_-<f_+<p$, now with $r>.040$. The pivot omission from
low rows exceeds $.59$. There are no rows below $.10$, but the
unreduced kernel admits no proper $.10$ cut, so test 8 still fails.
After any deletion of at most $.055$, all retained rows have
neighbors and the coloring is forced as before. Even a $.34$
upper cap forces deletion of **all** low rows since
$d<.66(b-.055)$. This also blocks the H27 B test with deletion
at most $.015$. The proper aspect tests with at most $.0011$
deletion still fail. For the H24 cut ball, all but at most
$.015$ of each reference have degree above $.44$, whereas the
new examples have $.021$ at degree $.202$. Testing the excess
against the full space gives discrepancy above $.001$.

For a $.10$ cap through $.055$ deletion the remaining deletion
allowance is only $.034$ after removing low rows. The third
population now satisfies
$$
 (r-.034)(b-.055)(.90-q/b)>br/2000 .
$$
The same covariance proof therefore works. In the $.026$
test some special columns remain, each missing at least
$$
 a-f_- -e(1-d/b)-(.026-e)>.03a ,
$$
because exactly $e(1-d/b)$ of the original missing mass in
each column lay on the low rows. The row-side $.03$ alternative
fails by the covariance argument.

For the new upper remove precisely the $e$ low rows. Their
degree into the retained core is $d/(1-e)$ in its own units.
With $A=(a-e)/(1-e)$ the normalized smaller side, the two caps
and relative mean are
$$
 1-q/b,\quad 1-\frac{f_- -de/b}{a-e},\quad
 1-\frac{h-ed}{(a-e)b}.
$$
The [script](focus6_large.py) verifies every endpoint condition
including the degree-square interval, pivot tests, $A_f$ and
$R$ lower bounds, with [four exact receipts](certificates/focus6_large.log).
Thus the larger population theorem applies in each case,
giving $V_W\le.043715346561081$.
