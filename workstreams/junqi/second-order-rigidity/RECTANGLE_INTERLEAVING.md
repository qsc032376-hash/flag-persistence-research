# Arbitrarily interleaved binary fast-side holes of every fixed row width

**Theorem.** The sides have masses $a=\alpha_*$ and $b=1-a$. Delete exactly the binary rectangle $X\times Y$, $|X|=s<a$, $|Y|=e$, with no internal originals. Its actual missing pair mass is $D=se$. Define $d=a-s$, $\zeta=d/(4a)$, $K=8a/d$, $R=0.45$, $\eta=0.001$, $\mu=1/32$, $C=5/a$. Under the explicit smallness conditions (8) below, the exact arbitrary-order maximum is
$$
 q^{\max}=F(a)-D^2/2-s e^3/6 .                                   \tag{1}
$$
It is attained by completion first, followed by optimal full-biclique clique growth with $Y$ activated first. The upper bound allows every interleaving. The conclusion holds for every fixed $0<s<a$ for all sufficiently small $e$, uniformly on compact ranges, and also as $s\to a$ if $e=o((a-s)^3)$. The final theorem gives the exact profile-dependent cubic term for every binary pattern inside the rectangle, including nonnested omissions. A separate [small-box proof](UNIFORM_LOCAL_RIGIDITY.md) covers a wider interval of aspect ratios. [Lower construction](../exceptional-vertex-rigidity/SECOND_ORDER_RIGIDITY.md)

## State inequalities

At an internal cut let $x,y$ be the square roots of twice the internal edge masses on $A,B$, and $u=a-x,v=b-y$. Let the actual internal active masses be $\alpha=x+g$, $\beta=y+l$; $g,l\ge0$. Denote by $M$ the mass of holes still unfilled. Every statement can be read first on a finite graph, with masses divided by $n$ or $n^2$ as appropriate and actual (positive) internal degree used for activation. Let $T$ be the mass of live originals after a slot. At most $(u-g)(v-l)$ have both ends inactive. A surviving original cannot have both ends active except possibly in the following situation: an endpoint on $A$ would need to have an internal neighbor joined to its $B$ endpoint by an unfilled hole, hence the $B$ endpoint must lie in $Y$; the analogous condition on the other side forces the $A$ endpoint into $X$. For an arbitrary hole pattern the edge in $X\times Y$ can itself be original and **both endpoints can indeed be active**. To avoid double counting or omitting this case, count
* every original at an active $B$ endpoint, for its row in $X$ (total row mass at most $s$),
* every remaining original at an active $A$ endpoint, for its inactive column in $Y$.

For a row with currently missing mass $m$ in its opposite side, let $p$ count its saved internal-active neighbors on that side. These neighbors have all their internal neighbors in the row's still-missing set. They are themselves present contacts, hence have no edges among themselves. For a side of mass $b$ with radius $y$ and active mass $\beta$, put $q_0=\beta-p$. Pair capacity gives
$$
 y^2\le q_0^2+2p\min(q_0,m),\quad
 p\le l+\sqrt{2ml},\quad p-l\le 2mp/y\quad(y>0).                \tag{2}
$$
For the middle inequality minimize $q_0+p-\sqrt{q_0^2+2p\min(q_0,m)}$ in $q_0$; the minimum is at $q_0=m$, and squaring gives the assertion. The last bound follows by factoring $y^2-q_0^2$. On $A$ use $g,x$ instead of $l,y$. In the first proof the absent whole rectangle excludes originals with two active endpoints. The general theorem below treats those originals by choosing the same additional active vertices for all rows at once.

For a **full binary rectangle**, all saved $B$-active edges have an inactive $X$ endpoint, since $X\times Y$ was entirely absent; saved $A$-active edges have an inactive $Y$ endpoint. Write $X_0,Y_0$ for their available inactive masses, bounded by $\min(s,u-g),\min(e,v-l)$. Write $H=(s-x)_+(e-y)_+$ for the minimum number of original holes inside a cross rectangle of remaining side masses $u,v$. The inactive rectangle contains $X_0Y_0$ holes. In particular (2) and Cauchy–Schwarz give
$$
 T\le(u-g)(v-l)+X_0l+Y_0g+\sqrt{2s l M}+\sqrt{2e g M}.           \tag{3}
