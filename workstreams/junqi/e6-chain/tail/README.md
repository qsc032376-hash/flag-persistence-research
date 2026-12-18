# Degree tails and the active sets of ordinary neighbors

**Theorem.** Let a triangle-free designated prefix have unordered
edge mass $.24007\le h\le .24013$, in units of $n^2$. Fix a cut into
rows of mass $a$ and columns of mass $b=1-a$. A missing degree means
the fraction of **the opposite side** missed in the original graph.
Suppose that

* the maximum missing degrees are bounded by $K$ for rows and $L$ for columns,
* outside fixed exceptional sets of relative sizes at most $J$ and $E$
  on the respective sides, these bounds improve to $K_0$ and $L_0$.

The following closed ranges suffice. Each row of the table uses the
entire interval between the first and last aspect knots.

| Family | $K$ | $L$ | $K_0$ | $L_0$ | $J$ | $E$ | Knots for $a$ |
|---|---:|---:|---:|---:|---:|---:|---|
| 1 | .25 | .29 | .25 | .04 | 0 | .019 | .464, .480, .500, .515 |
| 2 | .42 | .255 | .42 | .04 | 0 | .024 | .485, .500, .505 |
| 3 | .40 | .25 | .40 | .04 | 0 | .005 | .500, .510, .525 |
| 4 | .25 | .25 | .04 | .04 | .01 | .01 | .4541, .456, .470, .500 |

For every suffix the normalized post-insertion reward satisfies
$$
 q\le .043660861109+\frac{h}{2n^2}.
$$
In particular the limiting score is at most $.043661<B_*-.00006629$.
If the assumptions hold after deleting at most $1/2500$ of all
vertices and renormalizing, the original limiting score is at most
$.043724437659<B_*-.0000028$. For this last bound add $1/(8n^2)$
in finite graphs.

This extends the [paired estimate](../../e6-next/paired/README.md)
to cover all three [delayed examples](../../e6-next/delayed/README.md)
that escape its hypotheses. Arbitrary correlations of the original
omissions, exceptional labels and suffix events are allowed. There
is no assertion of full coverage of any focused chart cell.

## 1. Fixed original and nested active sets

Both maxima are strictly below $1/2$. Two vertices on one side
therefore have a common original neighbor, forcing every original
edge to cross by triangle-freeness. Use the same cut and labels
throughout. Keep the two inserted internal graphs and all current
cross pairs. An internal insertion on a side adds both endpoints to
its active set. The opposite internal graph and all its labels are
unchanged. Fills change neither active set. Within the active columns
we will also track those with an internal ordinary neighbor, and
likewise for rows. These are nested as well. Every comparison below
applies to the actual labelled state after the insertion.

Use $z=ab$, and write $d=1-h/z$ for the original hole fraction.
Then $D=.0313\le d\le M=.04$ since $.4541\le a\le .5459$.
Write $m$ for the remaining hole fraction and $\ell$ for the fraction
of all cross pairs that are live originals, meaning that they still
lie in no triangle. Normalize the two internal insertion counts
$u_A,u_B$ by the squares of the respective side sizes. Let
$$
 W(w_A,w_B)=w_A\int\ell\,du_A+w_B\int\ell\,du_B
                  -\int (1-d-\ell)\,d(-m).
$$
The following identity includes the finite self credit,
$$
 q=zh-h^2/2+z^2 W(a/b,b/a)+h/(2n^2).                           \tag{1}
$$
Indeed the prefix earns $h^2/2+h/(2n^2)$, the fills provisionally
earn $h(z-h)$ before deducting the last integral times $z^2$, and
the internal events earn $a^2z$ and $b^2z$ times their integrals.

Use any lower bounds $0\le X\le\sqrt{2u_A}$,
$0\le Y\le\sqrt{2u_B}$. Let $\alpha,\beta$ be the active fractions.
Then $X\le\alpha$ and $Y\le\beta$ by counting ordered pairs.

### A smaller active subset controls the large missing degrees

Let $\Gamma$ be the active columns having at least one ordinary
internal neighbor. Use $\gamma=|\Gamma|$ in relative units, and
$t=\beta-\gamma$. Every live edge incident to a column in $\Gamma$
has its row among the omissions of a fixed ordinary neighbor, so
its column has live degree at most $L_0$. The remaining active
columns have live degree at most $L$ and internal degree at most
$E$. Thus the ordered internal mass outside $\Gamma^2$ is at most
$2Et$. With $\zeta=\sqrt{(Y^2-2Et)_+}$ we obtain
$$
 \gamma\ge\zeta,\qquad
 \gamma-\zeta\le \beta-Y-(1-2E/Y)t\quad (Y>0).                 \tag{2}
