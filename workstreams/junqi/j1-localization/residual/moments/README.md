# Independent neighborhood pivots and retained variance

Junqi · J1-20261214-2137-Q-relief H1 and L2 · also a Q3 exclusion

## Result and scope

**Proved analytically with exact scalar checks.** Write $h$ for unordered
original edge mass, $f$ for degree in vertex units and $\sigma=h-\int f^2$.
The original graph is triangle-free and every completion is allowed. For
$z=h-.1945$ put
$$
 L=.704-1.8z,\qquad A=.00344-.079z .
$$
At every point of the **closed** strip
$$
 0\le z\le .03,\qquad 0\le\sigma\le LA
$$
the normalized post-insertion designated lifetime satisfies
$$
                q\le B_*-1/50000+h/(2n^2).                       \tag{1}
$$
Omit the last term in the limit. This supplies a constant gap on the
intersection with every fixed annulus $D_*\ge\rho>0$.
It uses a weighted choice of a single neighborhood cut on which
both types of error are small in combination. The uniform-pivot
variance bounds in §§3–4 are separate and can also be used outside
this strip. Their gains cannot simply be added to (1).

**Actual extension.** The original complete biclique of masses $.271,.718$
with $.011$ isolates has $h=.194578$, $\sigma=.002140358$, inside (1).
For $a=\alpha_*$, $b=1-a$, choosing the large target side inside the
$.718$ part gives $0<ab-h\le D_*\le h+ab-2b\cdot.271\le.132494287775$.
Equality with the constructed cost follows from the [low-density
minimum](../../slopes/README.md) since the larger part exceeds $b$.
In particular $\sigma>D_*^2/9$. The variance exceeds $4\cdot10^{-11}$
and $\sigma<.040900$. No claim of a score near $B_*$ is required.
The other test family $.48,.50$ with $.02$ isolates is **outside**
(1). Its exact penalty regression is in §5.

### Normalization and inputs

