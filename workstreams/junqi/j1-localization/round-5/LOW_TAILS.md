# M24 · Joint tails in the three Focus charts

**Two new tests.** Use $L=.24007\le h\le H=.24013$ and
$.007576368\le\sigma\le.007636368$. There is no assumption on the
coloring of the original, minimum degree, or deleted internal edges.
All degrees below refer to the *full original*. Define
$x_0=0$ and subsequent endpoints
$$
 (.10,.15,.20,.225,.25,.30,.35,.40,.43,.44).
$$
Put $e_i$ equal to the mass in $(x_{i-1},x_i]$, including zero
in the first band. Set $e=\sum_i e_i$, $c=1-e$,
$J=\sum_i(2H-x_{i-1})e_i$. In particular $e$ includes degree
exactly .44. The conclusions for the designated envelope are

* **ALL.** If $e\le.00090$, then $V_W\le.043717268283$.
* **GLOBAL.** If $e\le.007$ and $J+e^2/4\le.0008c^2$, then
  $C-V_W\ge.000006730113$. The second condition can instead use
  the exact lower-band integral $\int_{\{f\le.44\}}(2h-f)$
  in place of $J$.

The first upper includes the entire exterior credit. The second uses
a positive vertex perturbation and concerns a different comparison.

## Simultaneous moment constraints

Write $g=f-2h$, $V=h-4h^2-\sigma$. Fix a prescribed cut $A$ of
mass $a=\alpha_*$ with maximal crossing on a common pullback,
$z=a(1-a)$, $s=D_*$, $s_0=(1-4a)h+z$. Such a cut exists by weak
compactness of $[0,1]$-valued fractional memberships of fixed mean
in $L^2$ and compactness of the integral operator with kernel $W$.
Independent auxiliary vertex marks realize fractional membership.
With $\lambda=\int_A g/z$ and $Y=g-\lambda(1_A-a)$,
$\lambda\ge(s_0-s)/(2z)$ since degree sum dominates crossing.
Here $s\le s_0$ by the [edit envelope](../round-4/EDIT_EQUALITY_CLASSIFICATION.md)
at these densities. Even without its sign, when $s>s_0$ the
trivial bound $V$ suffices for the projection cost. Hence
$$
 \|Y\|^2=V-z\lambda^2\le R=V-(s_0-s)_+^2/(4z).
$$
On each band the fitted degree is at least
$d_0=2h-a\sqrt{V/z}>.441$ since $\lambda\ge0$. Thus if
$w_i=d_0-x_i$,
$$
 \sum_i e_i w_i^2+\frac{(\sum_i e_i w_i)^2}{c}\le R.           \tag{1}
$$
The first term uses pointwise deviations on disjoint bands, the
second uses the zero integral of $Y$ and Cauchy on the complement.
One may refine within the two sides using their actual fitted means.
For a pivot neighborhood $N$ of mass $p$ and missing mass $D$,
$\int_N g=p(1-p)-D-2hp$. Set $v=|N\cap A|$,
$Z=1_N-(v/a)1_A-((p-v)/(1-a))1_{A^c}$. If $\|Z\|>0$ take
$\chi=[p(1-p)-D-2hp-\lambda(v-ap)]/\|Z\|^2$.
Then the same inequality holds with right side $R-\chi^2\|Z\|^2$
and band weights given by the fitted means
$2h+\lambda(1_A-a)+\chi Z$ minus the upper band endpoints on
each of the four membership classes. Use only positive weights,
and the complement of those counted cells in the denominator.
Indeed $Y-\chi Z$ has mean zero and the stated norm bound. If
$\|Z\|=0$ omit the second direction, which has zero covariance.
This handles mismatched prescribed and pivot cuts without summing
two competing lower bounds for variance.

## Extracting the retained score

Remove the union of the bands in one operation. Write $I_E$ for the
unordered original mass inside it and $H_K$ for the retained original
mass in whole units. Since $\int_E f$ counts $I_E$ twice,
$$
 H_K=h-\int_E f+I_E,\qquad
 L\le H_K/c^2\le H+(J+e^2/4)/c^2 .                            \tag{2}
$$
Here $I_E\le e^2/4$ by Mantel and $.44<L(2-e)$. The exact integral
alternative uses $h(1-c^2)\le2he$. Every retained vertex has degree
at least $.44-e>.4$ in whole units. A triangle-free graph of minimum
degree above two fifths is bipartite. Indeed a shortest odd cycle of
length at least five is chordless and has at most two neighbors at
every vertex (three would give a shorter odd cycle via an odd gap).
Counting incidences contradicts the degree bound. For graphons sample
the retained law. Conditional degree concentration and a union bound
give bipartite samples with probability tending to one. Passing to a
colored limit preserves the bipartition and the kernel up to coupling.