$$
Indeed $\zeta\ge Y-2Et/Y$, including when the right side is negative.
In particular $t\le Y(\beta-Y)/(Y-2E)$ for $Y>2E$. This accounts
for a concentration of active columns whose only internal neighbors
are exceptional. Counting just the exceptional vertices themselves
would miss this possibility. The transposed result uses $X,\alpha,J$.

### Strong vertices and the original rectangle

A row is strong if its internal degree exceeds $L_0$. A live
edge there must lead to an exceptional column since all internal
neighbors are current holes of the other endpoint. Define strong
columns by the threshold $K_0$. Write $s,p$ for the two strong
fractions. Weak active rows contribute at most
$$
 R=\begin{cases}
 K_0(\alpha-s)+(K-K_0)X(\alpha-X)/(X-2J), & X>3J,\\
 K(\alpha-s), & X\le 3J .
 \end{cases}
$$
This follows by transposing (2) and charging possible excess only
on rows with no ordinary neighbor. The threshold $3J$ keeps the
multiplier bounded by three. Let $C_b$ denote the transposed
expression using $L,L_0,Y,\beta,p,E$.

Independently remove all active or only strong labels on each side,
of sizes $r\in\{\alpha,s\}$ and $v\in\{\beta,p\}$. Use $i,j$ equal
to one for the respective **all active** choices and zero otherwise.
The removed strips together contain at most
$Z=K_0r+(K-K_0)J+L_0v+(L-L_0)E$ original holes. Their complement
contains at least $(D-Z)_+$ original holes, which never earn live
credit. By covering the strips with the individual live degree
bounds, for every $\theta\in\{0,1/8,\ldots,1\}$,
$$
 \ell\le (1-r)(1-v)+Es+Jp+iR+jC_b+\theta(Z-D).                \tag{3}
$$
We also use $\ell\le1-D$ and (3) with $J=E=0,K_0=K,L_0=L$
and the corresponding strong thresholds. For each estimate the
charging is entirely within that estimate.

To evaluate (3), for rows put $k=L_0$. In addition to
$0\le s\le\alpha\le1$ and $X\le\alpha$, ordered internal pairs give
$$
 X^2\le s^2+(\alpha-s)(k+\min(k,s)).
$$
Count the strong square, weak degree sum and weak-to-strong
incidences once more. Use the transposed count for columns.
For fixed opposite variables the right side of (3) is affine in
$\alpha,s$. Therefore upper bounds follow from the following
outer support vertices, taking all products of the two lists.

* Include both ends of $s=\alpha$ on $[X,1]$. For $X\le k$ include
  both ends at $s=0$ and stop.
* For $X>k$ write $c=X^2-k^2$. Up to $\alpha=k+c/(2k)$ the count
  forces $s\ge k+\sqrt{X^2-2k\alpha+k^2}$. Indeed $s<k$ would imply
  $X^2\le k\alpha+s(\alpha-k)<2k\alpha-k^2$. The square root is
  concave, so use the endpoints up to $\alpha=1$.
* Beyond this point $s<k$ implies $s\ge c/(\alpha-k)-k$.
  Two supporting lines at heights $0,k$ and nonnegativity give
  $s\ge\max(0,k-(\alpha-k)k^2/c,3k-4(\alpha-k)k^2/c)$,
  valid also for $s\ge k$. Use the endpoint at one and the corners
  at $\alpha=k+2c/(3k),k+c/k$ if at most one.

No exchange of vertices in an actual history follows from these
affine upper estimates.

## 2. Splitting the remaining holes

Select the $1-X$ fraction of lowest internal degree among rows,
splitting ties if necessary. At a column with missing degree
$w\le k$ the live fraction outside this selection is at most
$C_k(X)w$, where
$$
 C_k(X)=\begin{cases}
 0,&X=0,\\
 \max\{1/X,(1+\sqrt{1-X^2})/X-1\},&0<X^2\le 2k-k^2,\\
 (X-k-\sqrt{X^2-2k+k^2})/k,&X^2>2k-k^2 .
 \end{cases}
$$
For completeness, if $r$ is the fraction of rows of degree above
$w$, the excess is at most $(X-r)_+$. Apply the preceding internal
pair count with threshold $w$ and active upper one. For $X>0$ and
$w\le w_0=1-\sqrt{1-X^2}$ this gives
$r\ge w+\sqrt{X^2-2w+w^2}$. The resulting excess bound is convex in
$w$, zero at zero, so its ratio to $w$ is largest at
$\min(w_0,k)$. On $[w_0,X^2]$ the degree sum gives
$r\ge(X^2-w)/(1-w)$, hence a ratio at most
$(1-X)(X+w)/(w(1-w))$. Here $X<1$ since $w\le k<1$.
The derivative has the sign of $w^2+2Xw-X$, giving the maximum
at an endpoint. For $w\ge X^2$ the ratio is at most $1/X$.
Substitution gives the stated fee.

