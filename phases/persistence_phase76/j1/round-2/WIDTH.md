# J1 · A width certificate for the remaining two-patch profile

This extends Junqi's balanced E5 profile argument (workstreams/junqi/e5-profile at 7c808e7) with a **zero row threshold**. It bounds the actual score, not just its gap to the unrestricted optimum. All quantities use total population mass one and unordered pair mass. There is no stationarity or moment assumption.

**Theorem.** Let a triangle-free designated prefix admit two parts $A,B$ of equal mass, with total original mass $.24007\le h\le .24013$. Assume original cross degrees at least $.25$ on $A$ and $.48$ on $B$. Then for every completion the limiting designated lifetime satisfies

$$
 q\le\begin{cases}
 1397400425507/32000000000000 &\text{if all originals cross},\\
 1397781101547/32000000000000 &\text{in general}.
 \end{cases}
$$

Both bounds are below $.043681<B_*$. For a finite graph add $2/n$ to bound the normalized score. These are sufficient conditions, not a proof that all near-extremizers have such a cut.

**Application.** In §6 of Junqi's E5 profile the row deficits are $.25,k,0$ with $k=.000847592/.0049<.25$, and the column deficits are $.02,.0196$. The row and column masses in that example give $h=.2401$, so the first bound holds. It works for any arrangement satisfying the same caps, without using the particular cyclic construction. Internal originals are genuinely permitted by the second bound: two rows with disjoint half-column neighborhoods can be adjacent.

## Proof

We give details for finite orders in the limit, equivalently atomless conditional pair-mark kernels. The facts used are that live original edges have no common present neighbor, that the insertion measure has no atoms, and that pair capacities are products of masses. For conditional pair marks, the product of a live conditional probability and two present probabilities at a possible witness vanishes almost everywhere; hence the same neighborhood statements apply up to null sets by Fubini.

Write $a=b=.5$, $m=.02$, $k_0=.25$. No original lies inside $B$, since two columns have intersecting original neighborhoods. Every row has an original column neighbor; its internal original neighbors must miss this column, so its internal original degree is at most $m$. Let $h_c$ be the original cross mass and $D=ab-h_c\le .01$. Reorder all originals to put cross originals first, preserving prefix reward by triangle-freeness and leaving every suffix graph unchanged. For conservative credits extend first through the prefix. From then on use radii $x,y$ with $x^2/2,y^2/2$ the internal insertion masses, **including internal originals**. Put $ds=x\,dx+y\,dy$. Let $M$ be currently missing cross mass, $\ell$ the live cross original mass.

A column is active if it has positive current internal degree. Its live mass is at most $m$, since any of its internal neighbors must miss all its live rows. The active mass $P$ is at least $y$ by edge capacity. Therefore a cross fill at radii $x_f,y_f$ loses at least $.46y_f$ against provisional credit $h_c$. Charge missing crosses during internal events at rate $\lambda(y)=11y/5$. Each such cross pays at most
$$
 (11/5)(y_f x_f^2/2+y_f^3/3)\le (11/5)(1/8+1/12)y_f\le .46 y_f
$$
before its fill. Every live internal original has endpoints of combined current missing cross degree at least $b$, so integrating its incidences bounds the live internal original mass by $\eta M$, $\eta=m/b=.04$ (take $\eta=0$ if all originals cross). Its fill contributions cost at most $\eta D^2/2$. Consequently
$$
 q\le ((ab)^2-D^2)/2+\eta D^2/2+\int [\ell-(\lambda(y)-\eta)M]ds. \tag{1}
$$

**Active columns.** Write $M_1,\ell_1$ for the active portions. For any row write $p,z$ for its active live and missing degrees. Each live/present ordered active pair on that row must lack the internal edge. Its row weight integrated over all such rows is at most $m$ by the active live cap. Thus $\int_A p(P-z)\le m(P^2-y^2)$. For $0<C\le1$, $P>0$,
$$
 p-Cz\le\frac{(1+C)^2}{4C}\frac{p(P-z)}P.
$$
By affinity check $p=0$ and $p=P-z$; at the latter endpoint the slack is $((1+C)(P-z)-2CP)^2/(4CP)$. Hence
$$
 \ell_1\le\min\{mP,\;m(1+C)^2(P-y)/(2C)+CM_1\}. \tag{2}
$$
This includes $P=0$ by inspection.

**Inactive columns.** Let their mass be $\nu\le V$, and write $M_0,\ell_0$ for their missing and live masses. The supremum $Z$ of currently empty rectangle areas there is at most $M_0$ and at most $mk_0=.005$: positive-area rectangles are at most $m$ rows by each column's original degree and at most $k_0$ columns by each row's original degree. For any $\rho\ge Z$ and $i\le x$ let $r$ count rows without live inactive neighbors. On every other row let $d,l$ be its current internal degree and its live inactive degree. Its internal neighbors must miss all its live columns, whence
$$
 d\le m,\quad l\le V,\quad dl\le\rho,\quad d>0\Longrightarrow l\le k_0.