$$
Thus $T-uv\le W=\sqrt{2sbD}+\sqrt{2eaD}$. The clock of internal events has total mass $(a^2+b^2)/2<1$. At a fill the shortfall from prefix reward $h=ab-D$ is $h-T\ge\max((a-s)y,(b-e)x)$: every active endpoint loses all its complete rows from outside the hole box. The old prefix and fills, initially crediting each fill at $h$, give $(ab)^2/2-D^2/2$. On any internal path $uv$ integrates to the complete-biclique path reward, whose loss relative to $F(a)$ is denoted by $I\ge0$. Consequently
$$
 q\le F(a)-D^2/2-I+\int_{\rm internal}(T-uv)\,dt
                     -\int_{\rm fill}(h-T)\,df.                    \tag{4}
$$
Here $dt=x\,dx+y\,dy$. A charge $\lambda(t)M(t)\,dt$ sums by Fubini to the integral over holes of the accumulated rate up to their individual fills. Each hole pays only its own fee.

## Inversion barriers and early slots

The loss $I$ dominates every inversion of the ironed radial priorities from the [biclique optimum](../BIPARTITE_OPTIMUM.md). An $A$ increment before $y=R$ precedes all $B$ increments in $[.45,.47]$. There, the decreasing $B$ priority is at least $.47(b-.47)$, versus $3a^2/16$ on $A$. Thus $I\ge\gamma x_R$, where $x_R$ counts these early increments and
$$
 \gamma=.02[.47(b-.47)-3a^2/16]>0.
$$
If $B$ reaches $b-\eta$ with $x<a-\mu$, the increments in $[b-2\eta,b-\eta]$ precede those on $[a-\mu,a-\mu/2]$. Their inversion cost is at least
$$
 \iota=\eta\mu[(a-\mu)\mu/2-2b\eta]/2>0 .
$$
This uses only the revealed terminal portions of both unpooled curves. Hence if $x_R>d/4$ or the second barrier fails, (4) and $W+De^2/2\le\min(\gamma d/4,\iota)$ already imply the upper (1). We may henceforth use both barriers and still use $I\ge\gamma x_R$ in (4); the first argument discarded whole paths, without debiting part of $I$ on the paths that remain.

For $y<R$ we have $u\ge a-d/4$. The capacity loss $uv-(u-g)(v-l)$ is at least $(1-\zeta)u l+\zeta v g$ because it separately dominates both $ul$ and $vg$. Here $(1-\zeta)u\ge s+d/2$.

It matters to retain $H$ without charging the same $B$-slack twice. Let $y_Y=e-Y_0$ and $E_B=(y_Y-y)_+$. Then $H\le X_0Y_0+X_0E_B+eg$, since $(s-x)_+\le X_0+g$ and $(e-y)_+\le Y_0+E_B$. For an inactive $X$ row every saved active $B$ neighbor is outside $Y$. If $y_Y>y$, this gives $p+E_B\le (\beta-y_Y)+(y_Y-y)=l$. Otherwise $E_B=0$ and (2) applies. Hence, after restoring $H$ to the left-hand side of the survival bound, the combined $B$ term is at most $s l+\sqrt{2sMl}$, and the $A$ term at most $2eg+\sqrt{2eMg}$. Maximizing the square roots against the drifts $d/2$ and $\zeta(b-R)/2$ gives
$$
 T-uv+H\le\lambda_H M\quad(y<Ke),\qquad
 \lambda_0=e/[\zeta(b-R)],\quad\lambda_H=s/d+2\lambda_0 .
$$
For $Ke\le y<R$, $H=0$ and (2) gives $p\le l/(1-2e/y)$ on every $X$ row. Since $s/(1-2/K)\le s+d/2$, the $B$ term is paid in full; the remaining excess is at most $\lambda_0 M$.

## Late slots and the per-hole bill

