# An asymmetric bound on every labelled chronology

**Computer-assisted theorem.** Use total vertex mass one, unordered edge mass, and normalized designated-original lifetime $q$. In the finite convention count an original at its own insertion and until just before its first triangle, then divide by $n^4$. Suppose $h\in[.24007,.24013]$ is the original edge mass. For a bipartite prefix with sides $A,B$ of masses $a,b=1-a$, call the vertices of $A$ rows and those of $B$ columns. Measure each missing degree as a fraction of its **opposite** side. Assume every column misses at most $.04$. The following pairs of conditions imply $q<.04372<B_*$ in the limit for **all** completions.

| Row mass $a$ | Upper on each row's missing fraction |
|---|---:|
| $[.4541,.5459]$ | $.40$ |
| $[.465,.5459]$ | $.50$ |
| $[.5,.5459]$ | $.70$ |
| $[.5,.53]$ | $1$ (unrestricted) |

**With the focused lower moment $\sigma\ge.007576368$**, the unrestricted-row conclusion extends to $a\in[.4541,.4542]\cup[.5,.5459]$ for bipartite prefixes, still with column cap $.04$. This uses the variance argument in §2. In particular every focused bipartite prefix whose **smaller side** has this omission cap is covered. Indeed take that side as columns. Jensen on the two sides gives $h-\sigma\ge h^2/(ab)$, so $ab\ge .24007^2/(.24007-.007576368)>.4541\cdot .5459$ and $a\in[.5,.5459]$.

For a balanced cut the same conclusion holds for a triangle-free prefix with internal originals, no row cap, and original internal degree on $A$ at most $.04$ of $A$. In particular this internal cap follows for a maximum cut with the stated column bound. For every finite upper in this note add $h/(2n^2)\le 1/(8n^2)$, including the two-patch bound below. The four ranges in the table and the balanced extension do not use $\sigma$. [Benchmark](../../BIPARTITE_RESULTS.md)

The new ingredients relative to the [equal-cap estimates](../../e5-cap/CAP.md) are separate degree thresholds, a partition of the **same** current holes by the actual active labels, and a potential whose differences certify the score of **each individual insertion**. No chronology is generated in the verification. The moment window alone does not force the required cut.

## 1. Exact state and score

Keep the original graph $H$, the cut, and all vertex labels fixed. A state retains the actual inserted suffix pairs $I$, the full missing set, the two sets of internal pairs in $G=H\cup I$, and
$$
 A_+(I)=\{v\in A:\deg_{G[A]}v>0\},\qquad
 B_+(I)=\{v\in B:\deg_{G[B]}v>0\}.
$$
The live originals are precisely the $uv\in H$ with no common neighbor in $G$. A transition adds one previously absent pair. At a row insertion the new active set is the union of the old one and its two endpoints, and the entire opposite internal graph and its active labels stay fixed. Column insertions obey the reverse rule. Fills freeze **both** internal graphs. Thus over any interval there is inclusion on both sides and exact equality on every side with no internal insertion. If tracking activations due only to the suffix as well, their sets are the endpoints of $I$ on each side, with the same update rules. In §5 internal originals are already present at the initial state. We never move their time or reset the supports.

Write $z=ab$. Use side measures normalized separately to one. Let $1-d$ be the original cross fraction, $m$ the present missing cross fraction, and $\ell$ the live cross fraction, each measured in units $z$. Let $u=x^2/2,v=y^2/2$ be present internal pair masses in units $a^2,b^2$. In the bipartite case $h=z(1-d)$. Define the weighted suffix functional
$$
 W(w_A,w_B)=w_A\int\ell\,du+w_B\int\ell\,dv
               -\int (1-d-\ell)\,d(-m).                              \tag{1}
$$
For finite orders all integrals are sums at the **post-insertion** states. Adding the triangular prefix and charging every fill initially at $1-d$ in cross units gives
$$
 q=zh-h^2/2+z^2 W(a/b,b/a)+h/(2n^2).                                 \tag{2}
