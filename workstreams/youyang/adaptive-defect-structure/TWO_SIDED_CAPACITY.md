# Two-sided capacity control of late holes

**Goal.** Control the live originals shielded by late holes at every state, on **both** sides, with **no** missing-degree caps on either side. This is obstruction B1 of [TIGHTNESS_AND_OBSTRUCTIONS.md](TIGHTNESS_AND_OBSTRUCTIONS.md).

**Answer at the level of a single state (pointwise).** The optimal bound is a **geometric mean** of slack and late-hole mass, not a multiple of the late-hole mass. The upper bound is proved, cap-free, for every state. A matching lower-bound family shows that its leading term cannot be improved. Consequently no bound of the form "residual $\le c\cdot\mu$" with bounded $c$ exists without caps, and any bound "residual $\le\eta\cdot$slack $+\,c\mu$" must have $\eta c\ge1/2$. Our bound achieves $\eta c\to1/2$.

**What this does not settle.** The *time-integrated* accounting (paying the geometric-mean residual over a whole chronology) is not done here.

**Notation.** As in MULTI_RECTANGLE.md: $g$ is extra activity, $I$ the isolated set, $k$ the active mass. For a witness $v\in B$, $\Lambda_v\subseteq\mathrm{Act}_A$ is the set of active $A$ vertices $u$ with $uv$ live. Let $T_v=N_U(v)\cap\mathrm{Act}_A$ and $t_v=|T_v|$; these are the late holes at $v$. Witnesses $u\in A$ are defined symmetrically.

## TC1. Per-witness capacity (PROVED — ANALYTICAL, no caps)

$$
|\Lambda_v|\ \le\ g_A+\sqrt{2g_A\,t_v}+2t_v .
$$
In finite form, $|\Lambda_v|\le g+2+\sqrt{2(g+1)t_v}+2t_v$.

*Proof.* By Lemma W, $\Lambda_v$ is independent, its neighbourhood lies in $T_v$, and $\Lambda_v\cap T_v=\varnothing$. Hence
$$x^2/2=e_A\le(k-|\Lambda_v|)^2/2+|\Lambda_v|t_v .$$
Write $d=|\Lambda_v|-g_A$, so $d\le x$ and $k-|\Lambda_v|=x-d$. The inequality becomes $d^2-2d(x-t)+2g_At\ge0$, which leaves three cases:

- **The discriminant is negative.** Then $(x-t)^2<2g_At$, so $d\le x<t+\sqrt{2g_At}$.
- **$d$ lies below the smaller root.** Then $d\le\min\{x-t,\ 2g_At/(x-t)\}\le\sqrt{2g_At}$.
- **$d$ lies above the larger root and $d\le x$.** This forces $(x-t)^2\le2g_At+t^2$, so $d\le x\le2t+\sqrt{2g_At}$. ∎

**TC1′ (set capacity).** For every $S\subseteq\mathrm{Act}$,
$$|S|\le g+\sqrt{2\sigma_S}.$$
*Proof:* $d^2\le d(2x-d)\le2\sigma_S$, with $d\le x$.

## TC2. Two-sided residual, all late-hole classes (PROVED — ANALYTICAL, no caps)

Split the late holes into three disjoint classes:

- $\mu_1$: holes $(\mathrm{Act}_A,I_B)$;
- $\mu_2$: holes $(I_A,\mathrm{Act}_B)$;
- $\mu_3$: holes $(\mathrm{Act}_A,\mathrm{Act}_B)$.

Let $C$ be the set of active $B$ vertices with a live partner in $\mathrm{Act}_A$. The slack splits exactly as $S=g_AI_B+g_Ag_B+g_BI_A$. The three pieces of the residual satisfy:
$$
\begin{aligned}
T_A^{I}-g_AI_B&\le\sqrt{2g_AI_B\,\mu_1}+2\mu_1,\\
E_B-g_BI_A&\le\sqrt{2g_BI_A\,\mu_2}+2\mu_2,\\
T_A^{\Lambda}-g_Ag_B&\le g_A\sqrt{2k_B\mu_3}+\sqrt{2g_A|C|\mu_3}+2\mu_3,\qquad |C|\le g_B+\sqrt{2k_B\mu_3}.
\end{aligned}
$$

*Proof.*

