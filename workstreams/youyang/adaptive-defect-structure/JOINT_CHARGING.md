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

## Proof attempt: the free-time reformulation (round 7)

### FT. Free-time identity (PROVED — ANALYTICAL, finite and exact, no caps)

Let $K_A$ be the set of **dead-active** $A$ vertices: active, with no live original left. $K_A$ only grows. Let $J_A=A\setminus K_A$, and define $K_B$, $J_B$ the same way. Every live original lies in $J_A\times J_B$. Let $N_i$ be the number of non-live originals in $J_A\times J_B$ at internal step $i$. Then exactly
$$
Q-\mathrm{AFC}=\sum_{\rm int}\Big[(p-|K_A|)(q-|K_B|)-|M\cap J_A\times J_B|-N_i\Big]-S^*(p,q)-\sum\mathrm{Dead}.
$$
The edge budget obeys
$$e_A\le\binom{|K_A|}2+\sigma(\Lambda_A),\qquad \sigma(\Lambda_A)=\sum_{u\in\Lambda_A}\deg_A(u),$$
where $\Lambda_A$ is the set of active $A$ vertices that still have a live original.

**Interpretation.** The internal edges at shielded vertices, $\sigma(\Lambda)$, are **free time**, exactly like fills. A shielded edge created at potential $w(s)$ and released when its vertex dies at $w(t)$ gains at most $w(s)-w(t)$. Here $w=(p-|K_A|)(q-|K_B|)$ is the potential.

### N+. AFC for shielding-free chronologies (PROVED — ANALYTICAL)

Suppose that at every internal step no active vertex keeps a live original ($\Lambda_A=\Lambda_B=\varnothing$). Late holes are allowed; they just must shield nothing. Then $T_A=E_B=0$, and the identity of Theorem N′ gives $Q\le\mathrm{AFC}$. This class strictly contains the activation-respecting chronologies.

**Corollary.** Any AFC violation, at any aspect, needs an active vertex that keeps a live original. The $n=13$ witness and the PR #8 family do this: the $X$ rows keep their $U$ originals while $Y$ grows.

### Where the attempt stops

The natural lossless inequality would drop the $N$ term:
$$\sum_{\rm int}w(K)-S^*\ \le\ \sum\mathrm{Dead}+\sum|M\cap J\times J| .$$
It is **false** near $\alpha_*$. An adversarial search (`projection_test.cpp`, free-time mode) found it exceeded in **27 of 30** prefixes, by up to 202 (`freetime_test.log`). In all of these $Q\le\mathrm{AFC}$ still held, so the loss is in the inequality, not in AFC.

So a proof must control $N$, the originals already dead between survivors, *jointly* with the free time and the path regret. Together with NEC-1 (no chronology-wise exchange) and NEC-2 (regret is necessary), this points to one method: a **verification function**. That is a potential $V$ on a relaxed state $(e_A,e_B,|K_A|,|K_B|,\text{shielded mass},\text{unfilled mass})$ with
$$V(\text{start})=\mathrm{AFC}\quad\text{and}\quad L_{\rm step}+\Delta V\le0\ \text{for every possible move}.$$
Such a $V$ carries regret, free time and $N$ simultaneously. Finding it is the open problem. A natural first test is to compute the exact value function on the relaxed state for small $n$, and look for a closed form that dominates it.

| status | statement |
|---|---|
| PROVED | FT (exact free-time identity); N+ (AFC for shielding-free chronologies; violations need shielding) |
| DISPROVED (exact search) | free-time inequality without $N$ near $\alpha_*$ (27/30) |
| OPEN | the joint inequality; the proposed route is a verification function on the relaxed state |
