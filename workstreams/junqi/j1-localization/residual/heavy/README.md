# Q2–Q3 · A stronger annulus by keeping the deletion orientation

**Analytical theorem with rational interval verification.** Let the designated
original graph be triangle-free, $h\ge.1945$, $s=D_*$ its actual edit to
the prescribed biclique split $\alpha=\alpha_*$, and
$\sigma=h-\int f^2$ for the original normalized degree $f$. Use unordered
masses and the post-insertion designated score $q$ from [J1.3](../../ANNULI.md).
For every chronological completion,
$$
 \boxed{\ \sigma\le s^2/5\quad\Longrightarrow\quad
          q\le B_*-.005s^2+\frac1{8n^2}.\ }                       \tag{1}
$$
Here $s$ uses the fractional target in a finite graph. In the limiting
theorem remove $1/(8n^2)$. Either version holds with any $0\le\rho\le s$
in place of $s$ in both occurrences. In particular one may use nearest
integer target edit less $1/(2n)$, clipped at zero, by nesting and pair
rounding as in [J1.2](../../LOCALIZATION.md).

This gives a uniform gap $.005\rho^2$ on $s\ge\rho>0$ if $\sigma\le s^2/5$.
For example, put $x=.39$, $y=.609$, $e=.001$ and use $K_{x,y}$ with
isolates of mass $e$. Its $\sigma=xy e$ lies strictly between $s^2/9$
and $s^2/5$ by the exact edit calculation in [the tests](examples.py).
A second example there deletes a binary rectangle, with neither side
isolated. Thus the extension applies to realized graphs in the residual
region. This is a sufficient test. In particular it does not cover the
$.48,.50,.02$ isolate example.

## 1. Fixed cut, heavy vertices and the two moments

Choose an integral free-size minimum-discrepancy cut of smaller mass $p$,
larger mass $q_0=1-p$. Let $i_A,i_B$ be internal original masses, $H$
the cross omissions, $E=H+i_A+i_B$. At each vertex let $m$ denote
cross-missing degree, $j$ internal-original degree and $d=m+j$.
All are in whole-graph units. A single flip gives $d\le1/2$. Write
$g(t)=t(1-t)$. Direct expansion of the degrees gives the signed budget
$$
 \begin{aligned}
 h&=g(p)-E+2(i_A+i_B),\\
 \sigma&=E-\int (m-j)^2-4(q_0 i_A+p i_B),\\
 V&=\int f^2-4h^2=h-4h^2-\sigma.                              \tag{2}
 \end{aligned}
$$
Indeed the two full degrees are $q_0-m+j$ and $p-m+j$ on the two
sides. In particular
$$
 h\le g(p)-E+(E-\sigma)/(2p) \quad(p>0).
$$
There is an equivalent parity budget $\sigma=E-\int d^2+4T$ where
$T$ is the mass of triangles in the mismatch graph. In fact
$T=\int mj-q_0 i_A-p i_B$. To see this, the only mismatch triangles
have one internal original edge and two holes. On such an edge the
union of endpoint hole sets is the entire opposite side, so their
overlap is exactly the sum of the two sizes less that side mass.
Thus (2) retains the joint internal-hole terms without independent
claims on the same triples.

By the pivot and parity inequalities of [J1.2](../../LOCALIZATION.md),
$E\le3\sigma$, $\sigma\ge E/2-4E^2$. In (1) we have
$s\le1/4,\ \sigma\le1/80$ and hence
$$
 E\le U(\sigma)=\frac{1-\sqrt{1-64\sigma}}{16}.
$$
Uniformly on $0\le\sigma\le d_0$, start with
$p\ge l=1/2-\sqrt{1/4-.1945+U(d_0)}>0$ from $g(p)\ge h-E$.
Whenever $p\ge l$, $0<l\le1/2$, (2) implies
$$
 g(p)\ge .1945-\max\{0,(U(d_0)-d_0)/(2l)-U(d_0)\}.             \tag{3}
