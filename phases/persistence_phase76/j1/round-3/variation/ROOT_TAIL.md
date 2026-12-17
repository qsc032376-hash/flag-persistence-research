# J1 · A rooted star test and a necessary tail of large omissions

Work in limiting designated-original lifetime units: edges have unordered mass, the original prefix is triangle-free, its mass is $h$, the order has score $q$, and $C_*$ denotes the supremum over all such prefixes and suffixes. The bounds below concern **near-global maximizers**, not arbitrary orders merely reaching $B_*$. We use the certified lower $B=.0437272942214410<B_*\le C_*$ and the balanced core chronological bound in Junqi PR9, commit 7c808e7, workstreams/junqi/e5-cap/CAP.md, joint table after (1), rounded up to $U=.185557$.

## Theorem

Suppose $C_*-q\le 1.8\cdot 10^{-9}$. Take **any** two disjoint independent parts $X,Y$ of masses $0<x\le y$, with residual $E$ of mass $e=1-x-y$. Assume each core vertex misses at most .16 of its opposite core side, and the missing area $D$ satisfies $D/(xy)\le.065$. Then $s=y-x$ satisfies
$$
 s+\tfrac32 e+c e^2>.1155,\qquad
 c=\begin{cases}40/3 &\text{without any condition on }h,\\
 7125/841& \text{if } h\ge .24.
 \end{cases}                                                    \tag{1}
$$
There is no bound on the exceptional degrees, orientations, multiplicities or internal graph beyond triangle-freeness. This strictly extends both earlier linear regions $2e+s\le .105$ and $2e+s\le .11$ respectively, as seen by checking the endpoints in $e$ of each line and using convexity.

**Original-cut consequence.** For any cut of smaller mass $.4541\le a\le.5$ and cross deficit at most $.0109$, if $h\ge .24$ and the same near-optimality holds, let $t=t(a)>0$ solve
$$
 \tfrac52 t+(7125/841)t^2=2a-.8845.
$$
More than $t$ mass of vertices must each miss **more than $.071$ whole units** of their opposite side. For $a\ge .4541,.46,.47,.48,.49,.5$, respectively, the strict lower bounds on that mass are
$$
 .00919,\quad .01357,\quad .02074,\quad .02761,\quad .03422,\quad .04061 .
$$
This applies to **every** maximum cut in the focused box of PR9 E5_E6.md, using its split and deficit bounds. It requires no peeling order. Indeed $t'(a)<.8$, and $t(.4541)<.0092$, so $a-t>.4449$. If deleting all these vertices cost $e\le t$, both remaining sides would have mass $>.4449$, giving relative omissions at most $.071/.4449<.16$. Two remaining vertices on the same side therefore have a common original neighbor, proving independence. Also $D/(xy)\le.0109/.4449^2<.065$ and $s\le1-2a+e$. This contradicts (1). Thresholds here may be applied in finite approximants before passage to limits; on a limiting degree law one may first use the slightly higher threshold $.0711$ since $.0711/.4449<.16$.

## A single-root bound

In finite orders count only credits on four distinct vertices, losing $O(n^3)$ counts before normalization by $n^4$. Each matching of the four vertices supplies at most one credit. If all three matchings contain originals, choose one original from each. The three chosen edges intersect pairwise and cannot form a triangle. Hence they form a star, and no other original is possible. Only the earliest edge joining two leaves can earn a credit: it kills the original spokes ending at both leaves, and the opposite original of either later leaf edge is among those killed. Thus **at most two** matchings earn credits on any four labels; on a full star, at most one.

Fix a root in $E$ of $X$-degree $p$. On triples from $X$ the number of credits is at most the number of original spokes, minus two whenever all three are present. Its integrated upper per unit root mass is therefore
$$
 p x^2/2-p^3/3 \le (\sqrt2/6)x^3.
$$
On two labels of $X$ and one of $Y$ the upper is $x^2y$ by the two-credit bound. In the direction weighting $X\cup E$ these two contributions have coefficients two and one, respectively. Thus the total positive charge on all tuples with just one exceptional label is at most
$$
 W=e(x^2y+.47141 x^3).
$$
One can subtract from $W$ the nonnegative expression
$$
 \tfrac23\int_E(p-x/\sqrt2)^2(p+\sqrt2 x)+\tfrac12\int_Y d_E(v)d_X(v)^2.
