# L06 and H15 · A clipped degree in the pivot inequality

Write $a=\alpha_*$, $b=1-a$, $s=D_*$ for minimum unordered
edit to the prescribed spanning biclique on an atomless extension,
$f$ for original degree, $K$ for the adjacency operator of the
triangle-free prefix kernel, and $h=\int f/2$.

**Theorem.** With $H=.1997$,
$$
 h\ge H\quad\Longrightarrow\quad
 s+\tfrac85(h-H)
 \le\frac{106835393781993604242846257}{723877219515292440000000000}
 <.147588.                                                     \tag{1}
$$
Consequently the full closed annulus $s\ge.147588$ has limiting
score at most $.043725083654649687$, by the
[low-density bound](../../e6-chain/levels/README.md).
The same upper holds when $s+\tfrac85(h-H)\ge.147588$.
This strengthens both the radius $.152176$ and the density
coefficient $1$ of [the previous test](../continuation/COVER.md).
In each Focus row a necessary condition is $s<.082996$.
The edit inequality also holds on finite equal-block blow-ups at
the fractional target. No chronological or extremality hypothesis
is needed in (1).

### Pivots and both orientations

For $0\le k<1$ set $\theta=.485$,
$\phi(x)=x-k(x-\theta)_+$. For any $d$ the function
$K\phi(f)-f\phi(f)+d(f-2h)$ integrates to zero. Choose an
almost-everywhere admissible pivot where it is nonnegative.
Write $p$ for its degree and $T=Kf$ at that point. The two
affine majorants of the clipped function give
$$
 T\ge U,\qquad (1-k)T+k\theta p\ge U,\qquad
 U=p\phi(p)-d(p-2h).                                         \tag{2}
$$
They concern **one** pivot. For $k>0$ the second inequality raises the
required $T$ when $U>\theta p$, while the first is unchanged
from the old test for $p\le\theta$.

Its neighborhood, formed by sampling the pivot adjacency
probability at each vertex with an extra uniform coordinate,
is independent by triangle-freeness. The mass is $p$ and the
crossing mass is $T$. For $P=\|f\|_\infty$ the complement of
each such neighborhood meets every edge, so
$h\le P(1-p)$ for almost every pivot. Taking $p$ approaching $P$
gives $h\le P(1-P)$, and $P<.725=M$ if $h\ge H$.
Thus $T\le\min(h,Mp,p(1-p))$.

If $a\le p\le b$, take a uniform fraction $a/p$ of the
neighborhood. If $p\ge b$, take fraction $b/p$. In either case
the crossing mass is the chosen fraction times $T$.
Alternatively for $p\le a$ take mass $b$ within its complement,
or for $a\le p\le b$ take mass $a$ there. With the corresponding
complement fraction $v$, the crossing mass is
$vT+2v(1-v)(h-T)$. Each construction uses a fresh uniform
coordinate. Their cut costs bound the infimum from above.

### Closed interval arithmetic

Let $\Delta=h-H\ge0$ and use $a_-=.432584$, $a_+=.432585$,
$b_-=1-a_+$, $b_+=1-a_-$ from the
[split enclosure](../../effective-local-radius/curvature_certificate.json).
Intersect the degree mesh with the three closed ranges
$[0,a_+]$, $[a_-,b_+]$, $[b_-,M]$, corresponding respectively
to $p\le a$, $a\le p\le b$, $p\ge b$. On each intersection
$[l,r]$ put $u=l\phi(l)-d(r-2H)$. Monotonicity of $p\phi(p)$
gives both lower lines $T\ge I+J\Delta$ from
$$
 (I,J)=(u,2d),\qquad ((u-k\theta r)/(1-k),2d/(1-k)).
$$
Since $J>1$, discard only when $I>\min(H,Mr,r(1-l))$
for some line. Otherwise use $0\le\Delta\le1/4-H$ intersected
with the upper bounds
$$
 (H-I)/(J-1),\qquad (Mr-I)/J,\qquad (r(1-l)-I)/J
$$
from each line.

Every available crossing construction gives a lower bound
$cT+Bh$ with $c>0$. For a fraction of the neighborhood take
$c=a_-/r$ or $b_-/r$ and $B=0$. For a fraction of its complement
of target mass in $[t_-,t_+]$, put
$w=t_-/(1-l)$ and $W=\min(1,t_+/(1-r))$. The verifier checks
$1/2<w\le W$. Since $w\le v\le W$ and $h-T\ge0$, one can use
$B=2W(1-W)$, $c=w-B$. The resulting edit upper for
$s+\gamma\Delta$ is the minimum of the affine expressions
$$
 H+a_+b_--2(cI+BH)+[1+\gamma-2(cJ+B)]\Delta .
$$
Its maximum is bounded at the two endpoints and pairwise line
intersections, or at the monotone endpoint when all slopes have
the same weak sign. The optimization variable here is the exact
continuous density increment. No sampled-density inference is used.

### Replay

Run `python3 -BS pivot.py` and compare with [pivot.log](pivot.log).
The script verifies all rows of [pivot_optimization.csv](pivot_optimization.csv).
The default run never writes the table. The coarse trials use
$d=.80,.805,\ldots,.88$ and 1450 equal closed degree intervals
on $[0,M]$. For $(k,\gamma)=(0,1)$ the best coarse trial uses
$d=.835$ and the 14500-piece replay reproduces the old fraction.
For $(k,\gamma)=(.2,1.6)$ the best coarse trial uses $d=.80$.
Here the fine mesh uses 250, 10000, 1200, 4000, 2150 pieces
on successive intervals with endpoints
$0,.25,.35,.47,.51,.725$. The 15255 retained intersections
give (1). The table records the largest certified upper in each
trial, a corresponding $\Delta$, orientation number (0,1,2 in
the order above), and degree interval. The extremal entry is
an upper bound and need not be realizable. No optimality of the
probe or of $d$ over a continuum is claimed.