Let $A_0=C_{L_0}(X)$ and $A_1=C_L(X)$. The holes on exceptional
columns total at most $EL$. Thus the row excess is at most
$$
 U_A=\min(A_1m,\ A_0m+(A_1-A_0)_+ EL).
$$
Use the transpose $U_B$ and $P=(1-X)(1-Y)$ to obtain
$$
 \ell\le\min(1-X+U_A,\ 1-Y+U_B,\ P+U_A+U_B).                  \tag{4}
$$

### A joint estimate charging disjoint sets of holes

Split the current holes into masses $m_0,m_1,m_2$ on inactive
ordinary, inactive exceptional and active columns respectively.
The inactive columns contribute at most
$(1-X)(1-\beta)+A_0m_0+A_1m_1$.

At each row let $v,w$ count the live and missing fractions inside
$\Gamma$, in full column units. Ordered choices of a live and a
present column there forbid their internal pair, including the
unavailable diagonal. The first column is live at at most $L_0$
fraction of rows. The ordered internal mass on $\Gamma^2$ is at
least $\zeta^2$, giving
$$
 \int v(\gamma-w)\le L_0(\gamma^2-\zeta^2).
$$
For $0<C\le1$ and $\gamma>0$ we have
$$
 v-Cw\le\frac{(1+C)^2}{4C}\frac{v(\gamma-w)}{\gamma}.
$$
Test the affine inequality at $v=0$ and $v=\gamma-w$. At the
second endpoint the slack times $4C\gamma$ is
$[(1+C)(\gamma-w)-2C\gamma]^2$. Thus total active credit is at most
$$
 L_0\frac{(1+C)^2}{2C}(\gamma-\zeta)+C m_2+Lt ,
$$
also valid for $\gamma=0$. Require both
$$
 L_0(1+C)^2\le2C(1-X),\qquad
 E=0\quad\text{or}\quad
 [Y>2E\ \text{and}\ LY\le (1-X)(Y-2E)] .
$$
If $E=0$, then $t=0,\zeta=Y$ even when $Y=0$. Otherwise (2)
absorbs the $Lt$ term. This proves an active upper of
$(1-X)(\beta-Y)+Cm_2$. Adding the inactive upper, the total
satisfies $\ell\le P+A_0m_0+A_1m_1+Cm_2$. In particular for
$R'=\max(C,A_0)$,
$$
 \ell-P\le\min\left\{
 R'm+(A_1-R')_+EL,\quad
 Cm+(A_0-C)_+ L_0(1-Y)+(A_1-C)_+ EL
 \right\}.                                                     \tag{5}
$$
This uses $m_0\le L_0(1-\beta)$ and $m_1\le EL$. Also use the
transpose and the versions treating every column or row as ordinary
with the full cap. The verifier uses the last admissible reciprocal
in the fixed denominator list $1,\ldots,10,12,16,20,24,32,40,48,60$
when available. Every bound remains valid at an upper estimate of $m$.

## 3. A single potential on every labelled path

The mesh argument is the one in
[paired §§3–4](../../e6-next/paired/README.md), with new live bounds,
dimensions and input ranges. For each aspect knot fix the two
weights $w_A=a/b,w_B=b/a$ at that knot. Use
$(u_A,u_B,M-m)$ on $[0,1/2]^2\times[0,M]$, with mesh steps
$1/(2T),1/(2T),1/H$ for $T=700,H=2000$ and $F=MH=80$.
At the upper node $(i,j,f)$ of a directed grid edge use
$$
 X=\sqrt{(i-1)_+/T},\qquad Y=\sqrt{(j-1)_+/T},\qquad
 m\le M-(f-1)_+/H
$$
with the downward rounding below. Denote the minimum live upper
from §§1–2 by $U$. Require the directed differences in the three
respective directions to be at least
$$
 w_A U/(2T),\qquad w_B U/(2T),\qquad -(1-M-U)_+/H .
$$
Start at zero at the origin, and use the largest rounded predecessor
requirement at every subsequent node. [potential.cpp](potential.cpp)
evaluates this fixed recurrence, checking the three inequalities
and nonnegativity on the initial fill axis.