Let the retained smaller side have relative mass $x$. For
$(e_{\max},A)=(.007,.4500)$ or $(.00090,.4534)$ one has $x>A$.
Otherwise its full degree sum is at least $h-.44e$, so
$$
 \sqrt{.0019592124}/2\ge\sqrt V/2
 \ge h-.44e-2hcx\ge L(1-2A)-e_{\max}(.44-2LA),
$$
contrary to the strict rational checks. This Cauchy test is an
alternative necessary inequality and consumes no score or extra
variance. In ALL we automatically have $J+e^2/4\le.00044c^2$.

For a band $x\in[l,r]$ and upper density increment $u=.0008$
or $.00044$, the relative mean omissions satisfy
$$
 1-(H+u)/(l(1-l))\le\kappa\le1-L/(r(1-r)).
$$
The retained relative minimum degree is at least
$(.44-e_{\max})/(1-e_{\max})$. Thus take the two omission caps
$1-(.44-e_{\max})/[(1-e_{\max})t]$ for $t=1-l,r$ respectively.
[The checker](tails5.py) rounds caps up to multiples of $1/n$
and the mean interval outward in ten-thousandths. Apply the
[Round IV signed clock](../round-4/SEVEN_REGION_CLOCKS.md) with
ordinary caps equal to the maxima. The seven exact inputs and
terminal potentials are recorded in [the receipt](certificates/tails5.log).
GLOBAL uses bands 0,1,2,3,4 and ALL uses 5,6,3,4. Reuse of 3,4
is valid since the GLOBAL input bounds contain the ALL bounds.
Both lists meet at shared closed endpoints and reach $1/2$.
For a terminal potential $T$, use
$F(l)-(l(1-l)\kappa_-)^2/2+\max(l(1-l)T,r(1-r)T)$.
The score losses from $B_*$ are at least .000042685986 and
.000093902678 respectively. This concerns the induced order on
one retained graph with labelled chronological insertions.

For GLOBAL set $u_0=1.4$ and $U=B_+-.000042685986$. Dropping all
nonnegative extra prefix terms in [H25](UNIFORM_DELETION.md) gives
$$
 C-V_W\ge
 \{[u_0-(1+(u_0-1)e)^4]B_--(u_0-1)c^4U\}/u_0 .
$$
The coefficient is positive and the expression decreases up to .007
since $B_->U$. For ALL apply
[Round IV (1)](../round-4/FOCUS1_ROUND4.md) at $e_{\max}$ using
$W_0=1/2-L+.44e_{\max}+(2/3)(.216)^3$, with
$.216^2\ge.5-.4534$ and $W_0>4B_+$. The resulting bound is
$(1-e_{\max})^4(B_+-.000093902678)+e_{\max}W_0+e_{\max}^2/2$.
This uses the single-root price and a disjoint multiple-root budget.
All constants are checked rationally including the ceilings.

## Realized enlargement

Fix a proper cut with column mass $b$, a row group of mass .001 at
degree $p=.531$, another of mass $e$ at degree $d$, and all remaining
rows of degree $t=(.2401-.001p-ed)/(1-b-.001-e)$. Use circular bands
so each column has degree $v=.2401/b$. The pivot in the first group
has $D=p(1-p-v)$ and $I=.2401+D-p(1-p)>0$. Two exact examples are

|$e$|$d$|$b$|test|
|---|---|---|---|
|.0008|.20|.54418|ALL|
|.004|.35|.54370|GLOBAL|

Both belong strictly to Focus 2 and miss all thirteen Round IV tests.
Their pivot has internal edges, so neither of the two pivot cap tests
can hold. Their highest $\alpha_*$ fraction by degree is on independent
rows, giving both a crossing maximizer and the actual residual check.
Their strict low tails exceed both old allowances. After removing at
most .0011 mass every pair of retained columns still shares neighbors
since $2v-(1-b)>.0011$, and every row has positive retained degree.
The only proper coloring therefore has smaller proportion at most
$(1-b)/.9989<.467$, including on fractional pullbacks. This also
excludes test 8 since no vertices have degree below .10. The exact
tests include the remaining original gates. By the strict inequalities,
small variations in these parameters still give realizations.
