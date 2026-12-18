# H11 · Original holes and two internal clocks

Use unordered masses and post-insertion scores as in [J1](../README.md).
Fix a cut with row mass $a$ and column mass $b=1-a$, both positive.
A missing degree is a fraction of the opposite part. Write $z=ab$.
Both maxima below are less than $1/2$, so by common original neighbors
and triangle-freeness every original crosses. Let $d=1-h/z$.
All upper bounds in this note hold for every suffix, for the limiting
score or for $q_n-h/(2n^2)$ with an integral cut in a finite graph.

## 1. Any aspect, including arbitrarily correlated binary omissions

If both missing degrees are essentially bounded by $k$ and $d\ge D$,
the following closed ranges suffice.

| $k$ | $D$ | Upper for every aspect | Largest coefficient on |
|---|---|---|---|
| .18 | .135 | .043618964300 | [.45,.46] |
| .19 | .155 | .043662738481 | [.46,.47] |

Here the intervals use the smaller side. The result is independent of
all row classes. It follows from a two-dimensional version of the
[degree-tail estimates](../../e6-chain/tail/README.md). We give the full
argument for this version.

Keep both actual internal graphs, the original and current crossing
pairs, and the two increasing unions of endpoints of internal insertions.
In a window of no column insertions the column union cannot change.
Use $u,v$ for the internal insertion masses divided by $a^2,b^2$
respectively. Let $\ell$ be the live original mass divided by $z$.
Prefix and fill events earn at most $h^2/2+h(z-h)$ after the finite
correction. Thus the upper to prove is
$$
 z^2(1-D^2)/2+z\int\ell(a^2\,du+b^2\,dv).                       \tag{1}
$$
The formula is an upper expression, since fill credit was enlarged.

For the row graph let $\alpha$ be the active fraction and $s$ the
fraction of internal degree **greater** than $k$ in row units. An
active row has live degree at most $k$, because a live column must
be missing at any internal neighbor. A strong row has no live
neighbors, since a live column would miss more than $k$ of all rows.
For $0\le X\le\sqrt{2u}$ the ordered internal mass satisfies
$$
 X\le\alpha,\qquad X^2\le s^2+(\alpha-s)(k+\min(k,s)).           \tag{2}
$$
Count the strong square, all weak incidences and the reverse of
weak-to-strong incidences. Weak here means active and not strong.
Use $\beta,p,Y$ for the column analogues.

Choose row removal $r=\alpha$ or $s$, column removal $t=\beta$ or
$p$. For either $\theta=0,1$,
$$
 \ell\le(1-r)(1-t)+k(I_A(\alpha-s)+I_B(\beta-p))
                  +\theta[k(r+t)-D].                          \tag{3}
$$
Here the indicators mean that all active labels on that side were
chosen. Indeed the remaining rectangle contains at least
$(D-k(r+t))_+$ original holes. Each removed strip is bounded by its
live degree sum. We also have $\ell\le1-D$. These are bounds on
one state, without any assertion that equality states concatenate.

For fixed $X$, maximize each expression (3) separately over an outer
polygon for (2). It suffices to give the upper edge $s=\alpha$
and a piecewise linear lower bound on $s$ for $X\le\alpha\le1$.
If $X\le k$ use zero. Otherwise set $c=X^2-k^2$ and
$r_0=k+c/(2k)$. For $\alpha\le r_0$, $s<k$ is impossible by
$X^2\le k\alpha+s(\alpha-k)$. Hence
$s\ge k+\sqrt{X^2-2k\alpha+k^2}$. Use its chord from $X$ to
$\min(r_0,1)$, a lower bound by concavity. Beyond $r_0$ use
$$
 s\ge\max(0,3k-4(\alpha-k)k^2/c)
$$
by the tangent to $c/(\alpha-k)-k$ at $r_0$ if $s<k$,
and directly otherwise. The zero is at $k+3c/(4k)$.
Both sides of (3) use the same state. Its right side is separately
affine, hence bounded above by the largest value on a pair of
polygon vertices. Now take the minimum of the eight maxima and $1-D$.