Extend by trilinear interpolation. During an actual insertion
move only its own coordinate. On every mesh cell crossed, its
potential slope is a convex combination of the corresponding grid
slopes. On faces take the same restriction from either side.
For **each** such edge the one-step retreat on every axis gives
lower radii and an upper remaining hole mass valid at the actual
post-insertion state. Thus $\ell\le U$ there, including for an
event spanning many grid cells. The fill debit satisfies
$1-d-\ell\ge (1-M-U)_+$. Integrating these slopes along the event
and summing over events bounds $W$ from above by the final corner
potential. The starting point at $M-d$ has nonnegative potential,
and the internal increments are nonnegative even if a finite path
stops short of the corner. There is zero additional window error.
This comparison retains the actual active subsets at every state
and never infers that a sequence of pointwise maximizers is legal.

For a limiting marked configuration as in
[the graph limit reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md),
take the cut and exceptional classes as fixed vertex marks.
If a death tag on an original is below the prefix threshold $\tau$,
first raise it to $\tau$. This can only increase the credit and
preserves admissibility because every witness triple of an original
contains a suffix edge with birth at least $\tau$ by triangle-freeness.
The same arguments apply by integration. Conditional on vertex
labels, pair marks are independent, and the integral for a live
edge and two present witness edges vanishes. Hence a live edge
of positive conditional probability forces the opposite cross
probability to vanish on almost every positive-probability internal
neighbor. Use positive internal degree for activity and positive
internal degree into the ordinary set for membership of $\Gamma$.
Counts such as the ordered nonedges in §2 use present-pair
probabilities, each at most one. The clocks are absolutely
continuous by the uniform time marginal. Integrate the potential
derivative almost everywhere on their path, taking tangential
derivatives when a coordinate stays on a grid face. This gives
the limiting version of (1) and its bound. Finite sequences meeting
the stated hypotheses also pass directly to the limsup by (1).

### Directed arithmetic and continuous aspect intervals

Use integer scale $S=10^6$. Square roots for lower radii are
floored. Subtractive radicals in the trim fee are floored, and
positive radicals use floor plus one. Support vertices are enclosed
by upper and lower bounds. Use lower sizes in complements, upper
sizes in added terms, and upper active minus lower strong in weak
terms. The sign of the hole correction in (3) is retained. For (5)
test the reciprocal exactly before increasing all three prices
in $A_0m_0+A_1m_1+Cm_2$ by upward rounding. Apply the two bounds
on the disjoint masses after rounding, so the differences in (5)
need no extra error term. Nonnegative divisions giving upper bounds
use ceilings, including both weights and weighted live fractions.
Potential units are $1/(2THS)$. The support list uses products
bounded by $4S^3$, fitting signed 64 bits. Nonzero radii are above
$.037$, hence fees below $55$ in real units. The factors in (2)
used for (3) are at most three. The other live products and sums
are bounded by $10^3 S^2$ in integer units. Each potential step
has magnitude below $4\cdot10^9$, with at most $2T+F$ steps.
The missing-predecessor sentinel participates only in comparisons.

On one normalized labelled history, $W(t,1/t)$ is convex for
$t>0$ since both internal integrals are nonnegative and the fill
debit is independent of $t$. Endpoint bounds apply at the two
endpoint **weights** for that same history, as the hypotheses
used by the potential are uniform on the interval. Thus use the
chord in $t=a/(1-a)$ between adjacent knots. For each closed
subinterval of length $10^{-5}$ take the larger endpoint chord
value and the larger endpoint value of $z$. None straddles
$1/2$. Use $h=.24013$ in (1) by monotonicity of $zh-h^2/2$
for $h\le z$. All arithmetic in [verify.py](verify.py) is rational.
In 14,190 subintervals the largest upper rounded up to
$10^{-12}$ is $.043660861109$, attained as a certificate upper
in family 4 on $[.45410,.45411]$. This includes the full mesh
and rounding allowances. The [log](replay.log) lists each knot
potential and the weakest subinterval and upper per knot pair.

For the benchmark, use the
[restricted profile formula](../../e6-final/BENCHMARK.md) at
$a=.4325840424701$, $r=a/(1-a)$. In its integral expand
$1-\sqrt{1-r^2u}$ through 40 positive terms of coefficients
$\binom{2j}j/[4^j(2j-1)]$ for $(r^2u)^j$. Integrate against
$1+\sqrt{1-u}$ on $[0,3/4]$ by $v=\sqrt{1-u}$ in the second term.
The omitted terms are positive. The checker obtains a lower bound
strictly above $.04372729422144104836$.

### Allowing arbitrary deleted vertices

