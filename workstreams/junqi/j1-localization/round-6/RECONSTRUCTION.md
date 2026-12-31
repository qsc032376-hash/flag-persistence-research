# H29–31 · Reconstruction by individual cutoffs

This test does not require optimality of a root or a sign assumption on
the timing of a suffix pair. Use any binary history with atomless death
measure and uniform suffix mass clock as in [the signed identities](SIGNED_TIME.md).
Assume $h>0$. Use the **same** graph and the same deadlines throughout.
In particular this applies to an attaining deterministic order.

## A measurable ranking and its exact obstruction

At vertex $x$ write $\mu_x$ for the distribution of incident original
deaths and $\nu_x$ for that of incident suffix births, using neighbor
mass without normalizing. The former has total mass $f_x$, the latter
$1-f_x$. These fiber laws may have atoms. Put
$$
 I_x=\int_{b<D}d\nu_x(b)d\mu_x(D),\qquad
 I=\int I_x\,dx .
$$
Then $0\le I\le\sigma$. The common third label on the two spokes
in such a triple cannot be joined to the other original endpoint
before $D$, by the witness constraint. Thus the triple has exactly
one original, and only one of its two competing suffix contacts
can qualify. Formally, fix the unordered original $ij$ and integrate
in $z$. Among the two orientations at most one contributes, and
the mass available is $\int_W(1-f_i-f_j)\,di\,dj/2=\sigma$.
Equality $I=0$ is equivalent to $b_{xy}\ge\max(T_x,T_y)$ almost
everywhere on suffix pairs by disintegration, with $T$ the last
spoke horizon. This statement also handles ties.

Choose any measurable $\theta_x\in[0,S]$ and rank by $\theta_x$,
using continuous private keys at atoms. Let
$$
 u_x(t)=\int(D-t)_+d\mu_x,\quad v_x(t)=\int(d(t)-d(b))_+d\nu_x,\quad
 p_x(t)=\mu_x((t,S]),\quad z_x(t)=\nu_x([0,t)).
$$
A successful disjoint comparison $b_e<D_g$ can be lost only when
some event endpoint $x$ and some original endpoint $y$ have
$\theta_x\ge\theta_y$. Denote $M_e=\max_{x\in e}\theta_x$,
$m_g=\min_{y\in g}\theta_y$. Use the following disjoint tests.

1. If $m_g\le b_e$, integrate in events. Uniformity costs at most
   $\int u_y(\theta_y)\,dy$.
2. Of the remainder, if $M_e\ge D_g$, integrate in originals.
   Atomlessness costs at most $\int v_x(\theta_x)\,dx$.
3. Otherwise we must have $b_e<m_g\le M_e<D_g$. The mass is at
   most $PZ$ where $P=\int p_x(\theta_x)\,dx$ and
   $Z=\int z_x(\theta_x)\,dx$. The disjoint event and original
   are independent. One can replace this product by the smaller
   integral of $1_{b_e<m_g\le M_e<D_g}$ over their actual laws.

Thus with $r$ this single ranking,
$$
 q-Q_{\rm v}(W,r)\le\int(u_x+v_x)(\theta_x)\,dx+PZ.           \tag{1}
$$
Omitting the third case from this proof would leave comparisons
unaccounted for. Alternatively every lost comparison has **either**
$m_g<D_g$ **or** $M_e>b_e$. Paying for these two unions directly
gives $q-Q_{\rm v}\le SP+hZ$. There is no need for independence
between the two endpoints of a given pair under its conditional law.

## Two bounds after eliminating the cutoffs

First let $c_x=\inf_t(Sp_x(t)+hz_x(t))$. For every incident original
death $D$, $h\nu_x([0,D))\ge(c_x-S p_x(D))_+$. Under $\mu_x$,
$p_x(D)$ is stochastically no larger than uniform mass rank on
$[0,f_x]$, since it takes the left end of each tied interval in
decreasing order. Since $c_x\le Sf_x$ by taking zero,
$$
 hI_x\ge\int_0^{f_x}(c_x-Sw)_+dw=c_x^2/(2S).
$$
Approximate the infimum measurably using rational times, both
endpoints and the quantiles of $\mu_x+\nu_x$ at rational fractions
of total mass. These are measurable functions of $x$, include all
atoms, and suffice by continuity at every other point. Take the
first choice within $\epsilon$ of the countable infimum. This
procedure applies to the next test as well.

