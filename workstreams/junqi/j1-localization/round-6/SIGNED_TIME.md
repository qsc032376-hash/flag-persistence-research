# H29, M31–34, M36, M39 · Accounting on the death clock

Use a deterministic binary history as in [Round V §§1–3](../round-5/ZERO_DEFECT.md).
All symmetric pair sets have unordered mass $dx\,dy/2$. The triangle-free
originals $W$ have mass $h$. Suffix births $b$ push suffix mass to
Lebesgue measure on $[0,S]$, $S=1/2-h$. Write $D_g$ for the maximal
death tag of original $g$, $d(t)=|\{D\le t\}|$ and $\ell=h-d$.
Throughout assume the aggregate death law is atomless, including in the signed version allowing late pairs. At a fixed-prefix optimum this follows from the window inequality.
Let $T_x$ be the essential last spoke death, zero on an empty fiber.
Rank the vertices by $T$, breaking atoms with private independent
uniforms. Denote these uniform ranks by $r_x$. Use $Z,L$ of
[M37](SHARP_RANKED.md). Write $m_e=\max(r_x,r_y)$ for suffix
$e=xy$, $n_g=\min(r_i,r_j)$ for original $g=ij$ and
$U_e=\max(T_x,T_y)$. Put $a(t)=|\{T\le t\}|$.

## 1. Two identities including tied horizons

At a global optimum the obstruction formula of Round V gives
$b_e\le U_e$ almost everywhere. Under this inequality define
$$
 P(t)=|\{e:b_e\le t<U_e\}|=t-Z(a(t)),\qquad
 B(t)=|\{g:D_g\le t<\min(T_i,T_j)\}|=L(a(t))-\ell(t).
$$
Thus $P$ measures installed pairs in advance of their endpoints,
and $B$ dead originals still in the tail. Let $\mu$ be the original
death measure. Then
$$
 \begin{split}
 G_{\rm early}&=\int P(t)\,d\mu(t)
   =\int_e[\ell(b_e)-\ell(U_e)],\\
 L_{\rm death}&=\int_g [Z(n_g)-Z(a(D_g))]
   =\int_e[L(m_e)-\ell(U_e)],\\
 q-Q_{\rm v}&=G_{\rm early}-L_{\rm death}.                  \tag{1}
 \end{split}
$$
Indeed $D_g\le\min(T_i,T_j)$ and the death law gives no mass to
the countably many atoms of $T$. Thus $n_g\ge a(D_g)$ almost
everywhere. For an independent event, $U_e<D_g$ amounts to
$m_e\le a(D_g)$ up to null pairs. Integrating gives the two forms
of the death debit. For the advance gain apply Tonelli to
$b_e<D_g\le U_e$. Subtract using the common prefix credit $h^2/2$.

More precisely, with $u(v)$ the generalized inverse of $a$,
$$
 L_{\rm death}=\int_0^1 [L(v)-\ell(u(v))]\,dZ(v).              \tag{2}
$$
Each jump of $a$ at $t$ is traversed in private rank order on
$(a(t-),a(t)]$. The integrand is nonnegative since a live original
has both endpoint ranks above the cut. This accounts also for
singular continuous $a$. When late pairs exist (1) still holds
if $P(t)=t-Z(a(t))$ is the signed difference between the mass
advanced across $t$ and that delayed across $t$. The two integrals
are tested separately in [time6.py](time6.py).

## 2. A joint bound by overlap at the actual live tail

At time $t$ put $U=\{T>t\}$, and write $g_x$ for live degree,
$f_x$ for original degree, and $d_x^0=\int_U W_{xy}\,dy-g_x\ge0$
on $U$. For a suffix incidence $xy$ already installed with $x\in U$,
every original neighbor of $x$ also adjacent to $y$ is already dead
at $x$. Let $N_x$ be the original neighborhood, and put
$$
 w_t(x,y)=|N_x\cap N_y\cap U|,\qquad
 K_t(x)=\{y:xy\text{ installed suffix at }t\}.
$$
Thus $w_t(x,y)\le d_x^0$ on these incidences. With
$\omega_t(x,y)=1$ for $y\notin U$ and $1/2$ for $y\in U$,
for every threshold $\theta>0$ we have
$$
 P(t)\le A_\theta(t)+
 \int_U \min\{1-f_x,\ C_x(t)d_x^0/\theta\}\,dx,               \tag{3}
$$
where
$$
 A_\theta=\int_U\int_{K_t(x)}\omega_t\,1_{w_t<\theta},\qquad
 C_x=\operatorname{ess\,sup}_{z\in U\cap N_x}
            \int_{K_t(x)\cap N_z}\omega_t(x,y)\,dy .
