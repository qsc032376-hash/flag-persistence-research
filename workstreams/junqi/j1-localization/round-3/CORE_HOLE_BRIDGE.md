# M05 · Holes and attachments on the same retained graph

Throughout, $C$ is any induced bipartite set, with whole-space masses
$u\le v$, $c=u+v$, $e=1-c$, original edge mass $H$, holes $D=uv-H$
and minimum induced degree at least $d$. The holes here belong to this
cut and can differ from the chart coordinate. Write $m$ for a core
vertex's missing degree, $g$ for its induced degree, $j=f-g$ there,
$X=\int_C j$ and $I$ for external internal edge mass. Then
$$
 h=H+X+I,\quad 0\le I\le e^2/4,\qquad
 E_{2,C}=\int_C m^2-cD^2/(uv).
$$
Use positive sides. Centered moment in renormalized units is
$E_{2,C}/c^3$. Define $t_z$ to be the full mass of neighbors in $C$
of each external label and $G_z$ the integral of $g$ over those
neighbors (weight the incidence by the original kernel).

**Shared triple budget.** With $\sigma=h-\int f^2$, one has
$$
 2dD\ \le\ cD-\int_C m^2
 \ \le\ \sigma-\int_{C^c}\big[H+t_z(c-t_z)-2G_z\big]\,dz .     \tag{1}
$$
Indeed $\int_C m^2\le (u+v-2d)D$. The middle quantity equals
$cH-\int_C g^2$, the one-edge triples entirely inside. With one
fixed outside label, a core edge avoiding its neighbors has mass
$H-G_z$. A unique spoke and no core edge has mass
$t_z(c-t_z)-G_z$. The two counts use independence of its neighbor
set in the original graph. Contributions from two or three outside
labels are nonnegative. The integrand is at least
$[H-(v-u)t_z-t_z^2]_+$. Thus the same low contacts that allow
peeling can consume a positive part of the triple budget.
The graphon formulas also follow directly by integration with
independent pair marks.

**Variance and tail budget.** Let $S$ be the partition into the two
sides and the outside. For $P$ denoting conditional averaging on $S$,
$$
 \sqrt{E_{2,C}}\le
 \sqrt{V-\|Pf-2h\|_2^2}
 +\sqrt{eX-\sum_{L\subset C}(\int_L j)^2/|L|}.
                                                               \tag{2}
$$
Sum over the two side cells only. Indeed the centered missing degree
on the core is $-(1-P)f+(1-P)j$ there. Apply the triangle inequality
and $0\le j\le e$. No independence of internal and external degrees
is required. For thresholds $T_u>D/u,T_v>D/v$, the masses $b_u,b_v$
of vertices on the two sides with $m>T_u,T_v$ satisfy
$$
 \sum_{\ell=u,v}\frac{\ell b_\ell}{\ell-b_\ell}
   (T_\ell-D/\ell)^2\le E_{2,C}
 \le(c-2d)D-cD^2/(uv).
$$
This is Cauchy on each tail and complement, using centering on each
side. Together with $D\le\sigma/(2d)$ for $d>0$, these hold on the
[.6175 anchored extension](../refinement/EXTENSION.md) with $d=.276c$
in the limit, giving $D\le\sigma/(.552c)$. They provide direct inputs
to [tail removal](TAIL_CONTACT.md) after normalization, without asserting
that every such core passes a contact test.

## Denser regime including all three Focus rows

**Theorem.** For $h\ge.24007$ in the limit, there is an induced bipartite
set of mass **at least .953** containing the terminal graph of any fixed
$10/29$ peeling. Its relative minimum degree is at least $.278$.
No score assumption is used.

Here are finite details with slack. Put $m_0=10/29$, $k=1-2m_0$,
$H_0=.240069$ and suppose $h-1/n\ge H_0$, $n\ge10^6$.
The terminal graph is bipartite by the
[template estimate](../refinement/CORE_OPTIMIZATION.md), since
$\max(m_0/2,1-4m_0+5m_0^2)<H_0$ also rules out emptiness.
If its mass $r$ already reaches $R=.953$ stop. Otherwise write
$u_0\le v_0$ for its sides. By [slack accounting](REVERSE_PEELING_STABILITY.md),
$$
 (v_0-r/2)^2+D_0\le d(r)=m_0/2+kr^2/4-H_0,\qquad r>.933 .
$$
On this interval $r/2-\sqrt{d(r)}$ decreases, since
$kr/2>\sqrt{d(r)}$ (square, or use $d(R)<.00281$).
Hence $u_0>.4234$, $v_0<.5296$ and $D_0<.00281$.

Until reaching $R$, admit any outside vertex of degree **greater**
than $\eta=.265$ into the current set, measured in whole-space units.
Restored mass $g<R-r<.020$. Each admission meets the initial set.
If it meets both sides, each contact mass is at most
$U=.5296-m_0(.933)$ by triangle-freeness and initial minimum degree.
Their product is at most $D_0$ and their sum at most $U+D_0/U$
by multiplying the two nonnegative differences from $U$. Even with
$g$ added this is below $\eta$. Thus the initial side seen is unique.
If an admission also sees a restored label on the other side, that
label sees more than $\eta$ mass on the first side by induction.
The new admission sees more than $\eta-g_2$ there for $g_2$ mass
restored on the second. Since $v_0+g<R-u_0<2\eta$, these neighborhoods
intersect, an impossibility. Thus the coloring extends.

At premature termination with current mass $w\in[.933,R)$, Mantel
on the two parts and the stopping condition give
$$
 h\le w^2/4+\eta(1-w)+(1-w)^2/4
 \le R^2/4+\eta(1-R)+(1-R)^2/4 < H_0.
$$
The right side is increasing on the indicated interval. The last
admission overshoots by at most $1/n$ and $\eta>.278(R+10^{-6})$.
This proves the assertion. The limit passage retains the colors and
uses the star argument of [CORE §4](../contacts/CORE.md).
The density threshold, orientation and arithmetic are checked in
[hole_rigidity.py](hole_rigidity.py). An anchored extension with
lower minimum degree does not itself certify a capped chronology.
