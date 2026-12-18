# LXXV — attempt at an unconditional strict loss against the optimal biclique

**Target.** Take a typed profile of partial $A$-type roots, with root graph $R$, mean degree $D$, and non-isolated original mass $D'$. In whole-graph units we want
$$q\le B_*-\Gamma_0e^2+O(e^3),\qquad\Gamma_0>0 .$$

**Verdict: NOT PROVED.**

- This phase reduces the target to one explicit **domination lemma (DL)**.
- It proves DL's main first-order inequalities.
- It isolates the single remaining gap: a timing conflict between two-root events and the clone comparator.

Notation follows SECOND_ORDER_NONBIPARTITE.md and PR #7.

## 1. A bound on the $K$ term for clone profiles (PROVED, in PR #7's marked-law framework)

**The clone profile.** Every root is a full $A$-clone, so the graph is $K_{A,B\cup Z}$. For every law $\hat q$ and **every** $t\ge0$,
$$
P_c(\hat q,t)=P_0+tJ_c+t^2P_{2,c}+t^3P_{3,c}+t^4P_{4,c}\le(1+t)^4B_* .
$$
This holds because $K_{A,B\cup Z}$ is complete bipartite and $Q^*(K_{p,q})\le n^4F(p/n)+3n^3\le n^4B_*+3n^3$ ([BIPARTITE_OPTIMUM.md], Theorem 1).

**Lemma K1.** For clone laws $\hat q_i\to\hat p$ with $\delta_i=B_*-P_0(\hat q_i)\downarrow0$ and $j_i=J_c(\hat q_i)-4B_*>0$,
$$
\limsup\frac{j_i^2}{4\delta_i}\le 6B_*-\liminf P_{2,c}(\hat q_i).
$$

*Proof.*

- Rearranging the polynomial inequality gives $tj_i\le\delta_i+t^2(6B_*-P_{2,c})+O(t^3)$ for every $t\ge0$.
- Put $t=2\delta_i/j_i$.
- If $t\to0$ along the sequence, this is the claim.
- Otherwise $j_i\to0$ with $t$ bounded below, and then $j_i^2/(4\delta_i)=j_i/(2t)\to0$. ∎

So the biclique bound on its own controls the clone $K$ term.

## 2. Reduction (PROVED)

**DL$(\varepsilon,\Gamma_0)$.** For every law $q$ of the $R$-profile within distance $\varepsilon$ of the face $\mathcal A_R$, there is a clone law $\hat q$ with the same core law such that:

- $J_c(\hat q)\ge J_R(q)$;
- $P_{2,c}(\hat q)\ge P_{2,R}(q)+\Gamma_0$.

**Theorem K2.** DL$(\varepsilon,\Gamma_0)$ implies $V_R(t)\le(1+t)^4B_*-\Gamma_0t^2+O(t^3)$. That is $q\le B_*-\Gamma_0e^2+O(e^3)$: a strict, unconditional second-order loss.

*Proof.*

- Laws at distance at least $\varepsilon$ from the face have $P_0\le B_*-\delta(\varepsilon)$, so their score is at most $B_*-\delta(\varepsilon)+O(t)$.
- Near the face, DL and the polynomial inequality give $P_R(q,t)\le P_c(\hat q,t)-\Gamma_0t^2+O(t^3)$.
- The coefficients $P_3,P_4$ are uniformly bounded. ∎

$K$ never appears in this argument; the clone comparator absorbs it.

**What $\Gamma_0$ would be.** On the face,
$$
P_{2,c}-P_{2,R}\ \ge\ \Big(\tfrac{a^2}2+\tfrac h2\Big)-\Big(\tfrac h2+\tfrac{D^2}2+D(a-D)-\Lambda^*\Big)=\frac{(a-D)^2}2+\Lambda^*_R .
$$
DL would therefore give strict loss for **every** partial profile:

- independent profiles with $D<a$ are included;
- for uniform $C_5$, $\Gamma_0$ is at least $3a^2/10-o(1)$.

## 3. What is proved toward DL

**The comparator.** Same core law. Each root $z$ becomes a clone $\hat z$ with all of $A$ original. Its $B$ contacts copy $z$'s, or are moved to the activation times (Lemma C). The one-root difference is
$$
J_c-J_R=\underbrace{\int_{w\notin N(z)}(h-L(s_w))}_{\text{fill gain}}+\underbrace{\Delta\gamma}_{\text{original credit}}-\underbrace{\mathrm{adv}}_{\text{extra kills}}-\underbrace{\mathrm{act}}_{\text{activation extension}} .
$$

**Lemma A (advance kills are paid by fill gains; PROVED for every core law).**

