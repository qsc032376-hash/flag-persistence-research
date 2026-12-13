# Maximum-cut repair using the edge count alone

**Theorem.** Let $H$ be any triangle-free graph with $n$ vertices and $h=|E(H)|/n^2\ge1/4-\delta$. In **every maximum cut**, let $I$ be the total number of internal originals divided by $n^2$. Then $I<J$ for each row below. Every $J$ is the smallest valid upper on the grid of millionths. No degree variance, triple statistic or chronology is required.

| $\delta$ | $J$ | Auxiliary cap $E_0$ | Witness $d$ |
|---:|---:|---:|---:|
| .005 | .000329 | .0268 | .04337 |
| .006 | .000442 | .0327 | .04783 |
| .0065 | .000504 | .0357 | .04994 |
| .00675 | .000536 | .0373 | .05097 |
| .007 | .000569 | .0388 | .05198 |
| .00715 | .000589 | .0397 | .05258 |
| .0073 | .000609 | .0407 | .05318 |
| .0075 | .000637 | .0419 | .05397 |
| .008 | .000708 | .0451 | .05590 |
| .00993 | .001016 | .0581 | .06297 |

At a maximum cut of masses $a,b$ the original cross omissions have mass $D_0=ab-h+I$. In particular every suffix on that cut has current cross omissions at most $\delta+J-(a-1/2)^2$. This input can be used in a chronological comparison without changing cuts between events.

## 1. Removing vertices with low cross degree

Use whole-graph units for vertex masses, degrees, edge counts and integrals. Let $a\le b=1-a$. The neighborhood cut of a maximum-degree vertex of degree $p$ in these units has internal mass at most $p(1-p)-h$. Indeed that neighborhood is independent, and the degree sum on its complement is at most $p(1-p)$. Thus $I\le\delta$ and $D_0\le 2\delta$.

For each vertex write $j,c$ for its internal and crossing original degrees. Then $j\le c$ by a single flip. Moreover $ab\ge h$ by the [local stability bound](../../../../lean/FlagPersistenceLean-XXXIII/README-XXXIII.md). To see this, on a side $Z$ opposite a part of mass $w$, an internal edge $uv$ has $c_u,c_v>0$ and $c_u+c_v\le w$ by triangle-freeness. Thus $(w-c_u)/c_u+(w-c_v)/c_v\ge2$. Summing gives $2I_Z\le\int_{Z\cap\{c>0\}}j(w-c)/c\le D_0$. Adding the two sides gives $I\le D_0$. In particular $a>.4$ and $b/2\le M=.30$.

