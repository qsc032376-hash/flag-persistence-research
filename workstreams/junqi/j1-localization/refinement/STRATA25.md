# A quarter-defect annulus via greedy deletion and the first contact window

**Theorem.** Let $s$ be actual minimum edit to a prescribed $\alpha_*$
biclique, $h$ the original edge mass and $\sigma=h-\int f^2$.
For every triangle-free designated prefix and every completion,
$$
 \sigma\le s^2/4\quad\Longrightarrow\quad
 q\le B_*-c s^2,\qquad
 c=\begin{cases}.003& h\ge.1997,\\.000035&\text{all }h.\end{cases}
$$
For finite post-insertion scores add $1/(8n^2)$, using fractional edit.
This improves the sufficient ratio in [STRATA](../continuation/STRATA.md)
from $.22$ to $.25$. The proof uses neither a near-optimality assumption
nor a bound on the outer edit radius. For $h\le.1997$ the same
[history certificate](../../e6-chain/levels/README.md) as in STRATA
suffices because $s\le1/4$ and
$.043725083654649687+.000035/16<.04372729422144104836$.
We give the changes to the [heavy proof](../residual/heavy/README.md)
for $h\ge.1997$. All core units and prices below follow that proof.

## 1. A single deletion order

Put $g(x)=x(1-x)$. Tile $s\in[0,1/4]$ by the closed intervals
$[s_l,s_u]=[i,i+1]/500$ and set $d=s_u^2/4$. For the minimum
free-size coloring let $p$ be its smaller mass and $E$ its error.
By [localization](../LOCALIZATION.md) and heavy (2)–(3),
$E\le3\sigma\le3/64<1/16$ and $\sigma\ge E/2-4E^2$.
For $i\ge101$ use $E\le3d$ and
$p\ge1/2-\sqrt{1/4-.1997+3d}$. This suffices to exclude the slab
by $s\le E+g(|p-\alpha_*|)$. Else put
$U=(1-\sqrt{1-64d})/16$, an upper bound on $E$. Start with the
same lower bound on $p$ with $U$ replacing $3d$, then iterate
heavy (3) eight times with density floor $.1997$. The correction
after substituting $U(\sigma)$ is convex in $\sigma$, hence bounded
using endpoints $0,d$. The same edit test excludes $73\le i<101$.
Otherwise $p>.2757$.

Use $K=.105$ in whole-graph units in all cells. In the fixed
coloring, repeatedly delete a vertex of **largest remaining
mismatch degree** $m_i$ while this value is at least $K$. The index
$i$ now counts deletions from zero. Let $e$ be the deleted mass,
$c_0$ a lower bound on retained mass $c=1-e$, $D$ the remaining
discrepancy and $X=D+Ke$. Keep the first-deletion triple allocation
of heavy (4). Because deleting vertices cannot raise any remaining
mismatch degree, the $m_i$ are nonincreasing. Opposite ordering
against $(2i+1)/n$ gives
$$
 \sum_{i<ne}m_i(2i+1)/n\le e\sum_{i<ne}m_i,
$$
since the mean of these increasing weights is exactly $e$. The
inequality also holds for no deletions. Heavy (4) therefore yields
$$
 \sigma\ge(1-K-2X/K)D+\frac1n\sum_i m_i(1-e-m_i).       \tag{1}
$$
No assertion of a stronger bound at each deletion is needed.

Set $A_0=1-K-2U/K$, $A_{j+1}=1-K-2d/(KA_j)$ through $A=A_6$,
using the outward-rounded $U$. All exceed $1/2$. Since
$e\le U/K$, $m(1-e-m)$ on $[K,1/2]$ is minimized at $K$ by
concavity and the endpoint test. Thus $\sigma\ge(1-K-2X/K)X$,
and induction gives $A_jX\le d$. Set
$$
 Z=d/A,\qquad e_0=\frac{d}{K(1-K-Z/K)},\qquad c_0=1-e_0.
