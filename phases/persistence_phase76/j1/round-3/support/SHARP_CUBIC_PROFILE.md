# Sharp cubic profile, stability, and arbitrary interleaving

All scores are limiting designated-original lifetime scores. The notation and previously paid debits in Case A are from MAX_HOLE_2_PERCENT.md (two-cap theorem); the support reduction in Case B is Theorem 2 of Junqi's [GRAPH_LIMIT_REDUCTION](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md). Neither case needs a claim about the unrestricted supremum.

Take $a+b=1$, $.42\le a\le.47$, with $B$ the larger side. Write $D=ab\kappa$ for the unordered missing cross mass. In *relative* units let $d(t)$ be the nonincreasing rearrangement on $[0,1]$ of B-vertex missing A-degree divided by $a$. Thus $\int d=\kappa$. Set $H(y)=\int_y^1 d(t)dt$. Use either hypothesis:

* **A.** An actual bipartite original prefix; every relative missing degree on both sides is at most $K=.02$, up to vanishing error. Set $R=.5$. No support assumption. All suffixes, including interleaved ones, are allowed.
* **B.** A graphon prefix $W$ with support exactly the complete biclique on these sides (almost everywhere); use $d$ from $1-W$ on the cross product. Set $K=1,R=.19$. No degree caps. This is an upper bound for every sequence converging in cut distance to $W$, not an assertion of attainability on each individual approximating sequence.

Then
$$
 q\le F(a)-D^2/2-ab^3\,J_R(d),\qquad
 J_R(d)=\frac12\int_0^1 \min(t,R)^2 d(t)\,dt.                 \tag{1}
$$
When $d$ vanishes beyond $R$, equality is attainable for **each** allowed pattern: fill first, then grow the optimal complete-biclique cliques, choosing the B activation rank by decreasing deficiency. In Case A this attains the limiting bound for the individual bipartite sequences; in Case B it attains the fixed-graphon envelope. In particular this conclusion does not require nested missing neighborhoods or a small common support on A.

## A. Retaining the early credit loss

Use relative internal radii $x,y$, $U=1-x,V=1-y,P=UV$, $dT=a^2x\,dx+b^2y\,dy$, and relative live mass $\ell$. Denote the still-unfilled relative mass by $M$, relative dead original mass by $W_d=1-\kappa-\ell$. The comparison identity from the two-cap theorem is
$$
 q=F(a)-D^2/2+ab\left[\int(\ell-P)dT-I-ab\int W_d\,d(-M)\right],
$$
where $I$ is the complete-path order loss **in bracket units**. On B increments with $y\le R$, let $x_0=\min(1/2,x_R)$, where $x_R$ is the A radius when B first reaches $R$.

If $x\le.5$, both residuals are at least $.5$. Let the positive-internal-degree masses be $x+t_A,y+t_B$. The actual inactive rectangle contains at least $H(y)-K(t_B+x+t_A)$ original holes: removing any $y$ columns deletes no more than the top-$y$ deficiencies, and every extra removed vertex costs at most $K$ per relative unit. Count the live mass incident to each positive-degree set by $L_A,L_B$. From the two-cap weighted missing-incidence bound with $\lambda=.2$,
$$
 L_i\le .2 t_i+ M/16.
$$
This follows by completing the square in $L_i\le 2Kt_i+\sqrt{2t_i/r_i}\,M_i$ with $M_i\le Kr_i$ and $r_i$ the positive-degree mass; zero mass is trivial. Also $Vt_A+Ut_B-t_A t_B\ge(Vt_A+Ut_B)/2$. Hence
$$
 \ell-P\le-H(y)+Kx+M/8-.03(t_A+t_B).
$$
In particular, weakly active vertices have been counted even if they enjoy a positive live reward. If $x>.5$ then $x_0=.5$ and $H(y)\le K= .04x_0$. Thus for every such early B increment one may **add** $H(y)-.04x_0$ to the left of the old upper estimate for $\ell-P$, at extra charge at most $M/8$ in the central region only. The central upper estimate being replaced is nonnegative. The negative term $-.03(t_A+t_B)$ can be retained where $x\le.5$.

The extra rate per outstanding hole integrates to at most $.36/64$ because these B increments have clock mass at most $b^2/8$. All former fill debits still cover the increased charge. Indeed the central bound becomes $c=.07(.52)+.36/64<.24(.96)/4$. Before $\max(x,y)=.25$ the old instantaneous rate at most 1 becomes at most $9/8$, covered by $(9/8)(.52)/8<.24(.96)$ after factoring out $\max(x,y)$. In the paid tail,
$$
 c+1.22(.375\cdot.36+.05\cdot.16)<.24(.96)(.95).