Vertex mass is $1/n$, edge mass $1/n^2$, triple mass $1/n^3$.
Write $g(p)=p(1-p)$, $Q=\int f^2$, $V=Q-4h^2$, $s=D_*$ at the
fractional prescribed target. Use $q$ and the optimum biclique
profile $F$ as in the [J1 guide](../../README.md). The working input is
[PR 9 at e02bfea](https://github.com/qsc032376-hash/flag-persistence-research/tree/e02bfead6f00f03b0db98f5f36fe38df9dcf72a4/workstreams/junqi/j1-localization).
The relevant mathematical notes are unchanged from
[0c4998d](https://github.com/qsc032376-hash/flag-persistence-research/tree/0c4998d7e813ea428617aa60ba1e0bfcc24ddd91/workstreams/junqi/j1-localization).
The shared historical comparison is
[7c808e7](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/e6-joint/LINEAR.md).
Section 3 audits [PR 18 MIDDLE, formula (4)](https://github.com/qsc032376-hash/flag-persistence-research/blob/994566d1b464eaa609271013f488902e7e8933c7/workstreams/sicheng/lxxvi-j1/MIDDLE.md).
The strip instead uses [PR 9 ranks (1), (1a)](../../ranks/README.md)
and the [split profile integral and certificate](../../../effective-local-radius/SPLIT_CURVATURE.md).
The only numerical profile inputs are $B_*\ge.04372729$ and
$.432584\le a\le.432585$.

For a pivot $v$ take its independent neighborhood as one side of a cut.
Let $i(v)$ be its internal original mass and $D(v)$ its cross omissions.
With $K$ the original adjacency operator in vertex units, one has
$$
 i=h-Kf,\qquad D=g(f)-Kf,\qquad
 D(v)=\int_{u\sim v}(1-f(u)-f(v))\,du .
$$
Indeed the crossing mass is the sum of degrees on the independent side.
Every integrand in the last expression is nonnegative by triangle-freeness.
Integration gives $\mathbb E i=\sigma$, $\mathbb E D=2\sigma$.
Each pivot compares against the **same** original graph and order.

## 1. A choice of pivot with a single budget

If $T$ is independent then $\int_T D\le\sigma$. Every edge has
at most one endpoint in $T$, and the sum over unordered edges of
$1-f(u)-f(v)$ is exactly $\sigma$. Also $\int_T i\le\sigma$
by nonnegativity. Thus for any $0\le u\le1$ there is a pivot in
$T$ of cost $(1-u)D+ui\le \sigma/|T|$ when $|T|>0$.
In particular a neighborhood of a maximum-degree vertex works.
One may replace the indicator of $T$ by any measurable
$0\le w\le1$ with $w(x)+w(y)\le1$ on each edge, and $|T|$ by
$\int w$.

**Size guarantee.** In the strip, the minimum unrestricted cut error
$E$ satisfies $E\le3\sigma$ and $\sigma\ge E/2-4E^2$ by the
[pivot and parity argument](../../LOCALIZATION.md). Here
$\sigma\le.00344\cdot.704<.00243$.
The quadratic is increasing through $.0051$ and beyond $3\sigma$,
and its value at $.0051$ exceeds $.00243$. Hence
$E<.0051$ and $E\le2.09\sigma$. For the smaller fraction $p$
of an integral minimizer we have $p>0$, $g(p)\le h+E$ and
crossing mass $(h+g(p)-E)/2$. The degree average on this part
is at least
$$
                  (h-E)/(2p)+(1-p)/2 .
$$
This decreases with $p$. Let $P$ be the smaller root of
$g(P)=h+E$, which exists here. Substituting $p\le P$
gives maximum degree at least $h/P$. On the whole strip,
$$
             h+2.09LA\le g(h/L),\qquad h/L<1/2 .                \tag{2}
$$
The first inequality is a quartic check after multiplying by $L^2$,
detailed below. Thus $P\le h/L$ and there exists an independent
neighborhood of mass at least $L$.

Take $u=.066$. For the chosen pivot let
$t=\min(f,1-f)$ and $w=g(t)-h=D-i$. The simultaneous bounds are
$$
 D\le D_0=A+uw,\qquad i\le i_0=A-(1-u)w.                        \tag{3}
$$
Both follow from the same scalar cost. In particular
$h-A/u\le g(t)\le h+A/(1-u)$, which implies $.17<t<.36$
even at the extreme values of $h,A$ taken independently.

## 2. Certifying the strip

Use the rank bound (1), (1a) with $C_0=4.165$, $\zeta=1.27$
and weaken the fill debit from $D(g(t)-3D/2)_+$ to
$D(g(t)-3D/2)$. With
$$
 J(t)=4.165(1-2g(t))-1.27(1-2t)-g(t)>0
$$
one obtains
$$
 q-\frac{h}{2n^2}\le
 F(t)+J(t)D+D^2+(1/2-h)i+i^2/2.
$$
Here $J=1.8325-1.27(1-2t)+2.3325(1-2t)^2$.
All terms are nondecreasing in the two nonnegative costs, so insert
(3). The profile satisfies, on $0\le t\le.36$,
$$
 F(t)\le t/6-t^3/2+t^4/3+.016\,t^5/(1-t).
$$
Indeed in the integral for $F$ set $r=t/(1-t)$ and use
$1-\sqrt{1-r^2x}\le r^2x/1.87$ on $0\le x\le3/4$.
Also $\int_0^{3/4}x(1+\sqrt{1-x})\,dx=229/480<16\cdot.016\cdot1.87$.
It suffices to show
$$
 \begin{aligned}
 M(h,t)={}&(1-t)\big[.04372729-.000020-t/6+t^3/2-t^4/3\\
 &\quad -J(t)D_0-D_0^2-(1/2-h)i_0-i_0^2/2\big]-.016t^5>0.
 \end{aligned}                                                   \tag{4}
$$

**Continuous certificate.** On $[.1945,.2245]$ the degree-four
Bernstein coefficients of $h(L-h)-L^2(h+2.09LA)$ have minimum
$4748489/80000000000$. For (4) subdivide this $h$ interval into four
equal closed pieces and $[.17,.36]$ into twelve equal closed pieces.
On all 48 rectangles $M$ has bidegree at most $(2,5)$ and its minimum
Bernstein coefficient is
$22189953765883/8640000000000000000$. The basis functions are
nonnegative and sum to one, so these two exact statements prove
(2) and (4), hence (1). To reproduce the coefficients, rescale each
interval to $[0,1]$ and sample a degree-$d$ polynomial at $j/d$
for $0\le j\le d$. Forward differences at zero in this grid give
the coefficients of $\binom{dt}{j}$. For power coefficients $p_j$,
Bernstein coefficient $i$ is $\sum_{j\le i}p_j\binom ij/\binom dj$.
Apply in each variable. All operations use exact fractions.

For limiting parameters on a strip boundary, take finite graphs
approaching those parameters and a subsequence attaining the score
limsup. At every finite stage independent of the strip, a minimum
cut, maximum degree and the pivot chosen with weight $u$ exist.
Take limits of their bounded statistics before using the strip
hypotheses. The pivot inequality before division by the neighborhood
mass is closed. Maximum degree is bounded below in the limit by $L>0$,
and the minimum cut has a positive limiting smaller fraction since
$g(p)\ge h-E$. This proves the same uniform strict gap at the
boundary without requiring the approximating graphs to lie in the strip.

## 3. PR 18 comparison and the H1 penalty

**Pointwise audit.** Here $a',b'$ are any two cut masses, $a'+b'=1$.
The [PR 18 argument](https://github.com/qsc032376-hash/flag-persistence-research/blob/994566d1b464eaa609271013f488902e7e8933c7/workstreams/sicheng/lxxvi-j1/MIDDLE.md)
gives, with $C=16/3+\pi/2$,
$$
 q\le F(\min(a',b'))+(1-h)i/2-D^2/2+C(a'^2+b'^2)D .            \tag{5}
$$
We record the checks that justify applying (5) to all pivots.

* The triangle-free prefix may be ordered with crossing edges first.
  Demotion of internal edges costs at most $i^2/2+(1/2-h)i$
  in the limit, bounded by $(1-h)i/2$ since $i\le h$.
  The crossing prefix and the $D$ fills contribute at most
  $(a'b')^2/2-D^2/2$. Empty parts need only demotion. With $D=0$
  the complete reference suffices. At finite order the diagonal
  corrections for the two original blocks sum to $h/(2n^2)$.
* For installed internal mass $x^2/2$ in the first part use
  $\gamma_x=1+\sqrt{(a'-x)/(a'+x)}$. The weights
  $\min(1,\gamma_x d/x)$ on degree $d$ have sum at least $x$.
  If saturated mass $t<x$, the degree sum on the rest is at least
  $\max((x^2-t^2)/2,x^2-a't)$. The first term suffices exactly
  for $t\ge x(2/\gamma_x-1)=a'-\sqrt{a'^2-x^2}$.
  For smaller $t$ the second suffices by affinity and agreement
  at that junction and the bound $\gamma_x\ge1$ at zero.
  At any live crossing edge, internal neighbors at either endpoint
  force corresponding holes at the other. Thus summing the weighted
  incidences costs at most $\gamma_x a'D/x$ and similarly
  $2b'D/y$ for the second part, while the product of unweighted
  remainders costs at most $(a'-x)(b'-y)$. Omitting the second
  weight gives the alternative $(a'-x)b'$ after the first cost,
  also valid for $y=0$. Integrating the first cost against $x\,dx$
  gives $(\pi/2)a'^2D$ by $x=a'\cos\theta$. Interchanging sides
  gives the other such cost.
* In the shifted clock use $G=3b'^2/16$ and skip $\kappa=0$
  if $a'^2/4\le G$, otherwise $\kappa=b'D/u_0$ where $u_0$ is the
  smaller root of $u_0(a'-u_0)=G$. Pay $a'b'\kappa$ for the
  skipped second-part moves, including the case of insufficient
  moves. The first-part skip is defined by the transposed rule.
  The retained motions follow the same chronology with
  $Y=(y^2-2\kappa)_+^{1/2}$ and the corresponding $X$.
  On a retained first-part slot $X\,dX=x\,dx$. The excess per
  $dX$ over the reference after the first cost is at most
  $\min\{wY,2b'DX/y-w(y-Y)\}$ with $w=X(a'-X)$, using only
  the first alternative at $Y=0$. For $Y>0$ and $w>G$,
  $2b'DX\le2\kappa G\le y^2G$ since $X\le G/u_0$.
  Hence excess is at most $GY$ in all cases. Also $y-Y\ge\kappa/y$
  bounds it by $P(X)/Y$ with $P=2b'DX$ for zero skip and
  $P=2b'DX(1-(a'-X)/(2u_0))_+$ otherwise.
* Earlier second-part ranks supply pooling slack
  $S(Y)=Y(3b'/4-Y)_+^2/3\ge GY-b'Y^2/2$, independently of the
  other orientation. Thus the excess net of $S$ is at most
  $b'P(X)/(2G)$ by multiplying positive excess by at most
  $\min(1,b'Y/(2G))$. Integrating gives $8a'^2D/3$ for zero skip.
  With a positive skip it gives, **including** the skipped moves,
  $(16/3)D[a'(a'-u_0)+a'u_0-2u_0^2/3]\le(16/3)a'^2D$.
  Each ordered rank pair is used once. Monotone continuation
  to the full radii with zero actual reward preserves these
  inequalities. The [pooled reference](../../ranks/README.md#exact-pooling-identity)
  contributes at most $F$ including its complete original block.
  The two skip charges are for different internal events. During
  finite slots the post-event masses dominate the interpolated
  radii, so the same bounds integrate without a sign reversal.

A second proof follows by dropping both the imbalance gain and the
fill debit from [PR 9 comparison (1)](../../ranks/README.md), using
$4.165<C$ and $i^2\le hi$. Thus subsequent use of (5) does not need
a further assumption on chronological realizability.

**Exact averaging.** Let $Z=(f-1/2)^2$, $\mu=\mathbb E Z=1/4-h-\sigma$,
$X=i-\sigma$, $Y=D-2\sigma$, $z=Z-\mu=X-Y$ (local notation in §§3–4).
Write $T=\mathbb E X^2$, $U=\mathbb E z^2$, $W=\sigma(h-\sigma)$.
Then $R_1=\mathbb E[i(h-i)]=W-T$, $R_2=\operatorname{Var}(D-i/2)$,
$R_3=\operatorname{Var}(D)$. Define
$$
 m=\max\{|\sqrt\mu-(1/2-\alpha_*)|,\ g^{-1}((s-3\sigma)_+)\}
$$
using the increasing branch. The split loss averages to at least
$.2116m^2$ by [the direct annular consequence](../../ranks/README.md#direct-annular-consequence).
Indeed Minkowski gives the first bound on the root mean square of
$|\sqrt Z-(1/2-\alpha_*)|$ and Jensen applied to $g$ gives the
second using $s\le i+D+g(|\sqrt Z-(1/2-\alpha_*)|)$.

At each pivot $(a'^2+b'^2)D=(1-2h)D+i^2/2-2(D-i/2)^2$.
Thus with $b_n=h/(2n^2)$, or zero in the limit,
$$
 \begin{aligned}
 B_*-q+b_n \ \ge{}& .2116m^2-
 [C(2-7h/2)+(1-h)/2]\sigma +(2+9C/2)\sigma^2+P,\\
 P={}& C R_1/2+2C R_2+R_3/2 .                                   \tag{6}
 \end{aligned}
$$
For $d=2C+1/2$, $\eta=C/d$, $\beta=C/(8C+2)$, completion gives
$$
 P=\beta W+(C/2-\beta)R_1+d\mathbb E(Y-\eta X)^2\ge\beta W .      \tag{7}
$$
This proves both proposed formulas. The identities hold with $C$
replaced **throughout** by any upper coefficient in (5), for instance
$6.905$ or $4.165$ by PR 9. Changing the coefficient only inside
the penalty would not follow from the averaging.

## 4. Scalar covariance bounds and the stronger comparison

Put
$$
 T_+=\min\{W,(2h+\sqrt h)^2 V\},\quad
 U_+=\min\{V,\mu(1/4-\mu)\}.
$$
Then $T\le T_+$, $U\le U_+$. Indeed $\|Ka\|_2^2\le\int f K(a^2)
=\int (Kf)a^2\le h\|a\|_2^2$ by Cauchy and the neighborhood cut.
Center $Kf=2hf+K(f-2h)$ and apply the triangle inequality to bound
$\sqrt T$. Also $0\le Z\le1/4$, and the map $f\mapsto Z$ is
1-Lipschitz. The variance formula with two independent copies
gives $U\le V$.

Let $t=\sqrt T$, $v=\sqrt U$, $\tau=\sqrt{T_+}$ and $\nu=\sqrt{U_+}$.
In (6),
$$
 P=CW/2+T/2+dU-(2C+1)\mathbb E(Xz).
$$
Set $k=2C+1$, $v_0=\min(\nu,k\tau/(2d))$,
$t_0=\min(\tau,k\nu)$. By covariance,
$$
 P\ge CW/2+t_0^2/2+d v_0^2-k t_0v_0 .                           \tag{8}
$$
Indeed minimize $t^2/2+dv^2-ktv$ on the stated rectangle.
For fixed $t$ take $v=\min(\nu,kt/(2d))$. Before truncation
the result is decreasing because $k^2>2d$.
After truncation the unconstrained minimum occurs at $k\nu$.
This proves the formula including zero side lengths. It is at
least (7) by the corresponding square completion with $T\le W$.

**PR 9 variant.** Now use $C_0=4.165$, $\lambda=(2C_0+1)/(4C_0)$
and $A_0=1/2+2C_0\lambda^2$. Keeping the imbalance term at the
uniform coefficient $1.27$ and the signed fill debit as in §2,
the pointwise error beyond $F$, the imbalance correction and $b_n$
is bounded by
$$
 [C_0(1-2h)-h]D+(1/2-h)i+A_0i^2-2C_0(D-\lambda i)^2 .
$$
Hence
$$
 \begin{aligned}
 B_*-q+b_n\ge{}&.2116m^2-
 \big[2C_0+1/2-(4C_0+5/2-2C_0\lambda^2)h\big]\sigma\\
 &+2C_0(2-\lambda)^2\sigma^2 + P_J + 1.27\,\mathbb E[D|1-2f|],\\
 P_J={}& A_0R_1+2C_0\mathbb E(Y-\lambda X)^2 .                 \tag{9}
 \end{aligned}
$$
Here the $D^2/2$ term of (5) has been combined with the signed
fill debit, so adding $R_3/2$ to this formula would count a term
already used. With $v_1=\min(\nu,(1-\lambda)\tau)$ one obtains
$$
 P_J\ge A_0 W-\tfrac32\tau^2+2C_0 v_1^2-(2C_0-1)\tau v_1 .        \tag{10}
$$
The expansion has $-3T/2$ and $-(2C_0-1)\mathbb E(Xz)$ because
$4C_0\lambda=2C_0+1$. After bounding covariance by $tv$,
the right side decreases with $t$ for fixed $v\ge0$, so take
$t=\tau$ and then minimize over $v$. Formula (10) is nonnegative
by the original expression with $W\ge T_+$ and full positive
correlation. For the imbalance gain put $d_{uv}=1-f(u)-f(v)$ on
original edges. Summing both endpoint contributions gives
$$
 \mathbb E[D|1-2f|]\ge2\int_{\rm edges} d_{uv}^2
               \ge 2\sigma^2/h.
$$
The integral uses unordered units. Use zero for this bound if $h=0$.

**An additional strict bound using the neighborhood operator.**
Even if (10) gives zero, for $h>0$ we have
$$
 P_J\ge\frac{(\lambda W+2\sigma^2)^2}
 {(\sqrt h+\lambda\sqrt W)^2/A_0+W/(2C_0)}.                     \tag{11}
$$
Indeed $0\le Ki\le h f$ and $\int f Ki=\int i Kf=R_1$, so
$(\mathbb E iD)^2\le(\mathbb E if)^2=(\int Ki)^2
\le\int(Ki)^2\le hR_1$, using $D\le f$.
Write $R_\lambda=\mathbb E(Y-\lambda X)^2$. Then
$\mathbb E iD\ge2\sigma^2+\lambda T-\sqrt{T R_\lambda}$.
Consequently
$$
 \lambda W+2\sigma^2
 \le(\sqrt h+\lambda\sqrt W)\sqrt{R_1}+\sqrt W\sqrt{R_\lambda}
$$
because $R_1,T\le W$. Weighted Cauchy gives (11).
Use the **maximum** of (10) and (11). Both are bounds on the
same quantity. Likewise (6) and (9) are alternative estimates.
They use only $h,\sigma,s$ and constants. In particular $V$
is determined by $V=h-4h^2-\sigma$. The uniform-pivot and single-pivot
estimates address different relaxations of the same history.
No penalty is added across these relaxations.

## 5. Replay, checks and handoff

From this directory run

~~~
python3 -BS verify.py
python3 -BS verify.py | diff -u replay.log -
~~~

[Verifier](verify.py) · [actual log](replay.log). Only the Python
standard library is used. Polynomial identities are checked after
substitution on five-point integer grids. Clearing the factor $2C+1/2$
in (7), or $4C$ in the $\lambda$ formulas, leaves degree at most
four in each variable. The analytical expansions above do
not require interpolation. The proof of (1) uses exact Bernstein
coefficients to cover the full domain.

For a complete biclique of masses $X,Y$ with $e=1-X-Y$ isolates,
the pivot types have weights $(X,Y,e)$, degrees $(Y,X,0)$,
$i=(0,0,h)$, $D=(Ye,Xe,0)$. Substitution for $X=.48,Y=.50$
gives
$$
 h=6/25,\quad \sigma=V=3/625,\quad
 R_1=0,\quad R_2=129/390625,\quad R_3=3/1562500 .
$$
Thus $P=(258/390625)C+3/3125000$, exceeding $W/8$
and hence the proposed lower bound. The exact PR 9 penalty
is $2254719/664062500$. For $X=Y=.5$, all three $R_j$,
$\sigma,V,W,P,P_J$ vanish. Both checks and the residual witness
pass $\sigma+V=h-4h^2$, nonnegative variances, the covariance
identities and the penalty tests with no discrepancy.

| Interface | Status | Use |
|---|---|---|
| PR 18 (4), retained (6)–(8) | Analytically checked | Any pivot, every completion. Same units as PR 9 |
| PR 9 (1), (1a), profile integral | Prior inputs | Equations (1) and (9)–(11) use the sharper pointwise theorem |
| Closed strip (1) | Proved with rational certificate | Remove the entire strip from the residual domain, including its faces |
| Penalty (9), scalar bounds (10)–(11) | Proved given the cited comparison | Intersect with (6) and the strip test. A scalar penalty alone does not supply a score gap unless the resulting right side is positive |
| Production high tail | Separate audit | No addition of these penalties to an endpoint-price upper without a common derivation |
| Arbitrary Betti order | Conditional application via [full free graph](../../../BETTI_BRIDGE.md) | The limiting estimate applies at that limit, without a fixed-prefix Betti upper |
| Remaining positive-distance domain | Open | Outside the strip impose all existing restrictions and nonpositivity of the limiting lower bounds for $B_*-q$ in (6), (9). This is a necessary set, with no assertion of graph realizability |

The finite correction uses post-insertion time. For (6) and (9) at
a nearest-integer prescribed size take $(D_n-1/(2n))_+$ for $s$.
The strip has no target-rounding dependence. Finite-to-limit passage
for (6)–(11) follows along converging subsequences, or by the
prescribed-cut continuity and sampling comparison linked above.
No assumption that the unrestricted optimum equals $B_*$, no global
closure and no proof-assistant verification enter these checks.