- The clone kills a core edge $wb$ earlier than $z$ does only if $b$ was contacted while inactive and $w$ was not yet filled.
- The cost per fill $w$ is at most $b\cdot I(s_w)$, where $I=(x^2+y^2)/2$ is the internal event mass.
- The gain per fill is $h-L(s_w)\ge ay+bx-xy$, by the capacity bound $L\le(a-x)(b-y)$, which holds for every law (PR #7 §1).
- The difference
$$\varphi=ay+bx-xy-\tfrac b2(x^2+y^2)$$
is a saddle ($\det\nabla^2\varphi=b^2-1<0$), and it is concave on each edge of $[0,a]\times[0,b]$. So $\varphi\ge0$, with equality only at the origin.
- Checked in exact rationals at both ends of the $\alpha_*$ enclosure (`clone_domination_check.py`).

**Lemma B (no activation extension for clique-nested cores; PROVED).** Suppose that at all times the core-internal graphs are cliques on the active sets, along any path and with any interleaving.

- An original $zw$ with $w\in N(z)$ outlives the clone's only while no other vertex of $U_A(z)$ is active.
- That happens for a null set of $w$, so $\mathrm{act}=0$.
- $R$-kills only lower $J_R$.

So within clique-nested cores, Lemmas A and B give $J_c(\hat q)\ge J_R(q)$ when the clone copies $B$ contacts, **provided** the clone's originals are not killed early.

**Lemma C (late first $B$ contact is dominated while $A$ is dormant; PROVED).**

- Suppose $z$ delays its first $B$ contact to $\beta$ while $x(\beta)=0$, to keep its originals alive.
- The clone instead contacts the $B$ vertices at their activation times. It gains at least $\int_0^{y}a(y-u)\,du=ay^2/2$.
- The actual originals earn at most $d\,y^2/2<ay^2/2$.

## 4. The remaining gap (OPEN)

**G1 — timing of within-exception events.**

- $P_{2,c}\ge a/2$ requires the $Z\times Z$ events to be inserted with core credit close to $h$, that is, early.
- But a clone pair event $\hat z\hat z'$ kills **all** of $\hat z$'s $A$-originals, because the clones share all of $A$.
- If $z$'s first $B$ contact is late, inserting early destroys $\Delta\gamma$ at **first** order, which breaks $J_c\ge J_R$.
- Inserting late (after both first $B$ contacts) loses $\int(h-L)$ in $P_2$.
- On the face both costs vanish, because the first $B$ contact is at $0$. Off the face, Lemma C handles the dormant-$A$ regime, but a general rate (cost $O(\delta)$ rather than $o(1)$) is missing.
- This is exactly where $K$ lives.

**G2 — cores that are not clique-nested.** Off-face core laws need not be nested, and the activation extension has no proved bound beyond the capacity $L\le(a-x)(b-y)$.

**G3 — two-root overlap terms in $P_2$ off the face.** These are continuous, so they contribute $o(1)$ near the face. They are harmless once G1 and G2 are settled.

## 5. Finite evidence (exact $Q^*$, `same_split_test.py`)

The test covers 660 configurations: a core $K_{p,q}$ plus $k\le3$ partial $A$-type roots with any legal $R$, $n\le9$, of which 342 have root–root originals.

- **All of them are strictly below the optimal biclique $\mathrm{BIC}(n)$.**
- Against the **same-split** biclique $K_{p,q+k}$ the comparison is **not** monotone at finite $n$. Example: $p,q,k=2,3,3$, with $N=\{\varnothing,\varnothing,\{0\}\}$ and $R=\{z_0z_2,z_1z_2\}$, has $Q^*=127>118=Q^*(K_{2,6})$. The roots gain by re-splitting.
- So a finite version of DL must allow the comparator split to change. The asymptotic DL keeps the core law fixed, and that is consistent only because $F'(\alpha_*)=0$.
- In 113 neighbourhood profiles some nonempty $R$ beats the $R$-free graph, as in LXXIII-C3.

## Status

| Claim | Status |
|---|---|
| K1: clone $K$ bound $\le 6B_*-P_{2,c}$ | PROVED (PR #7 framework) |
| K2: DL $\Rightarrow$ unconditional strict loss with $\Gamma_0=(a-D)^2/2+\Lambda^*$ | PROVED |
| Lemma A: advance kills $\le$ fill gains, every core law | PROVED (exact rational check) |
| Lemma B: activation extension $=0$, clique-nested cores | PROVED |
| Lemma C: late first $B$ contact dominated while $A$ dormant | PROVED |
| DL itself, hence unconditional strict loss | **OPEN** (gaps G1, G2) |
| Finite: all 660 configurations strictly below BIC; same-split comparison fails | EXACT COMPUTATION |