Use $T=300$, mesh step $1/(2T)$ on both axes, and at the upper
node $(i,j)$ of each directed edge use $X=\sqrt{(i-1)_+/T}$
and $Y=\sqrt{(j-1)_+/T}$ rounded **down** to multiples of $10^{-6}$.
Call the resulting live upper $L_{ij}$. The [integer checker](caps.py)
rounds vertex coordinates down in complements and up in costs, taking
upper active minus lower strong for weak mass. It keeps the sign of
the last term of (3). All products then use exact integers.

Start with potential zero at the origin. At each node take the
largest of the available predecessor potentials plus
$a^2 L_{ij}/(2T)$ from the row direction or $b^2 L_{ij}/(2T)$
from the column direction. Extend bilinearly. Each slope is a convex
combination of the parallel edge slopes. On the entire cell, the
one-step retreat on **both** coordinates makes each edge's $X,Y$
valid lower radii, also when using the post-state for a whole
insertion. Integration bounds the integral in (1) by the corner
value $P(a)$ since both slopes are nonnegative, even for a finite
path ending before the corner. No additional time discretization
error is needed.

The same proof works directly in a marked limit. Conditional on
vertex types draw pair marks independently. At each time a live
original and the other two present pairs have zero joint probability
on almost every triple. Thus the bounds above use positive internal
degree for activity and conditional probabilities for counts. The
probability of a positive live event forces zero cross presence at
almost every positive-probability internal neighbor. This gives both
degree tests. The clocks are absolutely continuous by uniform total
birth time, and the derivative bound holds almost everywhere,
tangentially on grid faces. Original tags can be raised to the prefix
end by triangle-freeness. This avoids any need to preserve closed
degree caps exactly in samples.

$P(a)$ is convex as a maximum of path costs with nonnegative
coefficients on $a^2,(1-a)^2$. This is a property of the potential
only. On every interval $[j/100,(j+1)/100]$, $0\le j<50$,
bound $P$ by its chord. For Bernstein coefficients $p_i,q_j$ of
degrees $m,n$, the product coefficient at $l$ is
$\sum_{i+j=l}p_i q_j\binom mi\binom nj/\binom{m+n}l$ by multiplication.
Use this first to form $z$, elevate the chord with the constant one,
then form (1). The quartic is at most its largest coefficient since
the basis is nonnegative and sums to one. [Exact maxima](caps.log)
give the displayed ceilings.

## 2. Keeping the fill clock and both choices of exceptional sets

Use the following **fixed** extra input. The row and column missing
degree caps are $K,L$. Outside row and column sets of relative sizes
at most $J,E$ they are $K_0,L_0$. Within a row of the following table
use all six caps divided by $10^6$. No correlation restriction is made.
For rows 1–3 require $.24007\le h\le.24013$ and
$|a-a_0|\le.0005$. Row 4 requires exactly $a=.42,d=.16$.

| Row | $a_0$ | $K,L,K_0,L_0,J,E$ in millionths | $10^6[D,M]$ for $d$ | Score upper |
|---|---|---|---|---|
| 1 | .468 | 212209,491553,7934,32152,155774,7934 | [35404,36000] | .043526400193 |
| 2 | .490 | 392070,469488,10503,34794,90079,10503 | [39056,39500] | .043562886244 |
| 3 | .520 | 372292,442408,1486,37600,101092,1386 | [37862,38500] | .043466375073 |
| 4 | .420 | 180000,160000,180000,160000,0,0 | [160000,160000] | .041376145997 |

Here is the change to [the three-clock proof, §§1–3](../../e6-chain/tail/README.md).
Invoke its (3) for each of the four choices
$$
 (K_0,J)\text{ or }(K,0),\qquad (L_0,E)\text{ or }(L,0)
