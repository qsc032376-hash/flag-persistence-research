# J1 · A cut-free quantile test and the complete limiting omission law

Use the **quadratic regime and the same analytic assumptions** as QUADRATIC_CONE.md: arbitrary triangle-free designated prefixes and legal suffixes, $s=D_*\downarrow0$, $q\ge B_*-Ms^2$ for some fixed finite $M$. These are limits first; this theorem is not a finite-radius certificate. Write $a=\alpha_*, b=1-a, c=b-a, K=-F''(a)$, and $f$ the full original degree function. No cut needs to be found to compute the observables below (other than the normalizing edit $s$).

Along a subsequence take
$$
 d=\lim(h-ab)/s,\qquad v=\lim\sigma/s,\qquad
 Z=\lim\frac1s\int(a-f)_+^2 .
$$
Set
$$
 u=v+Z,\qquad w=(d+u)/c,\qquad r=(-w)_+,\qquad
 \Lambda(t)=\lim\frac1s\sup_{|T|=ts}\int_T (a-f)_+ .
$$
Take limits along one common subsequence. Then
$$
 \boxed{1=u+|w|-2\Lambda(r)},\qquad
 \boxed{\liminf\frac{B_*-q}{s^2}\ge\frac{Kw^2+u^2}{2}} .
$$
Thus the density, one-edge-triple mass and **one lower partial second moment** determine the tilt, missing mass and sharp quadratic cost. The lower degree quantile at a *determined* mass $rs$ tests geometric feasibility. In the old cone, $d,v$ alone did not specify the missing mass. A further necessary condition is $s^{-1}\int(f-b)_+^2\to0$.

## Whole law and converse

There is a finite nonnegative measure $\mu$ on $[0,a]$ with mass $u$, first moment $Z$, and
$$
 \Lambda(t)=\inf_{0<\lambda\le a}
 \left[t\lambda+\int_{(0,a]}(1-\lambda/z)_+\,d\mu(z)\right].
$$
The mass at zero represents diffuse omissions and contributes nothing to a bounded top quantile. The limit holds uniformly for $t$ in bounded intervals. Moreover for each integer $j\ge1$,
$$
 \lim\frac1s\int(a-f)_+^{j+1}=\int z^j\,d\mu(z).
$$
The converse is sharp: take any such measure and $w\in\mathbb R$ satisfying the boxed transport equation, with $u=\mu([0,a])$ and $r=(-w)_+$. There exist bipartite prefixes and fill-first completions with these quantiles, $d=cw-u$, $v=u-\int z\,d\mu$, and equality at the boxed quadratic cost.

Even if restricted to polynomial degree statistics (ordinary stars), the entire measure is identifiable:
$$
 \lim\frac1s\int (f-b)^2(a-f)^{j+2}
 =\int(c+z)^2z^{j+1}\,d\mu(z),\qquad j=0,1,\ldots .
$$
These are the moments of $z(c+z)^2\mu$, determining its integrals against continuous functions by polynomial approximation. In particular $Z$ is recovered by testing against $1/(c+z)^2$. Recover $u=v+Z$, hence also the atom at zero. A positive atom away from zero can encode an entire group of deficient vertices; shrinking this to its first moment need not preserve the top-quantile test.

## Proof

Use only the established one-sided cut and transport in QUADRATIC_CONE. Remove $o(s)$ internal originals, changing the degrees by $o(s)$ in $L^1$. This changes each displayed Lipschitz test and every top integral by $o(s)$ before dividing. In the bipartite remainder the small side has mass $p=a+ws+o(s)$, total holes $us+o(s)$ and uniformly $o(1)$ missing degree there. Its degrees are uniformly $b+o(1)$ and have $L^1$ deviation $O(s)$ from $b$. This gives negligible contribution to the lower tails and to the displayed star tests, and also proves the upper-tail assertion since opposite degrees are at most $p$.

On the large side $f=p-m$ for the omission degree $m$. Define $\mu_s$ to be the pushforward of $m\,dx/s$ by $m$. It has bounded mass, supported on $[0,p]$. Extract a weak limit $\mu$ supported on $[0,a]$. Replacing $(a-f)_+$ by $m$ costs $O(s)$ pointwise, hence $O(s^2)$ on a top set of mass $ts$. For the integrated powers of order at least two, the error is bounded by $O(s)\int(m+s)=O(s^2)$; the same argument works for the polynomial tests. Finally $\sigma/s\to u-\int z\,d\mu$ by the hole-square identity. This proves all moment claims and recovers $w$ from the density.

For a top integral of $m$ the finite threshold formula is $\inf_{0\le\lambda\le1}[t\lambda+\int(m-\lambda)_+/s]$, by taking the upper level set with ties split. Each fixed positive threshold passes to the weak limit. For a sequence of minimizing thresholds tending to $\lambda>0$, use uniform continuity away from threshold zero. If instead they tend to zero, restrict the integral to $m>\rho$ for any continuity point $\rho>0$ of $\mu$ and then let $\rho\downarrow0$: the liminf is at least $\mu((0,a])$, the limit of the claimed expression at $0+$. Thus no degree mass diffusing at zero creates a fictitious top quantile. Uniformity follows from the common Lipschitz bound. Apply the prior transport identity and lower bound.

For the converse first use any finite atomic $\mu$. For each atom at $z>0$ of weight $m_z$, use $(m_z/z)\epsilon$ large-side rows with omission $z$ (capped at $p$). Spread the zero atom over $\epsilon^{3/4}$ rows as in QUADRATIC_CONE and take $p=a+w\epsilon$. Concentrate these modified rows at the start of the large-side clock. As in the previous construction the additional suffix cost is $O_\mu(\epsilon^{5/2})$ and the fill loss half the squared omitted mass. The edit divided by $\epsilon$ tends to $u+|w|-2\Lambda(r)$ by the same toggling argument before imposing normalization. For general $\mu$ approximate weakly by atomic measures of the same total mass. The threshold argument above gives convergence of the quantiles, so the auxiliary edit ratios tend to one, even if not exactly one at an intermediate approximation. Take a diagonal sequence, first fixing each atomic approximation and then making $\epsilon$ sufficiently small for its estimates and the first increasing number of moment tests. This proves the sharp characterization.

## Example separating the quantile from all three scalar inputs

Take $u=.25$, $r=.85$, $w=-r$, and $Z=.025$. The transport equation requires $\Lambda(.85)=.05$. A measure with mass $.0625$ at $.4$ and the remainder at zero gives $\Lambda=.0625$; putting everything at $.1$ gives $.085$. Both fail. To see a feasible and an infeasible law with the same scalar inputs, use instead $r=.9$, so the required value is $.075$. The second law gives $.09$, hence fails. The first law gives $.0625$; by continuity an intermediate mixture gives exactly $.075$. In fact putting $1/5$ of the second law and $4/5$ of the first gives $.05+.05=.10$ (the two nonzero populations fit in $.9$). The required mixture is therefore $1/15$ of the second and $14/15$ of the first, giving $7/120+1/60=.075$. Their shared $d=-.9c-.25$, $v=.225$, $Z=.025$ are insufficient to separate them. The infeasible laws are **not** claimed to be realizable at that prescribed edit.