$$
The correction is increasing in $E$ at fixed $\sigma$. After replacing
$E$ by $U(\sigma)$ it is convex in $\sigma$, hence maximized at
$0$ or $d_0$. This is important when only an upper bound on $\sigma$
is known. Iterate (3). Necessarily
$s\le E+g(|p-\alpha|)$ by nesting. The [rational tests](verify.py)
give $s<.152$ and $p>.262$.

For a threshold $0<K<1/2$, successively delete any vertex of this
one coloring with remaining mismatch degree $m_i\ge K$ (here $m_i$ includes internal
originals). Stop when there is no such vertex. The chronological
history itself is unchanged. Let $e$ be deleted mass, $c=1-e$, $D$
remaining mismatch mass and $X=D+Ke$. For each deleted vertex charge
only the defects with both other vertices still present at its deletion.
Exactly as in [J1.3 §1](../../ANNULI.md), with $i=0,\dots,ne-1$,
$$
 \begin{aligned}
 E&=D+\sum_i m_i/n,\qquad X\le E,\\
 \sigma&\ge(1-K-2e-2D/K)D
           +\frac1n\sum_i m_i(1-(2i+1)/n-m_i).                 \tag{4}
 \end{aligned}
$$
For clarity, the core contributes at least $(c-K)D-2D^2/K$ by the
parity formula and $(K-d_u)(K-d_v)\ge0$ on its mismatches. The
neighborhood of the deleted vertex on the remaining labels differs
from the original coloring, up to complement, on mass $m_i$. Its
one-edge triple contribution before the $1/n$ factor is at least
$m_i(1-(i+1)/n-m_i)-D-\sum_{j>i}m_j/n$, by the triangle inequality
and independence of the neighborhood. Summing gives (4). Thus no
ordinary triple is assigned to a second exceptional label.

Equation (4) permits varying the threshold. For the following certificate
take $K=.1$. For $d_0\ge\sigma$ in a surviving interval let
$$
 A_0=1-K-2U(d_0)/K,\qquad A_{j+1}=1-K-2d_0/(KA_j).
$$
The verifier checks $A_0>1/2$. Since $e\le U(d_0)/K$, the function
$m(1-2e-m)$ on $[K,1/2]$ has minimum at $K$. By (4) this gives
$\sigma\ge (1-K-2X/K)X$, so $\sigma\ge A_0 X$ and inductively
$\sigma\ge A_j X$. Define $A=A_6$, $Z=d_0/A$, $e_0=Z/K$.
In particular $X\le Z$ and $e\le e_0<.06$. Retain the stronger form
$$
             AD+\frac1n\sum_i m_i(1-2e_0-m_i)\le\sigma .         \tag{5}
$$
Both remaining sides have mass $>.262-.06>2K$. A retained internal
edge would have a common neighbor across the retained cut, impossible.
Thus the core is genuinely bipartite, and $D$ counts only cross holes.
Its smaller normalized split $a$ satisfies $a\ge(.262-e)/(1-e)>.21$.
Write $b=1-a$, $c_0=1-e_0$. In core units $D/c^2\le Z/c_0^2<.007$
and both missing degrees are bounded by $K/c<.107$. These are absolute
degrees in the unit core, not fractions of an opposite side.

## 2. A joint one-root cap and exact finite overlap accounting

Project the actual completion onto the core. Any retained successful
comparison stays successful under projection. Each deleted label
separately has normalized original degrees $u,v$ into core sides
$A,B$ of normalized sizes $a,b$. Then $uv\le D/c^2$ by
triangle-freeness. Its contribution against three retained labels
is at most $c^3/n$ times
$$
 W(u,v)= ab+\frac{b^2-a^2}{2}(v-u)
             -\frac{u^3+v^3}{3}+D/c^2.                         \tag{6}
