# An independent set in the same four-label history

**Scope.** All masses are in the original probability space, edges unordered. The prefix has edge mass $h$, degrees $f$, $Q=\int f^2=h-\sigma$ and no triangles. Write $q$ for a designated chronological score, $B_- = .04372729422144104836<B_*$, and $C$ for the unrestricted designated supremum. Use $C\le C_+=.044978$ as justified below. An obstruction to $q=C$ and an upper below $B_*$ are different conclusions.

## Theorem

* Every maximizer has independence number less than $5/8$. For $1/5\le h\le7/32$ every maximizer has $\sigma\ge .010240332785$.
* On $h\ge1/5$, the presence of any independent set of mass at least $2/3$ forces $q\le .043708709176$ for **every** suffix. On $1/5\le h\le .208$, $q\ge B_*$ requires $\sigma\ge .008187816164$.
* On the original E6 chart these inequalities and the internal-moment refinement below exclude **thirteen entire open global rows from the maximizer question**. They do not give thirteen new whole rows with all-order upper below $B_*$.

The estimates hold for limiting finite histories and for marked-law scores. One may equivalently read the first claim as excluding a sequence of independent sets whose masses tend to $5/8$ or more.

## 1. A third-label price

Fix an independent set $S$ of mass $p$, put $c=1-p$, and on $S^c$ let $d,g$ be original degrees into $S,S^c$. Write
$$
 H=\int_{S^c}d,\qquad I=\tfrac12\int_{S^c}g,\qquad H+I=h.
$$
A successful comparison tests an original against a later insertion while the original is still outside triangles. Call its mass $q_j$ when exactly $j$ of its four distinct labels are in $S$. Repeated labels are negligible in the limit. Then $q_4=0$, while two original edges contribute exactly once as an unordered pair, so $q_1\ge HI$ and $q_0\ge I^2/2$. In particular $q_1+2q_0\ge hI$.

The only three-label configuration is a mixed original versus a suffix insertion within $S$. Fix its exterior endpoint and its **actual** neighborhood $N\subseteq S$ of mass $d$. Insertions in $S$ outside the pair set of $N$ earn at most $d(p^2-d^2)/2$ in aggregate. For the $k$-th insertion inside $N$, at least $\sqrt{2k}$ distinct labels there have already been touched, including the current pair. Every one of their originals to this endpoint has died by this event. Rescaling by the order $n$ and integrating the decreasing curve gives at most
$\int_0^{d^2/2}(d-\sqrt{2x})\,dx=d^3/6$.
The finite right sums are bounded above by that integral. Thus
$$
 q_3\le J=\frac{p^2H}2-\frac13\int_{S^c}d^3
 \le \min\left\{\frac{p^3c}{3\sqrt2},F_p(H)\right\},\qquad
 F_p(y)=\frac{p^2y}2-\frac{y^3}{3c^2}.                         \tag{1}
$$
The first bound maximizes the integrand at $d=p/\sqrt2$, the second uses Jensen. The case $p=1$ has $h=0$. This does not add payments from different exterior endpoints to a shared death. It counts each mixed original only at its exterior endpoint. Shared witnesses can decrease the receipt. No clock, support or endpoint set is exchanged.

Give vertices in $S$ weight $r\in(0,1)$, and other vertices weight one. Replicate every edge as its block in the same order, placing within-label pairs last. All successes on four distinct labels persist under replication because every earlier triangle on distinct classes would already have existed before replication. Consequently
$$
 C(c+pr)^4\ge\sum_j r^j q_j
 \ge r^2 q-r^2(1-r)J+r(1-r)hI .
$$
In the last step $1-r^2\ge2r(1-r)$. This gives the two prices
$$
 q\le C_+\frac{(1-p+pr)^4}{r^2}+(1-r)(J-hI/r),                \tag{2}
$$
$$
 q=C\quad\Longrightarrow\quad (4p-2)C\le J-hI.             \tag{3}
$$
For (3) use the actual $C$ in (2), then let $r\uparrow1$. For $p\ge5/8$ the necessary inequality (3) fails by more than $.00028$, since $1/(3\sqrt2)<.235703$ and $(p^3(1-p))'\le1/4$ for $p\ge1/2$.

For $p\ge2/3$ and $h\ge.2$ we have $p<.725$ by $h\le p(1-p)$ for an independent set of mass above half. To prove the latter, each edge of $S^c$ has at least $p$ combined omissions toward $S$ by disjoint neighborhoods. Each omission is charged at most $c$ times, so $pI\le c(pc-H)$ and $I\le pc-H$. For $r=.71$, $F'_p(y)\ge-p^2/2$ on $0\le y\le h$ and $h/r>p^2/2$. Therefore
$$
 J-hI/r\le F_p(h)\le F_p(.2).
