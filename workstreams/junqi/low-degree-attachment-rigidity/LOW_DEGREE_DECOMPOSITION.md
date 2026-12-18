# An adaptive low-degree decomposition

**PROVED — ANALYTICAL.** The fixed-floor local theorem has a single defect-dependent extension. The threshold below is expressed through the uniform rooted tangent modulus. It tends to zero without assuming a polynomial rate for that modulus. The result gives a necessary *joint mass and orientation condition* on every countersequence, including a quantitative lower bound on the portion of the low-degree population almost completely missing the larger core side.

Use $q(H)=Q^*(H)/n^4$, unordered edit mass $D_*$ to a minimizing cut of prescribed smaller size $\lfloor\alpha_*n\rfloor$, and $\Delta=D_*+n^{-1/2}$. For all sufficiently small $\Delta$ define
$$
 z=\Omega(\sqrt\Delta),\qquad
 h=\max\{\Delta^{1/5},z^{1/4}\}.                               \tag{A1}
$$
The common monotone function $\Omega$ is defined below. Choose **any** minimizing cut $A,B$, with $B$ the larger part. Put $E=\{v:\deg_H(v)/n<h\}$, $r=|E|/n$, $U=1-r$, and for each of its vertices let $w_v=|N_H(v)\cap(B\setminus E)|/(Un)$. Write
$$
 E_0=\{v\in E:w_v\le200z\},\qquad E_1=E\setminus E_0,\qquad
                   r_0=|E_0|/n .
$$
Then every triangle-free designated prefix and unrestricted suffix satisfy
$$
 B_*-q(H)\ \ge\ D_*^2/250+
                   \frac1{400n}\sum_{v\in E_1}w_v-r_0z-10/n .      \tag{A2}
$$
The same statement holds in continuum units with $\Delta=D_*$ and no rounding error. The canonical exceptional set used in (O) can be much larger than $E$ and is not needed to evaluate (A2). The displayed partition uses total degree for the first test and an actual core neighborhood for the second. It never assumes that the minimizing cut is a persistence maximizer.

In particular all degree floors at least $h(\Delta)$ are covered, even when they tend to zero. Any family with $r_0z\le D_*^2/500$ has a quadratic local loss. If $z>0$, this tolerates up to $D_*^2/(500z)$ adaptive-flat exceptional mass, a factor tending to infinity compared with $D_*^2$. On a continuum countersequence with $q\ge B_*$, or a finite one with $1/n=o(D_*^2)$, one necessarily has
$$
 r_0 z\ \ge\ (1/250-o(1))D_*^2
             +\frac1{400n}\sum_{v\in E_1}w_v,\qquad r_0\le 7D_* .
                                                                    \tag{A3}
$$
For a continuum statement the sum divided by $n$ denotes integration. Thus the mass below the *vanishing* floor must include a large population with larger-side degree into the entire original cut at most $200z+7D_*$. If $z=0$ then (A2) already proves the local quadratic inequality. For any fixed $\eta>0$ the sharper exponents $h=\max(\Delta^{1/(4+\eta)},z^{1/(3+\eta)})$ also suffice, since $\Delta/h^4$ and $z/h^3$ still tend to zero, and $\Delta/h=o(\sqrt\Delta)$. The function $h$ can vanish much more slowly than any selected power; (A1) does not assert coverage of a prescribed power-law minimum degree.

## The modulus and its quantifiers

For a finite graph with an induced core on $m$ vertices and $k\ge1$ further vertices set $U=m/(m+k)$, $r=1-U$. Give the core a cut with smaller aspect $a_C$, and write $e_C$ for its total edit to that cut's complete biclique in core units. Let $\bar L$ be the average one-root loss over the $k$ omitted vertices. It is evaluated at their original degree into the larger **core** side divided by $m$, clipped at $b_*=1-\alpha_*$. Define $\Omega(t)$ to be the supremum of zero and all positive values of
$$
       \frac{q(H)-U^4 q(C)}{r U^3}-4B_*+\bar L
