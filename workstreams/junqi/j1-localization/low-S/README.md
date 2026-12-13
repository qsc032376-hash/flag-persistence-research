# Sharp edit upper at low second moment

Use unordered mass throughout. Fix $.43258\le a\le.43259$, $b=1-a$,
and write $D_a$ for minimum edit to a spanning biclique with one part
of mass $a$ in the atomless blow-up. For a triangle-free graph or
graphon of edge mass $h$, put $Q=\int f^2$ for degree $f$ and
$S=Q/h=1-\sigma/h$.

**Theorem.** For every $h\ge.24$ and $4h\le S\le2\sqrt h$,
the exact supremum at fixed $h,S$ is

$$
                      D_a\le h+ab-aS .
$$

Consequently the density-only upper $h+ab-4ah$ of
[the companion proof](../envelope/README.md) improves by exactly
$a(S-4h)$ on this whole range. Here $S\ge4h$ is automatic by Jensen.
No hypothesis on the chronological order or on the score is used.

**Attainment.** Take two classes of mass $u=2h/S$ each, put density
$S^2/(4h)$ across them, and leave the rest isolated. The stated range
gives $2u\le1$, valid density, and $u\ge\sqrt h>a$. Every nonisolated
vertex has degree $S/2$, giving the prescribed moments. The maximum
crossing mass of a target cut is $aS/2$, attained within one class.
Since edit equals $h+ab$ minus twice the crossing mass, this suffices.
At $S=4h$ this is the balanced constant-density construction, and at
$S=2\sqrt h$ it is a balanced complete biclique with isolates. In the
notation of the companion proof the latter has $X=Y=\sqrt h$ and
$aY=aS/2$. Its small-defect hypothesis
$(h-ab)_++\sigma\le.00215$ forces $S^2>4h$, so neither the boundary
nor any smaller $S$ is covered by that hypothesis.

## Proof of the upper bound

Work on a finite graph with equal vertex blocks. Use a maximum cut of
side masses $p\le r=1-p$, crossing mass $H=h-i$, total internal mass
$i$, and missing mass $m=pr-H$. Write $g,j$ for crossing and internal
degrees. The following facts are also proved in the companion proof.

* A maximum-degree neighborhood of mass $v$ is independent. The
  degree sum on its complement gives $h+i'\le v(1-v)$, where $i'$
  is the internal mass for that cut. Thus $i\le1/4-h\le.01$,
  $H\ge 2h-1/4\ge.23$, and $m\le.02$.
* A single vertex flip gives $j\le g$. For each internal edge $xy$
  on a side opposite mass $w$, the crossing neighbor sets are
  disjoint, so $g_x+g_y\le w$. On that side
  $\int(w-g)j\ge w I$ for internal mass $I$, or more sharply
  $2I\le m$. Indeed $(w-g_x)/g_x+(w-g_y)/g_y\ge2$ and summing
  uses $j/g\le1$ (take zero at $g=0$). Hence $i\le m$ and
  $pr\ge h$, so $r\le.6$.
* The rectangle of internal neighbors times crossing neighbors of
  either endpoint is entirely missing by triangle-freeness. The
  two rectangles are disjoint, so $g_xj_x+g_yj_y\le m$. Thus
  $j_x+j_y\le\sqrt{2m}\le.2$.

Write $C$ for the largest target crossing mass. If $p\le a$, take
the top $b$ mass by crossing degree on the $r$ side for the larger
target part. This gives $C\ge bH/r\ge b\cdot.23/.6>a/2\ge aS/2$.
If $a\le p\le2H/S$, take the top $a$ mass on the $p$ side to get
$C\ge aH/p\ge aS/2$.

It remains to treat $p>2H/S$. Since $(2h-1/4)/\sqrt h$ is increasing,

$$
 p>2H/S\ge H/\sqrt h\ge.23/\sqrt{.24}>.23/.49 .
$$

Hence $r<R=.531$ and $H> aR$. On either side $Z$ take the fraction
$ag_x/H$ of each vertex block $x\in Z$ into the smaller target part,
nothing on the opposite side. This is feasible by $g_x\le r$ and
has total mass $a$. Let $E_Z$ denote the unordered internal edges
of $Z$. Counting crossing and then internal contributions gives

$$
 C\ge \frac aH\left[
   \int_Z(g^2+gj)-\frac{2a}{H}\int_{E_Z}g_xg_y\right].
$$

In the sum over both sides the discrepancy between the two brackets
combined and $Q$ is the integral over internal edges of

$$
 g_x+g_y+j_x+j_y+\frac{2a}{H}g_xg_y .
$$

If $g_x,g_y\ge d=.14$, the rectangle inequality bounds this by
$R+.02/d+(2a/.23)R^2/4$. Otherwise $g_xg_y\le d(R-d)$, giving
$R+.2+(2a/.23)d(R-d)$. Both are strictly below $.96\le S$. Thus
$2C\ge(a/H)(Q-Si)=aS$ as required. This accounts for originals
inside both parts of the maximum cut.

## Finite and limiting interpretation

At integral $an$ a fractional selector can be rounded without losing
crossing. Move two fractional coordinates in opposite directions,
fixing their sum. The crossing objective restricted to that segment
is convex, since the coefficient of their product is nonpositive and
vertex blocks have zero diagonal. Move to the better endpoint and
iterate. For nonintegral $an$ round the last coordinate to nearest,
adding at most $1/(2n)$ to the edit upper. For graphons pass to
triangle-free finite samples as in the
[companion proof, §4](../envelope/README.md#4-sharpness-and-limits).
At domain boundaries one can take subsequential limits of
$p,r,H,m$ before the tests. In particular if $p=2H/S$ the top-set
estimate holds by continuity, and if $p>2H/S$ the strict selector
bounds persist. The same sampling gives asymptotic attainment.
Run **python3 -BS verify.py** to reproduce [the rational checks](replay.log).
