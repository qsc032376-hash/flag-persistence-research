# J1 · Joint exceptional and aspect tilt

The two-patch example left in both ledgers at Junqi commit 7c808e7 cannot approach the global supremum, independent of completion. This is a gap to the unrestricted supremum, **not** an upper below the bipartite benchmark for arbitrary orders.

## Statement

Use limiting designated lifetimes, a triangle-free prefix, total vertex mass one, unordered pair units. Let $C_*$ denote the unrestricted supremum, $q$ the attained score of an order. Partition into $X,Y,E$ of masses $0<x\le y,e$ (with $e$ allowed to vanish). Put $A=X\cup E$, $a=x+e$, $z=xy$. Let $D$ be missing $XY$ mass, $P$ original $EY$ mass, $T$ original $EX$ mass, $J$ original mass inside $X$ and inside $Y$ combined. No restriction is imposed within $E$ beyond triangle-freeness. Define
$$
 \gamma=\frac{y^2-x^2}{x^2+y^2}\le\tfrac12,\quad
 \lambda=1-4e+\gamma(4a-2),\quad 
 g=1_E-\gamma 1_A-(e-\gamma a),\quad r=\int |g|.
$$
The displayed cap on $\gamma$ is a hypothesis. Set
$$
 L=\frac{z^2-D^2}{2}+\frac{2z^3}{x^2+y^2}
 \left(16\frac{1051}{24576}-\frac12+\frac{79D}{3z}\right),\qquad
 R=L+\gamma[exz+T(x^2+z)]+\left[\frac{1+2\gamma}2+2\gamma e(x+y)\right]J.
$$
For $\Delta(q)=\lambda q+P^2/2-R$ and $t>0$ with $1+tg>0$,
$$
 C_*-q\ \ge\ t\Delta(q)-[3(tr)^2+4(tr)^3+(tr)^4]/8. \tag{1}
$$
Since $C_*\ge B_*$, if $\lambda\ge0$ a lower bound on $\Delta(B_*)$ may replace $\Delta(q)$ on the right by dividing that entire right side by $1+t\lambda$. Thus a positive test excludes all sufficiently near maximizers, without assuming $C_*=B_*$.

## Proof

Work first with ordinary finite prefixes followed by any completion, passing to subsequential limits of all the displayed masses and credit counts. Ignore $O(n^3)$ repeated-endpoint credits at scale $n^4$. For each disjoint successful comparison (credited original, event), let $j$ count its exceptional endpoints and $S$ its number of endpoints in $A$ minus two. Write $\sum$ for integration against successful credit mass. The direction $g$ gives first variation
$$
 V=\sum[j-4e-\gamma(S+2-4a)]=\lambda q-\sum(1-j+\gamma S).
$$
We bound that last sum, retaining all signs.

**No exceptional endpoints.** Project the order to the core. Dropping witnesses does not hurt any retained credit and $1+\gamma S$ is nonnegative. Remove its $J$ internal originals and append them after all other events. The loss costs at most $(1+2\gamma)J/2$: every lost comparison uses at least one deleted pair, and an unordered pairing yields at most one comparison. Every remaining original crosses. Normalize each side to mass one separately. For cross holes of relative mass $d=D/z$, let $A',B'$ be the normalized internal-event integrals and $F'\ge0$ the fill debit (loss against full possible reward $1-d$ on cross fills) as in Junqi e5-cap/CAP.md (1)–(2). Then weighted reward is
$$
 (z^2-D^2)/2+K(A'+B')-z^2 F',\qquad
 K=(1+\gamma)zx^2=(1-\gamma)zy^2=\frac{2z^3}{x^2+y^2}\le z^2.