$$
Indeed three $A$ labels yield at most $a^2u/2-u^3/3$ by the count
of original spokes less two in a full star. Three $B$ labels give
the transpose. Four distinct labels have at most two disjoint
successes, and only one on a full star, by [J1.3 §2](../../ANNULI.md).
For two $A$ labels and one $B$ this gives at most $a^2b$ less
$\tfrac12\int_{N_B}d_A^2$, where $N_B$ is the root's neighborhood on
$B$ and $d_A$ is retained crossing degree in core units. The discount
is at least $a^2v/2-aD/c^2$ by expanding the square. The transpose
discount is at least $b^2u/2-bD/c^2$. Adding proves (6). In particular
the star counts centered at opposite singletons use disjoint types of
triples. The two omission allowances sum to one copy of $D/c^2$
per normalized root and are multiplied by deleted mass in the score.

Here is the finite justification of the cubic measure in (6). Integrate
the nonnegative counting bounds on ordered retained triples with factor
$1/6$, allowing repetitions. On three distinct retained labels this
already gives the required disjoint comparison bound. For a retained
pair $x,y$ the triples $xxy$ and $xyy$ each have weight $1/2$ in
count units. Each bound on them is at least one whenever the root
and the pair support any comparison. For mixed pairs it is two less
at most one, and for same-side pairs at least one spoke must be
original, so the spoke count less two on a full star is at least one.
The second of three event edges can credit the first, but the third
closes their triangle, so at most one comparison with three distinct
labels must be covered. This verifies the estimate including the
three-label overlaps.

Let $k=ne$, $m=nc$, where $m\ge2$ by $h\ge.1945$ and $e<.06$.
After the preceding allocation, all other comparisons involving both
types of labels are bounded by
$$
 2\binom{k}{2}\binom m2+\binom{k}{2}m+km+2\binom k3m
 \ \le\ k^2m^2/2+k^3m/3 .
$$
These terms cover two labels of each type, two deleted and one retained,
a diagonal on a mixed pair, and three deleted and one retained,
respectively. The first three terms use $m\ge2$. Entirely deleted
comparisons cost at most $k^4/12$ by the finite count in J1.3.
The total allowance for these remaining comparisons is therefore
$(1-c^4)/12-e c^3/3$ after normalization.

Apply [the capped chronology estimate](CLOCKS.md), with coefficient
$C(a)$ bounded by a rational on each split interval. For each deleted
root let $W_i^+\le1/3$ upper bound (6). The result is
$$
 B_*-q+\frac1{8n^2}
 \ \ge\ c^4[B_*-F(a)]-C(a)D-\frac1n\sum_i
       \left[.15843-c_0^3(1/3-W_i^+)\right].                   \tag{7}
$$
Here the core price $c^2 C(a)D$ was rounded up, the rank correction
is at most $c^2/(8n^2)$ and
$(1-c^4)(1/12-B_*)\le.15843e$.

## 3. The orientation-dependent edit debit

Set $t=|a-\alpha|$. The core cut extends by fractional membership $a$
on deleted labels to a split of size $a$. Its discrepancy is at most
$D+(1-a)e$, since for two fractional labels both $2ab$ and $a^2+b^2$
are at most $b$. Distance to the prescribed family is 1-Lipschitz,
so
$$
                   |s-g(t)|\le D+(1-a)e .                       \tag{8}
$$
For $t\ge e_0$ improve the upper direction. Let $\beta_i=1$ if the
deleted vertex belonged to the original color extending $A$, zero
otherwise. The original size of this color is
$a+\sum_i(\beta_i-a)/n$, even if it was originally the larger color.
It stays on the same side of $\alpha$ as $a$. Nesting and the tangent
to $g$ now give
$$
 s-g(t)\le D+\frac1n\sum_i
 \underbrace{\left[m_i+(1-2t)\operatorname{sign}(a-\alpha)
                                  (\beta_i-a)\right]}_{L_i}.    \tag{9}
$$
Some of these prices are negative. They are retained in the test.
If $t<e_0$ we may always take $L_i=1-a$ from (8).
The same orientation controls (6). For $\beta_i=1$, $v\ge b-m_i/c$,
while for $\beta_i=0$, $u\ge a-m_i/c$. Each follows because at
deletion *all* final retained neighbors and nonneighbors were still
present. Bounds on $W_i^+$ and $L_i$ must therefore use the same
orientation and mismatch interval.