$$
In particular both following convex nondecreasing bounds hold independently:
$$
 V-l\ge \phi(d),\qquad
 \phi(d)=(Vd-\rho)_+/m\quad\text{or}\quad \phi(d)=(V-k_0)_+d/m. \tag{3}
$$
The first follows by dividing by $d$ when positive. **At $d=0$ both right sides are exactly zero**, so no width restriction on $l$ was used at a zero-degree row. The second is the step bound with threshold zero; its denominator is $m$, not the threshold.

By counting internal pairs touching live rows, $i^2\le r^2+2\int_{l>0}d$. For $r<a$ Jensen gives
$$
 D_r=(i^2-r^2)_+/(2(a-r))\le m,\qquad
 \ell_0\le(a-r)(V-\phi(D_r)).
$$
At $r=a$ take zero. For $t\in[0,m]$ the least feasible $r$ for $D_r\le t$ is $R_t=0$ if $i^2\le2at$, and otherwise $t+\sqrt{i^2-2at+t^2}$; in particular $R_0=i$. For each choice in (3) take the maximum of
$$
 (a-R_{t})V,\qquad (a-R_m)(V-\phi(m)),\qquad
 a(V-\phi(i^2/(2a)))\ \text{if }i^2\le 2am,
$$
where $t=\min(m,\rho/V)$ for the area choice and $t=0$ for the step choice. At $V=0$ take zero. Indeed for $D_r\le t$ use the first term, and on $r\le i$, $t\le D_r\le m$ the expression is convex quadratic in $r$ on every feasible interval, so the endpoints at $D_r=t,m$, $r=0,i$ suffice. The least feasible radii bound either branch of each boundary. Take the smaller maximum as $W$.

**Integer path bound.** The attached verify_width.cpp uses $R=2000$ length units per population, $S=1000$ per side, $R^2$ area units. For radii bounded below by $i/R,j/R$ slice $R^2 Z$ into closed intervals $[p,\rho]$ with endpoints $0,4000,8000,12000,20000$. Use the upper endpoint in $W$ in integer units. The code rounds down square roots and subtracted costs, rounds up the width $\rho/m$ at the $m$ boundary and checks $R_0=i$ in integer units. Let $D_+=39720$ in the cross-only case, $40000$ otherwise, $h_+=960520$. Put $v=S-j$, $V=\lceil R\nu\rceil\le v$, $\pi=11j/(5R)-\eta$, $\pi_+=\max(\pi,0)$. By (2), each of the following is an upper bound on $R^2(\ell-\pi_+ M_1)$:
$$
 h_+,\quad\max_{0\le V\le v}(W+40(S-V+1)),\quad
 \max_{0\le V\le v}(W+c(v-V+1))+\lceil D_+(C-\pi_+)_+\rceil,
$$
with $c=\lceil40(1+C)^2/(2C)\rceil$, $1/C\in\{1,2,3,4,6,8,10,12,16,20,24,32,40,48,64\}$. The extra unit covers rounding $V$. From the minimum subtract $\lfloor\pi_+ p\rfloor$ and add $\lceil D_+(-\pi)_+\rceil$, then maximize over slices to get $L_{ij}$. Thus the negative-price case is included and the two charges concern disjoint holes. Maxima over $V$ are running prefix maxima.

Sort the two radial block sequences by block starts, resolving ties arbitrarily. In a block reaching start counts $i,j$, at least $(i-1)_+,(j-1)_+$ blocks have finished throughout that block. Its reward in units $1/(2R^4)$ is at most $L_{(i-1)_+,(j-1)_+}$ times $2i-1$ or $2j-1$ according to direction. Maximize over the two predecessors at each cell beginning at zero. Add $S^4-(S^2-h_+)^2$ and, in the mixed case, $40000^2/25$ for (1). All radicands are below $10^{13}$, scores below $10^{13}$, and the final integer comparisons fit signed 64-bit. For the finite correction, blow each vertex up into an equal interval, play consecutive pair blocks with continuous marks, and append diagonal blocks last. Every successful comparison of four distinct labels persists since a new witness before it would project to an old one. At most $2n^3$ comparisons involve repeated endpoints.

Replay with assertions enabled:

~~~sh
c++ -std=c++17 -O3 -Wall -Wextra -pedantic -fsanitize=undefined -fno-sanitize-recover verify_width.cpp -o /tmp/j1-width
/tmp/j1-width
~~~

Expected:
~~~
step  1397400425507/32000000000000
with internal originals, step  1397781101547/32000000000000
~~~