For a retained fraction $c$ use the induced order on retained labels.
Removing possible witnesses cannot decrease the count of surviving
comparisons involving only retained labels. Credits using deleted
labels cost at most $(1-c^4)/12$ as in
[paired §5](../../e6-next/paired/README.md). Indeed each support
of four labels gives at most two disjoint edge-event credits.
Otherwise each perfect matching credits one original, and the
three chosen originals pairwise intersect, hence form a star by
triangle-freeness. The first leaf-pair insertion kills both incident
spokes, ruling out all three credits. Three labels give at most one
credit using all three since the final edge closes the triangle,
and two labels at most one self credit. The resulting count upper
is $T(n)-T(cn)$ for $T(v)=2\binom v4+\binom v3+\binom v2$.
The forward difference of $v^4-12T(v)$ is nonnegative for integers
$v\ge0$. Thus the normalized score is at most
$$
 c^4(.043661)+(1-c^4)/12+1/(8n^2)
 \le .043724437659+1/(8n^2)
$$
for $c\ge1-1/2500$. Here the finite correction uses
$c^2 h_{\rm retained}\le1/4$.

## 4. Nonempty focused subregions

Use the [delayed constructions](../../e6-next/delayed/README.md)
with $h=.2401,\sigma=.007606368$, large omission mass $M_1=.12$,
and the following $a,m_1$ in whole-space units. In each construction
the columns of mass $w$ miss an entire set of $M_1$ rows. Other
columns miss $m_1$ rows each in a biregular mask on a subset of
mass $u$ of these rows. Define
$$
 \delta=ab-h,\quad w=(\delta-bm_1)/(M_1-m_1),\quad
 u=\frac{(b-w)^2m_1^2}{\delta-\sigma-wM_1^2-(b-w)m_1^2
             -M_1w^2-2w(b-w)m_1},\quad R=w+(b-w)m_1/u .
$$
The script checks $0<m_1<u<M_1<a$, the moments, the chart
indices and the six inputs $(R/b,M_1/a,R/b,m_1/a,0,w/b)$ against
the table. The pivot has degree $p=\max(b,a-m_1)$. Its neighborhood
complement has internal mass $i=0$ for $p=b$, else $m_1(b-R)$.
Use $p(1-p)+i-h$ for the canonical hole mass.

| Focused index | $(a,m_1)$ | Family | All-order limiting upper |
|---|---|---:|---:|
| $(14,17,0,0,0,0,0)$ | $(.468,.015)$ | 1 | .043579087079 |
| $(15,16,0,0,0,0,0)$ | $(.490,.017)$ | 2 | .043553015736 |
| $(15,16,0,0,1,0,0)$ | $(.520,.0195)$ | 3 | .043456305962 |

These uppers use the chord at the actual aspect and $h=.2401$.
The construction admits initial growth of a clique on $.07$ mass
of full rows without fills. The proof covers all other beginnings
as well. The cap and chart inequalities that vary with the input
are strict, so small parameter variations preserving the construction
also give covered subregions.

For a realization of family 4 with exceptions on both sides take
$a=.456,h=.2401$. Mark relative mass $e=.01$ of each side with
missing degree $k=.24$. Use $d=1-h/z$, ordinary missing degree
$p=(d-ek)/(1-e)$ and set
$$
 r=(k-e)/(1-e),\qquad \lambda=(p-er)/(1-e).
$$
Omit the entire exceptional square, relative width $r$ on both
mixed rectangles and $\lambda$ on the ordinary rectangle. For
every rational width $j/t$ use $t$ equally sized classes on each
axis of the corresponding rectangle, omitting cyclic differences
$0,\ldots,j-1$. This also realizes the preceding biregular masks.
Taking common multiples of the class-size denominators gives
arbitrarily large finite binary examples.

Now $\sigma=h-z[e(1-k)^2+(1-e)(1-p)^2]$, the maximum degree is
$b(1-p)$ and the internal mass in the complement of the pivot
neighborhood is $z[er(1-k)+(1-e)\lambda(1-p)]$, by summing over
its missed columns. The checker places this example in
$(15,16,0,0,1,0,0)$ and gives the limiting upper $.043640559752$.
All four examples have maximum missing fraction above $.22$ on
each side, beyond the prior paired tests on these cuts.

## Reproduction

Copy only this directory to a fresh location. With Python 3.10+
and a C++17 compiler named c++, run

~~~sh
python3 -BS verify.py > actual.log
diff -u replay.log actual.log
~~~

The checker uses no search program or external input. The log
certifies the fixed scalar and directed inequalities. The proofs
of their applicability to actual orders are analytical. No Lean
verification or upper for an entire focused cell is claimed.