## 4. Fixed rational certificate

Run **python3 -BS verify.py** with standard Python 3.10 or later.
It computes all chronology prices from scratch before the following
closed-cell test. Write $\alpha\in[l_*,u_*]=[.432584,.432585]$.
Use $s\in[l_s,u_s]$ of width $1/500$ covering $[0,1/4]$ with
$d_0=u_s^2/5$. Use eight steps of (3), and the exclusion there, to
discard intervals starting at $.152$ or higher. All square roots
used in a lower or upper bound are respectively rounded down or up
on the grid $10^{-8}$. In each surviving interval the preceding
bounds on $A,Z,e_0,c_0$ are checked explicitly.

Use core intervals $a\in[l,u]$ of width $1/200$ in $[.21,.5]$.
Bound $t$ by $t_0=\max(0,l_*-u,l-u_*)$ and
$t_1=\max(u_*-l,u-l_*)$. Skip only if (8) fails, using
$D+(1-a)e\le(1-l)Z/K$. As in [J1.3 §3](../../ANNULI.md),
$B_*-F(a)\ge r\,g(t)^2$, with
$$
 r=\max\{.23489,\ r_0/(1-t_0)^2\},\quad
 r_0=\begin{cases}.23367&u\le l_*,\\ .23489-.345t_1&u>l_*.\end{cases}
$$
The interval crossing the enclosure of $\alpha$ uses $t_0=0$.
In (9) use the upper endpoint $L^+$, selecting the upper factor
$1-2t_0$ for positive products and $1-2t_1$ for negative ones.
Use (8) throughout the cell if $t_0<e_0$.

For each $\beta\in\{0,1\}$ and $m_i\in[m_0,m_1]$ of width $1/40$
in $[.1,.5]$, put $d_+=1-2l$, $d_-=1-2u$, $M=Z/c_0^2$.
The maximum of $\phi(v)=d_+v/2-v^3/3$ on $v\ge0$ is
$d_+\sqrt{d_+/2}/3$. For $\beta=1$ restrict to
$v\ge\max(0,1-u-m_1/c_0)$, evaluating at this endpoint if it is
above the maximizer. For $\beta=0$ write $w=\max(0,l-m_1/c_0)$.
If $w>0$ cap the maximum also by $d_+M/(2w)$ since $uv\le M$
(here $u$ in $uv$ denotes the root degree). In the latter orientation
subtract $d_-w/2+w^3/3$. Adding $g(u)+M$ with $u$ now the split
interval endpoint gives $W^+$ in (7). Verify $W^+\le1/3$.

Finally $g(t)^2\ge s^2-2s(s-g(t))$. Apply (9), multiply by
$c^4r$ and use $c^4\ge1-4e$ on the leading term. A root pays
at most
$$
 \lambda=.15843-c_0^3(1/3-W^+)
       +2r\max\{u_s L^+,l_s c_0^4 L^+\}+4u_s^2r.
$$
The second argument is necessary for a negative $L^+$.
Set $J=\min_{j=0,1}m_j(1-m_j-2e_0)$ on this mismatch interval.
By concavity $J$ is a lower bound for the corresponding root fee
in (5). The overall price is positive from the ordinary term, so
a negative numerator needs no payment. Thus (7) gives the following lower coefficient of $s^2$
after applying the **single** budget (5),
$$
 r-\frac15\max\left\{
 \frac{C^++2u_s r}{A},\
 \max_{\beta,[m_0,m_1]}\frac{\lambda}{J}
 \right\}.
$$
Here $C^+$ is the [certified chronology price](CLOCKS.md). All 707
surviving cells pass. The minimum rounded down at $10^{-8}$ is
$.00567604$, proving (1). There is no division by $s$.