For $y\ge R$ assign the $B$-excess to its inactive $A$ rows. From (2) we have $p\le(b-y)/(1-2e/y)$ and then
$$
 p\le l+\lambda_B m,\qquad \lambda_B=2(b-y)/(y-2e)<.54 .
$$
Thus the base $(u-g)(v-l)$ plus $B$-active contributions is at most $(u-g)v+\lambda_B M$. For $v\ge\eta$ the remaining $A$ contributions are at most $Y_0g+\sqrt{2e g M}$. Subtracting $vg$ leaves at most $e M/[2(\eta-e)]\le .01M$.

For $v<\eta$ the second barrier gives $x\ge a-\mu$. There is a useful last-stage estimate independent of the width $s$. On the $A$ side (2) implies $x^2\le2a q_0-q_0^2$ since $p\le a-q_0$ and $m$ can be replaced by $q_0$. Thus $q_0\ge a-\sqrt{a^2-x^2}$ and
$$
 (p-g)/m\le 2(a-q_0)/(x+q_0)
 \le (a+\sqrt{a^2-x^2})/x-1 < .6 .
$$
The assertion is needed only for $m>0$ and $p>g$. Therefore $vg$ pays the base part of these $A$ contributions and the extra fee is at most $.6 M$. All slots after $y\ge R$ have total time at most $(a^2+b^2-R^2)/2<.16$ and slots with $v<\eta$ use at most $a\mu+b\eta<.016$. In both regions $H=0$.

**Every fill pays its bill.** For a fill at $y<R$ write $x',y'$ for its radii. The high-rate part of its bill is at most
$$
 \lambda_H\big[(d/4)x'+(Ke)y'\big]/2 \le .06x'+d y'/8
$$
by (8) and $s+2\lambda_0d<.48$. The remaining early rate contributes at most $\lambda_0(x'+y')/2\le d(x'+y')/16$. Together these cost at most $[(b-e)x'+d y']/2\le h-T$. For a late fill the high-rate cost is bounded by $.06(d/4)+dR/8<.032$ (use the radii at the end of the high-rate band). The rest of its bill costs at most $.02+.55(.16)+.6(.016)$. The full total is below $.16$. Every fill at $y\ge R$ loses at least $a\sqrt{R^2-2be}>.19$. Indeed removing $Y$ deletes at most $be$ current internal $B$-edge mass. Vertices active in $B\setminus Y$ among themselves have at least this square-root mass, and all their original edges to $A$ are dead.

It follows that $q\le F(a)-D^2/2-I-\int H\,dt$. Let $z$ be the $A$ radius grown before $y=e$. During $B$ steps up to $e$, the target $H$ costs at least $(s-z)e^3/6$, by integrating $(e-y)y\,dy$. The $z$ early increments invert the full $B$ plateau on $[e,3b/4]$ by at least $3(b^2-a^2)/16$ per pair of increments, so $I\ge z(3b/4-e)3(b^2-a^2)/16\ge ze^3/6$. This proves the upper (1). The full optimal chronology with $Y$ first and the initial fill attains it.

A sufficient explicit collection of smallness conditions is
$$
 e\le10^{-5},\quad Ke<R,\quad
 \lambda_0\le\min(.02,d/8),\quad (s/d+1)Ke\le d/4,\quad
 W+De^2/2\le\min(\gamma d/4,\iota).                              \tag{8}
$$
All rounded comparisons use $.4325<a<.433$ and $b=1-a$. For each fixed $0<s<a$ the conditions hold for sufficiently small $e>0$. They hold jointly for $s\to a$, $e=o((a-s)^3)$ as well: $W=O(\sqrt e)=o(d)$, and the fourth condition has left side $O(e/d^2)=o(d)$. The case $s$ tending to zero needs no lower bound on $s/e$, since then $d$ stays bounded below and $D\le ae$. The dense-row endpoint $s=a$ and the remaining approaches to this endpoint require further bounds.

