# Toward a lossless joint charging theorem

**Target.** For every chronology near $\alpha_*$, pay the late-hole residual of TWO_SIDED_CAPACITY.md exactly, out of four payers:

- fill debits $\sum\mathrm{Dead}$;
- holes between isolated vertices $\int|M\cap I\times I|$;
- capacity slack (already netted inside $\mathrm{Res}$);
- path regret $\mathrm{Reg}$.

Paying it in full is equivalent to AFC near $\alpha_*$, and hence to cap-free Theorem M.

**Status.** The theorem is **not proved**. This note proves its exact lossless form (JC), and two necessity results that any proof has to respect. It also adds targeted evidence on the extremal configuration.

## JC. The lossless joint charging criterion (PROVED — ANALYTICAL, no caps)

For every bipartite prefix, compatible cut and chronology (continuum normalisation),
$$
Q_H(\pi)-\Big[F(a)-\tfrac{D^2}2\Big]\ \le\ \int\!\Big[\sqrt{2g_AI_B\mu_1}+\sqrt{2g_BI_A\mu_2}+2(\mu_1+\mu_2)+R_{aa}\Big]d\tau\;-\;\Big[\sum_f\mathrm{Dead}_f+\int|M\cap I\times I|\,d\tau+\mathrm{Reg}\Big].
$$
Here $R_{aa}=T_A^\Lambda-g_Ag_B$, the both-active residual bounded in TC2.

*Proof.* Combine the exact identity of Theorem N′ with the per-class bounds of TC2. ∎

The criterion is lossless in three senses:

- **Without late holes the bracket vanishes**, and the criterion is Theorem N exactly. It keeps the equality family of Proposition E.
- **The constants in the bracket are sharp** (TC3). No bound with a smaller leading term holds.
- **Every payer appears with coefficient 1.**

AFC holds for a chronology whenever its late-hole bracket is at most its payers.

## NEC-1. No chronology-wise exchange proof (PROVED — exact counterexamples)

The *activation projection* $P$ moves every late fill to just before the first internal edge at either endpoint. $P(\pi)$ is activation-respecting, so Theorem N gives $Q(P\pi)\le\mathrm{AFC}$. If $Q(\pi)\le Q(P\pi)$ held for every chronology, AFC would follow.

It does not hold. An adversarial search over chronologies (`projection_test.cpp`) gave:

| aspect | prefixes | projection loses on | largest loss $Q(\pi)-Q(P\pi)$ |
|---|---|---|---|
| $0.38$–$0.50$ | 40 | **40 of 40** | 396 |
| $0.05$–$0.20$ | 40 | 33 of 40 | 878 |

So a lossless theorem cannot compare each chronology with its own projection. It has to be **global**, comparing with the AFC value directly.

## NEC-2. Path regret is a necessary payer, even near $\alpha_*$ (PROVED — explicit exact witness)

In the exact identity
$$
Q-\mathrm{AFC}=\underbrace{\textstyle\sum_{\rm int}(T_A+E_B-S)}_{\text{late residual}}-\underbrace{\textstyle\sum_{\rm int}|M\cap I\times I|}_{\text{isolated holes}}-\underbrace{\textstyle\sum\mathrm{Dead}}_{\text{fill debits}}-\mathrm{Reg},
$$
the witness has $n=11$, $p=5$ (aspect $0.45$) and $m=5$ holes. Its values are:

| term | value |
|---|---|
| $Q-\mathrm{AFC}$ | $-3$ |
| late residual | $88$ |
| isolated holes | $0$ |
| fill debits | $75$ |
| $\mathrm{Reg}$ | $16$ |

Fills and isolated holes leave a shortfall of 13. Only the path regret (16) restores $Q\le\mathrm{AFC}$. The search found 7 such prefixes out of 40 at aspect $0.38$–$0.50$ (`payer_test.log`). The witness is stored in `payer_witness.txt`. `payer_witness_check.py` recomputes every term from scratch, in an implementation independent of the search, and checks the identity exactly.

**Consequence.** A lossless joint charging theorem must couple the late-hole residual with **path regret**. Fill debits and slack alone are insufficient, even at the optimal aspect.

The obstacle is visible in the extremal configuration of TC3 ($K_{T,\Lambda}$ with $g\gg y$). Its excess is driven by the extra activity $g$, which the path functional $\Phi$ does not see. So in general it cannot be charged to regret computed from the path $(x,y)$ alone. A lossless theorem therefore needs a **regret notion that sees activity**: for example, the slack-augmented functional $\Phi-\int S$ on the full state $(x,y,g_A,g_B)$, not $\Phi$ on $(x,y)$. This is a conclusion drawn from the structure above, not a theorem.

## Evidence on the extremal configuration

This is the configuration where the theorem is hardest: $T\subset B$ sees only $k_0\in\{1,2,3\}$ vertices of $A$. That is the near cut change of TC3.

`tight_family_search.cpp` (family 4) uses seeds that build $K_{T,\Lambda}$ first and keep $U\times T$ late. Over $n=14$–$30$ at aspect $0.4326$ it ran 45 searches and found **no violation**. **30 of them attain AFC exactly** (`near_isolated_search.log`).

## Status

| status | statement |
|---|---|
| PROVED | JC: exact, lossless joint charging criterion with sharp constants |
| PROVED (exact witnesses) | NEC-1: chronology-wise projection fails; NEC-2: path regret is a necessary payer near $\alpha_*$ |
| EVIDENCE | extremal near-cut-change configuration: no violation in 45 searches, equality in 30 |
| OPEN | the joint inequality itself (late bracket ≤ payers) near $\alpha_*$, equivalently AFC$_\alpha$ and cap-free Theorem M. The proposed route is an activity-aware regret on $(x,y,g_A,g_B)$. |
