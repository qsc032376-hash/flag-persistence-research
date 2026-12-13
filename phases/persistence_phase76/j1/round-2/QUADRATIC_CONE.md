# Quadratic-scale J1: sharp density, omission and tilt cone

This is a local statement for limiting designated-original scores, conditional on the analytic inputs of [PR 14, Sections 1–3](https://github.com/qsc032376-hash/flag-persistence-research/blob/aec5e01bccff6ddbf3b1702692e983e3e957d0de/phases/persistence_phase73/lxxiii-d/local-proof.md), including the signed root receipt and ideal-star classification. It does not assume the global supremum is the bipartite value, and does not rule out a separated maximizer. Take graphon or marked-law limits first; there is no interchange with a finite-size error.

Write $a=\alpha_*$, $b=1-a$, $c=b-a>0$, $K=-F''(a)\simeq .4697960858865$, $\Delta=h-ab$, $\sigma=h-\int f^2$, and $s=D_*$ in unordered whole-graph mass. Suppose $s\downarrow0$ and $q\ge B_*-Ms^2$ for a fixed finite $M$. All assertions about limits can be read along subsequences.

## The cone and its consequences

After subselection there is a cut with small side $p=a+ws+o(s)$, cross holes $us+o(s)$, internal originals $o(s)$, and **uniformly** $o(1)$ missing degree on the small side. Let $r=(-w)_+$ and $m_v$ be the missing degree on the large side. Define $Z$ as the limit of $\int_B m_v^2/s$, and $L$ as the limit of the maximum of $\int_T m_v/s$ for $T\subset B$ of mass $rs$. Then
\[
 d:=\lim\Delta/s=cw-u,\qquad v:=\lim\sigma/s=u-Z,\qquad
 1=u+|w|-2L,\qquad
 \liminf (B_*-q)/s^2\ge (K w^2+u^2)/2.                     \tag{1}
\]
Moreover $0\le Z\le au$ and, when $u>0$,
\[
 Z\min(1/a,r/u)\le L\le\min(u,ar,\sqrt{rZ}).             \tag{2}
\]
At $u=0$ both $Z,L$ vanish. Every point of (1)–(2) is realized to first order with equality in the score bound by a bipartite prefix and fill-first schedule.

* **Fixed density.** If $h=ab+o(s)$, necessarily $w=1/(1+c)$, $u=c/(1+c)$, and
\[
 c/2\le v\le c/(1+c),\quad
 \liminf (B_*-q)/s^2\ge \frac{K+c^2}{2(1+c)^2}\simeq .1894545962 .
\]
Both endpoints and all intermediate values occur at this best score coefficient, even with $h=ab$ exactly. Compared with moments alone, the former upper endpoint $v=c$ drops to $c/(1+c)\simeq .1188122340$.
* **Sharp unrestricted quadratic loss.** If the loss ratio tends to $K/[2(1+K)]$, then $u=K/(1+K)$, $|w|=1/(1+K)$, $L=0$. For positive tilt $d=(c-K)/(1+K)\simeq-.2278983963$, $v\in[bu,u]$. For negative tilt $d=-(c+K)/(1+K)\simeq-.4113686291$, and $v=u$: there can be no first-order concentration of holes in the large-side degree square. Indeed $1\le u+|w|$ and Cauchy force the claimed equalities, and (2) eliminates $Z>0$ on the negative branch.
* **Sharp loss at every limiting density slope.** Minimize $(Kw^2+u^2)/2$ over these at most two candidates:
  * for $-1\le d\le c$: $w=(1+d)/(1+c)$ and $u=(c-d)/(1+c)$;
  * for $-1\le d\le-c$: $r=\max\{(1+d)/(1-c),-cd/(K+c^2)\}$, $w=-r$, $u=-d-cr$.

Indeed on the negative branch $L=(u+r-1)/2\ge0$ gives $r\ge(1+d)/(1-c)$ and $L\le ar$ gives $d\ge-1$. Since $u\le1$ (also follows from $1=u+r-2L\ge u+cr$), $d\le-c$ follows from $d=-c-(1-c)u-2cL$. The quadratic has its unconstrained minimum at $-cd/(K+c^2)$. The first proposed radius has $L=0$, $u\ge0$ and $r\le1$; the unconstrained one, when larger, has $u\ge0$ and $r<1$, so $L\le u$ too. Any such $L$ can be attained by deleting $L/r$ in each of $rs$ large-side rows and spreading $u-L$ diffusely in the rescaled units. On the positive branch $L=0$ automatically.

## From the signed receipt to a one-sided cut

Here is why PR 14's input applies to **any bounded quadratic loss**, not just the numerical contender used there. Start from a prescribed cut of cost at most $2s$. First fix any sufficiently small $\tau>0$ (at most $10^{-54}$). Use the marking and absorption step of PR 14 with this threshold. Its elementary counting gives exceptional mass in core units $t=O_\tau(s)$, ordinary missing mass $D=O(s)$, normalized smaller side $a_0=a+O_\tau(s)$, and $p=a_0/(1+t)$. The surviving ordinary sides are independent and ordinary missing degrees at most $2\tau$. Write $N=D+t(a_0-\mathbb E d_A)$, $V=(1+t)^4q$, $G=(1+t)^4F(p)$.

The initial test $V\ge G-8N^2$ was used before the receipt only to upper-bound the ordinary regret $R$. Replace $8N^2$ in that preliminary bound by $(1+t)^4Ms^2$, valid since $F(p)\le B_*$. Thus $D+R\le H=C_{\tau,M}s$ for a sufficiently large constant; take $H$ also to dominate the split displacements, $D,t,N$. With $E=H^{1/12}$, bad root fraction $\beta$ defined by the same $J_z<J_0-E$ test, PR 14 Sections 2–3 before discarding the bad-root debit give
\[
 V\le G-N^2/2+o_{\tau,M}(s^2)+2\beta t^2-\beta t E/2.
\]
For clarity about the parameter dependence: at fixed $\tau$, the ideal margin $\tau/2$ is fixed, all good-root tolerances are $O(E)$, the early lag is $O_\tau(\sqrt E)$, and one takes the common early radius $C_\tau\sqrt E$ with $C_\tau$ large enough for both the lag and $O(E)/y$ bounds. The terminal and corridor tests hold for sufficiently small $H$. The explicit errors in the receipt are $O_\tau(E)tD + O_\tau(\sqrt E+H)t^2+O(t^3)$; no uniform constant in $\tau$ is required. The $2\beta t^2$ term is absorbed by $\beta t E/4$. Therefore $\beta t=O_{\tau,M}(s^2/E)=o_{\tau,M}(s)$ and
\[
 B_*-q\ge [K(p-a)^2+(N/(1+t)^2)^2]/2-o_{\tau,M}(s^2).
\]
Put all residual roots on the large side. The cross holes are exactly $N/(1+t)^2$. Good roots have ordinary large-side original degree $O(E)$, so the internal mass is $O(tE+\beta t+t^2)=o_{\tau,M}(s)$. Small-side missing degree is at most $2\tau+t$. Both $(p-a)/s$ and $N/[(1+t)^2s]$ now have bounds independent of $\tau$ by the score inequality. To let $\tau\to0$, choose a decreasing sequence of fixed thresholds tending to zero, and pass to a diagonal subsequence where at threshold $j$ the normalized remainder errors, internal mass divided by $s$, and $t$ are each below $1/j$. This can be done inside any subsequence realizing the desired limiting slopes and lower loss. This proves the asserted cut properties and score bound.

## Exact transport

The density identity is immediate. Dropping internal mass $o(s)$ changes $\sigma$ by $o(s)$ by the degree-square Lipschitz bound. For the remaining bipartite graph, $\sigma$ equals the hole mass minus both hole-degree square integrals. The small-side integral is $o(s)$ by the uniform degree bound.

Any near-best prescribed cut differs from this cut on mass $O(s)$ after alignment: the target bicliques differ on $O(s)$ pairs, while toggling mass $z$ changes $z(1-z)$ pairs. Alignment keeps small sides together since $a<1/2$. If masses $x,y$ move out of and into the small side then $x-y=p-a$, and the new edit is
\[
 us+x+y-2\int_{T_B}m_v+o(s).
\]
Indeed toggles involving two moved vertices contribute at most $O(s^2)$, small-side cancellations are $o(s)$, and internal edges are negligible. Moving extra mass in both directions cannot help at first order: an extra swap of size $z$ costs $2z$ and cancels at most $2pz+o(s)$. Thus the best first-order cost uses only the compulsory mass and the top large-side omissions, proving (1).

For (2), apply Cauchy and the cap $m_v\le p$. For the lower bound the top-mass integral divided by $s$ is the minimum over $0\le\lambda\le p$ of $\lambda r+\int_B(m_v-\lambda)_+/s$. Use $(x-\lambda)_+\ge x(x-\lambda)/p$ on $[0,p]$, and nonnegativity. Minimizing $\lambda r+(Z-\lambda u)_+/a$ gives (2) in the limit.

## Sharp constructions

In the rescaled large-side row law each atom at omission level $x>0$ of rescaled row mass $j$ represents $j\varepsilon$ rows; the moment contributions are $jx,jx^2$. A diffuse omission amount $D$ is spread over $\varepsilon^{3/4}$ rows, each with deficiency $D\varepsilon^{1/4}$. It adds $D$ to $u$, nothing in the limit to either $Z$ or the top $r$ integral. Use $p=a+w\varepsilon$ and cap levels at $p$ if necessary, a vanishing rescaled change. Cases with $u=0$ or $Z=0$ need only the diffuse part or no omissions.

For $u,Z>0$ the smallest top integral is realized by an atom of mass $Z/a^2$ at $a$ plus diffuse remainder when $r\ge u/a$; otherwise use the single level $Z/u$ of mass $u^2/Z$. For the largest top integral:
* If the minimum upper bound is $u$, use the single level $Z/u$ of mass $u^2/Z\le r$.
* If it is $\sqrt{rZ}$ with $r>0$, use mass $r$ at $\sqrt{Z/r}$ and diffuse remainder.
* If it is $ar$, use mass $Z/a^2\ge r$ at $a$ and diffuse remainder.

At $r=0$ any law with the right moments works. Mixtures of the two endpoint laws interpolate: total moments remain fixed and the top integral is continuous in the mixture weight by the minimum formula over a compact threshold interval. Realize the omissions on arbitrary subintervals of the small side. Then small-side missing degrees are uniformly $O(\varepsilon^{3/4})$. The transport calculation yields $s=\varepsilon+o(\varepsilon)$ (the same proof first uses the easy $s=O(\varepsilon)$ bound). At $d=0$ one can impose exact density by adjusting total omissions to $p(1-p)-ab$, an $o(\varepsilon)$ change.

Finally insert all originals, fill the missing cross pairs, and follow the optimal complete-biclique nested-clique order with all modified large-side rows first. This order starts with a large-side-only stage of width bounded below near $a$. The prefix and fill comparison with the complete graph costs exactly half the squared hole mass. Each omitted pair would have died by internal time $O(\varepsilon^{3/2})$ at the latest, since all modified rows have then activated. Its missing reward in the suffix costs in total $O(\varepsilon^{5/2})$. Taylor expansion of $F(p)$ proves equality to quadratic order. Atomless schedules may equivalently be implemented by successively finer finite blocks.

