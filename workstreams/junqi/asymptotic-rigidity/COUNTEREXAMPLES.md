# Obstructions and sharpness examples

## Identical limiting birth data can hide a positive lifetime loss

Let $n=4m$, $m\ge2$ even. Start with $K_{2m,2m}$ and split its first side into sets $U,V$ of $m$ vertices each. In order one, insert all edges of $U$ in clique-growth order, then a perfect matching of $V$. In order two interchange these runs. Finish both in the same order. During every clique event, the first order has $2m^2$ extra live cross edges at $V$. During every matching event the second order has $2m^2$ extra at $U$. All other contributions agree. The score difference is
$$
 2m^2\bigl[\tbinom m2-m/2\bigr]=m^3(m-2),
 \qquad (Q_1-Q_2)/n^4\longrightarrow1/256 .
$$
Moving $m/2$ edges changes the other normalized birth ranks by at most $m/(2N)$. With probability tending to one a fixed vertex sample sees none of the moved matching edges. Thus along any convergent subsequence the two birth-marked graphs have the same limiting sample laws and the same prefix. Actual scores can be smaller than the saturated graph-limit score. This also illustrates why fixed-prefix cut convergence alone gives an upper envelope in the graph-limit theorem.

## A quadratic loss with sharp leading coefficient for a family of diffuse holes

Let the two parts have masses $p=\alpha_*$ and $q=1-p$. Fix $0<c<\min(p,1/4)$ and $0<e<c$. Take $X,Y$ of masses $c,e$ in the respective parts. On their cross rectangle remove a fraction $0<\theta<1$ uniformly in the graphon sense; all other cross pairs are present, and internal pairs are absent. Write $d=\theta ce$ in unordered-pair units. Its graphon still has full biclique support. The support inequality gives $B_*-V_W\ge d^2/2$.

For the reverse comparison, take finite sizes approaching these proportions. Fill all $D$ omissions first. Compared to the complete prefix the exact pre-internal loss is $D(D+1)/2$. Use the asymptotically optimal biclique clique-growth order with the first $|Y|$ vertices in the larger-side growth belonging to $Y$. This can be done without any competing side event before $Y$ is activated: for $p<q$ the larger side's first pooled block has strictly larger score, and it grows to asymptotic size $3q/4$. Here $e<c<1/4<3q/4$. The restricted Betti schedule has the same leading lifetime score by the clique-count comparison. At most $D$ additional originals can be missing from the live rectangle for each of the first $\binom{|Y|}{2}$ internal steps. All later live rectangles are disjoint from $Y$, hence have exactly the reference count. The construction works for each pattern of omissions in this rectangle; one may sample $W$ to obtain the stated limiting density. Consequently
$$
 d^2/2\ \le\ B_*-V_W\ \le\ d^2/2+d e^2/2 .                     \tag{1}
$$
For these samples the original split is a nearest biclique. In fact flipping $t\le n/2$ vertices of a cut toggles $t(n-t)$ pairs, of which at most $t\max(|X|,|Y|)$ were omissions, by incidence counting. Thus the change in edit cost is at least $t(n-t-2\max(|X|,|Y|))\ge0$ for all large $n$. The normalized nearest distance tends to $d$. Take first the graph limit then $e\downarrow0$ with $c,\theta$ fixed. The ratio of loss to **squared distance to the nearest biclique** tends to $1/2$. Therefore a global signed stability estimate with any positive coefficient is impossible for exponent $r<2$, and at $r=2$ its coefficient cannot exceed $1/2$ in these units. This sharpness test uses a family for which the loss has a proved sign. The bound for $r\ge2$ on arbitrary prefixes is open. [Related earlier obstruction in the one-edge-triple normalization](../../../lean/FlagPersistenceLean-XVI/README-XVI.md)

There is also an obstruction in the dual formulation. For the same graphon $\sigma=d[1-\theta(c+e)]$: the degrees on $X$ and $Y$ decrease by $\theta e$ and $\theta c$, respectively, and substitution in $\sigma=h-\int g^2$ gives the identity. Fix $c,\theta$, set $d=(1-\theta c)\lambda$ and $e=d/(\theta c)$. By (1),
$$
 C(\lambda)\ge B_*+\tfrac12(1-\theta c)^2\lambda^2-O_{c,\theta}(\lambda^3).
$$
Sending $\lambda\downarrow0$ first and then $\theta c\downarrow0$ proves $\liminf_{\lambda\downarrow0}(C(\lambda)-B_*)/\lambda^2\ge1/2$. A candidate quadratic upper bound with intercept $B_*$ must accommodate this coefficient.

## Cloning and witness constraints

* On the four-vertex path $01,12,23$, complete enumeration of its three-edge suffix gives $Q^*=9$. Cloning either endpoint into the other produces a three-leaf star with $Q^*=7$. The two branch choices both lose even after optimizing their suffixes. The independent checker below reproduces the prior finite example. The earlier four-type construction also gives a strict asymptotic loss for this pair. [Phase 88](../../../phases/persistence_phase88/README.md)
* Identifying vertices $0,2$ of the cycle $0,1,2,3,4,0$ while taking the union of their incident types produces the triangle $\{0,2\},3,4$. An arbitrary coarsening need not preserve triangle-freeness. Even for safe prefixes the two-suffix constraint cannot be dropped: with only original edge $01$, adding $02$ and $12$ kills it although neither insertion has an original common neighbor. The support proof controls both witness ranks simultaneously.
* A strict local maximum of a fixed block order on a nonbipartite prefix can occur after optimizing the internal paths. That archived obstruction addresses a restricted space; our root test is only necessary on the full space. [Phase 93, §3](../../../phases/persistence_phase93/README.md)

