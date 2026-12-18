# Overlap and consistency control for multiple defect rectangles

The task asks for inequalities that control shared missing neighbourhoods, never double-count compensating losses, extend beyond pairwise products, and keep correlations between rectangles. All statements below are **PROVED — ANALYTICAL**. Each is checked in exact finite form by `lemma_check.py` (40,000 random structured states).

## O1. Multi-witness inclusion (shared missing neighbourhoods)

Let $u$ be active and $uv$ live. Then **all** internal neighbours of $u$ lie in the single unfilled neighbourhood $N_U(v)$ (Lemma W). Every internal neighbour is a witness, and all witnesses share the common missing partner $v$. Consequently:

- $\Lambda_v=\{u\in\mathrm{Act}_A:uv\text{ live}\}$ is independent, and $N(\Lambda_v)\subseteq N_U(v)\setminus\Lambda_v$.
- $\deg_A(u)\le\deg_U(v)$. With caps, low degree is necessary for survival.
- If $v$ is also active, the condition is two-sided: $N_B(v)\subseteq N_U(u)$.

Overlapping or nested rectangles therefore cannot be counted separately. A vertex survives only through a single missing neighbourhood that contains **its whole** internal neighbourhood.

## O2. Triple inequality (no double counting)

$$\int_{\mathrm{Act}_A}\ell(u)\deg_A(u)\ \le\ \sum_{(w,v)\in U}|N_A(w)\cap\Lambda_A|\ \le\ \mu\,\Delta_A .$$

Each unfilled pair $(w,v)$ pays once for each $u\in N(w)\cap\Lambda_A$. The $B$-side triples split by whether the $A$ endpoint is active or isolated. These two classes use disjoint sets of unfilled pairs, so the total coefficient in Lemma P is $2\mu(\Delta_A/x+\Delta_B/y)$ and not twice that.

## O3. Block partitions (beyond pairwise products)

Take arbitrary partitions $A=\bigsqcup_iA_i$ and $B=\bigsqcup_kB_k$, for example the projections of several rectangles. Restricting the triples to $u\in A_i$ and $v\in B_k$ gives
$$
W_A^{(i,k)}\le\sum_{(w,v)\in U,\ v\in B_k}|N_A(w)\cap\Lambda_A\cap A_i|,\qquad \sum_{i,k}W_A^{(i,k)}=W_A .
$$
So the matrix $\big(W^{(i,k)}\big)$ is dominated entrywise by the block-restricted unfilled masses weighted by **joint** quantities $|N(w)\cap\Lambda\cap A_i|$, not by products of marginals. Likewise
$$|H\cap I_{A_i}\times I_{B_k}|=|I_{A_i}||I_{B_k}|-|M_{ik}\cap I\times I|$$
holds blockwise. The fill-first loss term $\int|M\cap I_A\times I_B|$ is the sum of the block terms, so correlations between rectangles that share rows or columns are kept exactly.

## O4. Slack and debits are each used once

The capacity slack decomposes **exactly** as
$$S=g_A(b-y)+g_BI_A .$$
The $A$-side residual uses only the first term, which covers live pairs from extra-active $A$ vertices to $I_B\cup\mathrm{Act}_B$. The $B$-side residual uses only the second, which covers pairs from $I_A$ to extra-active $B$ vertices. These pair classes are disjoint.

Each fill's debit $\mathrm{Dead}(t_f)$ pays exactly its own accumulated charge $C(t_f)=\int_0^{t_f}c$, by Fubini. Each unit of unfilled mass is charged once per unit time. The path regret $\mathrm{Reg}$ is used only on degenerate paths, and there it is used once, globally.

## O5. Independent witness classes (sparse activity)

Independent sets have mass at most $\sqrt{k^2-x^2}$. Splitting $v$ by $|N_U(v)\cap\mathrm{Act}|\gtrless\beta k$ gives
$$T_A\le\frac{2}{1-\beta}g_Ar_A+\frac{\mu}{\beta}\frac{\sqrt{2xg_A+g_A^2}}{x+g_A}.$$
This is the inequality that removes the need for any regret on the non-degenerate early part of a chronology, including the optimal path itself. It is the reason Theorem M needs no early-activity hypothesis.

## O6. Connection to the 52-variable capacity relaxation (CONNECTION — not integrated)

The LIX/LXI model (`lean/FlagPersistenceLean-LIX/README-LIX.md`) uses block masses, original block edge masses, degree-product moments and live endpoint moments. O1–O5 supply the following candidate rows. Each is valid at every time and for every chronology.

1. $T_A\le r_A\lambda_A$ and $\lambda_A\big(1-2r_B/x\big)\le g_A$. These are linear in $(T_A,\lambda_A,g_A)$ for fixed $(x,r_A,r_B)$.
2. Lemma P, which needs one extra nonnegative variable per side for $\Delta$, bounded by row 1.
3. $\mathrm{Dead}\ge k_A(b-2r_A)+k_B(I_A-2r_B)$, a fill-debit row.
4. Lemma I, which is linear in $\mu$ once $\theta$ is bounded on a $g/x$ box.

None of these rows has been added to the LIX linear programs. No new global bound is claimed from them. Integrating them, and testing whether they close any part of the 14-slab cover, is the natural next computation (OPEN).