$$
On reweighting this same core to equal sides $1/2,1/2$, its score is $[(1-d^2)/2+A'+B'-F']/16$. The linear inequality in Junqi e6-joint/LINEAR.md (1) on this balanced cut gives $A'+B'-F'\le16F(1/2)-1/2+79d/3$ with $F(1/2)=1051/24576$ from BIPARTITE_OPTIMUM.md. Reweighting in finite approximants uses equal-sized clones within each side in the required ratio, playing consecutive pair blocks: disjoint successes lift, and comparisons with repeated projected endpoints contribute $o(1)$ for fixed positive limiting sides. Equivalently use the balanced marked law with the same conditional marks. Thus the core bound is $L+(1+2\gamma)J/2$. A better certified upper on $A'+B'-F'$ can be substituted in $L$.

**Exactly one exceptional endpoint.** Only $\gamma S$ matters. For an $XY$ original only $EX$ events have positive $S$, namely one. A root with original $Y$ degree $d_v$, after making contacts of mass $s$ in $X$, has killed at least $sd_v-D$ of the $XY$ originals: they lie in its contacted rectangle. If a prefix contact precedes some original births, credit is still bounded by the complement of this rectangle, since no original in the rectangle can be live. Integrating over $s\in[0,x]$ gives an upper for this class of
$$
 ex(z-D)-Px^2/2+exD=exz-Px^2/2.
$$
For $EY$ originals positive $S$ only occurs at $XX$ events, adding at most $Px^2/2$, exactly cancelling the displayed debit. For $EX$ originals the $XX,XY$ event weights are $2,1$, costing at most $T(x^2+z)$. For $J$ originals all root events cost at most $2e(x+y)J$. This proves the claimed one-root estimate without assuming common or disjoint hole profiles.

**At least two exceptional endpoints.** The coefficient $1-j+\gamma S$ is nonpositive. Each unordered pair of $EY$ originals contributes one prefix credit with $j=2,S=0$, leaving at least $P^2/2$ in the negative direction. This proves $V\ge\Delta(q)$.

**Variation.** Reweight vertices by $1+tg$. Rational cloning and continuity give a competitor lower bound integrating the old credits times the product of their four weights. Indeed a new witness before an old success would project to an old witness; append within-clone edges last. The symmetrized credit kernel on four uniform labels lies in $[0,1/8]$, since each of three pairings has at most one successful orientation and each yields four permutations out of 24, with factor $1/4$ converting ordered to unordered pairs. Each of the six quadratic terms loses at most $r^2/16$ since $\int g_+=\int g_-=r/2$. Bound the cubic and quartic terms absolutely using the same kernel bound. This proves (1). Marked limits may use the finite sampling transfer, or extend shortened prefix credits first.

## Rational consequences

* Junqi e5-profile/README.md §6 has $a=y=1/2$, $e=.02+.0049^2/.000847592$, $x=1/2-e$, $D=T=J=0$, $P=.2401-z$. The calculation gives $\Delta(B_*)>.0000272046$. With $t=1/250$, $C_*-q>6.05\cdot10^{-8}$. This includes any placement of holes with those masses in the same rows.
* A whole strip also works: $a=y=1/2$, $0\le e\le .0484$, $h\ge.24007$, $D\le5\cdot10^{-7}$, $T\le10^{-4}$, $J\le10^{-6}$. Here $P\ge(h-z-T-J-e^2/4)_+$ by Mantel inside $E$. With $t=1/2000$, $C_*-q>1.86\cdot10^{-9}$. Thus a sufficiently near maximizer fails at least one stated test for every such balanced partition.

For both checks $\gamma\ge 2e$ by substitution, so $r=2x(e+\gamma/2)$. The checker below bounds $x,z$ from above at the left endpoint, $\gamma$ from above and its denominator from below at the right endpoint; in $L$ it drops $-D^2/2$. The final denominator $1+t$ is conservative since $0\le\lambda\le1$ here and the numerators are positive. References are to workstreams/junqi at 7c808e7.

```python
from fractions import Fraction as F
B=F(".0437272942214410")
C=16*F(1051,24576)-F(1,2)
def test(l,u,h,D,T,J,exact=False):
    y=F(1,2)
    m=y-u
    x=y-l
    z=x*y
    w=m*m+y*y
    g=(y*y-m*m)/w
    P=max(0,h-z-T-J-(0 if exact else u*u/4))
    L=z*z/2+2*z**3*C/w+F(158,3)*z*z*D/w
    Delta=(1-4*u)*B+P*P/2-L-g*(u*x*z+T*(x*x+z))-((1+2*g)/2+2*g*u*(x+y))*J
    r=2*x*(u+g*y)
    assert u-g*y<=0
    assert 0<=g<=F(1,2)
    t=F(1,250) if exact else F(1,2000)
    v=t*r
    loss=(t*Delta-(3*v**2+4*v**3+v**4)/8)/(1+t)
    return Delta,loss
e=F('.02')+F('.0049')**2/F('.000847592')
d,gap=test(e,e,F('.2401'),0,0,0,True)
assert d>F('.0000272046') and gap>F('0.0000000605')
print('two-patch: Delta, gap',float(d),float(gap))
boxes=[test(F(i,100000),F(i+1,100000),F('.24007'),F('.0000005'),F('.0001'),F('.000001')) for i in range(4840)]
mg=tuple(map(min,zip(*boxes)))
print('box: Delta, gap',*map(float,mg))
assert mg[0]>F('.00000524') and mg[1]>F('.00000000186')
```