The proof applies to subsequential limits of normalized finite counts: post-event radii have mesh at most $\sqrt2/n$, crossings change a radius by at most this mesh, the full-path right endpoint integrals converge by monotonicity, and prefix diagonal errors are $O(1/n^2)$. Equivalently the four-distinct-vertex blow-up comparison gives a finite upper with the same empirical proportions and additive $2/n$ by applying the limiting bound to arbitrarily large equal blow-ups. The original typed graphon interpretation follows by sampling the marked order and its typed prefix together. [Sampling and blow-up details](UNIFORM_LOCAL_RIGIDITY.md)

## Arbitrary binary masks, including overlapping or nested rectangles

**Theorem.** Let the holes be any measurable binary subset of $X\times Y$, with $s<a$, $e$ and $a,b$ as above, and denote their unordered mass by $D\le se$. For $y'\in Y$ let $d_0(y')$ be its original missing degree and $d_0^\downarrow$ its decreasing rearrangement. Under the bounds (9) below the exact unrestricted score is
$$
 q^{\max}=F(a)-D^2/2-\tfrac12\int_0^e r^2d_0^\downarrow(r)\,dr .
$$
This allows arbitrary correlations between columns, arbitrary side-length ratios when $s$ stays bounded away from $a$, and every fixed $s<a$. For a family with $s\to a$, $e=o((a-s)^6)$ suffices for this mask theorem. The single full rectangle admits the stronger cubic-width condition proved above. No minimum degree or lower bound on $D$ is required.

Here are the details replacing the full-rectangle steps. Set $L(x,y)$ equal to the infimum of the original missing mass in the product of two sets of masses $u,v$ from the respective parts. The actual unfilled mass $M$ is still used for every charge. Use the earlier thresholds $K=8a/d$, $\zeta=d/(4a)$, $R=.45$, $\lambda_0=e/[\zeta(b-R)]$, $\gamma=.02[.47(b-.47)-3a^2/16]$, but now put
$$
 \mu'=d/16,\quad \eta'=\min(.001,a\mu'/(16b)),\quad
 \iota'=\eta'\mu'[(a-\mu')\mu'/2-2b\eta']/2,\quad
 W'=a(\sqrt{2be}+e).
$$
Sufficient smallness conditions are
$$
 e\le\eta'/100,\qquad Ke<R,\qquad
 \lambda_0\le\min(.02,d/8),\qquad
 (5s/d+1)Ke\le d/4,\qquad
 W'+De^2/2\le\min(\gamma d/16,\iota').                           \tag{9}
$$
Both inversion barriers have the same proof, using $x_R\le d/16$ and $x\ge a-\mu'$ whenever $v<\eta'$. For the crude upper $T\le uv+W'$ regardless of $s$, the $A\times(B\setminus Y)$ part has live original mass at most $(a-x)(b-e-\sqrt{(y^2-2be)_+})$, by its complete rows there and the $B\setminus Y$ internal capacity argument. All remaining originals have mass at most $ae$. Thus a barrier violation already gives a score strictly below the right side of the theorem, or equal in the harmless boundary case. Under $d\to0$, $\iota'$ has order $d^3$ and $W'=O(\sqrt e)$, explaining the stated sufficient joint rate.

**A common choice of vertices for all rows.** Add to the actual inactive $B$ set the $l$ lowest-degree active $B$ vertices, splitting ties as necessary. Call the result $B'$ (mass $v$). For a fixed $X$ row of current missing mass $m$, let $w$ be the mass of active vertices with internal degree at most $m$, $q_0=\beta-w$. All its live active neighbors are among these $w$ vertices. Its live mass outside $B'$ is at most $z=(w-l)_+=(y-q_0)_+$. Counting edges touching the low-degree set gives $y^2\le q_0^2+2mw$. If $z>0$, then $z^2\le y^2-q_0^2\le2m(l+z)$. When $m\le l$ this implies $z\le m+\sqrt{m^2+2ml}\le(1+\sqrt3)\sqrt{ml}$. When $m>l$, the whole live active mass is bounded by (2) by $(1+\sqrt2)\sqrt{ml}$. Thus **outside the common set $B'$**, the live mass in each row is at most $3\sqrt{ml}$. This estimate has no division by the internal radius.

