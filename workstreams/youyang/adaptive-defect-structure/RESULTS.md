# Adaptive partitions and overlapping defects — results

Researcher: Youyang Shang · branch `youyang/adaptive-defect-structure` · stacked on PR #9 (`junqi/low-degree-attachment-rigidity`).

The objective is $C_*=B_*$. **It is not claimed.** The all-fields interval remains $0.0437272942214410\le B_*\le C_*\le0.04535537919350359\ldots$ (PR #8).

## Primary milestone: a multi-rectangle inequality under arbitrary chronology

**Theorem M.** Take a cut of aspect $a\in[0.42,0.45]$ and a bipartite prefix $H\subseteq K_{A,B}$. The holes may be **any** pattern: unions of rectangles, overlapping, nested, concentrated, or none. Suppose every vertex misses at most $10^{-4}n$ opposite vertices. Then every interleaving of fills and internal insertions satisfies
$$
q(H)\le F(a)-\tfrac12D^2\le B_*-\tfrac12D^2,
$$
where $D$ is the total actual missing cross mass. The coefficient $1/2$ is sharp in this class. The radius is explicit: $D\le4.5\cdot10^{-5}$. [Proof](MULTI_RECTANGLE.md) · [Regret certificate](PATH_REGRET.md)

The proof rests on three ingredients:

1. an **exact finite ledger** relating any chronology to the biclique optimum, the fill debits and an explicit residual;
2. a **cap-free pointwise multi-defect inequality** (Lemma P), whose residual is $2\mu(\Delta_A/x+\Delta_B/y)$ with $\mu$ the unfilled mass;
3. a split of chronologies into **non-degenerate** ones and **degenerate** ones. In non-degenerate chronologies every residual is paid by slack or by the debit of the fill it delays. Degenerate chronologies lose a certified regret $c_0\ge4.01\cdot10^{-5}$.

## Status of every statement

| Status | Statement | Where |
|---|---|---|
| PROVED — ANALYTICAL (finite, exact) | Ledger identity, Theorem L, for every chronology; $Q^*(K_{p,q})=pq(pq+1)/2+S^*(p,q)$ | MULTI_RECTANGLE §1 |
| PROVED — ANALYTICAL | Witness inclusion; independence of $\Lambda_v$; set and weighted capacity; triple bound; **Lemma P (no caps)**; independent-set Lemma I | MULTI_RECTANGLE §2, OVERLAP_INEQUALITIES |
| PROVED — ANALYTICAL + EXACT CERTIFICATE | **Theorem M**, for $a\in[0.42,0.45]$ and caps $10^{-4}$. The case analysis is analytical. 480 interval inequalities and the path-regret DP are exact. | MULTI_RECTANGLE §5, `theorem_m_certificate.py` |
| PROVED — COMPUTER-ASSISTED | Lemma R2: degenerate paths lose $\ge4.01\cdot10^{-5}$, with an independent `__int128` replay that agrees digit for digit | PATH_REGRET |
| PROVED — ANALYTICAL | Cut-relative ledger with internal originals (A1); $m\ge\max(\nu(J_A)q,\nu(J_B)p)$ (A1′); adaptive reduction Theorem A3 | ADAPTIVE_PARTITIONS |
| PROVED — COMPUTER-ASSISTED (exhaustive) | Theorem A4: the adaptive fill-first cut bound for every bipartite triangle-free graph on $n\le7$ | ADAPTIVE_PARTITIONS §A3 |
| EVIDENCE (not proof) | No failure of A4 in 450 random exact bipartite instances, $n=8,9,10$; capped hole scans on $n\le10$; 40,000 random lemma audits; 400 random ledger replays | logs |
| DISPROVED | **Conjecture AFC** for all $n$: exact counterexample at $n=13$ and a certified infinite family at $a=3/26$ | AFC_DISPROOF |
| DISPROVED | Nearest biclique as the comparison cut (surplus up to 30 at $n=7$); cut bounds ignoring internal originals; cap-free $F(a)-D^2/2$ | COUNTEREXAMPLES_AND_OPEN |
| PROVED — ANALYTICAL (exact) | Unified comparison for **all triangle-free prefixes and all cuts**: the deletion identity U1 and the unified ledger; the hole-codegree identity and $4j^2\le|V(J)|\sum_M\mathrm{codeg}$; incompatibility of caps with internal originals; the death certificate for internal originals | UNIFIED_NONBIPARTITE |
| CONDITIONAL | $q\le B_*-\frac{K_-}{2(1+K_-)}D_*^2$, given a certified curvature lower bound $K_-$ on $[0.42,0.45]$. As $K_-\to-F''(\alpha_*)$ the constant tends to PR #9's $0.1598$. | MULTI_RECTANGLE §6 |
| CONNECTION (not executed) | O1–O5 as new valid rows for the 52-variable relaxation | OVERLAP_INEQUALITIES O6 |
| PROVED — ANALYTICAL (finite, exact, no caps) | **Theorem N**: AFC holds for every $n$ and every aspect over activation-respecting chronologies (no hole left open after an endpoint activates); the continuum gives cap-free $F(a)-D^2/2$ for this class. **Theorem N′**: in general the excess over AFC comes only from late holes, bounded by $\frac2x\mu^A_{\rm late}\Delta_A+\frac2y\mu^B_{\rm late}\Delta_B$ | ACTIVATION_RESPECTING |
| OPEN | AFC near $\alpha_*$ for arbitrary chronologies, and cap-free Theorem M (both imply PR #7's open quadratic-loss problem); larger or one-sided caps; AFC$_\alpha$ (aspect window); Theorem M with an exceptional set (which would give nonbipartite exclusion); macroscopic exclusion; $C_*=B_*$ | COUNTEREXAMPLES_AND_OPEN |

## What is new relative to PRs #8 and #9

- PR #8 handles arbitrary hole patterns in two restricted settings: inside one rectangle of sufficiently small fast width (exactly up to $e\le10^{-15}$), or with a row cap of $10^{-52}$ at $a\in[.432,.433]$. Theorem M covers arbitrary overlapping or nested patterns with **both** caps at $10^{-4}$, for all $a\in[0.42,0.45]$, relative to $F(a)$ with the sharp $1/2$.
- PR #9's universal theorem has radius $10^{-1000000}$. Theorem M has explicit radius $4.5\cdot10^{-5}$ for this class. It uses an independent mechanism: Lemma P and Lemma I with fill charging, instead of trimmed root clocks.
- The adaptive-partition data shows concretely that the nearest biclique is the wrong comparison, and that the best compatible cut is right in every tested bipartite case.

## Follow-up round: AFC and nonbipartite prefixes

- **AFC cannot be proved for arbitrary $n$: it is false.** It holds for $n\le7$ but fails at $n=13$. A certified infinite family exists at aspect $3/26$, with limiting excess at least $4.1\cdot10^{-4}$. No violation was found near $\alpha_*$. [AFC_DISPROOF.md](AFC_DISPROOF.md)
- **Unified comparison for nonbipartite prefixes.** This is an exact identity that turns any triangle-free prefix into a bipartite prefix plus explicitly paid internal-original lifetimes, relative to any cut. Non-bipartiteness is shown to cost holes, $j\le\frac12\sqrt{\zeta D}$. Strict nonbipartite exclusion remains open. [UNIFIED_NONBIPARTITE.md](UNIFIED_NONBIPARTITE.md)

## Third round: AFC near $\alpha_*$ and removing the caps

Neither is proved in full; they are one open problem, at the level of PR #7's OPEN item. Proved instead:

- **Theorem N** (cap-free, every $n$, every aspect, for activation-respecting chronologies).
- **Theorem N′**: every possible violation is localised on late holes, with an explicit bound.

Evidence: 500 searches near $\alpha_*$ found no violation. [ACTIVATION_RESPECTING.md](ACTIVATION_RESPECTING.md)

## Fourth round: late holes, exact remainders, signed regret

None of the three is achieved in full. Results:

- **Proposition E** (proved): AFC is attained **exactly** near $\alpha_*$ for $K_{p,q}\setminus(X\times Y)$ with $|Y|\le2$ (48 of 48 exact replays, $n\le52$). Any proof must therefore be lossless.
- **O1** (proof sketch from audited lemmas): A-side late-hole control with $B$ missing degrees unrestricted.
- **Obstructions B1–B3**, quantified. The concrete next step is a capacity lemma with factor $1+o(1)$ in place of $2/(1-\beta)$. Signed regret alone raises the caps by at most a constant factor.

[TIGHTNESS_AND_OBSTRUCTIONS.md](TIGHTNESS_AND_OBSTRUCTIONS.md)

## Fifth round: two-sided late-hole capacity

The single-state problem is solved, cap-free on both sides:

- **TC1/TC2 (proved):** the residual is bounded by $\sqrt{2\,\text{slack}\cdot\mu_{\rm late}}+2\mu_{\rm late}$, with slack coefficient exactly 1. This removes the factor $2/(1-\beta)$ of Lemma I.
- **TC3 (proved):** the $K_{T,\Lambda}$ family shows the leading constant is exact, that no linear bound $c\mu$ exists without caps, and that the trade-off $\eta c\ge1/2$ is optimal.
- The time-integrated accounting remains OPEN.

[TWO_SIDED_CAPACITY.md](TWO_SIDED_CAPACITY.md)

## Sixth round: lossless joint charging

The theorem is not proved in full. Results:

- **JC (proved):** the exact lossless criterion, with sharp constants; it reduces to Theorem N when there are no late holes.
- **NEC-1 (exact counterexamples):** activation projection is not monotone, even near $\alpha_*$ (40 of 40 prefixes), so no chronology-wise exchange proof exists.
- **NEC-2 (exact witness, independently replayed):** at $n=11$, aspect $0.45$, fill debits and isolated holes fall short by 13 and only path regret (16) pays. Regret is a necessary payer.
- **Evidence:** the extremal near-cut-change configuration gives no violation in 45 searches, with equality in 30.
- **Route proposed:** an activity-aware regret on $(x,y,g_A,g_B)$.

[JOINT_CHARGING.md](JOINT_CHARGING.md)

## Seventh round: proof attempt

Not completed. Results:

- **FT (proved):** an exact free-time identity. Internal edges at shielded vertices act as free time, like fills.
- **N+ (proved):** AFC holds for every chronology in which no active vertex keeps a live original. Violations therefore require shielding.
- **Disproved (exact search):** the free-time inequality without the term $N$ (originals already dead between survivors), in 27 of 30 prefixes near $\alpha_*$.
- **Route:** a verification function on a relaxed state that carries regret, free time and $N$ at once.

[JOINT_CHARGING.md](JOINT_CHARGING.md)

## LXXIII: exceptional sets

- **A1/A2 (proved; exhaustive over 66,452 graphs):** an exact characterisation of legal configurations with arbitrary triangle-free $H[E]$, giving a canonical type decomposition that misses nothing.
- **B1–B3 (proved):** an exact repartition-budget identity; clone-like roots are automatically independent; **absorption**: clone-like exceptional populations with arbitrary $H[E]$ reduce to Theorem M, so $q\le B_*-D'^2/2$, with budget change at most $e\rho+e_Ae_B$.
- **C1/C2 (proved):** odd-cycle packing, weighted independent set and fractional-chromatic lower bounds on forced internal originals; internal originals force holes.
- **C3/C4 (exact tests):** non-bipartiteness is **not** a loss relative to bipartite reducts (29 of 40 beat them), nor at first order. Every tested nonbipartite graph is strictly below the biclique benchmark. A strict loss must come from forced holes; that part is open.

[EXCEPTIONAL_DECOMPOSITION.md](EXCEPTIONAL_DECOMPOSITION.md)

## LXXIV: second-order loss of nonbipartite structure

- **E (proved, exact finite identity):** deleting a set $G$ of originals loses at most their own suffix lifetime plus $\binom{g+1}2$.
- **F (proved):** the fill–kill game. Root–core originals die at the first fill by an $R$-neighbour, and the loss is $\Lambda\ge\kappa(R)D'^2/2$.
- **C (proved on the face):** $P_2\le a/2-(a-D)^2/2-\Lambda^*_R$, exact for the face-restricted optimum. For uniform $C_5$ the face coefficient is $a/2-3a^2/10$, so the whole-graph face loss is at least $0.1022$, against $0.0461$ for independent roots. Odd cycles cost at least $a^2/4$ extra.
- **Off-face:** $\bar c_2(R)\le\bar c_2(\varnothing)$ is proved. A strict loss relative to the biclique is **conditional** on $\sup K<6B_*-a/2+(a-D)^2/2+\Lambda^*_R$; bounding $K$ is open.
- **Negative:** odd cycles of empty roots ($D'=0$) cost nothing extra.

[SECOND_ORDER_NONBIPARTITE.md](SECOND_ORDER_NONBIPARTITE.md)

## LXXV: attempt at an unconditional strict loss (not completed)

- **Proved:**
  - K1: the biclique bound controls the clone $K$ term.
  - K2: one domination lemma (DL) implies unconditional strict loss, with $\Gamma_0=(a-D)^2/2+\Lambda^*$; this would also cover independent profiles with $D<a$.
  - Lemmas A–C: the first-order parts of DL.
- **Open:** DL itself. The gap is the timing of within-exception events against the clone's originals (G1), and cores that are not clique-nested (G2).
- **Finite:** all 660 configurations are strictly below BIC, but the same-split biclique can be beaten.

[UNCONDITIONAL_LOSS_ATTEMPT.md](UNCONDITIONAL_LOSS_ATTEMPT.md)

## E5: the residual parameter boxes of PR #9

- Of the 243,932 global and 57,765 focused unresolved boxes (`junqi/low-degree-attachment-rigidity`, `JOINT_BUDGETS.md` §4):
  - **excluded (proved):** 199,763 global and 8,170 focused boxes, via the score certificate $h\le H_0=0.19458\Rightarrow q<B_*$, PR #9's rules on shrunk boxes, the coupled Mantel rules and one-level bisection;
  - **exact optimal-biclique obstructions:** 1,372 global boxes;
  - **exactly realizable:** 11,896 global and 16,435 focused boxes;
  - **unresolved:** 36,901 global and 33,160 focused boxes.
- The block-refined common-time capacity lemma is proved, but it certifies no whole residual box. The static excess $U(h)-B_*$, up to $1.65\cdot10^{-3}$ for $h\ge H_0$, remains open.

[E5_RESIDUAL_BOXES.md](E5_RESIDUAL_BOXES.md)

## J3: Betti local entry

- **J3.1/J3.2 (proved, exact at every $n$ and every field):**
  - exact inversion penalty $P(\pi^\uparrow)-P(\pi)\ge\mathrm{Inv}(\pi)\ge l(l-n+1)_+$; the swap identity is checked with equality over $\mathbb F_2$ and $\mathbb F_3$;
  - $\mathrm{NF}(i)\cdot\mathrm{CF}^+(i)\le M_n-P$.
- **J3.3 (proved given PR #18):** near-extremal free graphs and actual states lie within $O(\sqrt{\sigma+\varepsilon})$ of the optimal biclique.
- **J3.4 (proved given PR #18):** if $\varepsilon<\min(d^2/10,5.47\cdot10^{-6})$ and $\sigma\le d^2/170$, then $D_n(H_f)<d$; inside the local radius the bounds are quadratic.
- **Open:** full entry, which is equivalent to strict separation on the high-$\sigma$ annulus.

[BETTI_LOCAL_ENTRY.md](BETTI_LOCAL_ENTRY.md)

## J4: proof-chain integration

- **J4.1 (proved given PR #9 and PR #18):** $\sigma\le D_*^2/250\Rightarrow V_W\le B_*-D_*^2/10$, splicing local rigidity and macroscopic separation with no gap.
- **Finite-size ledger:** static exclusion effective from $n\ge701{,}620$; Betti transfer error about $2/\sqrt n$.
- **Dependency chain:** 25 pinned nodes and 7 replays pass. The only open nodes are O1 (giving $C_*=B_*$) and O2 (giving stability) on $\{D_*>d,\ D_*^2/170<\sigma<.041073,\ .19458<h<.249935\}$.

[PROOF_CHAIN.md](PROOF_CHAIN.md)

## Reproduction

```sh
sh run_all.sh          # about 1 minute; writes nothing outside this directory
sh run_all.sh --full   # adds the random n = 8, 9, 10 adaptive tests (about 6 minutes)
```

The logs are [`replay.log`](replay.log) and [`random_adaptive.log`](random_adaptive.log). The certificate data is in [`theorem_m_certificate.json`](theorem_m_certificate.json) and the machine-readable ledger in [`result_ledger.json`](result_ledger.json).

The replays use only Python's standard library and C++17, except that `networkx` enumerates the graph atlas for $n\le7$; the counts are cross-checked against OEIS A006785. No Lean verification is claimed.