Let $E$ be the vertices with cross degree at most half the opposite mass. Its complement consists of two independent sets $X,Y$, since retained vertices on the same side share an opposite neighbor. Denote their masses by $x,y$, set $e=1-x-y$ and let $r$ count the internal edges of $H[E]$. We have $e\le2D_0/(ab)<1/2$ by missing incidences. Also $e(1-e)\le4(\delta+I)$ by the [two-sided repair calculation](../../e5-cut/README.md#1-choosing-the-cut-and-finding-a-bipartite-core). Indeed if $a=1/2-s$ and the exceptional masses are $e/2+z,e/2-z$, their missing incidences count at least $e/4+sz$ before subtracting at most $e^2/4-z^2$ double counts. Use $D_0\le\delta+I-s^2$ and $s^2+sz+z^2\ge0$. Consequently $e<.09$.

Write $d^2$ for the missing area in $X\times Y$. For $v\in E$ sort its retained degrees as $p_v\le q_v$ and put $U=\int_E p_v$, $G=\int_E(p_v+q_v)$. Both degrees are at most $M$, by $j\le c$. The rectangle of neighbors across $X,Y$ is missing, so $p_v^2\le p_v q_v\le d^2$. Assigning every exception to the less connected side gives
$$
 I\le U+r,\qquad h=xy-d^2+G+r.                                     \tag{1}
$$
Now $G\le e(M+d^2/M)$ from $(M-p_v)(M-q_v)\ge0$ and $r\le e^2/4$ by Mantel. Using $xy\le(1-e)^2/4$ gives
$$
 \delta\ge d^2(1-e/M)+e(.2-e/2).                                  \tag{2}
$$
As $d^2\le D_0\le2\delta$, we have $.2-e/2-d^2/M>0$. Thus $d\le\sqrt\delta<.10$. Also $e\le E_0$ since $E_0(.2-E_0/2)\ge\delta$ and this quadratic increases up to $.09$.

## 2. A common fractional vertex cover

We use a number $c_*$ in $[0,e/2]$ for which, with $k=.585$,
$$
   r\le c_*(e-c_*),\qquad U\le d(e-kc_*),\qquad
                     \int_E p_vq_v\le d^2(e-c_*).                \tag{3}
$$
Take $c_*$ to be the minimum mass of a fractional vertex cover of $H[E]$. This means weights in $[0,1]$ summing to at least one on each edge, integrated in whole-graph units. Constant weights $1/2$ suffice. On an edge $vv'$ of $H[E]$ the two neighbor rectangles have disjoint projections on each side, whence
$$
 p_vq_v+p_{v'}q_{v'}\le d^2,\qquad p_v+p_{v'}\le\sqrt2\,d.
$$
For $d>0$ both $1-p_vq_v/d^2$ and $\min(1,(d-p_v)/(kd))$ are covers since $k<2-\sqrt2$. This proves the last two bounds in (3), also immediate for $d=0$.

For the first bound take a minimum cover and a uniform threshold $t\in(0,1/2)$. Round weights below $t$ to zero, those above $1-t$ to one, and all others to $1/2$. This preserves coverage and the expected weight at each vertex. Some such rounding has mass $c_*$. Let $u,v$ be the masses assigned weights one and half, respectively. Then $u+v/2=c_*\le e/2$. Outside the weight-one set only edges among the half vertices can occur, of mass at most $v^2/4$. Each edge in the weight-one set forces at least $e-u$ missing incidences to its complement within $E$. Each missing cross pair can be charged at most $u$ times in vertex units. As $u\le e-u$, there are at least as many missing cross pairs as edges internal to the weight-one set. It follows that
$$
 r\le u(e-u)+v^2/4\le c_*(e-c_*),
$$
where the second difference is $v(e-2u-v)/2$. This proves (3), including the empty exceptional set.

## 3. Reduction to five quartics

Suppose $I\ge J$. Integrating $(M-q_v)(d-p_v)\ge0$ gives $(M-d)U\le eMd-dG+\int_Ep_vq_v$. Use $G\ge d^2+e/2-e^2/4-\delta-r$ from (1) and use (3). Together with $J\le U+r$ this gives
$$
\begin{aligned}
 J &\le ed+c_*(e-kd)-c_*^2,\\
 (M-d)J&\le d[\delta-d^2+e(-.2+d+e/4)]+c_*(Me-d^2)-Mc_*^2 .
\end{aligned}                                                       \tag{4}
$$
Adding $\lambda\ge0$ times the first line to the second, the right side becomes
$$
 d[\delta-d^2+e(\lambda-.2+d+e/4)]
 +c_*[(M+\lambda)e-d^2-k\lambda d]-(M+\lambda)c_*^2 .             \tag{5}
$$

**For $e\le .275d$**, (4) forces $J\le ed$ and hence $d>.034$. Choose
$$
 \lambda=.2-d-(e+J/d)/4\ge .2-(1+.275/2)d>0.
$$
The coefficient of $c_*$ in (5) is at most $d[.275M-d-(k-.275)\lambda]<0$ by substitution of this lower bound. Drop both terms involving $c_*$. Cancellation of $eJ/4$ and multiplication by $d$ then give
$$
            d^4-(\delta+2J)d^2+Jd/2-J^2/4\le0.                    \tag{6}
$$
The first certificate shows the left side is strictly positive on $[.034,.10]$.

**For larger $e$**, maximize the quadratic in (5) over all real $c_*$. This requires
$$
 0\ge (M+\lambda-d)J-d[\delta-d^2+e(\lambda-.2+d+e/4)]
        -\frac{[(M+\lambda)e-d^2-k\lambda d]^2}{4(M+\lambda)}.   \tag{7}
$$
The right side is concave in $e$, so it suffices to verify strict positivity at the two endpoints of each of the following intervals.

| Range of $e$ | $\lambda$ | Endpoint substitutions |
|---|---:|---|
| $[.275d,.35d]$ | $.10$ | $.275d,.35d$ |
| $[.35d,E_0]$ | $0$ | $.35d,E_0$ |

Each substitution gives a polynomial in $d$ of degree at most four. The four certificates test all of $[0,.10]$, including cases where an interval is empty. This contradicts (7), completing the upper bound.

## 4. Lower witnesses and exact replay

In each row take $d$ from the last column and set $e=(J-.00000099)/d$, $v=(1-e)/2-d$. Blow up the five-cycle with cyclic masses $(e,d,v,v,d)$. The total edge mass is at least $1/4-\delta$. Some maximum cut assigns every class whole, by separate affinity of the crossing count in each class split. Its internal mass equals the cheapest neighboring class product, as a two-coloring must miss at least one adjacency and can miss just that one. Here the minimum is $ed=J-.00000099>J-.000001$. These examples are rational and yield finite graphs by clearing denominators. Thus the upper rounded to millionths cannot be lowered.

Run `python3 -BS verify.py` here and compare [replay.log](replay.log). The [standalone verifier](verify.py) checks the scalar endpoint tests, witnesses, and the five polynomials per row. On each of 128 fixed closed subintervals it recovers the degree-four Bernstein coefficients from the values at relative coordinates $0,1/4,1/2,3/4,1$. It checks this conversion once on the five coordinate vectors. All coefficients are strictly positive, so the polynomial is positive by the nonnegative Bernstein basis and its partition of unity. The checks use exact rationals without a search or numerical solver.

All graph estimates apply in the limit. In particular the parameters in (2)–(4) have compact ranges, so a sequence approaching $J$ would give a limiting tuple satisfying the same closed inequalities and contradict the polynomial tests. No Lean verification is claimed.
