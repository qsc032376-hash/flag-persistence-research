# J3 — Betti local entry

**Setting.**

- Orders $\pi_n$ insert the edges of $K_n$ one per step, with clique complexes and an arbitrary coefficient field (which may depend on $n$).
- $P(\pi)=\sum_i\beta_1(G_i)$ is the Betti persistence, and $M_n(\mathbb F)$ is its maximum.
- An insertion is **free** if its endpoints have no common neighbour at that moment. $H_f$ is the graph of all free insertions.
- $\pi^\uparrow$ stably moves the free edges to the front.
- Notation follows [BETTI_BRIDGE.md](https://github.com/qsc032376-hash/flag-persistence-research/blob/493f3c09b895a5b62d545f48b1582b6080b1e2f4/workstreams/junqi/BETTI_BRIDGE.md) (PR #9, pinned at `493f3c0`).
- Free-graph statistics: $h_n$ (density), $\sigma_n$ (one-edge triple density, $=h-\mathbb Ef^2$), $D_n=D_n(H_f)$ (prescribed-size edit to the target biclique).
- $u_n=l/n^2$, where $l$ is the number of non-free insertions among the first $h_nn^2$ steps.
- Constants: $\gamma=1/2-\alpha_*$, $g(z)=z(1-z)$, $k=529/2500$, $C(h)=161/6-553h/12$, $c=0.1598\ldots$ (the local coefficient).

**Status.**

| Result | Status |
|---|---|
| J3.1, J3.2 | PROVED for every $n$ and every field; exact checks |
| J3.3, J3.4 | PROVED as limsup statements, **given** the J1 estimate (1) of PR #18 (unmerged, with its own replay) and PR #9's transfer |
| Full entry for every near-optimal order | OPEN; equivalent to strict separation on the high-$\sigma$ far set |

## J3.1 Exact inversion penalty

**Adjacent swap identity.** Let a non-free $t$ be followed immediately by a free $f$ in state $G$. Swapping them changes $P$ by exactly
$$
[\,f\text{ joins two vertices already connected in }G\,]+\big(\beta_1(G)-\beta_1(G+t)\big)\ \ge\ [\,f\text{ cycle-creating}\,].
$$

*Proof.*

- Only the intermediate state changes.
- $f$ is free in $G+t$, hence also in $G$. So $\beta_1(G+f)=\beta_1(G)+[f\text{ closes a cycle}]$.
- No triangle contains both $f$ and $t$: if $t=uv$, $f=vw$ and $uw\in G$, then $f$ would not be free after $t$.
- $t$ has a witness in $G$, so it stays non-free, does not change connectivity, and satisfies $\beta_1(G+t)\le\beta_1(G)$.

**Theorem J3.1.**
$$
P(\pi^\uparrow)-P(\pi)\ \ge\ \mathrm{Inv}(\pi):=\sum_{f\text{ free, cycle-creating}}\#\{t\text{ non-free before }f\}\ \ge\ l(l-n+1)_+ .
$$

*Proof.*

- Bubble each free edge forward past the non-free edges in front of it.
- Its cycle-creating status is constant during this, because non-free edges never change connectivity.
- The relative order and types of the free edges are unchanged.
- The last inequality is BETTI_BRIDGE (1): the $l$ late free edges include at least $l-n+1$ cycle-creating ones, each preceded by the $l$ early non-free edges. ∎

**Checks** (`j3/inversion_penalty_check.py`):

- random orders for $n=4,\dots,8$, over $\mathbb F_2$ and $\mathbb F_3$;
- the swap identity holds **with equality** on 7,000+ adjacent swaps;
- $\mathrm{Inv}$ is strictly stronger than $l(l-n+1)_+$ in about half of the orders with $n\ge5$.

## J3.2 Quantitative penalty for early non-free insertions

For every step $i$:
$$
\mathrm{NF}(i)\cdot\mathrm{CF}^{+}(i)\ \le\ \mathrm{Inv}(\pi)\ \le\ M_n(\mathbb F)-P(\pi),
$$
where $\mathrm{NF}(i)$ counts non-free insertions among the first $i$ steps, and $\mathrm{CF}^+(i)$ counts cycle-creating free insertions after step $i$.

So if $\Delta_n=(M_n-P)/n^4$, then before the last moment at which $\theta n^2$ cycle-creating free edges remain, at most $\Delta_nn^2/\theta$ non-free edges can have been inserted. This is **exact** at every $n$ and over every field, and it refines the bound $u_n\le\sqrt{\Delta_n}+1/n$ of PR #9.

## J3.3 Structural stability of near-extremal filtrations

**Theorem J3.3** (PROVED given PR #18 (1)). For every sequence of orders and fields,
$$
\limsup_{n}\Big\{P(\pi_n)/n^4+u_n^2+k\,m_n^2-C(h_n)\sigma_n+\tfrac{245}{4}\sigma_n^2\Big\}\le B_*,
\qquad m_n=\max\{|\sqrt{1/4-h_n-\sigma_n}-\gamma|,\ (D_n-3\sigma_n)_+\}.
$$

*Proof.*

- Take a subsequence realising the limsup, and on it a cut limit $W$ of $H_f$.
- PR #9 (3) gives $\limsup\{P/n^4+u_n^2\}\le V_W$ and $D_n\to D_*(W)$.
- $h$ and $\sigma$ are homomorphism densities, so they are cut-continuous.
- PR #18 (1) holds for marked laws: $V_W\le B_*-k\,m(W)^2+C(h)\sigma-\tfrac{245}4\sigma^2$.
- $m$ is continuous. ∎

**Consequences for near-extremal orders.** Suppose $P\ge M_n-o(n^4)$, so that $P/n^4\to C_*\ge B_*$, or more generally $P/n^4\ge B_*-\varepsilon$. Then eventually, up to $o(1)$:

- $D_n(H_f)\ \le\ 3\sigma_n+g(\min(T_n,\tfrac12))$, with $T_n^2=(\varepsilon+C(h_n)\sigma_n-\tfrac{245}4\sigma_n^2)/k$;
- $u_n^2\le\varepsilon+C(h_n)\sigma_n$;
- consequently $D_n(G_h)\le D_n+2u_n$ and $D_n(G_{h_*})\le2D_n+2u_n$ (PR #9 (2));
- the free density lies in $(.1945,\ .249935)$ (PR #9, E6) and is above $0.19458$ (E5 static certificate). The second bound holds when $\varepsilon<5.47\cdot10^{-6}$, the margin $B_*-U(.1945)$.

So **near-extremal free graphs are within $O(\sqrt{\sigma+\varepsilon})$ of the optimal biclique, and so are the actual states.** Values from `j3/localization_table.py`, worst case $h=.1945$:

| $\varepsilon$ | $\sigma$ | $D_n(H_f)\le$ | $u_n\le$ |
|---|---|---|---|
| 0 | $10^{-8}$ | 0.00092 | 0.00042 |
| 0 | $10^{-6}$ | 0.0091 | 0.0042 |
| 0 | $10^{-4}$ | 0.084 | 0.042 |
| 0 | $10^{-3}$ | 0.209 | 0.134 |

As PR #9 §1 shows, the literal longest triangle-free initial segment is **not** stable: it can be a spanning tree. Stability concerns $H_f$, $G_h$ and $G_{h_*}$.

## J3.4 Quantitative Betti local entry

**Theorem J3.4** (PROVED given PR #18). Assume:

- $0<d\le1/2$;
- eventually $P(\pi_n)/n^4\ge B_*-\varepsilon$ with $\varepsilon<\min(d^2/10,\ 5.47\cdot10^{-6})$;
- eventually $\sigma_n(H_f)\le d^2/170$.

Then $\limsup D_n(H_f)<d$.

If moreover $d\le10^{-1000000}$ (the certified local radius), PR #9 (4)–(5) gives:

- $\limsup D_n(H_f)\le\sqrt{\varepsilon/c}$;
- $\limsup D_n(G_h)\le\sqrt{\varepsilon(1+4c)/c}$;
- $\limsup D_n(G_{h_*})\le2\sqrt{\varepsilon(1+c)/c}$.

*Proof.*

- By J3.3 and the static certificate, every limit $W$ has $h>.1945$ and $V_W\ge B_*-\varepsilon$.
- If $D_*(W)\ge d$, the row $h\ge.1945$, $\sigma\le\rho^2/170$ of PR #18 (with $\rho=d$) would force $V_W\le B_*-d^2/10<B_*-\varepsilon$, a contradiction.
- Cut continuity of $D$ transfers this to the sequence. ∎

The row $\sigma\le d^2/250$ needs no density hypothesis.

**What remains.** Entry for **every** near-optimal order is equivalent (PR #9 §5) to strict separation on the far set. After J3.4 and the J4.1 theorem in [PROOF_CHAIN.md](PROOF_CHAIN.md), that set is only
$$
\{D_*\ge d,\ \ D_*^2/170<\sigma<.041073,\ \ .1945<h<.249935\}.
$$

- If that set has a gap $\gamma(d)>0$, entry holds for $\varepsilon<\min(d^2/10,\gamma(d))$.
- **OPEN.**

## Finite scope

| Result | Finite status |
|---|---|
| J3.1, J3.2 | Exact at every $n$ |
| J3.3, J3.4 | Pass through the sampling transfer, which has error $Nn(s+3b)/n^4\approx2/\sqrt n$ (exact thresholds in `j4/finite_budget.log`) |

A finite version that resolves a score gap $\gamma$ therefore needs $n\gtrsim4/\gamma^2$. For the certified local radius this is astronomically large. The finite statements of PR #9 §4 (complete blow-ups, $n\ge2\cdot10^{1000000}$) are unchanged.