$$
Omit the last term in the limit. These formulas also give upper bounds if credit is conservatively shortened.

The same proof applies to atomless marked orders. Native internal graphs are the present pair kernels, and positive degrees define the active labels up to null sets. Increasing kernels with unchanged integral agree almost everywhere. All witness restrictions below follow by integrating the zero product of live probability on one pair and the two present probabilities at a possible witness. In particular, if the internal kernel is positive at a neighbor, the latter misses essentially all opposite live neighbors of this endpoint. All three clocks are absolutely continuous in global birth time. [Marked model](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)

## 2. Universal inequalities on the labelled state

Use caps $K$ on rows and $L=.04$ on columns. Suppose $D\le d\le M=.04$. At any state take arbitrary $X\le x$, $Y\le y$ nonnegative. All current-hole terms also hold with any upper on $m$. Strong rows have internal degree greater than $L$, and strong columns have internal degree greater than $K$. Write $\alpha,\beta$ for the actual active fractions and $s,t$ for the strong fractions. Strong vertices have no live cross. A weak row (active but not strong) has live degree at most $K$, using an internal neighbor's missing set. The weak-column bound is $L$. For $r\in\{\alpha,s\}, p\in\{\beta,t\}$ and $\theta=0,1/8,\ldots,1$,
$$
 \ell\le (1-r)(1-p)+K(r-s)+L(p-t)+\theta(Kr+Lp-D).                     \tag{3}
$$
Indeed remove the chosen active or strong labels on each side. At least $(D-Kr-Lp)_+$ original holes remain in their complementary rectangle. Any live pair outside touches a removed weak vertex.

For completeness, the finite list bounding (3) comes from
$$
 X\le\alpha\le1,\qquad X^2\le s^2+(\alpha-s)(L+\min(s,L)).
$$
Count the strong square, the weak degree sum and the weak-to-strong mass again. For fixed opposite data (3) is affine in $(\alpha,s)$. Include $(X,X),(1,1)$ for the upper line. If $X\le L$, include $(X,0),(1,0)$. Otherwise write $c=X^2-L^2$ and $r_0=L+c/(2L)$. Up to $\alpha=\min(1,r_0)$ the capacity forces $s\ge L+\sqrt{X^2-2L\alpha+L^2}$, so the endpoints of this concave lower curve suffice. Beyond $r_0$, for $s<L$ the inequality is $\alpha-L\ge c/(L+s)$. Tangents at $0,L$ give
$$
 s\ge\max\{0,L-(\alpha-L)L^2/c,3L-4(\alpha-L)L^2/c\},
$$
also true for $s\ge L$. Include the endpoints and the corners with $\alpha=L+2c/(3L),L+c/L$ within the interval. Apply the same argument on the other side with $Y,K$. Taking the largest affine value on these lists for each of the 36 inequalities and then the smallest upper is valid for **every** actual support. The list points carry no vertex identities and are never substituted into the chain.

**Two trims.** For a side with lower radius $X$ and opposite missing cap $k$, set $C_k(0)=0$ and
$$
 C_k(X)=
 \begin{cases}
 \max\{1/X,(1+\sqrt{1-X^2})/X-1\},&0<X^2\le2k-k^2,\\
 (X-k-\sqrt{X^2-2k+k^2})/k,&X^2>2k-k^2.
 \end{cases}
$$
Select the $1-X$ fraction of lowest internal degree, splitting ties fractionally. At an opposite vertex missing fraction $w\le k$, live mass outside the selection is at most $(X-q_0)_+$ where $q_0$ is the fraction of internal degree greater than $w$. As above,
$X^2\le q_0^2+(1-q_0)(w+\min(q_0,w))$.
For $w\le w_0=1-\sqrt{1-X^2}$ and $w<1$ this forces $q_0\ge w+\sqrt{X^2-2w+w^2}$. The function $X-w-\sqrt{X^2-2w+w^2}$ is convex on $[0,w_0]$, vanishes at zero, and its ratio to $w$ is bounded by the ratio at $\min(k,w_0)$. For $w_0\le w\le X^2$, $w<1$, use $q_0\ge(X^2-w)/(1-w)$. The ratio is then at most $(1-X)(X+w)/(w(1-w))$, with derivative of sign $w^2+2Xw-X$ for $X<1$. Its endpoint maximum is bounded by $C_k(X)$. For $w\ge X^2$ use $X/w\le1/X$, also covering $w=1$. Thus the outside mass is bounded by $C_k(X)w$ in all cases.

