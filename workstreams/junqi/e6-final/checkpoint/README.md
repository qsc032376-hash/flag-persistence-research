# A necessary delay of fills, uniform in all three focused rows

Fix any maximum cut of the **original** graph for the entire history.
Let $w$ count suffix edges internal to that cut, in whole-graph units,
and $M$ count still missing crosses. All contacts, including exceptional
internal originals, are allowed. If **any actual state** in the following
table occurs, the limiting designated score is below $B_*-.000003$.
The same conclusion holds for limits of matching finite checkpoints.

| $w$ | $M$ at most |
|---:|---:|
| 0 | .000010 |
| .001 | .000005 |
| .0015 | .000002 |
| .0019 | 0 |

In particular filling all crosses before $.0019$ internal suffix time
is excluded. The table uses the full focused moment range, without
a bipartiteness, row-cap, or column-cap hypothesis. A surviving order
has to violate every applicable upper on $M$ for **each** maximum cut.
These tests leave delayed or interleaved fills open.

## A general checkpoint bound

On any fixed positive cut of masses $a\le b$ put $z=ab$, $S=a^2+b^2$,
$I$ for original internal mass, $D=z+I-h$, $K=I+w$. Then
$$
\begin{split}
 q\le F(a)-D^2/2 + I^2/2-(D-I)w
 +\frac{2\sqrt{2S}}3 K^{3/2}
 +M S\left(\frac{79}6+\frac12\left[\frac ab+\frac ba\right]\right).
\end{split}                                                        \tag{1}
$$

Credit the prefix and every cross fill by at most $h^2/2+hD$ together.
Credit the first $w$ internal suffix events by $hw$. Now use the actual
two internal clocks **including** the internal originals at the start,
as radii $x,y$ with counts $x^2/2,y^2/2$. On these clocks assign a
fictitious constant $z$ to the first $K$ events, retaining the separate
$hw$ allowance and subtracting $zK$ at the end. At later internal events, live
internal originals in the first side have mass at most $aM/b$. For
each such edge its endpoints' missing cross degrees sum to at least $b$.
Sum over these edges and bound the multiplicity at a vertex by $a$.
The second side gives $bM/a$. Their combined contribution is at most
$MS(a/b+b/a)/2$ because the total internal time is $S/2$.

Here is the shortened-clock estimate for the remaining terms, including
why it applies in the presence of an early arbitrary history. Use the
[linear comparison](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/e6-joint/LINEAR.md).
At a post-checkpoint first-side event, live cross originals have mass
at most
$$
 (a-x)(b-y)+2aM/x+\min\{(a-x)y,2bM/y\}.                          \tag{2}
$$
Use zero in the minimum when $y=0$. Indeed the endpoint weight
$\min(1,2g/x)$ at internal degree $g$ has total mass at least $x$.
If the weight-one mass is $k$ and total weight is $l$, counting
internal pairs gives $x^2\le k^2+(l-k)x\le\max(l^2,lx)$.
Sum weights against live pairs by counting each forced missing pair
with multiplicity at most $a$. Applying the other weight too, or only
the first, gives (2). Use the transposed inequality on the other clock.
For the fictitious early reward the same inequalities hold upon adding
$b x+a y\le\sqrt{2S u}$ at cumulative internal time $u$. Its integral
to $K$ is the power term in (1).

For precision, skip the first $\kappa_A=32bM/(3a)$ and
$\kappa_B=32aM/(3b)$ internal time on the two sides (truncate if
necessary), at cost at most $z(\kappa_A+\kappa_B)=32SM/3$.
Use $X=\sqrt{(x^2-2\kappa_A)_+}$ and $Y=\sqrt{(y^2-2\kappa_B)_+}$
on the retained path and append increasing moves to $(a,b)$.
In the first-side integral the own term $2aM/x$ costs at most $2a^2M$.
Put $u=a-X$, $u_0=3b^2/(16a)$. The opposite excess above
$(a-X)(b-Y)$ is at most
$\min\{uY,2bM/y-u(y-Y)\}$ when $Y>0$, and at most zero otherwise.
As $y-Y\ge\kappa_B/y$ for $Y>0$, it suffices to treat $u<u_0$.
If $Y\ge 3b(1-u/u_0)/4$ the second term is at most $8M/3$,
costing at most $b^2M/2$.