Second put
$$
 A_x=\int_{b<D}\int_b^D[d(t)-d(b)]\,dt\,d\nu_x(b)d\mu_x(D),
 \qquad A=\int A_x\,dx.
$$
Let $l_x=\min_t (u_x(t)+v_x(t))$. By continuity this minimum exists.
As $-u'_x=p_x$ almost everywhere, Tonelli gives
$$
 A_x=\int_0^S v_x(t)p_x(t)\,dt
   \ge\int_0^S(l_x-u_x(t))_+(-u'_x(t))\,dt=l_x^2/2 .
$$
Here $u_x(S)=0$ and $u_x(0)\ge l_x$. For a computable bound on both
costs fix any $\lambda,\eta>0$, set
$$
 L_{\lambda,\eta}=\int\inf_t\{u_x(t)+v_x(t)+\lambda p_x(t)+\eta z_x(t)\}\,dx.
$$
At the approximate optimizer $\lambda P+\eta Z\le L_{\lambda,\eta}+\epsilon$.
Using $PZ\le(\lambda P+\eta Z)^2/(4\lambda\eta)$ and convexity in
$\lambda P+\eta Z$ on this interval gives the second bound below.
Apply [the ranked theorem](SHARP_RANKED.md) to each ranking separately
and let $\epsilon$ tend to zero. The result is
$$
 q\le B_*-J(s)+\min\left\{
 \int\sqrt{2hS I_x}\,dx,\
 \inf_{\lambda,\eta>0}\max\left(L_{\lambda,\eta},
                  L_{\lambda,\eta}^2/(4\lambda\eta)\right)
 \right\}.                                                    \tag{2}
$$
One may also use $\int\sqrt{2A_x}\,dx+PZ$ at a measurable minimizer
of $u_x+v_x$, for instance the leftmost one obtained from the running
minimum on rational closed intervals. The area $A$ prices actual
overlap duration and the increment of the death curve on that overlap.
No monotonicity of the death density is needed.

In particular a maximizing history at $s>0$ must have
$I\ge J(s)^2/(2hS)$ by Cauchy. Taken together with the strict
[augmentation obstruction](COUNTEREXAMPLES.md), this shows precisely
why pointwise reconstruction by horizon sorting is a substantive
requirement. An attaining prefix of positive edit with either test
in (2) strictly below $J(s)$ cannot be globally optimal. No upper bound
of that strength for every extremal order has been proved.

## Independent late-support obstruction

Here is a test on the actual live graph at each cut $t$. A matching
means a symmetric nonnegative density supported on live originals,
of row sums $a(x)\le1$ and unordered mass $m=\int a/2$.
Absolute continuity with respect to the live edge law is essential.
With $J_t$ the installed graph and $w=1-2m$,
$$
 h+t\le 1/2-m+m^2.                                           \tag{3}
$$
Indeed installed degrees at the ends of a live pair sum to at most
one, giving $\int a\deg_{J_t}\le m$. For almost every vertex its
installed neighborhood meets the matching in at most one endpoint
per edge, so its installed degree weighted by $a$ is at most $m$.
The remaining degree weighted by $1-a$ is at most $w$. Hence twice
installed mass is at most $m+w(m+w)$, proving (3).

Suppose a measurable error $\epsilon(t)\ge0$ is given with such
matchings of mass at least $\rho\sqrt{\ell(t)}-\epsilon(t)$
(or arbitrarily close), $0\le\rho\le1$. No measurable choice of
matching is needed. The right side of (3) is decreasing and
1-Lipschitz up to $1/2$. Integrating against the death law gives
$$
 q\le h/2-h^2/2-(2\rho/3)h^{3/2}+\rho^2h^2/2
                       +\int\epsilon(t)\,d\mu(t).
$$
Use $q=\int(h+t)d\mu-h^2/2$ and the atomless uniform mass ranks
$\ell(t)$ under $\mu$. The polynomial part is increasing in $h$
on $[0,1/4]$, since its derivative is at least
$(1-\rho)^2/4$ by evaluation at $1/4$. At $\rho=.92$ it is at most
$3/32-\rho/12+\rho^2/32<B_*-.00019$.
Thus a necessary obstruction is actual deficiency on a set of
positive death mass. This is independent of the expansion test
in [the promotion proof](PROMOTION.md), which concerns only specified
contact sets. A matching in the entire original graph alone would
not suffice here.