$$
over $1/m,\ r,\ |a_C-\alpha_*|,\ e_C\le t$. One can include the analogous marked continuum configurations in the supremum. For $t<1/4$ it is bounded, by counting pairs of edges with an omitted endpoint and projecting the other credits onto $C$. This modulus is monotone and $\Omega(t)\downarrow0$ as $t\downarrow0$. Otherwise almost-maximizing examples would give a subsequence violating the centered rooted comparison, which keeps the finite core-only term exact even at $k=1$. To recall its key step, choose a root maximizing its one-root credit plus $L$. An excess separated from zero forces the core-only score to approach $B_*$, since all multiple-root credits are $O(r^2)$ and the isolated core optimum tends to $B_*$. A rooted subsequential limit retains the common triangle-death inequalities, has a complete optimal-aspect core and violates the one-root upper on its maximizing face. This is impossible. The continuum version uses the same compactness argument, or finite sampling at each fixed entry before taking the outer sequence. If $k=0$ use the exact unperturbed comparison, with no quotient. [Centered comparison for a nearly bipartite core, §1](../second-order-rigidity/MINIMUM_TOTAL_DEGREE.md) · [One-root comparison](../exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md)

This definition is a modulus for a projected comparison, not the target quadratic deficit. Its convergence uses the existing first-order theorem only. The theorem gives no numerical convergence rate for $\Omega$. Equation (A1) makes that dependence explicit instead of substituting a vanishing floor into a result with an unknown floor-dependent radius.

## Reapplying the positive-degree construction uniformly

In an optimal-size cut every vertex of $E$ must gain at least $\alpha_*-1/n-h$ degree to arrive at the target. Since the edit counts each endpoint at most once per changed pair, $r\le7D_*$ for small $\Delta$. Write $J=H-E$ and $D_J^*$ for its intrinsic optimal-size edit. Extending a minimizing cut of $J$ with enough vertices of $E$ on each side to hit the target integer size gives $D_*\le U^2D_J^*+r$. Conversely restriction and size correction gives $D_J^*=O(\Delta)$. Its minimum degree in its own units is at least $(h-r)/U\ge h/2$ eventually. All asymptotic constants below are absolute, also when $h$ varies as in (A1).

We prove $q(J)\le B_*-(D_J^*)^2/100+4/(Un)$ in this regime rather than invoking the fixed-floor theorem at $h/2$. Start from a minimizing cut of $J$. If $p,q$ are the two original neighborhood masses at any vertex, then $pq\le D_J^*$ by the missing rectangle forced by triangle-freeness, so $\min(p,q)\le4D_J^*/h$. Assign each vertex opposite its larger neighborhood, measured in the initial cut. Any vertex moved missed more than $.4$ mass of its old opposite side for small $\Delta$. Thus at most $5D_J^*$ mass changes sides, total new cross omissions are at most $6D_J^*$, and every new cross degree is at least $h/2-4D_J^*/h-5D_J^*\ge h/3$. The new smaller aspect differs from $\alpha_*$ by $O(\Delta)$.

Mark the new smaller-side rows whose original missing degree exceeds
$$
                   \epsilon_0=10^{-16}h.
$$
Write $t$ for their mass in $J$ units and $C$ for what remains. Thus $t=O(\Delta/h)$. The following simultaneous bounds explain why the diagonal threshold works:
$$
 \Delta\le h^5,\quad z\le h^4,\quad
 t=O(h^4)=o(h^3),\qquad
 t=O(\Delta^{4/5})=o(\sqrt\Delta).
$$
The cut of $C$ has internal and missing mass together $O(\Delta)$ and aspect error $O(\Delta+t)$. Indeed reassignment changes at most $5D_J^*$ pair mass and restriction introduces no new discrepancies before renormalization. Its retained rows miss at most $2\epsilon_0$ in core units. Its columns see at least $(h/3-t)/(1-t)\ge h/8$ there. For sufficiently small $\Delta$ it falls inside the certified aspect bracket and the directed-bond theorem (B+) applies, including its internal originals. The row cap is below both $10^{-12}$ and $10^{-7}(h/8)$, and the cross edit is below $10^{-24}$ eventually. Writing $d_C$ for its cross omissions,
$$
 q(C)\le F(a_C)-d_C^2/4+2/|C|,\qquad i_C\le d_C .
$$
Here $|C|$ is the number of core vertices and $i_C$ is its internal edge mass in its own units. [Directed-bond theorem (B+)](ORIENTED_BOND_CHARGING.md)

A marked row has larger-side core degree at least $h/3$ and at most $b_C-\epsilon_0/(1-t)$, since all marked vertices lie on the other side. As $|b_C-b_*|=O(\Delta+t)=o(\epsilon_0)$, each such row has
$$
 L\ge \min\{h/300,(\epsilon_0/2)^3/6\}\ge c_1 h^3