$$
The premature-tail budget is unchanged: at most $.000105$ in bracket units, already paid by a priority inversion rectangle in $[.5,.75]\times[.9,.95]$ or its transpose.

The new inversion rectangle $[0,x_0]\times[.5,.75]$ is disjoint in area from both old ones. All its A increments precede the B increments, so the two-cap pooled priority comparison reserves at least
$$
 x_0(.75-.5)(3/16)(b^2-a^2)\ge .0028125 x_0
$$
of $I$. The error $.04x_0$ integrated over these early B increments costs at most $.04(.36)x_0/8=.0018x_0$. This leaves at least $.001 x_0$. Finally $\int_0^R H(y)y\,dy=J_R(d)$ by Fubini. This proves (1), with the following extra quantity available for subtraction on its right:
$$
 ab\left[.001x_0+.03\int_{\{B\text{ increments}:\,y\le R,\ x\le.5\}} (t_A+t_B)dT\right].                            \tag{2}
$$
All estimates can be read on finite graphs first: the inactive rectangle and incidence bounds apply to post-event states. Interpolate a single increment by its internal edge mass; monotone radii, monotone activation masses, and the Lipschitz function $H$ give vanishing quadrature errors. A cut crossing $R$ costs a vanishing clock interval. The inequalities then pass to subsequences (or apply to the finite profiles with an $o(1)$ error).

## B. Arbitrary fractional deficiencies on complete support

The support theorem advances all within-support fills first without changing the envelope. Internally the weighted live mask is then supported on pairs with both ends inactive: any positive internal degree forces positive codegree because the opposite cross support is full. At each cut take subsets of the active sets of relative masses $x,y$; these exist by clique capacity. The remaining rectangle has at most $P$ mass and contains missing weight at least $H(y)-x(1-y)$. Thus $\ell-P\le0$ always and $\ell-P\le-H(y)+x_R(1-y)$ on B increments up to $R$. There is no further fill charge. The rectangle $[0,x_R]\times[R,.75]$ gives inversion loss at least $(.75-R)(3/16)(.06)x_R$. This exceeds the error $.36(R^2/2-R^3/3)x_R$ by at least $.0006x_R$. The same integration proves (1).

For equality in either case, the pooled optimal path starts by growing B alone through at least $.75$ relative radius since $a<b$. During its first $R$ the actual missing weight left in the inactive rectangle under the indicated B ranking is precisely $H(y)$, and thereafter zero when $d$ is supported on $[0,R]$. The ranked clique order is realized in the limit by nesting cliques; each finite growing clique has at most two extra active vertices beyond its radius count. In B the fixed-support integral in the cited theorem directly evaluates this order.

## Sharp extremizers at given mass, and an inverse theorem

For $0<z=\kappa/K\le R$, put $L=\int_z^1 d(t)dt$. From (1),
$$
 q\le F(a)-D^2/2-\frac{D^3}{6(aK)^2}
                  -ab^3\frac{z L^2}{3K}.                       \tag{3}
$$
Indeed the minimum of $J_R$ is attained by $K1_{[0,z]}$, with value $Kz^3/6$. Subtract this profile and center the weight at $z^2/2$. The positive tail costs nonnegatively; the deficit inside $[0,z]$ has mass $L$ at density at most $K$. Its least possible cost is $K\int_{z-L/K}^z(z^2-t^2)dt/2\ge z L^2/(3K)$. Also $2L$ is the $L^1$ distance to the minimizing degree profile. At zero defect use (1).

In A the mass-only bound is sharp for every $\kappa\le.01$: omit a $K$ fraction of A on each of the first $z$ columns, distributing them uniformly by cyclic intervals (column coordinate scaled by $1/z$). Every A row then misses $zK\le K$. Rounding or independent sampling with vanishing cap slack gives finite examples. In B the mass-only bound is a **supremum** for $\kappa\le .19$: take missing degree $1-\epsilon$ on the first $\kappa/(1-\epsilon)$ columns, with constant positive cross weight $\epsilon$ there. The optimal B-only initial stage extends through $.75$, so this achieves the limiting cubic value even at $\kappa=.19$ as $\epsilon\downarrow0$. Positive full support precludes $d=1$ on positive measure, hence it does not attain the mass-only bound for $\kappa>0$.

This is not a reduction of all incomplete bipartite graphs to completion first. Outside these hypotheses neither (1) nor such a reduction has been established here.