For $y<Ke$, start with the actual inactive rectangle of capacity $(u-g)(v-l)$. Extend it first by the selected $l$ vertices and then by any $g$ rows, to obtain row and column masses $u,v$. In the selected $l$ columns, original holes newly counted against the inactive rows and saved active-$B$ original edges from *all* rows are disjoint subsets of $X$ times those $l$ vertices. Together they cost at most $s l$. The extra $g$ rows add at most $eg$ holes. Outside $B'$ the preceding common-set bound on active-$B$ credits costs at most $3\sqrt{sMl}$ by Cauchy–Schwarz. All active-$A$ contributions cost at most $eg+\sqrt{2eMg}$ by (2). An original with two active ends may be counted twice here, which only increases the upper bound. Thus, after adding the static loss $L$ (at most the missing mass in the enlarged product), the combined positive terms above the actual inactive capacity are bounded by
$$
 s l+3\sqrt{sMl}+2e g+\sqrt{2eMg}.
$$
Pay from $(1-\zeta)u l+\zeta v g$ as before. The early rate is at most $\lambda'_H M=(5s/d+2\lambda_0)M$. For $Ke\le y<R$ we have $L=0$ since $y\ge e$. Applying (2) on all $X$ rows and all $Y$ columns bounds the $B$-active term by $s l/(1-2e/y)$, paid by the same slack as before, and the remaining excess by $\lambda_0 M$.

For $y\ge R$, the common-set bound also gives $q_0\ge\sqrt{y^2-2be}$ and $z\le 2(b-q_0)m/(y+q_0)<.54m$ when positive. Hence all originals outside $B'$ cost at most $.54M$. Inside $B'$ use the capacity $(u-g)v$ of the inactive rows plus the active-row term from (2), including both-active originals. For $v\ge\eta'$ the latter minus $vg$ costs at most $eM/[2(v-e)]\le.01M$. For $v<\eta'$ trim the active $A$ vertices by the same lowest-degree procedure, enlarging the inactive set to $A'$ of mass $u$. In a column with missing mass $m\le s$, write $q_0$ for the active $A$ mass of internal degree above $m$. The sum of all degrees gives $x^2\le a q_0+m(a-q_0)$. Thus $q_0\ge(x^2-as)/(a-s)\ge7a/8$, since $x\ge a-d/16$. Factoring $x^2-q_0^2\le2m(a-q_0)$ bounds the live mass in that column outside $A'$ by $2(a-q_0)m/(x+q_0)<.6m$. Inside both chosen sets the total is at most $uv$; $L=0$ there throughout the late range. This accounts for both-active survivors without requiring them to have an inactive endpoint.

Each fill pays its accumulated rate: in the early receipt bound replace $.06 x'$ by $.07x'$, using $x_R\le d/16$ and $\lambda'_H d/32<.07$. The high-rate $B$ term is at most $d y'/8$ by (9). The early bill is still bounded by $[(b-e)x'+dy']/2$. The late receipt is bounded by $.07(d/16)+dR/8+.02+.55(.16)+.6(.016)<.16$, with the same fee exceeding $.19$. No additional fill charges occur.

Finally for $B$ steps $y<e$, removing $x$ rows lowers each remaining column deficit by at most $z_A$, the total $A$ radius before reaching $e$. Hence $L(x,y)\ge\int_y^e d_0^\downarrow(r)\,dr-z_A(e-y)$. Integration loses at most $z_A e^3/6$ versus the displayed cubic functional, paid by the early plateau inversion cost. Completion first with the columns sorted by decreasing $d_0$ attains the functional. This proves the general mask theorem.

The [rational verifier](verify_width_extension.py) checks the uniform bounds (9) on the split bracket for $s\le1/8,1/4,2/5,431/1000$ at $e\le10^{-15},10^{-16},10^{-21},10^{-29}$ respectively. These are rectangular sufficient ranges: each replay uses independent worst endpoints for $s,e,a$. It also tests the common-set inequality on every internal graph and current row mask for two through five vertices. [Recorded results](width_extension_checks.json)