Write $A'=C_L(X), B'=C_K(Y), P=(1-X)(1-Y)$. The two trims together and either alone give
$$
 \ell\le\min\{P+(A'+B')m,\ 1-X+A'm,\ 1-Y+B'm\}.                      \tag{4}
$$
These selections bound a sum without changing the native sets.

**Disjoint allocation to actual active and inactive columns.** Put $J=B\setminus B_+(I)$ and write $m_0,m_1$ for current holes on $J$ and $B_+(I)$ respectively. In particular $m_0\le L(1-\beta)\le L(1-Y)$. The row trim gives live mass on $J$ at most $(1-X)(1-\beta)+A'm_0$.

On each row let $p,w$ count live and missing fractions on the active columns. Then $p+w\le\beta$. Each ordered pair of a live and a present active column in the row lacks an internal edge. Each such ordered pair has row weight at most $L$ by the live cap on its first endpoint. Hence $\int p(\beta-w)\le L(\beta^2-Y^2)$. For $0<C\le1$,
$$
 p-Cw\le\frac{(1+C)^2}{4C}\,\frac{p(\beta-w)}{\beta}
$$
when $\beta>0$, by affinity in $p$ and completing a square at $p=\beta-w$. It follows, also for $\beta=0$, that the live mass on the active columns is at most $L(1+C)^2(\beta-Y)/(2C)+Cm_1$. This is the [active-column count](../../e5-profile/README.md#2-active-columns).

Whenever $L(1+C)^2\le 2C(1-X)$, addition gives
$$
 \ell\le P+A'm_0+Cm_1\le P+\min\big\{\max(A',C)m,\ Cm+(A'-C)_+L(1-Y)\big\}.   \tag{5}
$$
The verifier uses the last admissible $C=1/q$ from the fixed increasing list of denominators in the source. It also applies the exchanged inequality. Crucially this uses a partition of the same currently missing labels. At an intervening fill the missing pair is removed from precisely its own class. At an internal activation the affected columns and their remaining holes move together. No new missing area is made available.

**Additional row variance bound.** Here the prefix is bipartite. Let $w$ be the original row omission fraction. The variance within each side is nonnegative, so in the normalized row measure
$$
 \int (w-d)^2\le \frac{h-\sigma-h^2/z}{ab^2}\le V.
$$
Indeed the degree second moment is $h-\sigma$ and the squared block means contribute $h^2/a+h^2/b$. The rational driver checks the last inequality on each aspect subinterval where this estimate is used. It bounds the numerator from above with $h=.24007$, $\sigma=.007576368$ and the larger endpoint $z$, and the denominator from below with the smaller $a$ and smaller $b$. A zero in the variance column of the replay means this extra bound is omitted.

Keep $J$ the **actual** inactive columns. Let $P$ be any upper bound on $1-\beta$, let $p_i$ be the live fraction in $J$ of row $i$, and put $\Delta=P-\int p_i$. Strong rows have $p_i=0$, so $sP\le\Delta$. Every current internal row neighbor of $i$ originally omitted at least the fraction $p_i$ of the columns. Thus for $p_i>M$ the internal degree of $i$ is at most $V/(p_i-M)^2$. In particular choose
$$
 k_0\ge M+\sqrt{V/L},\qquad P>k_0,\qquad
 V/(P-M)^2\le k<L .
$$
On nonstrong rows use the cap $L$ up to $k_0$ and the chord of the convex reciprocal square above it. This bounds internal degree by $k+(L-k)(P-p_i)/(P-k_0)$. Counting the strong square plus twice the remaining row degree sum yields
$$
 X^2\le s^2+2k(1-s)+2\frac{L-k}{P-k_0}(\Delta-sP).
$$
Since the right side is convex in $s$, it is at most its larger endpoint value at $0$ or $\Delta/P$. Solving the two endpoint inequalities gives, for $X^2>2k$,
$$
 \Delta\ge e=\min\left\{P\left(k+\sqrt{X^2-2k+k^2}\right),
                 \frac{(X^2-2k)(P-k_0)}{2(L-k)}\right\}.
$$
Take $e=0$ when the stated conditions fail. For each successive positive $P=1-Y,1-Y-.01,\ldots$ this gives the following conditional bound when $P-.01\le 1-\beta\le P$,
$$
 \ell\le P-e+.144\min\{1-Y,1-Y-P+.01\}+m/5.
$$
The last two terms are the earlier active-column estimate at $C=1/5$, using $m_1\le m$. Take the largest upper over these intervals to cover the actual $\beta$, with $m/5$ alone sufficient if $Y=1$. This estimation does not select a new active set. The integer verifier rounds $k_0,k$ up and each displayed lower bound for $e$ down.

## 3. A potential on the full labelled state space

Use $U$ for the minimum of one and the numerical uppers (3)–(5), including the additional variance upper where specified. We verify a potential by directed differences. This avoids any need to assert that a sequence of optimizing supports or envelopes can occur.

For the state $(H,I)$ with its exact labels, evaluate a trilinear function $\Phi$ at
$$
 (u,v,M-m)\in[0,1/2]^2\times[0,M].
$$
The mesh is $1/(2T),1/(2T),1/H_0$ with $H_0=25F$. At index $(i,j,f)$ use the bounds
$$
 X=\sqrt{(i-1)_+/T},\quad Y=\sqrt{(j-1)_+/T},\quad
 m\le M-(f-1)_+/H_0 .
$$
In the bipartite runs $E=0$. Section 5 uses $E=.04$ times this upper on $m$. Set $R=U+E$ and $B=(1-M-U)_+-E$. Starting with value zero at the grid origin, the directed differences to each node from its existing predecessors must be at least
$$
 w_A R/(2T),\qquad w_B R/(2T),\qquad -B/H_0                         \tag{6}
$$
in the respective directions. The fixed recurrence sets each grid value to the largest predecessor requirement with upward rounding. This determines a single rational potential. The checker verifies each difference and the nonnegative values on the initial fill axis.

Here is the verification for **each exact labelled transition**. Take the actual post-insertion graph. Along the scalar segment from the preceding to the new coordinates only the insertion's own coordinate changes. In each cell crossed the directional slope is a convex combination of the corresponding parallel edge slopes of that cell, including the one-sided interpretation on faces. For each such edge its upper endpoint indices give lower bounds on the actual post-event radii and an upper on its remaining missing area, by the one mesh step allowed above. Hence every $U$ used in that slope bounds the live fraction of this **same** post-event graph. The slope therefore covers the weighted post-event reward per unit progress, including the signed debit on a fill. Integrating on just this segment proves the required inequality for the individual insertion. The segment is an evaluation of the potential, with no intermediate graphs. In particular no graph or support is fitted to any scalar edge in (6).

Sum on the given labelled chain, so the terminal state of one transition is literally the initial state of the next. The potential telescopes. Its starting value is nonnegative, and its final value is bounded by the last grid corner since both internal directions are nondecreasing. For finite graphs the internal clocks may stop short of $1/2$. No extra insertions are needed. For marked limits the same slope bounds hold at almost every time and are integrated against all three clock derivatives. Thus the final corner bounds (1), with the extra terms of §5 when used. No endpoints of different labelled histories can be spliced by this proof. Labelled states sharing a potential value need not admit each other's transitions.

## 4. Aspect intervals and the two patches

For any fixed order $W(R,1/R)$ is convex in $R>0$ by (1). At each tabulated endpoint $a_0$, set $R=a_0/(1-a_0)$. The bounds at both endpoints of an interval apply to that **same order** in its normalized coordinates whenever its row cap is at most both listed caps and $d$ is in both ranges. This requires no change of side masses in the original graph. Interpolate the bounds by a chord in $R$ and use (2). The [rational verifier](verify.py) subdivides $a$ into closed intervals of length $.00001$. It uses the smaller endpoint value of $z=a(1-a)$ to check $d\ge D$, and the larger for $zH-H^2/2+z^2 W$ with $H=.24013$. It takes the larger chord value at the endpoints. Each interval lies on one side of $1/2$ and $zh-h^2/2$ increases in $h\le z$. All fourteen interval checks pass $.04372$.

For the [two disjoint patches](../../e5-profile/README.md#6-a-remaining-example-at-the-same-moments), column deficits are $.02,.0196$ in whole units and the largest row deficit is $.25$. Thus $K=.50$, $L=.04$ and $a=.5$. In particular the node with $K=.55$ applies. Using $h=.2401$ gives
$$
 q\le\frac{30358864573}{704000000000}<.043124
$$
in the limit. This covers every allowed biregular second mask, including the [realizable E6 residual](../../e6-joint/README.md#5-ledger-and-replay). It does not depend on the suffix being a block order.

**Additional consequence at global attainment.** For $K=.55$, $L=.04$, $.0313\le d\le.04$ the unit-weight node gives $W(1,1)\le8393364093/44000000000<.19148$. Thus this entire class is excluded from global attainment on the focused aspect window $[.4541,.5459]$ by the [stationarity identity and tilt](../../e5-cap/CAP.md#4-applying-the-bound-at-a-global-maximizer). The unit weight is symmetric under exchanging the two sides. The preceding arbitrary-order bounds do not use stationarity.

## 5. A balanced nonbipartite extension

With $a=b=1/2$ and $L=.04$, columns have common original row neighbors, so internal originals occur only on $A$. Assume their degrees in $A$ units are at most $.04$. A row with any original column neighbor satisfies this automatically by triangle-freeness. A zero-cross row on a maximum cut has no original neighbors by the singleton flip test.

Write $i$ for internal original mass in whole units, $c=h-i=z(1-d)$. We have $.03948\le d\le.04$ by $c\le h$ and the column cap. For a surviving internal original the current missing fractions of its two endpoints sum to at least one. Summing and using the internal degree bound gives surviving internal mass divided by $z$ at most $.04m$. Thus the total live mass in cross units is bounded by $U+E$ and the fill debit relative to $1-d$ is at least $B$ in §3.

At the actual prefix the internal coordinate is already $u=i/z$, the other one is zero, and $m=d$. The initial potential is at least $(i/z)(1-d+i/z)$. Indeed evaluate the first-coordinate segment up to this point using the actual prefix as the upper witness for all bounds in §3. Every cross and every internal original is live there. The initial fill axis has nonnegative potential. This accounts for the extra triangular prefix term $ci+i^2/2$ after multiplying by $z^2$, without moving any internal originals. Hence the upper is $zc-c^2/2+z^2\Phi_{TTF}$ plus the finite correction $h/(2n^2)$. Use $c\le .24013$. The final node gives limiting upper $3715963493/85000000000<.04372$.

## 6. Real families in the three canonical focused cells

This subsection uses the chart of the E6 last-two-items packet. For identification only, take a maximum-degree vertex of degree $p$ and measure the internal edge mass $i$ in the complement of its neighborhood. The chart has $x=\min(p,1-p), y=1-x$, canonical missing mass $D_{\rm can}=p(1-p)-h+i$ and no exceptional set. Its focused indices are the bins of $32x,32y$, two zero indices for the fixed moment box, the bin of $64D_{\rm can}$, and two zero indices. These chart variables are independent of the radii and lower bound $D$ in §2. The score uses **one fixed bipartition throughout**. Looking up its original graph in the chart never changes this bipartition or the active labels.

Fix $h=.2401,\sigma=.007606368$. At each row mass $a$ below put $b=1-a$ and define
$$
 \delta=ab-h,\quad C=\delta/b,\quad R=1-\sigma/\delta-C,\quad s=\delta/R.
$$
Start with the complete bipartite graph. Delete holes between a subset of rows of mass $s$ and all columns, biregular there, with missing mass $R$ at each such row and $C$ at each column. These are whole-space units. Indeed $0<s<a$ and $0<R/b=C/s<1$. For a finite realization write this common fraction as $k/t$. Split the subset and the columns each into $t$ equal parts. In row part $j$, omit column parts $j,\ldots,j+k-1$ modulo $t$. All masses are rational, so taking a common multiple of their denominators and successive blowups realizes these examples on arbitrarily many labelled vertices. The proof works for every such biregular mask. The original moments are
$$
 ab-sR=h,\qquad h-(a-s)b^2-s(b-R)^2-b(a-C)^2=\delta(1-R-C)=\sigma.
$$

The maximum degree is $p=\max(b,a-C)$, attained on a full row or a column, respectively. In the first case $i=0$. In the second, the column misses precisely mass $C$ of rows of degree $b-R$, giving $i=C(b-R)$. The two cases are strict in the table. Every row has missing fraction below $.5$ and every column below $.04$. The first example even has row cap $.4$. The exact score bounds are from §4 and are rounded upward here.

| Cell | Orientation | $a$ | $p$ | $D_{\rm can}$ | Limiting $q$ at most |
|---|---|---:|---:|---:|---:|
| $(14,17,0,0,0,0,0)$ | $p=y$ | $.46$ | $.54$ | $.0083$ | $.0436822682$ |
| $(15,16,0,0,0,0,0)$ | $p=y$ | $.49$ | $.51$ | $.0098$ | $.0433276632$ |
| $(15,16,0,0,0,0,0)$ | $p=x$ | $.512$ | $2401/4880$ | $237699/15250000$ | $.0433695104$ |
| $(15,16,0,0,1,0,0)$ | $p=x$ | $.518$ | $2401/4820$ | $237699/15062500$ | $.0432976335$ |
| $(15,16,0,0,1,0,0)$ | $p=y$ | $.52$ | $2401/4800$ | $79233/5000000$ | $.0432682219$ |

In the first cell $p=x$ is impossible since $p\ge2h>15/32$. Each other orientation therefore contains actual examples with a strictly certified upper for every suffix. The bin, aspect eligibility and cap conditions have slack in each example, so nearby parameters also give families below $.04372$. The examples do not settle the unrestricted cells.

## Replay and scope

With Python 3.10 or newer, assertions enabled, and a C++17 compiler, run the following in this directory.

~~~sh
python3 -BS verify.py | diff - replay.log
~~~

The [standalone directed verifier](verify.cpp) uses fixed nodes, no search input, integer square roots by bisection, and scale $S=10^6$. All radius lower bounds round down. Each support endpoint is enclosed by integers with the rectangle, weak masses and positive hole corrections rounded outward. The fee $C_k$ uses the upper square root in a positive term and the lower one under subtraction. In (5) the fee and $C$ can both be increased because the underlying form $A'm_0+Cm_1$ is monotone, or directly because $L(1-Y)$ may be replaced there by its minimum with $m$. The code takes the minimum with the first alternative. Entries use units $1/(2TH_0 S)$ and upward rounding in (6). Products in the support calculation are below $6\cdot10^{17}$, the new variance products are at most $10^{18}$, and grid entries have magnitude below $10^{14}$ in these units. The Python driver checks the continuous aspect ranges, examples and their chart coordinates by rational arithmetic. [Replay](replay.log)

This is a restricted mathematical and computer-assisted certificate. No claim of universal macroscopic separation or Lean verification is made.