For limits satisfying only the limiting hypotheses take a subsequence
approaching the score limsup. Select converging scalar parameters of
the fixed cut. The bounds on the split and the projection mass have
strict slack, so the bipartite-core argument works eventually. In
particular one can pass (4) at fixed $K$ before the numerical tests.
The bounded deletion measures on mismatch, color and the two root
degrees admit subsequential weak limits, with the same support
inequalities. In (6)–(9) take limits of the polynomial inequalities
first, using the actual color mass in the nesting bound before
taking a tangent. Apply the closed intervals to these limits, which
also covers equality on the edit, moment and tangent boundaries.

## 5. Dependencies and scope

The pinned Junqi tree is [e02bfea](https://github.com/qsc032376-hash/flag-persistence-research/tree/e02bfead6f00f03b0db98f5f36fe38df9dcf72a4/workstreams/junqi/j1-localization),
including the original [0c4998d](https://github.com/qsc032376-hash/flag-persistence-research/commit/0c4998d7e813ea428617aa60ba1e0bfcc24ddd91)
J1.2 and J1.3 analysis and the [7c808e7 comparison input](https://github.com/qsc032376-hash/flag-persistence-research/commit/7c808e7b14b8a871d38a402dc5da35abd0d16cc6).
We use the split profile and curvature, parity, pooled rank identity
and elementary cut geometry. The chronology certificate derives
its own smaller error under caps. The tests use exact rational arithmetic.
[The log](replay.log) records the interval and example runs. Continuous
inequalities are analytical, without a proof-assistant claim.

The following comparisons from PR 17 were consulted. None is used
to infer that arbitrary benchmark contenders satisfy stationarity.

* [Sharp cubic profile](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/support/SHARP_CUBIC_PROFILE.md)
  requires the indicated split window and either both two-percent caps
  or full graphon support. The absolute $.107$ cap here does not give
  either property.
* [Mixed support](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/support/MIXED_SUPPORT.md)
  also uses two support caps and an additional weighted deficit bound.
  Equation (2) concerns actual binary discrepancies in a finite cut
  and retains the internal-hole overlap.
* [Root tail](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/variation/ROOT_TAIL.md)
  uses near-unrestricted optimality for its variational conclusion.
  Only the elementary star count is adapted here. Equations (6)–(9)
  are direct bounds on a fixed actual history.

## 6. Reproduction and nonempty extension

Run from this directory with standard Python and assertions enabled.

~~~
(python3 -BS verify.py && python3 -BS examples.py) | diff -u replay.log -
~~~

The first script computes the coefficient table and checks every
remaining interval in (1). The second is a separate regression.
For binary weighted step graphs it checks (2) and the mismatch
triangle identity on every block coloring. For the prescribed target
$.432584$ it maximizes crossing with at most one split block. This
suffices since moving mass in opposite directions on two split
independent blocks gives a convex crossing objective. Free edit
minimization uses whole blocks by coordinatewise concavity. Nesting
allows $10^{-6}$ in target edit for the true $\alpha$. The second
script also enumerates all orders, triangle-free prefix breaks,
choices of root and bipartite core cuts on three and four labels,
checking the full finite count behind (6). Those regressions are
separate from the general proof.

Three examples even satisfy $.18s^2<\sigma<s^2/5$, all with
$h>.1945$, $V>4\cdot10^{-11}$ and $\sigma<.040900$.

* A complete $.39,.6087$ biclique with $.0013$ isolates.
* The same biclique with its isolate mass replaced by a disjoint
  five-cycle of equal independent classes of mass $.00026$. All
  consecutive classes have complete cross edges. These prefixes
  are genuinely nonbipartite.
* A complete $.39,.61$ biclique with a missing $.0015$ by $.30$
  rectangle. The mismatch graph in the indicated coloring has
  mass $.00045$ and degree-square integral $.00045(.3015)$,
  giving $\sigma=.00045(.6985)$ exactly.

These are rational weighted graphs realized by finite blow-ups.
The strict inequalities persist on small rational block-size
perturbations by continuity. The $.48,.50,.02$ benchmark is tested
as an explicit case outside (1). On any positive-distance annulus
the remaining structural range for this test at $h\ge.1945$ is
$\sigma>s^2/5$. No sufficiency for realizing its moment triples or
attaining any score in this range is asserted.
