# Quantitative stability of a complete bipartite core

**PROVED — ANALYTICAL.** Normalize the core vertex mass to one, with $a<b$, $a+b=1$. Pair and event masses below are unordered. The core originals form $K_{a,b}$. Allow a marked extension with exceptional witnesses, an arbitrary suffix, and conservative credited deaths. Sort core originals before exceptional originals. Write $P_0$ for its core-original/core-event score and $\delta=F(a)-P_0$. All statements are continuum estimates, applicable to asymptotic ordered limits. Constants are explicit below. These estimates concern core events in their own clock; exceptional contact clocks may have atoms on it.

## Exact decomposition

Let $i,j$ be the two internal insertion masses and $s=i+j$ the core-internal clock. Put $x=\sqrt{2i}, y=\sqrt{2j}, u=a-x, v=b-y$, so $ds=x\,dx+y\,dy$. The radius path is continuous and monotone. Write $Y(x)$ for the opposite $B$ radius before the $A$ increment $dx$, and $X(y)$ for the converse. Choices at jumps have no effect on integration against the corresponding radial Lebesgue measure. The actual positive-internal-degree support masses are $x+t_A$ and $y+t_B$. Capacity gives $0\le t_A\le u$, $0\le t_B\le v$. In a pair-random decoration use the positive conditional degree support on the latent vertex space. Every core original touching this support is dead almost everywhere since all opposite core crosses are present. Write $\ell(s)$ for the core live credit at a core internal event, let $L=uv$, and define the nonnegative densities
$$
 S=L-(u-t_A)(v-t_B),\qquad E=(u-t_A)(v-t_B)-\ell.
$$
Here $S\ge(ut_B+vt_A)/2$. The term $E$ includes any conservative early death tags.

Define $f_m(r)=r(m-r)$, $p_m=3m/4$, and $G_m=3m^2/16$ on $[0,p_m]$, $G_m=f_m$ on the decreasing tail. Write
$$
 H_m(r)=\int_0^r(G_m-f_m)=\begin{cases}r(p_m-r)^2/3,&r\le p_m,\\0,&r>p_m.\end{cases}
$$
Let $Y_*(x)=(b+\sqrt{b^2-4G_a(x)})/2$ and $y_0=Y_*(0)>p_b$. For almost every pair of radii the higher smoothed priority precedes the lower on the optimal path; thus $B$ precedes $A$ exactly for $y<Y_*(x)$. Define the inversion cost
$$
 I=\int_0^a\int_{\min(Y,Y_*)}^{\max(Y,Y_*)}
             |G_b(y)-G_a(x)|\,dy\,dx.
$$
With $D_0=h^2/2-P_{0,\mathrm{prefix}}\ge0$, $h=ab$, one has the identity
$$
 \delta=D_0+\int (S+E)\,ds+I+\int H_a(x)\,dy+\int H_b(y)\,dx.       \tag{1}