$$
for an absolute $c_1>0$ and all small $\Delta$. This uses the certified one-root loss $L(w)=\min(\alpha_*^2w-\alpha_*w^2/2-w^3/6,(b_*-w)^3/6)$ on the clipped axis. The cubic polynomial's ratio to $w$ is at least $1/100$. All four arguments in the definition of $\Omega$ for reattaching these rows to $C$ are at most $\sqrt\Delta$ eventually, including the factor in $O(\Delta^{4/5})$. Thus each row retains the uniform loss $c_1h^3-z\ge c_1h^3/2$. The centered inequality uses the average and the same single error $z$ per unit mass. Since $t=o(h^3)$, the resulting loss dominates $t^2/4$ in $J$ units. Using the local aspect inequality $B_*-F(a_C)\ge(a_C-\alpha_*)^2/5$ gives
$$
 B_*-q(J)\ge d_C^2/8+(a_C-\alpha_*)^2/10+t^2/4-2/|J| .
$$
For $t=0$ apply the core estimate alone. Finally $D_J^*\le2d_C+|a_C-\alpha_*|+2t+1/|J|$ by cut extension and size correction. Squaring via Cauchy–Schwarz gives the claimed coefficient $1/100$ and error $4/|J|$. These transformations bound edit and project actual orders; they assume no monotonicity under filling a hole.

## Replacing the low-degree vertices

For the projection of $H$ to $J$ use the restriction of the **original** minimizing cut of $H$. This cut has the same larger side used in defining $w_v$, edit $O(\Delta)$ in $J$, and aspect error $O(\Delta)$; also $r=O(\Delta)$ and $1/|J|=o(\sqrt\Delta)$. Hence the reattachment excess is at most $z$ per unit root mass. The clipping in $L$ is irrelevant since $w_v\le h/U\to0$. On this small-degree interval $L(w_v)\ge w_v/100$, as the other branch tends to $b_*^3/6>0$. Consequently $L(w_v)-z\ge w_v/200$ on $E_1$, and $L(w_v)-z\ge-z$ on $E_0$. Multiplying by $U^3\ge1/2$ in the positive term gives the orientation-dependent terms of (A2).

The exact normalization leaves $B_*(6r^2-8r^3+3r^4)\ge r^2/100$ for small $r$. Thus the core quadratic estimate and this term give at least $(U^2 D_J^*+r)^2/200-4/n$, by $(x+y)^2\le2x^2+2y^2$. The previously stated extension inequality gives (A2), including the relaxed constants at the integer boundary.

## What degree scales remain

The argument above rejects nearly complete clones through the asymmetric core bound, rejects positive-degree nonclones through the marked-row loss, and tests the remaining low population by its larger-side degree. Within $E_0$, let $p_v=\deg_J(v)/n$ denote its total original degree **into** the retained core $J$ and set $P=n^{-1}\sum_E p_v$, $i_E=e(H[E])/n^2$. The exact degree identity $P+2i_E=n^{-1}\sum_E\deg_H(v)/n\le hr$ yields useful bookkeeping. For a disjoint partition one may first separate genuine isolates and vertices with $p_v=0$ but internal originals; then use $0<p_v<r/2$, $r/2\le p_v\le2r$, and $2r<p_v\le h$; and further subdivide these intervals dyadically if needed. On the first positive interval the attachment mass is bounded by $r\,|E_{\rm class}|/(2n)$, while on the middle interval it lies between $r\,|E_{\rm class}|/(2n)$ and $2r\,|E_{\rm class}|/n$. No signed loss of order $P$ follows just from these identities. In particular (A2) can leave all three positive intervals in the residual when their original neighbors are on the smaller side. Equation (A3) identifies exactly what they must supply together for any violation. The chronological [directed-bond comparison](ORIENTED_BOND_CHARGING.md) separately eliminates intermediate vanishing degrees without $\Omega$ when the maximum row omission is at most $10^{-7}$ times the minimum original column degree and both its fixed smallness conditions hold.

The explicit test population with degree $\sqrt r$ belongs to the $p_v\gg r$ range irrespective of how its small row neighborhoods overlap. It is the directed charging estimate or the refined test-family calculation, rather than the fixed-floor theorem, that proves a sign for such examples under their actual core hypotheses. General configurations with very low-degree roots, uneven row omissions and positive imperfect-core loss remain outside (A2)'s signed alternatives when $r_0z$ is too large. A separate [lossy-root projection](PEELING.md) and [trimmed-clock analysis](UNIFORM_TRIMMED_CLOCK.md) address those remaining populations. Equation (A2) alone does not establish (O) on that full remainder.