$$
We have $X\le Z$ and $e\le e_0$ by (1) and $e\le Z/K$. In
particular $p-e_0>2K$, so every retained same-color pair shares a
neighbor of the opposite color. All remaining originals cross.
The smaller normalized side $a\ge(p-e_0)/(1-e_0)>.21$. Since
$X\le d/A_5$, the coefficient of $D$ in (1) is at least $A$.
Our **single** budget is
$$
 AD+\frac1n\sum_i m_i(1-e_0-m_i)\le\sigma.              \tag{2}
$$

The retained graph has absolute omission degrees below $K/c_0$
and error $D/c^2\le Z$ in normalized units. Indeed
$(Z-Ke)/(1-e)^2$ decreases for $2Z<K$. These strict bounds are
checked against $k,M_0$ in the table. The proof of the clock
bound below uses $k\le1/8$, including $k\le a'/4$ for any
moving side of mass $a'\ge1/2$.

| Edit indices | $k$ | $M_0$ | clock mesh $N$ |
|---|---:|---:|---:|
| 0–39 | .107 | .002 | 220 |
| 40–72 | .112 | .007 | 250 |

## 2. Saving part of the charge on the first clock

Only in this section use whole **core** units. Take
$a\in[l,u]=[j,j+1]/200$, $b=1-a$, and the notation of
[CLOCKS](../residual/heavy/CLOCKS.md). The radii $x,y$ have
relative values $z=x/a,v=y/b$. Let $M$ be remaining cross-hole
mass. Use separate trim caps $\eta_A=k/l,\eta_B=k/(1-u)$ for
selections on the first and second side. Indeed a column misses
at most $k/a$ of the rows and a row at most $k/b$ of the columns.
Use the corresponding $T_A,T_B$ of CLOCKS §1.

Until the first relative radius reaches
$R=(1-2k/l)_+$, one can charge the moving first clock only
$M x\,dx$ in place of $aM T_A(z)\,dx$ while keeping **both**
alternatives in CLOCKS (11). To see this, let $\alpha$ be the
mass of active rows and $L$ the mass of lives there. Then
$$
 L\le 2k(\alpha-x)+M .
$$
This is [CONTACT (6)](../contacts/CONTACT.md) in absolute units.
Indeed in $\alpha L$ the internal nonincidences cost at most
$k(\alpha^2-x^2)$ because an active row has live degree at most
$k$. For internal incidences every live neighbor of a column
has internal degree at most the column's hole mass. These terms
cost at most $\alpha M$. Divide when $\alpha>0$.

If $R>0$ then $b-y\ge 2k$ in this window. Count active rows
by $L$. On inactive rows select $y$ mass of active columns.
They contribute at most $y\min(a-x,k)$ and the other columns
at most $(a-\alpha)(b-y)$. Alternatively trim the columns at
relative radius $v$, giving at most $M T_B(v)/v$ outside the
selection and the same rectangle inside. Subtract $(a-x)(b-y)$.
The term $2k(\alpha-x)$ is absorbed in $(\alpha-x)(b-y)$.
Multiplying by $x\,dx$ proves the claim, with the first
alternative at $v=0$. Transpose on the second clock. The two
selections give inequalities on the actual state and never
replace the active labels. Consequently the opposite terms of
CLOCKS §§3–4 remain valid, with $T_B$ for motion on $A$ and
$T_A$ for motion on $B$.

Consider a fill at $Z'=\max(z,v)$. If $Z'\le R$, the total
own-clock charge per unit of this fill is at most
$(1-2g(l))R^2/2$. For $Z'>R$ at least one side has traversed
the whole first window. Against the original two-clock integral
upper we save at least
$$
 l^2(2R-R^2-5R^3/27).
$$
Indeed the checker ensures $R\le.6$ and both trims are in their
first branch up through $R$. There
$T(w)-w\ge 2-2w-5w^2/9$ because
$1/(1+\sqrt{1-w^2})\le5/9$. This is nonnegative throughout.
Every other increment uses at most the former price. After
subtracting the saving, the later-fill bound is the supremum
over $0\le Z'\le1$ of
$$
 \int_0^{Z'}[a^2T_A(w)+b^2T_B(w)]\,dw
 -[g(l)Z'-M_0(1+\max(T_A(Z'),T_B(Z'))/Z')]_+
 -l^2(2R-R^2-5R^3/27).
