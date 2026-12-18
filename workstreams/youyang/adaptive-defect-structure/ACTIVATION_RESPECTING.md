# AFC near the optimal aspect and removing the caps: what is proved

This round had two goals: (i) AFC near $\alpha_*$, and (ii) Theorem M without the two-sided missing-degree caps. **Neither is proved in full.** Both turn out to be the same open problem: PR #7 lists, as OPEN, a positive loss in actual edit distance for every small binary defect. A cap-free $q\le F(a)-D^2/2$ near $\alpha_*$ would resolve it.

What is proved is a **cap-free, every-$n$, every-aspect** theorem for the chronologies that cannot produce violations (Theorem N). The excess over AFC is then localised **exactly** on one mechanism: holes left open after an endpoint becomes active (Theorem N′). Both requested statements reduce to controlling that mechanism.

## Theorem N (PROVED — ANALYTICAL, finite and exact, no caps, any aspect)

Let $H=K_{A,B}\setminus M$, with $|A|=p$, $|B|=q$ and $m=|M|$. Call a chronology **activation-respecting** if every hole is filled before the first internal edge at either of its endpoints. Fill-first is one example; fills may otherwise be interleaved freely. Every such chronology satisfies
$$
Q_H(\pi)=Q^*(K_{p,q})-\frac{m(m+1)}2-\sum_{\rm fills}\mathrm{Dead}_f-\sum_{\rm int}\big(|M\cap I_A\times I_B|+S_i\big)-\mathrm{Reg}(\pi)\ \le\ Q^*(K_{p,q})-\frac{m(m+1)}2 .
$$

*Proof.* At every internal step, unfilled holes have both endpoints isolated. By Lemma W, a live original at an active $A$ vertex $u$ needs a hole $(w,v)$ with $w\in N_A(u)$ still unfilled; but $w$ is active, so no such hole exists. Thus $T_A=0$. Likewise $E_B=0$. Theorem L then reads as displayed, and all subtracted terms are nonnegative. ∎

Two consequences:

- **AFC holds for every $n$ and every aspect when fills respect activation**, with no missing-degree hypothesis at all.
- In the continuum, the activation-respecting optimum satisfies $q_{\rm resp}(H)\le F(a)-D^2/2$ for every bipartite prefix. This is Theorem M with **both caps removed**, over this class of chronologies.

The bound is sharp to third order. PR #7's high-degree nonclone is realised by a fill-first schedule with $q\ge F(a)-D^2/2-De^2/6$.

**Exact check.** `qstar_r.cpp` computes the exact optimum over activation-respecting chronologies, together with the unrestricted $Q^*$. Across all 165 hole classes with $n\le9$, $R^*(H)$ never exceeds the AFC value. The check is weak, because AFC itself holds at these sizes; it is a consistency check, not evidence for the theorem. In 26 of the classes, delayed fills gain up to 8 units over $R^*$ (`theorem_n_check.py`).

## Theorem N′ (PROVED — ANALYTICAL): the excess comes only from late holes

For an arbitrary chronology, call an unfilled hole **late** if one of its endpoints is active. Write $\mu^{A}_{\rm late}$ for the number of late holes whose $A$ endpoint is active, and $\mu^{B}_{\rm late}$ similarly. Then
$$
Q_H(\pi)-\Big[Q^*(K_{p,q})-\frac{m(m+1)}2\Big]=\sum_{\rm int}\big(T_A+E_B-S-|M\cap I\times I|\big)-\sum\mathrm{Dead}-\mathrm{Reg},
$$
with $T_A+E_B=0$ at every step without late holes. Moreover
$$
T_A+E_B-S\ \le\ \frac2x\,\mu^{A}_{\rm late}\Delta_A+\frac2y\,\mu^{B}_{\rm late}\Delta_B ,
$$
because the triples of Lemma T only use holes with an active endpoint.

Every AFC violation must therefore keep some hole open after one of its endpoints activates. The $n=13$ witness and the whole family of [AFC_DISPROOF.md](AFC_DISPROOF.md) fill $X\times Y$ only after the $Y$ clique is complete. The size of any violation is bounded by the late-hole integral, minus the debits of exactly those late fills.

Checked on 3,000 random delayed-fill chronologies, with exact counts (`theorem_n_check.py`, N2).

## Where the caps enter

In Theorem M the caps are used in four places:

| use | quantity | needed for |
|---|---|---|
| (a) | late-hole degrees: per-vertex live $\le r$, low-degree set $\Lambda$, $\lambda\le(1+\epsilon)g$ | residual bounds |
| (b) | prefix degrees: $\mathrm{Dead}\ge k_A(b-2r)+\dots$ | paying delayed fills |
| (c) | $\int\mathrm{Res}\le r(a^2+b^2)/2$ against the certified regret $c_0\approx4\cdot10^{-5}$ | degenerate paths |
| (d) | early and late thresholds $Kr$ | case split |

Theorem N removes all four by forbidding late holes. Removing them for arbitrary chronologies needs two things:

- a residual estimate for late holes at vertices of **macroscopic** missing degree;
- a replacement for (c) that does not lose a linear term.

The tightest known example (PR #7's nonclone, margin $De^2/6$) shows that any such estimate must be exact to third order in the exceptional mass.

## Status of AFC near $\alpha_*$

| | |
|---|---|
| PROVED | for all $n$, at every aspect, over activation-respecting chronologies (Theorem N); for $n\le7$ over all chronologies (Theorem A4); asymptotically in the capped window $a\in[0.42,0.45]$, caps $10^{-4}$ (Theorem M) |
| EVIDENCE | **no violation** in 500 local searches at aspects $0.30$–$0.50$ with $n\le24$, while the same search finds violations at skew aspect. The PR #8 family's best continuum gap is negative for $a\ge0.30$ (numerical). PR #7's sharpest constructions stay below AFC by $De^2/6$. |
| OPEN | arbitrary chronologies in a window around $\alpha_*$, and cap-free Theorem M. Each would imply PR #7's open quadratic-loss problem and refine PR #9's $B_*-0.1598D_*^2$. |
