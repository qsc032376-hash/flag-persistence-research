# H16 · Joint payment by restricted histories and an intrinsic Focus strip

All gains and losses use [the disjoint partition](ATTACHMENT_DECOMPOSITION.md).
The first bound below keeps the induced core order, the other bounds
eliminate it. Neither uses an unknown unrestricted extremum.

## 1. A finite path bound with shared loss prices

Take as structural inputs the retained original graph and its induced
order, the actual original neighborhoods of the outside vertices in
the core, and their original graph on $E$. These may be retained as
a labelled empirical distribution, including all intersections.
Use [M03 prices](FIRST_DEATH_CHARGING.md). Put core originals first.
For each $z$ solve a separate acyclic recursion on $(t,P)$, with
$t$ the number of core steps taken and $P$ the **set** of its current
contacts in $C$. Start just after the core originals with $P$ empty.
Let $N$ be the original core neighbors of $z$, $G_t$ the installed
retained graph, $K_t$ the retained live originals and define
$$
 S(t,P)=|\{i\in P\cap N:N_{G_t}(i)\cap P=\varnothing\}|,\qquad
 W(t,P)=K_t\cap[P]^2.
$$
A move adds either one contact or one core step. First add all of $N$
in any order, with no intervening core steps. Then allow all remaining
moves in any interleaving respecting the core order. Using **post**
states $(t,P)$, assign the following rewards

* At a contact, $|K_t|-|W(t,P)|+S(t,P)$.
* At a core step, $S(t,P)-\sum_{g\in W(t,P)}\lambda_{zgt}$.

Let $T_z$ be the maximum sum to the final state. This uses at most
$(\binom{|C|}{2}+1)2^{|C|}$ states per root. Let $G_4(U)$ be the count
cap on a four-set from [M02](TWO_TYPE_ATTACHMENT.md). Then
$$
 J-L\le n^{-4}\left[
 \sum_z T_z+
 \sum_{|U|=4,\ |U\cap E|\ge2}G_4(U)
 +{\bf1}_{|E|\ge2}\left(\binom n3+\binom n2\right)\right].
 \tag{1}
$$
Indeed the true order projects to a permitted path. A tested retained
edge on a contact can earn only outside $W$. A spoke can earn only
among the $S$ spokes, since its witnesses in the core persist in the
full graph. Subtract the priced losses by M03, then use the separate
comparison classes for the rest. In particular $W$ at a contact
limits a positive gain, while its price at a core step pays a lost
core comparison. These are different events. No unnormalized sum of
root-wise losses is deducted. For one external label the maximum
with unit prices is exact, since all witnesses are then accounted for
and any such path is an actual completion. For multiple roots (1)
relaxes cross-root constraints only after bounding the common actual
history. Feasible independent paths need not combine to a real order.
A structure-only version takes the maximum of the right hand side
over core suffix permutations.

## 2. A closed, order-free bound

In whole-space units let the retained graph be bipartite with side
masses $a\le b$, $a+b=c$, original mass $H$ and hole mass $D=ab-H$.
Use $u,v$ for the original degrees of one outside vertex into these
sides. Thus $uv\le D$ by triangle-freeness. Let $\mu_E$ be the empirical
probability law of these two degrees among outside vertices. Put
$$
 \begin{aligned}
 Z(u,v)&=ab(b+a/2)+(u+v)(c^2/2-H),\\
 W(u,v)&=abc+(b^2-a^2)(v-u)/2-(u^3+v^3)/3+cD,\\
 M(e)&=(1-c^4)/12-ec^3/3 .
 \end{aligned}
$$
Then, for any completion,
$$
 J-L\le e\,\mathbb E_{\mu_E}\min(Z,W)+M(e)
        +{\bf1}_{e>0}(\binom n3+\binom n2)/n^4.                 \tag{2}
$$
Omit the expectation term if $e=0$. The error vanishes in limits.

For $Z$, take one-root comparisons on four labels. The core originals
earn at most $ab-PQ$ per unit of contacts when current contacted masses
are $P,Q$. At rank $t=P+Q$, $PQ\ge b(t-b)_+$ by checking both endpoints
of the concave product. Integrate the nonincreasing cap from 0 to $c$,
which also upper bounds post-state sums. The prefix rearrangement now
matters. Original spokes against retained events can earn only in the
**suffix**, of mass at most $c^2/2-H$. Thus this charge uses the same
core prefix just once.

