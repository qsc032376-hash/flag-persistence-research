# What changing the core order contributes at second order

**PROVED — ANALYTICAL.** There is an exact formula for the upper second derivative of the *optimized* score. It explains why even the exact optimal-core schedules and their two-exception credits do not give a complete Hessian calculation.

Fix a typed prefix profile, in core units. On its compact feasible marked-law space $\mathcal P$ write the continuous coefficients of the four-vertex polynomial as $P_0,J,P_2,P_3,P_4$, as in the [first variation](FIRST_VARIATION.md). Put $F=\max P_0$, $J_*=\max_{P_0=F} J$ and $\mathcal A=\{P_0=F,\ J=J_*\}$. For $p\in\mathcal A$ define the nonnegative extended real number
$$
 K(p)=\lim_{\epsilon\downarrow0}
 \sup_{\substack{\operatorname{dist}(q,p)<\epsilon\\P_0(q)<F}}
 \frac{(J(q)-J_*)_+^2}{4[F-P_0(q)]},
$$
with supremum zero for the empty set. Any metric for convergence of typed marked laws gives the same definition. Then
$$
 \limsup_{t\downarrow0}
  \frac{V(t)-F-tJ_*}{t^2}
   =\max_{p\in\mathcal A}\bigl[P_2(p)+K(p)\bigr].              \tag{S}
$$
If optimization is restricted to the exact face $P_0=F$, the limit exists and equals $\max_{\mathcal A}P_2$ by a second application of first-order compactness. On the full space (S) makes no assertion of existence of a two-sided Taylor expansion.

**Proof.** A maximizing law $q_t$ has all its cluster points in $\mathcal A$ by the first-order argument. For $\delta=F-P_0(q)>0$ and $j=J(q)-J_*$, completing the square gives $-\delta/t^2+j/t\le j_+^2/(4\delta)$. If $\delta=0$, then $j\le0$. Continuity of $P_2$ and boundedness of the higher terms give the upper inequality along every maximizing subsequence. Conversely $p$ itself realizes $P_2(p)$. If $K(p)>0$, take $q_i\to p$ with $\delta_i>0,j_i>0$ approaching the defining ratio (diverging when $K=\infty$), and choose $t_i=2\delta_i/j_i$. Since $\delta_i\to0$ and the ratio is bounded away from zero, $t_i\to0$. At those $t_i$ completion of the square is equality. This gives the reverse inequality. The upper envelope defining $K$ is upper semicontinuous on the compact face, so the displayed maximum exists, including in the extended-real case.

**A positive contribution forced by a genuinely partial root.** Let every exceptional vertex be a copy of one independent type with original neighbors of mass $d$ on $A$, $0<d<a=\alpha_*$. Write $m=a-d$. Its infinitesimal gain is $J_*=4B_*$, and on the maximizing face
$$
 P_2\le h/2+ad-d^2/2=a/2-m^2/2,\qquad h=ab.
$$
Indeed at equality all contacts with $A$ occur by internal core coordinate zero and $B$ contacts occur at activation. The root originals are dead in mass at positive core time. The core-original/exceptional-pair credits are at most $h/2$. Two single-exception contact events give at most $d^2/2+d(a-d)$: during the original prefix only the earlier of each two originals can be credited, and additional zero-coordinate fills to $A$ have mass $a-d$. Contacts to $B$ carry no mass at coordinate zero. There are no original pairs within the independent exceptional type. This is a bound on an explicit coefficient on the optimizing face. [Equality chronology](EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

On the other hand completing the cut and activating the fast exceptions first yields
$$
 V(t)\ \ge\ (1+t)^4F\big(a/(1+t)\big)-t^2m^2/2-O(t^3).
$$
Since $F'(a)=0$ the right-hand side has second coefficient $6B_*+a^2F''(a)/2-m^2/2$. Subtracting the face upper bound and applying (S) gives
$$
 \max_{p\in\mathcal A}K(p)\ \ge\
 6B_*+a^2F''(a)/2-a/2\ >\ 1/500 .
$$
The same positive discrepancy persists for every fixed $0<d<a$. Thus an order change away from the exact maximizing core face is necessary even for the **attainable lower bound** on this second variation. Merely counting direct two-exception credits at fixed maximizing schedules underestimates the unrestricted upper second derivative. The strict rational comparison follows from the restricted curvature enclosure. [Arithmetic](CONSTANT_CERTIFICATE.md) · [Fill-first and full-support bounds](SECOND_ORDER_RIGIDITY.md)

For a fixed one-sided profile with $F=B_*,J_*=4B_*$, an upper bound strictly below $6B_*$ on the right of (S) proves a quadratic loss in whole-graph units for all sufficiently small $e$. A value above $6B_*$ yields an asymptotic counterexample via a sequence of positive $t$. Equality requires higher-order information. This criterion fixes the core split and the profile; a universal signed edit inequality must also control varying profiles and side proportions. Uniform bounds on $K$ for binary missing rectangles under arbitrary suffixes remain open.