- **First two lines.** Sum TC1 over witnesses and apply Cauchy–Schwarz: $\sum_v\sqrt{t_v}\le\sqrt{I_B\sum_vt_v}$.
- **Third line, columns.** Apply TC1 to each column $v\in C$.
- **Third line, $|C|$.** Apply TC1′ to $C$. Every $v\in C$ has a partner $u$ with $N_B(v)\subseteq N_U(u)\cap\mathrm{Act}_B$. Choosing one partner per column gives $\sigma(C)\le\sum_ut'_u|\Lambda'_u|\le k_B\mu_3$. ∎

Adding the three lines gives, at every state and without caps,
$$\mathrm{Res}=O\Big(\sqrt{(\text{slack}+k)\,\mu_{\rm late}}\Big)+2\mu_{\rm late}.$$
The residual vanishes exactly when there are no late holes, which recovers Theorem N.

The bound is sharpened per side with **slack coefficient exactly 1**. This removes the factor $2/(1-\beta)$ of Lemma I, as B1 required.

## TC3. Sharpness (PROVED — explicit family, exact counts)

Take the following state:

- $A=A_0\sqcup I_A$, with a clique on $A_0$;
- $B=T\sqcup\Lambda\sqcup I_B$, with $|T|=t$ and $|\Lambda|=\ell$;
- the $B$-internal graph is the complete bipartite graph $K_{T,\Lambda}$;
- the holes $I_A\times T$ are unfilled (late, since $T$ is active).

Every pair $(u,v)\in I_A\times\Lambda$ is live, because its only possible witnesses lie in $T$. Hence

- $\mathrm{Res}=|I_A|(\kappa(t\ell)-t)\approx|I_A|\sqrt{2t\ell}$;
- $\mu=|I_A|\,t$;
- $g_B\approx\ell$.

Exact simulation (`two_sided_check.py`, $|I_A|=10$):

| $t$ | $\ell$ | Res / $\mu$ | Res / $\sqrt{2g_BI_A\mu}$ |
|---|---|---|---|
| 1 | 8 | 4.0 | 1.414 |
| 1 | 32 | 8.0 | 1.155 |
| 1 | 128 | 16.0 | 1.069 |
| 1 | 512 | 32.0 | 1.033 |
| 4 | 512 | 15.25 | 1.016 |

Consequences:

- **No linear control.** The ratio Res/$\mu$ is unbounded, so no bound $\mathrm{Res}\le c\mu$ can hold without caps.
- **Exact constant.** The geometric-mean bound of TC2 is attained with constant $1$ in the limit.
- **Trade-off.** Comparing $\eta\ell+ct\ge\sqrt{2t\ell}$ over all ratios $t/\ell$, any bound $\mathrm{Res}_{\rm iso}\le\eta\,g\,I+c\,\mu$ needs $\eta c\ge1/2$. AM–GM applied to TC1 gives
$$\mathrm{Res}_{\rm iso}\le\eta\,gI+\big(2+\tfrac1{2\eta}\big)\mu,$$
for which $\eta c=2\eta+\tfrac12\to\tfrac12$. So the trade-off is **optimal**.

For the term with both endpoints active, sharpness of the exact constants is not established. The bound itself is proved.

## Verification

`two_sided_check.py` checks TC1, TC1′, the three lines of TC2 and the bound on $\sigma(C)$ in exact finite form. It uses 40,000 random states with **unrestricted** hole patterns: rectangles with macroscopic sides on both sides. Dropping the $\sqrt{2(g+1)t}$ term makes it fail immediately. The sharpness table comes from direct simulation of the live set.

## What this changes, and what remains

- **B1 is resolved at the single-state level.** Late holes at vertices of macroscopic missing degree, on both sides, contribute at most a geometric mean of slack and late-hole mass. This is optimal.
- **What remains is the time integration.** A proof of cap-free Theorem M or of AFC near $\alpha_*$ must pay $\sqrt{\text{slack}\cdot\mu}$-type residuals over a whole chronology. By the trade-off above, it must keep a positive fraction $\eta$ of the slack in reserve, and pay $c\approx1/(2\eta)$ per unit of late hole from fill debits or regret.
- **The configuration that forces this is now explicit.** It is $K_{T,\Lambda}$ shielded by $I_A\times T$: a set $T$ that is nearly isolated from $A$, which amounts to a near cut change. That points to doing the integrated accounting together with the adaptive cut (ADAPTIVE_PARTITIONS.md). **OPEN.**