$$
To prove it, write $\int L\,ds$ as the integral over $[0,a]\times[0,b]$ of $f_a(x)$ if $A$ goes first and $f_b(y)$ otherwise: expand the remaining opposite mass in each single-side integrand. Replacing $f$ by $G$ increases the result by the two Stieltjes pooling integrals, by integration by parts against the mass of remaining opposite ranks. The smoothed optimal integral earns the larger of the two priorities pointwise. Its monotone path keeps the two initial pools uninterrupted, so both pooling costs vanish. Nested cliques attain $L$ along it. Adding the prefix proves (1). Labels may be permuted arbitrarily in each side of the optimal core. There is no deficit bound on the distance to *one preassigned* order of vertex labels. [Restricted scheduling proof](../BIPARTITE_OPTIMUM.md) · [Maximizing face](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

## Path, pool, and support estimates

For $c_b=(3b^2/16-3a^2/16)/y_0>0$,
$$
 \int_0^a(Y-Y_*)^2 dx\le 2I/c_b.                                \tag{2}
$$
On the $B$ tail, $|G_b(y)-G_b(Y_*)|\ge (b/2)|y-Y_*|$. On the initial $B$ pool the ratio is minimized, for given $Y_*$, at $y=0$. The lower ratio bound $(3b^2/16-f_b(Y_*))/Y_*$ increases for $Y_*\ge y_0>3b/4$, by differentiation. Also $c_b<b/2$. Integrating the resulting triangular lower bound on each disagreeing row gives (2). On the upper side $w=(Y-Y_*)_+$ the row contribution is exactly $(2Y_*-b)w^2/2+w^3/3$.

For $k<y_0$, the mass of $A$ radii traversed while $y\le k$ is at most
$$
 I\big/\int_k^{y_0}(G_b(y)-3a^2/16)\,dy.                         \tag{3}
$$
Each such increment precedes all these $B$ increments. Also, for $0<\epsilon<p_a/2$, the $B$ radial movement while $\epsilon\le x\le p_a-\epsilon$ is at most $3\delta/((p_a-\epsilon)\epsilon^2)$. This follows from the minimum of $H_a$ on that interval. The exchanged pooling bound holds on the initial $B$ block. The plateau at $y=y_0$ permits macroscopic $A$ growth. Consequently a uniform stability statement for the inverse radius at *that* coordinate would be false. In the continuous chronological clock $s$, the radius path does converge uniformly as $\delta\to0$: $x,y$ have the uniform modulus $\sqrt{2|\Delta s|}$, and (2) identifies every subsequential limit as the unique monotone curve with row boundary $Y_*$, including its vertical segments at the endpoints, parametrized by $(x^2+y^2)/2$.

There is also unweighted integrated support stability, even as the inactive masses vanish. Put $\beta=3b/16$ and $\eta=\min(a/(2b),\beta/(4a))$. Then
$$
 \int t_B^2\,ds\le \frac{2}{\eta}\int S\,ds+
             \left(\frac{8a}{\beta}+\frac{2b}{\eta\beta}\right) I .       \tag{4}
$$
Exchange $a,b$ for the other support. Indeed $\beta(b-y)\le G_b(y)$ and $G_a(x)\le a(a-x)$ everywhere. At an $A$ increment with $u\le\eta v$, every later $B$ rank in $[y,y+v/2]$ has priority gap at least $\beta v/4$. This charges $\beta v^2/8$ per such $dx$ to $I$. At a $B$ increment under the same condition, all $A$ ranks in $[a-2\eta v,a-\eta v]$ precede it with priority gap at least $\beta v/2$, charging $\eta\beta v^2/2$ per such $dy$. Each charge separately integrates to at most $I$. Use $ds\le a\,dx+b\,dy$ and $t_B\le v$ on this region. On $u>\eta v$, use $t_B^2\le ut_B/\eta\le2S/\eta$. This proves (4).

Rank the vertices by their first positive internal activation, resolving positive-mass ties on an atomless space. At a core cut the initial $x$ ranks lie inside the active $A$ support, up to the harmless choice at a jump. The current internal edge kernel has ordered mass $x^2$ and is supported on the active square of mass $(x+t_A)^2$. Its $L^1$ distance from the unit clique on the first $x$ ranks is at most $2[(x+t_A)^2-x^2]\le4a t_A$. The same holds on $B$. By (4) the time integral of the *squared* $L^1$ distance to these nested cliques is $O(\delta)$ with an explicit constant. This controls a noncanonical labeling by its own activation order. Timewise equality of ranks across prescribed exceptional neighborhoods is a separate compatibility condition.

## A sharp root gain for changing the path

For a root with all its $A$ contacts present by internal coordinate zero and its $B$ contacts at ideal $B$ activation, the canonical contact reward on a clique path is
$$
 J_f(Y)=ah+\int_0^a\int_0^{Y(x)}(b-y)\,dy\,dx.                    \tag{5}
$$
This schedule is available to partial $A$-neighbor roots. Its originals die at the start of $B$ activation. For paths starting with $A$ growth there can also be root-original credit; (5) denotes only the indicated contact functional. Put
$$
 I_f(a)=\int_0^a \frac{(b-Y_*(x))^2}{2Y_*(x)-b}\,dx.
$$
Then, for *every* path,
$$
 J_f(Y)-J_f(Y_*)\le \sqrt{2I_f(a)\, I}.                           \tag{6}
$$
Only $Y>Y_*$ can improve the signed difference. Its row reward gain is $(b-Y_*)w-w^2/2$, while its inversion cost is $(2Y_*-b)w^2/2+w^3/3$. Cauchy–Schwarz on the rows proves (6).

The upper quadratic reward available by changing this path for (5) is exactly $I_f(a)/2$. For sufficiently small positive $t$ choose
$$
 Y_t(x)=\frac{b-t+\sqrt{(b+t)^2-4G_a(x)}}2.
$$
This monotone row boundary solves $(Y_t+t)(b-Y_t)=G_a(x)$, keeps both initial pools intact and satisfies $w_t=t(b-Y_*)/(2Y_*-b)+O(t^2)$ uniformly. For $t>0$ small its numerator stays on the decreasing branch, and $Y_t\ge Y_*$. The two exact row formulas give core regret $t^2I_f/2+O(t^3)$ and contact gain $t I_f+O(t^2)$, so (6) has the sharp local constant. These paths begin with $B$ growth and have no omitted root-original term in (5).

The number also equals the curvature expression appearing in PR #7. Insert fast-side mass $t$ into a complete biclique and place it first in the larger-side activation ranking. Along its first $t$ ranks there is no $A$ growth. Removing those vertices from the order leaves the row boundary $Y_t$: the new larger priority on an old $B$ rank $y$ is $(t+y)(b-y)$, and the unchanged smoothed smaller priority is $G_a(x)$. In the augmented order, compare with the decomposition on the unit old core. Core-only reward is the clique path value at $Y_t$. With exactly one new endpoint, contacts to $A$ earn $ah$ in aggregate per unit mass (sort the two original groups first), and core originals credited on new-to-old $B$ events give $\int (a-x)(b-y)dy$ per unit mass. Old-core events after the initial new clique do not credit new originals. With two new endpoints the coefficient is $a^2/2+h/2=a/2$: pair two new-to-$A$ originals in their prefix, or credit an old-core original on a within-new event in the initial clique. By postponing end effects or using true nested clique ranks these counts hold in the continuum. Tuples with three or four new endpoints cost $O(t^3)$. Consequently
$$
 (1+t)^4F(a/(1+t))=F(a)+tJ_f(Y_*)+
                  t^2\big[a/2+I_f(a)/2\big]+O(t^3).
$$
Comparing Taylor coefficients gives
$$
 J_f(Y_*)=4F(a)-aF'(a),\qquad
 I_f(a)/2=6F(a)-3aF'(a)+a^2F''(a)/2-a/2.                         \tag{7}
$$
These estimates hold uniformly for $a$ in a compact neighborhood of $\alpha_*$ contained in $(0,1/2)$. In particular at $a=\alpha_*$ the positive quantity $I_f(a)/2$ exceeds $1/500$ by the [PR #7 rational certificate](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md). The companion [root-clock estimate](CORE_CHRONOLOGY_STABILITY.md) treats arbitrary contacts rather than the prescribed clocks in (5).

**Independent arithmetic check — PROVED, COMPUTER-ASSISTED.** With $z=x/a$ and $\phi(z)=G_1(z)$, write $D=b^2-4a^2\phi(z)$. The expression for $I_f/2$ is $(a/8)\int_0^1 (b-\sqrt D)^2/\sqrt D\,dz$. The function $\phi$ is nonincreasing and nonnegative. On each of 32768 equal cells the replay bounds the discriminant by its two outward endpoint bounds over both the cell and the PR #7 split enclosure; it encloses its square root by integer floor/ceiling. It uses the outward $b$ and square-root endpoints in the nonnegative numerator, clamping the lower difference at zero, then encloses each rational quotient outwards. This yields $0.0021154<I_f(\alpha_*)/2<0.0021156$. Run `python3 verify_core_chronology.py` in this directory. [Replay](core_chronology_replay.log)
