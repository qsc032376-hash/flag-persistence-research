# H15 · Using prescribed edit to bound a high-cutoff peeling

Write $a=\alpha_*$, $b=1-a$, $s=D_*$ for prescribed edit,
$h$ for original density, $V=h-\sigma-4h^2$ for degree variance.
For $\lambda\ge0$ define
$$
 s_0=h+ab-4ah,\qquad R_\lambda=V-\lambda(s_0-s)+\lambda^2ab .
$$

**Theorem.** For each row below, if $h\ge H$ and
$R_\lambda\le E$ for **some** $\lambda\in[0,\Lambda]$, every
chronological completion has limiting designated score at most
$.043675<B_*- .000052$. These are closed tests. The first four rows
use $R_0=V$, extending the [small variance test](../residual/variance/README.md)
in the stated density ranges. When $\Lambda>0$, the best choice is
$(s_0-s)/(2ab)$ clipped to $[0,\Lambda]$ by convexity.

| $H$ | $\Lambda$ | $E$ | $S\ge\sqrt E$ | cutoff $m$ | deletion limit $t$ |
|---:|---:|---:|---:|---:|---:|
| .230 | 0 | .00000023 | .00048 | .453 | .0050 |
| .235 | 0 | .00000125 | .00112 | .454 | .0050 |
| .240 | 0 | .00000325 | .00181 | .454 | .0049 |
| .245 | 0 | .00000580 | .00241 | .455 | .0048 |
| .235 | .01 | .00000028 | .00053 | .457 | .0038 |
| .240 | .01 | .00000130 | .00115 | .458 | .0042 |
| .240 | .02 | .00000031 | .00056 | .462 | .0036 |
| .245 | .02 | .00000130 | .00115 | .462 | .0035 |
| .245 | .03 | .00000035 | .00060 | .466 | .0029 |
| .246 | .04 | .00000005 | .00023 | .470 | .0024 |

## A joint inequality for every initial segment of the peeling

On a finite graph use its equal-block graphon, $f$ the normalized
degree and $\mu=2h$. Choose any target cut $A,A^c$ with $|A|=a$
and discrepancy at most $s+\epsilon$. If its crossing mass is $C$,
then
$$
 \int_A(f-\mu)\ge C-a\mu\ge (s_0-s-\epsilon)/2 .
$$
This uses only proximity to the infimum and allows fractional labels.
For $Y=f-\mu-\lambda(1_A-a)$,
$$
 \int Y=0,\qquad \int Y^2\le R_\lambda+\lambda\epsilon,
 \qquad \sqrt V\le\sqrt{R_\lambda}+\lambda/2 .
$$
The first inequality follows by expansion, the last by the triangle
inequality and $\epsilon\downarrow0$. In particular $R_\lambda\ge0$.

Delete any vertex of current degree at most $m$ times the current
order, until this is impossible. For the first $un$ deleted labels
$P$ (any integral length with $0<u<1$), the original degree sum
$\int_P f$ counts each edge lost at these deletions once and edges
within $P$ once more. By the deletion rule and Mantel this is at most
$$
 m(u-u^2/2)+mu/(2n)+u^2/4 .
$$
Thus $\int_P Y\le u(m+(1/4-m/2)u+m/(2n)-2h+\lambda a)$
regardless of how much of the target cut lies in $P$.
Apply Cauchy on both $P$ and its complement using $\int Y=0$,
and let $\epsilon\downarrow0$ to obtain
$$
 R_\lambda\ge\frac{u}{1-u}
 [2h-\lambda a-m-(1/4-m/2)u-m/(2n)]_+^2.                    \tag{1}
$$
This inequality applies to the fixed $4/11$ peeling as well, or any
staged rule with all preceding cutoffs at most $m$. The table uses
higher cutoffs to force the contact caps. In the range
$0\le s_0-s\le2ab\Lambda$ the optimized residual measures the
excess of $V$ above $(s_0-s)^2/(4ab)$, the elementary lower
bound in [prescribed-edit localization](../slopes/README.md).
Equation (1) accounts for the low-degree tail using that excess.

## Forcing the retained aspect and both caps

Take limits along any sequence with the indicated limiting inputs,
using a fixed admissible $\lambda$ for the limits. If at least
$\lfloor tn\rfloor$ labels are peeled infinitely often, apply (1)
at $u=\lfloor tn\rfloor/n$. This contradicts the strict check
$$
 E<\frac t{1-t}[2H-\Lambda a-m-(1/4-m/2)t]_+^2 .
$$
Thus the terminal induced graph has mass $c\ge1-t$ eventually and
minimum degree above $.4$ times its own order. It is bipartite by
the shortest odd cycle argument in [H14](FOCUS_INTRINSIC.md).

Let $x\le y$ be the two terminal masses in whole-space units. Total
full degrees on those sides differ by at most $m(1-c)$ because
the retained internal edges of this graph contribute equally and
every removed-to-retained edge was charged at a removal. Integrate
$f-\mu$ against the signed difference of the two indicators and
apply Cauchy. Hence
$$
 2h(y-x)\le\sqrt V+m(1-c),\qquad
 \frac{x}{c}\ge A-o(1),\quad
 A=\frac12-\frac{\Lambda/2+S+mt}{4H(1-t)} .
$$
In every row $A>.46$ and $m>.90(1-A)$, so both relative missing
degrees are at most $.10$ for large $n$. This yields the two
hypotheses of the [directional contact theorem](asymmetric_caps.md).
Every retained successful comparison remains successful on restriction.
Other comparisons cost at most $(1-c^4)/12+o(1)$ by the
[four-label count](../contacts/FOCUS.md). With the
[global split bound](../../effective-local-radius/SPLIT_CURVATURE.md),
[its enclosures](../../effective-local-radius/curvature_certificate.json)
and $a_+=.43258404248$, put
$$
 U=.04372729422144104837-.2116(A-a_+)^2.
$$
The limiting upper is therefore
$(1-t)^4U+[1-(1-t)^4]/12$ since $U<1/12$. The
[exact substitutions](tilt.py) check all strict inequalities
in the table, with [output](tilt.log). Prefixes converging in cut
distance have convergent $h,V$ by star densities and convergent
prescribed edit by the [common pullback comparison](../continuation/CONTACT.md).
Thus the [marked envelope](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
obeys the same inequalities. The peeling only analyzes the original
graph and does not change its realized chronology.

## A joint box with nonbipartite interior

For the closed box
$$
 h\in[.240098,.240102],\quad V\in[.00009810,.00009825],
 \quad s\in[.060282,.060284],
$$
substitution at $\lambda=.02$ gives $R_\lambda<.00000012$,
sufficient for the seventh row, whereas the first four variance
tests fail. This box lies below the outer annular gate and satisfies
$.25s^2<\sigma<.03875$. For the residual upper use $a$ in
$[.43258404247,.43258404248]$ and take the smallest $s_0$, largest
$ab,V,s$ by separate outward substitutions.

For a witness take $H_0=.2401$, $d=2H_0-.02a_+$, $u=d+.02$,
$y=H_0/d$, $g=.00000005$. Give one column class mass $y$ and
two row classes masses $a_+$ and $1-y-a_+-5g$, with respective
constant probabilities $u/y,d/y$ to the columns. On five further
classes of mass $g$ put a disjoint complete five-cycle blow-up.
No other originals occur. This kernel is triangle-free and
nonbipartite. The first row class has maximum degree $u$ and
contains an independent set of mass $a$. Therefore the greatest
target crossing mass is precisely $au$ by the degree upper, so
$s=h+ab-2au$. The script checks all three strict memberships.
This witnesses the parameter box, without assuming extremality.