$$
The first term is the exact cubic slack before rounding. The second counts full stars centered in $Y$, with one exceptional leaf and two $X$ leaves. Neither refinement is needed below.

## Score variation and proof

Take full prefix credits (shortened credits can be extended), put $z=xy$, $w=x^2+y^2$, $\gamma=(y^2-x^2)/w$, $A=X\cup E$, and
$$
 g=1_E-\gamma 1_A-[e-\gamma(1-y)],\qquad \lambda=1-4e+\gamma(2-4y).
$$
Let $j$ count exceptional labels and $S$ count labels in $A$ minus two. Write $\sum$ for integration against credit mass. Reweight the vertices by $1+\tau g$. The first variation of lifted credits is
$$
 V=\lambda q-\sum(1-j+\gamma S).
$$
To contradict the reverse of (1) it suffices to treat $e\le .058,s\le .1155$, so $0\le\gamma\le2s/(1-e)<.246$, $0<\lambda<2$. For $j=0$, delete $E$ and project the schedule, preserving or increasing all remaining credits. The weights $1+\gamma S$ on cross and two internal events are $1,1+\gamma,1-\gamma$, respectively. As in CAP.md, let $A',B'$ be the side-normalized internal integrals and $F'\ge0$ the normalized fill debit. Since $(1+\gamma)zx^2=(1-\gamma)zy^2=2z^3/w\le z^2$, the resulting weighted score is at most
$$
 (z^2-D^2)/2+(2z^3/w)(A'+B')-z^2 F'
 \le (z^2-D^2)/2+(2z^3/w)U .
$$
For $j=1$ the upper is $\gamma W$ by the rooted count. For $j\ge2$ the coefficient is at most $-(1-2\gamma)$. Every pair of originals touching $E$ supplies a prefix credit of this kind. Their original mass is $P=h-z+D$, so
$$
 V\ \ge\ \lambda q-(z^2-D^2)/2-2z^3U/w-\gamma W+(1-2\gamma)P^2/2.       \tag{2}
$$
The last two squares $D^2/2+(1-2\gamma)P^2/2$ together are at least $(1-2\gamma)(h-z)^2/2$, since $P,D\ge0$. For the uniform check we just drop $D^2/2$, and use $P\ge .24-z$ in the high-density case when $e\ge .021$ (then $z<.24$); elsewhere we drop both squares. The exact checker shows that substituting $q=B$ gives $V>.0000056$ throughout the reverse region of (1).

For completeness, for any small positive $\tau$ the lifted quartic is a lower competitor: for rational weights expand vertices into proportional independent clones, play old pair blocks in their order, and append within-clone pairs last. Each old disjoint success lifts with product weight, since an earlier witness would project to an old witness. Pass to real weights by continuity. The symmetrized credit kernel is between zero and $2/24=1/12$ by the four-label bound (using $1/8$ would also suffice). With $r=\int|g|$, each quadratic term has negative product integral at most $r^2/2$ before applying this kernel bound, because $g$ is centered. Bound the cubic and quartic terms absolutely. Thus
$$
 C_*-q\ \ge\ \tau V-\big[3(\tau r)^2+4(\tau r)^3+(\tau r)^4\big]/12 .
$$
If $g$ on $Y$ is nonpositive then $r\le2e$; otherwise $r=2x(e+\gamma y)$ and $\gamma y\le(1+s/(1-e))s\le1.123s$. Consequently $r<.131$ by the reverse of (1). Since $q\ge B-(C_*-q)$, at $\tau=.00065$ the last inequality implies $C_*-q>1.8\cdot10^{-9}$, a contradiction.

## Exact check

Run `python verify_root_tail.py`. The two coordinates are $e$ affine on the specified interval and $s=v(.1155-1.5e-ce^2)$ for $0\le v\le1$. The code multiplies the margin by positive $w$ and tests all rectangular Bernstein coefficients for positivity on the closed unit square. For a monomial $t^l v^k$ the coefficient at $(i,j)$ of bidegree $(m,n)$ is $\binom{i}{l}\binom{j}{k}/[\binom{m}{l}\binom{n}{k}]$, by the factorial moments of independent binomials. No samples are used in the proof.