In the remaining case use the unused ordering allowance of the
complete-biclique profile. For a rank pair $(X,Y')$ the reference
earns $X(a-X)$ if $X$ precedes $Y'$, otherwise $Y'(b-Y')$,
by Fubini. Pool each rank function on its first three quarters at
$3a^2/16$ or $3b^2/16$. This only increases integrals over initial
segments, by the primitive $X(3a/4-X)_+^2/3$ on side A. Integrating
the larger pooled value over pairs gives $F(a)-z^2/2$, by the
[pooled identity](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/second-order-rigidity/CORE_ORDER_STABILITY.md).
The first-side pooled value is at most $au$. For each $dX$ all
$Y'$ from $Y$ to $3b/4$ are later. Their allowance is at least
$(3b/4-Y)(3b^2/16-au)\ge auY\ge XuY$ per $dX$, paying the first
term in the retained clock $X\,dX$. The other side charges only pairs
in the opposite order. The same accounting holds if an initial clock
is exhausted, with the appended ranks still available.

Thus the sum on internal slots including fictitious early rewards is
bounded by $F(a)-z^2/2$, the power term and $(32/3+2+1/2)SM$,
plus the internal-original tail allowance. Using
$h^2/2+hD+hw-zK-z^2/2=I^2/2-D^2/2-(D-I)w$ proves (1).
Nothing changes the labels, activation sets or insertion order. The
shortened radii are only functions used in the comparison integral.

## Numerical specialization

The [maximum-cut certificate](../repair/README.md) gives $I\le .001016$.
Block means of the original degrees give
$h(1-2a)\le I+\sqrt{ab(h-\sigma-4h^2)}$ by Cauchy–Schwarz.
Thus $a>.45179$, $D>.007545$. Use
$F(a)\le B_*-(a-.433)^2/5$ by the
[global split bound](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/effective-local-radius/SPLIT_CURVATURE.md).
The coefficients on $K^{3/2},M$ in (1) are below $.671,7.2$.
The [replay](replay.log) checks the four rational upper roots for
$K$ and resulting losses. Run **python3 -BS verify.py** here. The
upper uses the actual checkpoint, with no interpolated window correction.

## Concrete delayed-fill states left by these tests

The [three constructions](states.py) give one state in each focused
row, in chart order, at $h=.2401$, $\sigma=.007606368$. They show that
the cap and checkpoint hypotheses need a further argument.
Take a bipartite graph of row mass $a$, column mass $b=1-a$.
Every column misses mass $m$ except a set of mass $w$ which misses
$M_1$. Use the following inputs $(a,m,M_1)$ in order.

* $(.468,.015,.060)$
* $(.490,.017,.045)$
* $(.520,.0195,.050)$

Write $D=ab-h$, $w=(D-bm)/(M_1-m)$,
$R=1-(\sigma+wM_1^2+(b-w)m^2)/D$ and $u=D/R$.
Place all omissions on the same rows of mass $u$, with constant
omission degree on each side of each of the two subrectangles.
For example take a cyclic interval of relative width $m/u$ or $M_1/u$
in the difference of the two normalized coordinates. All parameters
are rational so a common cyclic subdivision realizes both on finite
blow-ups. Each affected row then misses exactly $R$.
The [rational output](states.log) checks the moments and chart.
In fact $p=\max(b,a-m)$. If a column gives the maximum then its
nonneighbors among the rows have total degree $m(b-R)$, the
internal mass of the canonical complement. If a full row gives the
maximum this internal mass is zero.

The bipartition is unique up to reflection since full rows connect
all columns and each row has neighbors. It is therefore also the only
maximum cut. Both relative missing caps exceed $.04$ and one exceeds
$.20$. Begin the suffix by growing a clique on a fixed mass $.07$
of full rows, leaving all missing crosses untouched. Its duration
exceeds $.0019$ and every checkpoint retains $D>.00001$.
This is a real prefix of a history. It can be completed by inserting
the rest in any order. Its role is to witness that the listed
sufficient conditions need not occur. No claim of a large score for
this particular beginning is made.