$$
Use zero on an empty fiber. The weighted incidence integral counts
each early pair once. For the high-overlap part interchange $y,z$.
A witness $z$ must be an already dead neighbor in $U$. The total
multiplicity at that oriented spoke is at most $C_x$. In particular
$\int_U d_x^0=2B(t)$ and $C_x\le1$. For the low-overlap part one
may enlarge $K_t(x)$ to the full nonneighborhood. Essential extrema
are measurable by rational superlevel tests. The witness test applies
simultaneously at all cuts by the triple constraint.

Let $\nu$ be the horizon distribution of suffix events, the pushforward
of $dZ(v)$ by $u(v)$. Put $\mu=g\,\nu+\mu_s$ for the Lebesgue
decomposition. At atoms of $\nu$ we have $g=0$. On the non-atomic
part $L(v)-\ell(u(v))$ equals $B(u(v))$ almost everywhere for $dZ$,
since $Z$ is absolutely continuous and the only nontrivial inverse
fibers are atom intervals of $T$. Thus for positive measurable $\theta(t)$,
$$
 q-Q_{\rm v}
 \le \int A_{\theta(t)}\,d\mu
      +\int (2g/\theta-1)_+ B\,d\nu
      +\int \min(t,2B/\theta)\,d\mu_s .                     \tag{4}
$$
For the singular term use $P\le t$. In taking the positive part
at atoms we discard only a nonnegative debit. Choosing $\theta=2g$
where $g>0$ cancels the high-overlap term there. In particular
if $\mu\ll\nu$ and $w_t\ge2g(t)$ on the relevant incidences
for $\mu$-almost all $t$, then $q\le Q_{\rm v}$. More generally
a right side strictly below $J(s)$ in [M37](SHARP_RANKED.md)
rules out a maximizing history at edit $s>0$. No claim is made
that overlap always suffices. A second comparison using missing
pairs appears in [the promotion theorem](PROMOTION.md).

## 3. Death slopes and unavoidable advance

For global optima put $\gamma=8C/(1-8C)>.538031726673$ as in
[Round V (5)](../round-5/ZERO_DEFECT.md). Its estimate
$d(t)\ge\gamma t$ is anchored at **zero**. It does not say
$d(t)-d(v)\ge\gamma(t-v)$ on every interval. For $t>0$ set
$A(t)=\int_0^t[d(v)-\gamma v]\,dv$. Reapplying reconstruction gives
$$
 d(t)\ \ge\ \sqrt{(1+\gamma)^2t^2+
                         2(1+\gamma)A(t)}-t.                 \tag{5}
$$
Indeed $(1-8C)(d(t)+t)^2\ge t^2+2\int_0^t d(v)\,dv$.
This also propagates a known excess. Since $d(t)+t\le1/2$ and
$(1+\gamma)t\le d(t)+t$, rationalizing (5) gives
$A'(t)\ge2(1+\gamma)A(t)$, hence $A(t)\ge A(v)\exp(2(1+\gamma)(t-v))$
for $v\le t$. For suffix pairs of mass $m$ the cumulative death
debit at their births is at least the integral of (5) over $[0,m]$
by monotonicity of $d$ and uniform births. Apply this once to the set
of all premature pairs of mass $R$. Then
$$
 J(s)+L_{\rm death}
 \le G_{\rm early}\le hR-\gamma R^2/2
 -\int_0^R\left(\sqrt{(1+\gamma)^2t^2+2(1+\gamma)A(t)}
                           -(1+\gamma)t\right)\,dt .          \tag{6}
$$
The lower bound uses $q=C\ge B_*$ and (1). Thus if $s>0$,
$R\ge J(s)/h$, even before the quadratic improvement. If $s=0$
the prefix is an optimal complete biclique and all its suffix pairs
join twins. The obstruction formula and their common neighbors force
$b_{xy}=\max(T_x,T_y)$ almost everywhere. In particular under the
strict comparison in §2, no maximizing history has premature mass.

### Nonbipartite alternative

For $h>25/121$ any nonbipartite maximizer has positive mass $e$ of
roots of degree at most $m=.36365$, by M37. More generally use any
such mass at any density. Put $j(x)=\int_{xy\notin W}
[\ell(b_{xy})-\ell(U_{xy})]\,dy$. In the root formula
[Round V (13)–(14)](../round-5/ZERO_DEFECT.md) the error is at most
$mR+j(x)$ for these roots. The same [envelope](rank6.py) gives
$$
 mR+j(x)\ge4B_*-.17382>.001089 .
$$
Since $\int j=2G_{\rm early}$, a necessary condition is
$$
 (me+2h)R-\gamma R^2\ge .001089 e.                         \tag{7}
$$
For $h\le25/121$ the Mantel tail calculation in M37 gives
$G_{\rm early}\ge B_*-h^2/2-1/48>.001$ and thus $R>.004$.
At the Focus densities, for the mass $e'$ of roots of degree at
most $.34$ the direct envelope of Round V §8 also gives
$(.34e'+2h)R-\gamma R^2\ge.009 e'$. A nonbipartite maximizer at
these densities must have $e'>0$. We have not assumed a uniform
lower bound on the size of a low-degree population.