For $W$ use [the heavy-root count §2](../residual/heavy/README.md)
rescaled to whole units. On three labels of side $A$ count original
spokes less two for a full star, giving $a^2u/2-u^3/3$, and transpose.
On two of $A$ and one of $B$ start with two credits per set and
discount one if the singleton is center of a full star. This saves
at least $a^2v/2-aD$ by squaring its retained degree on the original
$B$ neighbors. Transpose and sum. The integrands counting these caps
are nonnegative, allowing repeated retained indices for upper bounds.
Take the minimum separately for each root and discard $L\ge0$.
Two credits per four-set with two or more external labels give
$M(e)=e^2c^2/2+e^3c/3+e^4/12$. The allowance for fewer labels is
the global one from the decomposition. Either (1) or (2) is valid
separately. Do not subtract a loss from (1) again in (2).

## 3. A stronger two-row exclusion

In both Focus 2 and Focus 3 let $p$ denote the canonical limiting
maximum degree, or any upper bound on the degree function $f$.
Use the **edge-weighted mean degree** $\pi$ and its absolute deviation
in unnormalized units
$$
 \pi=\frac{h-\sigma}{2h},\qquad
 A_f=\frac12\int f|f-\pi|=\int f(\pi-f)_+=\int f(f-\pi)_+ .
$$
The equalities follow from $\int f(\pi-f)=0$. In particular $\pi$
need not bound the degrees. Suppose
$$
 h\in[.24007,.24013],\quad \sigma\in[.007576368,.007636368],
 \quad A_f\le\delta=.000112 .
$$
Then
$$
                         V_W\le .043714 < B_*-.000013 .
 \tag{3}
$$
This includes **every** case with $\Delta=2ph-h+\sigma\le.000112$,
since $\pi\le p$ gives $A_f\le\int f(p-f)=\Delta$.
It thus extends the intrinsic $.000048$ strip of
[G23](../refinement/FOCUS_INTRINSIC.md) in both orientations,
and also allows rare high-degree peaks beyond the enlarged strip.
The canonical pivot upper bound follows from convergence of fixed
star densities as in G23. There is no hypothesis on the original
graph of the deleted vertices.

**Extraction.** Use $h_-,h_+$ for the endpoints. We have
$P_-<\pi<P_+$, with the rational endpoints specified below.
Delete types with $f<r=.45965$.
Write $\nu=\int_E f$, $\xi=\int_C(\pi-f)_+$,
$\rho=\int_C(f-\pi)_+$ and set
$$
 v_0=\delta/(P_--r),\quad w=\delta/r,\quad \rho_0=\delta/P_-,\quad
 E_0=1-2h_-/P_+,\quad E_+=1-(2h_--v_0-\rho_0)/P_+,\quad
 C_+=(2h_++w)/P_- .
$$
Then $\nu\le v_0,\xi\le w,\rho\le\rho_0$ by integrating on
the respective type sets. In particular the last inequality uses
$f\ge\pi$ on the high tail. We have
$c=(2h-\nu+\xi-\rho)/\pi\le C_+$ and $e\le E_+$.
Use the marked finite samples of the decomposition,
with vanishing errors suppressed. Conditional concentration of
incident edges holds uniformly by Hoeffding and a union bound, so
the retained minimum degree is at least $r-E_+>.4$. This forces
bipartiteness by the shortest odd cycle argument of G23. Use any
resulting retained cut with masses $a\le b$. On either side $X$ the
original degree sum is at least $H\ge h-\nu$ and at most
$\pi|X|+\rho$. Thus each side has mass at least
$(h-\nu-\rho)/\pi$. In particular
$$
 a/c\ge\frac{h-\nu-\rho}{2h-\nu+\xi-\rho}
 \ge A=\frac{h_--v_0-\rho_0}{2h_--v_0+w-\rho_0},\qquad
 D\le D_0=C_+^2/4-h_- .
$$
For the first use monotonicity in $h,\nu+\rho,\xi$ separately.
For the latter use $c\le C_+-\nu/P_-$ and $H\ge h_--\nu$.
The convex quadratic correction
$\nu(1-C_+/(2P_-))+\nu^2/(4P_-^2)$ is nonpositive at both endpoints
$0,v_0$. All uses of these sample bounds below have strict slack or
are passed to the limit.