$$
At zero take zero debit. The joint integral uses a convex
quadratic in $a$ at each $w$, so take its larger endpoint,
integrating by left rectangles through the right endpoint of
each mesh cell. Evaluate the debit at its left endpoint.
Take the maximum with the early-fill bound. Exchanging still
missing pairs with clock increments charges each pair only
until its own fill and uses the dead-original debit once.
Adding the two opposite terms gives the new price $C^+$.
All comparisons work through the finite post-state interpolation
and the appended zero-credit increments of CLOCKS.

## 3. Closed edit cells and final comparison

Keep heavy (6)–(9), including its overlap accounting. The
retained size is at least two since $e_0<.062$ and $n\ge2$.
The integrated one-root allowance for ordinary omissions
still carries the weight $c^3/n$ for each deleted label.
No such allowance is added to the chronological core count.

Enclose $t=|a-\alpha_*|$ by $[t_0,t_1]$ via
$.432584\le\alpha_*\le.432585$. Skip a cell only if the
distance between $[s_l,s_u]$ and $[g(t_0),g(t_1)]$ exceeds
$(1-l)Z/K$, using heavy (8) and $D+Ke\le Z$.
Use the curvature constant $r$ and signed upper $L^+$ exactly
as in heavy §4, using the fallback $1-l$ throughout
$t_0<e_0$ and nesting otherwise. Subdivide remaining mismatch
degree by the consecutive endpoints in `MISMATCH` divided by
200, checking both orientations with the same degree interval
in the root upper $W^+$ and the edit price.

Put $\Delta=\max(0,s_l-g(t_1),g(t_0)-s_u)$. Keep the last term
in the identity
$$
 g(t)^2=s^2-2s(s-g(t))+(s-g(t))^2.
$$
Its contribution after multiplication by $c^4r$ is at least
$c_0^4r(\Delta/s_u)^2 s^2$. The denominator here is always
positive, including the first closed slab. Using $c^4\ge1-4e$
on the first term and heavy (9) on the mixed term gives
the following certified lower coefficient of $s^2$ after (2)
and heavy (7).
$$
 r[1+c_0^4(\Delta/s_u)^2]-
 \frac14\max\left\{
 \frac{C^++2s_u r}{A},
 \max_{\beta,[m,n']}
 \frac{.15843-c_0^3(1/3-W^+)
       +2r\max(s_u L^+,s_l c_0^4L^+)+4s_u^2 r}
      {\min_{w\in\{m,n'\}}w(1-w-e_0)}
 \right\}.
$$
The smaller multiplier is essential on a negative edit price.
Concavity gives the denominator. The maximum is positive
from its ordinary term.

[The standalone certificate](strata25.py) uses exact fractions,
integer floor and ceiling, outward square roots on the $10^{-8}$
grid and the directed products of CLOCKS §4. The 196 and 538
surviving cells have lower coefficient floors $.00325593$ and
$.00386672$, respectively. Thus $.003$ suffices. All intervals
are closed. For graphon limits pass the finite inequalities
through the scalar and bounded deletion-measure subsequences
of heavy §4 before imposing the closed hypotheses. In particular
(1) has already used the ordered-degree inequality before this
passage. The retained cut and numerical caps have strict slack.
This proves the theorem for arbitrary chronological orders.

A realized input in the extension is the disjoint union of the
$.39,.6085$ complete biclique and the balanced pentagon blow-up
of mass $.0015$ proposed for comparison in STRATA. With
$x=.39,y=.6085,e=.0015$ its density and defect are
$xy+e^2/5$ and $xye+e^2/5-4e^3/25$. Replacing the pentagon
by isolates changes edit by at most $e^2/5$. Since $x+e<\alpha_*$,
the [isolate formula](../residual/isolates/README.md) is
$xy+g(\alpha_*)-2x(1-\alpha_*)$, increasing on the target
enclosure. The resulting interval gives $.22s^2<\sigma<s^2/4$.