$$
independently. Reclassifying all rows as ordinary with the looser
cap does not change a single edge, either active set, or the
exceptional columns. The transposed statement holds as well.
For each choice calculate the strong thresholds anew. The row
threshold is the chosen **column** cap, and conversely. Thus the
two added evaluations use the pairs of threshold states
$(L_0,K)$ and $(L,K_0)$. Take all four live bounds by minimum at
each node, together with the existing (4)–(5). This operation
neither adds debits nor combines states of different histories.
The old proof used only the two simultaneous choices.

In detail, if $m$ is the remaining hole fraction then
$$
 q=zh-h^2/2+z^2\left[
 (a/b)\int\ell\,du+(b/a)\int\ell\,dv
             -\int(1-d-\ell)\,d(-m)\right] .                     \tag{4}
$$
This identity uses the finite correction and actual post-states.
For credited tags it gives an upper after enlarging prefix credit.
Upper bound the bracket at weights $a_0/(1-a_0),(1-a_0)/a_0$ by
the same directed differences as in §3 there. Use mesh sizes
$1/(2T),1/(2T),1/H$ on $u,v,M-m$, with $(T,H)=(700,2000)$
or $(1400,4000)$ in row 4. In particular the third step charges
at most $-(1-M-L_{ijf})_+/H$ for the live upper $L_{ijf}$.
The original proof of trilinear interpolation and initial fill
axis applies for every $D\le d\le M$, including $D=M$.
All three clocks advance on the original labels.

[The checker](four.py) verifies the SHA-256 of the prior source,
specializes the parameters and inserts exactly the two mixed calls
in a temporary copy. It compiles the fixed inequalities without a
solver. The scale is $10^6$. For the enlarged mesh the smallest
positive lower radius is at least $.0267$, so real trim prices are
below $76$ by their two formulas (in the second use
$(X-k-\sqrt{X^2-2k+k^2})/k=2(1-X)/(X-k+\sqrt{X^2-2k+k^2})$
and increase $k$ to $1-\sqrt{1-X^2}$, decreasing the denominator.
The resulting price is $(1+\sqrt{1-X^2})/X-1$, with the endpoint
$X=1$ handled directly. Flooring a radical and taking a ceiling
in the fee adds at most $.000723$ since $k\ge.001386$). The support products stay below $4(10^6)^3$,
all other live intermediate sums below $10^3(10^6)^2$. Weights
are below $1.5$, rounded potential increments at most $7\cdot10^9$
in magnitude, and there are at most 3440 steps. These bounds fit
signed 64-bit arithmetic and the sentinel is below all feasible
values. As in §1 the window enlargement is already included.

For $a\in[l,r]$ the bracket can increase over that bound by at most
$$
 \tfrac12\max\left\{\frac r{1-r}-\frac{a_0}{1-a_0},
                       \frac{1-l}l-\frac{1-a_0}{a_0}\right\}.
$$
Only one weight increases, each integral is at most $1/2$, and
the fill term is unchanged. With $Z_-,Z_+$ the two extrema of
$z$, use $D\le1-h_+/Z_-$ and $M\ge1-h_-/Z_+$.
The first term of (4) increases in $h\le z$ and $z$. Use
$h_+,Z_+$ and the nonnegative corrected bracket upper. The
[fractions and margins](four.log) include all outward errors.

Rows 1–3 contain the three [delayed examples with rectangle
size .23](../../e6-chain/README.md), in order. Use its $U,W$
as the exceptional sets. The six actual relative bounds are
$(R/b,.23/a,w/b,m/a,u/a,w/b)$ in its notation. The checker reruns
the canonical index calculation and rounds **each** cap up with
a further .0001 allowance. In particular $m$ is divided by the
row mass. The minimum margin against $B_-$ among the three boxes
exceeds $.0001644$. They still leave all three whole chart rows
open. Row 4 covers the binary example in [the cover audit](COVER.md).