$$
The last inequality uses $.2^2>p^2c^2/2$. The resulting right side of (2) is decreasing in $p$, since $4C_+(1-.725+.725r)^3/r^2>.2\cdot.725$ and $\partial_pF_p(.2)\le.2p$. Its ceiling at $2/3$ is the asserted all-order upper.

## 2. Weighted Mantel and an outside moment

Now $S$ is the actual neighborhood of a maximum-degree pivot. Thus $f\le p$ and $f|_S\le c$. For any $P\ge\sup f$, applying Mantel with vertex weights $f$ gives
$$
 \int_{uv\in W} f(u)f(v)\le h^2.
$$
Indeed the total weight is $2h$, so ordinary Mantel on a weighted blow-up gives this statement by rational approximation. Integrating $(P-f(u))(P-f(v))$ over originals yields
$$
 0\le\int_{uv\in W}(P-f(u))(P-f(v))
 \le h^2-PQ+P^2h,
 \qquad \sigma\ge w(P,h)=h(1-P-h/P).                          \tag{4}
$$

For $p>1/2$ put $Z=\int_{S^c}d(p-f)$ and $L=h^2-pQ+p^2h$. The cross terms in (4) give $(2p-1)Z\le L$. Also
$\int_{S^c}dg\le pI$ since the endpoints of an internal original have disjoint $S$-neighbors. Hence $\int d(p-d)\le Z+pI$. Using $d(p^2-d^2)\le 2p d(p-d)$ in (1) gives
$$
 J-hI/r\le p^2h/6+\frac{2pL}{3(2p-1)}+(p^2/2-h/r)I .         \tag{5}
$$
Here $r=1$ is allowed when using (3). This counts the internal contribution once, inside the same inequality as the mixed comparison term.

Use $h\in[.2,.25]$. For the maximizer test take $p\le5/8$ with $r=1$, and $T(p)=(4p-2)B_-$. For every suffix with $q\ge B_*$ take $p\le2/3$, $r=3/4$, and
$T(p)=[B_--C_+(1-p+pr)^4/r^2]/(1-r)$.
Both require $J-hI/r\ge T(p)$ on $p\ge1/2$, and $p^2/2-h/r<0$. Eliminating $L$ gives the **continuous** inequality
$$
 \sigma\ge w(p,h)+\frac{3(2p-1)}{2p^2}
          [T(p)-p^2h/6]_+.                                    \tag{6}
$$
For $p\le1/2$ just use $P=1/2$ in (4), equal to the endpoint of (6).

On a closed $p$-cell $[u,v]$ and $h\le H_1$ substitute
$$
 w(v,H_1)+\frac{3(2u-1)}{2v^2}[T(u)-v^2 H_1/6]_+.
$$
Indeed $w$ decreases in both variables here, $T$ increases, and all factors following $w$ are nonnegative. Take the minimum of all consecutive width $.001$ cells starting at $.5$ and ending at $.625$ or $.667$. The exact [replay](global5.py) rounds down to $10^{-12}$ and clips at zero. This proves both moment floors including all endpoints. The weak numerical floors are outer conditions. Their displayed all-order application does not assert a score margin for a general boundary point below the floor.

## 3. Global row 23, with both moments coupled

Keep the [canonical constraints](../../e6-final/domain/README.md) and [index](../../e6-chain/ledger.csv), including $x\in[3/8,7/16]$, $y=1-x$, $h\in[3/16,7/32]$, $\sigma\in[1/128,1/64]$, $D\in[1/16,3/32]$, $P_{\rm chart}=\kappa_{\rm chart}=0$. For $h\ge.2$ the orientation $p=x$ violates $\sigma\ge h(1-2p)$. Suppose $p=y$. Here $H=pc-D$, $I=h-H$, $I\le cD$ and $I\le c^2/4$.

Every vertex in $S$ sees an independent subset of $S^c$ of mass at most
$$
 R=(c+\sqrt{c^2-4I})/2.
$$
Indeed if an independent set has more than half the outside mass, apply the omission argument following (3) in that graph. Otherwise the bound holds automatically. Therefore $Z\le L/(p-R)$. We have a second bound using $\int_{S^c} g^2\le cI$ by disjoint neighborhoods. In detail
$$
 Q\le RH+pH-Z+\int dg+\int g^2\le(p+R)H-Z+I .
$$
This and the previous bound constrain the **same** $Z$. With $\bar\sigma=1/64$ write
$$
 z=\min\left\{\frac{h^2-p(h-\bar\sigma)+p^2h}{p-R},
                 \bar\sigma-(1-p-R)H\right\},\quad
 X=[p(H-I)-z]_+.