## Rectangle and source audit

Lean-XLVII treats the optimum when a missing $x$-by-$y$ rectangle is filled **before** any internal event. With $i,j$ internal edges and $r(i)$ the least feasible activated count ($r(0)=0$), the live rectangle has at most $(p-r(i))(q-r(j))-(x-r(i))_+(y-r(j))_+$ originals. The bound is attained simultaneously by growing both cliques with hole vertices first. Monotone grid paths enumerate all side interleavings. For $(p,q,x,y)=(6,7,3,6)$ our independent implementation constructs the actual graphs at each grid point, tests every original edge for a common neighbor, and optimizes the grid. It gives 1133 for the full prefix and 912 after filling the hole. The proposed cubic equality gives $1133-18\cdot19/2-3\binom63=902$. The achievable 912 refutes that equality without an unrestricted suffix search. This cubic counterexample alone does not decide whether completion first is optimal; the direct comparisons in the next section decide the universal assertion. Formula (1) above uses genuine fractional support and does not imply this binary-hole assertion. [XLVII](../../../lean/FlagPersistenceLean-XLVII/README-XLVII.md)

XLVII records **two reported nine-vertex finite counterexamples** to Youyang's SC-E net-defect conjecture. Neither their graphs, their orders, nor the report's precise inequality appear in that source. The published repair branch ends at the XX compression and promotion work; its PR supplies no additional witness. We could audit the fact of the report and the independent cubic refutation, but could not authenticate the two SC-E examples. No identification of SC-E with the cubic equality or the completion-first assertion is used. Neither SC-E nor its negation is a premise here. [Published repair branch](https://github.com/qsc032376-hash/flag-persistence-research/tree/chatgpt-rectangle-repair/chatgpt/rectangle-repair-XX) · [Independent computations](verify_rigidity.py)

## Connected single rectangles can beat completion first

XLVII leaves universal completion-first optimality for connected single rectangles as a target. The earlier repair branch XIX already gives a connected four-class graph whose score exceeds its full biclique's score. That graph **is** a single rectangular deletion: on the split $X\cup C$ versus $B\cup Y$ the only missing block is $X\times Y$. Since the completion-first envelope cannot exceed the full biclique score, the two reports together already imply a negative answer. Here are an independent small witness and a smaller four-class family with an explicit limiting discontinuity. [Original fixed-cut obstruction, §1](https://github.com/qsc032376-hash/flag-persistence-research/blob/chatgpt-rectangle-repair/chatgpt/rectangle-repair-XIX/PROOF.md)

Write $a,b,c,e$ for the sizes of $X,B,C,Y$, with $p=a+c$, $q=b+e$, $h=pq-ae$. All positive sizes give a connected triangle-free prefix. Suppose $e\ge2$. First grow a clique on $Y$, then insert $B\times Y$ one complete row at a time, then make $C$ and finally $B$ into cliques in clique-growth order. Append the rest arbitrarily. The following lower bound counts these slots:
$$
 L=\binom{h+1}2+pb\binom e2+c\binom e3+
      e\left(ab^2+c\binom b2\right)+ab\binom c2+a\binom b3.    \tag{2}
$$
During the first run all $pb$ edges to $B$ survive; the $c$ copies of each as-yet isolated $Y$ vertex also survive. Each $B$ row then costs precisely the $c$ original edges from that vertex to $C$, while all $ab$ edges $X\times B$ survive. The $C$ clique leaves these $ab$ untouched. During $B$ clique growth the surviving $X\times B$ edges are exactly those at isolated $B$ vertices. The identity $\sum_{k=2}^t(k-1)(t-k)=\binom t3$ gives (2).

* For $(a,b,c,e)=(1,7,1,4)$, at $n=13$, (2) gives **574**, with successive contributions $171,88,280,0,35$. The exact completion-first optimum is **569**. After the fill there are $171+4\cdot18=243$ pre-internal points. The one small-side internal edge would kill everything, so place it last. In the large side grow a clique with the four hole columns first, attaining every slot's upper bound as in XLVII. The full large-side continuation contributes $2\binom{11}3=330$ and missing originals subtract $2+1+1=4$. The full $K_{2,11}$ optimum is $253+330=583$. Therefore the stronger comparison $Q^*(H)\le Q^*(K)-D(D+1)/2$ for arbitrary suffixes also fails here: its right side is **573**. The quadratic comparison in XLVII was only proved for completion first.
* For every integer $r\ge1$ take $(a,b,c,e)=(2,16,1,7)r$, so $n=26r$. In the full biclique each first-side internal slot with $k$ vertices necessarily activated earns at most $q(p-k)$, and symmetrically on the other side. Summing by minimal activation sizes bounds its entire score by $U=\binom{pq+1}2+q\binom p3+p\binom q3$. Expansion of (2) gives
$$
 L-U=\tfrac12r^2(79r^2+753r-80)>0 .
$$
For $r=1$ the bounds are $8127>7751$. In the limit the binary prefix has value at least $F(3/26)+79/913952$. Sprinkle the missing rectangle with any positive uniform probability. The support becomes the full $3:23$ biclique, so its envelope is at most $F(3/26)-(1-\epsilon)^2(7/169)^2/8$. Thus the optimized envelope itself jumps under arbitrarily small $L^1$ perturbations, by at least $79/913952+(7/169)^2/8$ in the limit. This obstruction is strictly below the global benchmark: $h/n^2=55/676$ and the trivial upper $hN/n^4\le55/1352<B_*$. It disproves universal semicontinuity from below and fixed-cut comparisons while leaving open continuity restricted to benchmark-reaching prefixes.

Neither example is asserted to be either of the reported nine-vertex SC-E witnesses.