**A direction-sensitive cap.** For a retained vertex $i$ in either
side $X$, write $Y$ for the opposite side, $e_i$ for its degree to
$E$ and $\nu_X$ for original mass between $X$ and $E$. The degree
sum on $Y$ is $H+\nu_Y\le h-\nu_X$. Hence
$\pi|Y|\le h-\nu_X+\xi$ and $|Y|\le B_0-\nu_X/\pi$ in mass units,
where $B_0=(h_++w)/P_-$. Every outside neighbor of $i$
has degree to $Y$ at most $B_0-r+E_+$, by independence of the
neighborhood of $i$. Its degree to $E$ is at most $E_+$. Integrating
over those neighbors, using $\pi-f>0$ on $E$ and
$\int_E(\pi-f)=\pi-2h-\xi+\rho$ gives
$$
 \pi e_i\le \pi-2h+\rho_0+\nu_X+E_+(B_0-r+2E_+).
$$
Consequently
$$
 e_i+.9|Y|\le E_0+.9B_0+
 \frac{\rho_0+.1v_0+E_+(B_0-r+2E_+)}{P_-}<r .
$$
Thus every retained vertex has at least $.9|Y|$ opposite neighbors.
Simply subtracting $E_+$ from every degree would not certify this
cap. Apply the [directional 10% theorem](../refinement/asymmetric_caps.md)
and [global split loss](../../effective-local-radius/SPLIT_CURVATURE.md)
to the retained order to obtain
$$
 Q_C\le U=.04372729422144104837-.2116(A-.432585)^2
$$
in the limit. This application uses those analytical inputs, including
their chronology arguments. The scalar script does not verify them.

**A single price for the deleted degree law.** Put $C_0=(2-A)/8$.
With $f$ the full degree of a deleted root, $f-e\le u+v\le f$,
we claim
$$
 \min(Z,W)\le c^3 C_0+3.86 f(\pi-f).
$$
Indeed $ab(b+a/2)\le c^3 C_0$. For $0\le f\le .2$ the extra
term of $Z$ is at most $(1/2-h_-+v_0)f$. For $.2\le f\le r$,
use $u^3+v^3=(u+v)^3-3uv(u+v)$ and $uv\le D$ to bound
$W-c^3C_0$ by
$$
 C_+^3 A/8+C_+^2(1-2A)f/2-(f-E_+)^3/3+D_0(C_++f).
$$
Subtract this from $3.86 f(P_--f)$. The result is concave on the
indicated interval, so both endpoint checks suffice.

Finally use (2) and integrate with the **unnormalized** mass
$e\,d\mu_E$. The one price is paid from $\int_E f(\pi-f)\le\delta$.
We obtain
$$
 q\le c^4U+ec^3 C_0+M(e)+3.86\delta .
$$
The derivative in $e$ is
$c^3(C_0-4U)+ec^2(1-3C_0)>0$ on $[0,E_+]$. Evaluation at $E_+$
proves (3). The [exact script](attachment_verify.py) takes
$P_-=.484095$ and $P_+=(h_+-.007576368)/(2h_+)$
plus $10^{-8}$, and verifies all strict tests.

**Non-vacuity.** Use the [G23 block construction](../refinement/FOCUS_INTRINSIC.md)
with ordinary row degree $.48416$, row and column mass
$.2401/.48416$ each and exceptional row mass $.00001$. At maximum
$p=.48436$ use leaf mass $.0003$ or $.001$ for rows 2 or 3
respectively. At $p=.4847$ use $.0006$ or $.00125$ respectively.
Keep its disjoint five-cycle of five masses $.00005$ each and
the rest isolated. Exceptional rows see every leaf and connect
to columns with probability $(p-\text{leaf mass})/(\text{column mass})$.
Ordinary rows see only columns. These are triangle-free, nonbipartite
and have a unique maximizing type. Block concentration gives the
prescribed limiting pivot and crossing as in G23. The script checks
strict chart membership, $A_f<.000112$, and residual $R>2\cdot10^{-8}$,
using $s\ge h+\alpha\beta-2\alpha p$ for prescribed edit,
hence $R\ge V-\alpha(p-2h)^2/\beta$. In both rows the first maximum gives
$.000048<\Delta<.000112$ and the second $\Delta>.0002$.
The strip extension does not close either row.