$$
We must have $z\ge Z\ge0$ and $\int d^2=pH-Z-\int dg\ge X$. Cauchy gives $\int d^3\ge X^2/H$. Here $H\ge .2-(7/16)^2/4>0$. Thus (3) requires
$$
 (4p-2)B_-\le p^2H/2-X^2/(3H)-hI .                           \tag{7}
$$

**Reduction to one omission endpoint.** At fixed $p,h$, decrease $I$ to $i_0=h+1/16-pc>0$, so $H=h-I$ rises to $H_*=pc-1/16$. Necessarily $i_0\le c/16$, since $I-cD$ increases with $D$. Along this interval $z$ is nonincreasing in the direction of *increasing* $I$. Its first entry has a nonnegative fixed numerator and increasing denominator. The derivative of the second is $c-R-H/(2R-c)\le0$ because $(c-R)(2R-c)\le c^2/8<H$. The repeated root follows by continuity. In particular $z$ stays nonnegative down to $i_0$. Wherever $X>0$, $X'\ge-2p$ and $0\le X/H\le p$. Hence the derivative in $I$ of the right side of (7) is at most
$$
 -p^2/2-h+4p(X/H)/3-(X/H)^2/3\le p^2/2-h<0.
$$
The bound also holds for $X=0$. The functions are piecewise smooth on the open radical interval and continuous to its endpoints. Thus it suffices to disprove (7) at $i_0$.

**Exact covering rule.** The function `row23` in [global5.py](global5.py) starts with $[9/16,5/8]\times[1/5,7/32]$. On $[l,u]\times[a,b]$ put
$$
 H_0=u(1-u)-1/16,\quad H_1=l(1-l)-1/16,\quad i=a-H_1,\quad j=b-H_0.
$$
Discard when $(1-l)^2<4i$, $i>(1-l)/16$ or $w(u,b)>1/64$. Otherwise bound $R$ above by $R_+$ using $1-l,i$ and an upper integer square root. Use
$$
 z_+=\min\{[b(b-u(1-u))+u/64]/(l-R_+),\ 1/64-(1-u-R_+)H_0\}.
$$
The first numerator increases in $h,p$ on the domain. In the second expression $1-u-R_+$ might be negative on a wide cell. In that case the cell must use $H_1$ in that product instead of $H_0$. Discard negative $z_+$. Otherwise use $X_-=[l(H_0-j)-z_+]_+$ and test
$$
 (4l-2)B_-+ai-u^2H_1/2+X_-^2/(3H_1)>10^{-4}.
$$
If it fails, bisect the wider axis, choosing density in a tie and retaining both closed halves. A depth guard aborts on failure. The [log](certificates/global5.log) records the counts and strict margin. This covers all continuous inputs, including both edit orientations, without a realizability assumption on the projected data.

## 4. Limits and dependencies

For any finite sequence keep the prescribed labels, insertion times and colors on a single graph, extract converging scalar subsequences, and use only limits of disjoint-label comparisons. Rational replications above work before passage to a limit. For a marked law, sample labels and independent pair marks, then sort by birth. The triangle and survival constraints preserve all marked strict successes almost surely. Densities of disjoint successes and prefix statistics concentrate by disjoint-sample independence. Thus the limiting finite score is at least the marked score, and equals it if the latter was $C$. An independent set is carried by its label color. For a canonical limiting pivot one may keep the two pivot colors with all their constraints and sample, with degrees within $o(1)$ of their type means by conditional concentration and a union bound. A triangle-free almost-everywhere zero rectangle yields no sampled edges. This argument also handles a pivot absent from the support in the limit. To use (6) without a prescribed pivot, simply take actual maximum-degree neighborhoods on the finite samples. No interchange of maximizing and taking limits is needed.

The numerical inputs use [Levels](../../e6-chain/levels/README.md) for $C_+$ and the low-density bound through $.1997$, [Round IV history](../round-4/DEGREE_HISTORY.md) from $.1997$ through $.2001$, and the [biclique series](../../effective-local-radius/SPLIT_CURVATURE.md) for $B_-$. In particular $h\le.2$ is excluded with both endpoints included.

One can avoid an external static structure theorem in the low-density input. In Levels §1 use the [edge price](../../e6-chain/EDGE_PRICE.md) on the whole live level of mass $L$. AM–GM gives $\mu\ge z+L(2\sqrt{(1-z)/z}-2)$. Its minimum over $0<z\le1/2$ occurs at $L=z^{3/2}\sqrt{1-z}$, by differentiation and monotonicity of the right side. Writing $w=\sqrt{(1-z)/z}$ gives the inverse pair $L=w/(1+w^2)^2$, $T=(w^4-w^2+2w)/(2(1+w^2)^2)$ of [the static integral](../../e6-next/STATIC.md). The zero level follows by continuity. Integrating this upper with Levels (1) gives exactly the static comparison used there on $h\le.19$.
