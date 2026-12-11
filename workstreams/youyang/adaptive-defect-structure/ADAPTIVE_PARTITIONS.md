# Adaptive, persistence-aware partitions

The comparison cut is a choice. Nothing forces it to be a maximum cut or the nearest biclique, and §3 shows that the nearest biclique is frequently the wrong comparison. This note gives three things:

1. an exact ledger valid for **every** cut of **every** triangle-free prefix (Proposition A1);
2. a selection criterion built from that ledger, which reduces to Theorem M whenever some cut has small missing degrees (Theorem A3);
3. exhaustive and randomised exact evidence for the criterion, with counterexamples to the naive rules.

## A1. Cut-relative ledger with internal originals (PROVED — EXACT, finite)

Let $H$ be triangle-free and $(A,B)$ any cut with $|A|=p$ and $|B|=q$. Let $c$ be the number of cross originals and $m=pq-c$ the number of missing cross pairs. Let $J=J_A\cup J_B$ be the internal originals, with $j=|J|$ and $j_A=|J_A|$, $j_B=|J_B|$. For every chronology,
$$
Q_H(\pi)\le Q^*(K_{p,q})-\frac{m(m+1)}2+\Psi_J-\sum_{\rm fills}\mathrm{Dead}^X_f+\sum_{\rm int}\big(\mathrm{Res}_i-|M\cap I_A\times I_B|\big),
$$
$$
\Psi_J=j\big[c-(p-\kappa(j_A))(q-\kappa(j_B))\big]+\tfrac{j(j+1)}2+\sum_{\rm steps}L_J ,
$$
where $L_J$ is the number of live internal originals.

*Proof.* The prefix has $h=c+j$ edges. One computes
$$h(h+1)/2+mc=pq(pq+1)/2-m(m+1)/2+jc+j(j+1)/2 .$$
Internal originals are internal edges present from the start, so the internal path starts at $(j_A,j_B)$. Prepending any monotone segment from $(0,0)$ shows that the rest of the path is worth at most $S^*-j(p-\kappa(j_A))(q-\kappa(j_B))$, since the weights decrease along paths. Cross live originals obey Lemma P of [MULTI_RECTANGLE.md](MULTI_RECTANGLE.md) unchanged: its proof never used the absence of internal originals. ∎

**Corollary A1′ (internal originals force holes).** If $uw\in J_A$, triangle-freeness gives $N_H(u)\cap N_H(w)\cap B=\varnothing$, so $\deg_M(u)+\deg_M(w)\ge q$. Summing over a matching of $J_A$, and separately over a matching of $J_B$, gives $m\ge\max\{\nu(J_A)\,q,\ \nu(J_B)\,p\}$, where $\nu$ is the matching number. The two sides cannot simply be added, because one missing pair may serve both. The fill-first loss $m(m+1)/2$ therefore grows quadratically in the matching numbers of the internal originals. $\Psi_J$ is at most linear in $j$ times the remaining time.

## A2. The adaptive criterion

For a cut, the ledger depends on four quantities:

- the persistence profile of the aspect, through $Q^*(K_{p,q})\approx n^4F(a)$;
- the missing mass $m$;
- the internal originals, through $\Psi_J$ and Corollary A1′;
- the chronology-dependent terms $\mathrm{Res}$, $\mathrm{Dead}$ and $\mathrm{Reg}$, which are controlled by the cut's missing-degree structure (Lemmas W, C, P, I).

The left-hand side $Q^*(H)$ does not depend on the cut. So the certified bound may be **minimised over all cuts**. The criterion selects
$$
(A,B)^\star=\arg\max_{(A,B)}\Big[Q^*(K_{|A|,|B|})-\tfrac{m(m+1)}2-\Psi_J^{\rm cert}\Big]
\quad\text{subject to residual control,}
$$
where $\Psi^{\rm cert}_J$ is any certified upper bound for $\Psi_J$. When residual control is available (Theorem M), the bound holds for every admissible cut, and the adaptive choice is the best of them.

**Theorem A3 (score-controlled reduction; PROVED).** Let $H_n$ be triangle-free. Suppose that for some cut $(A_n,B_n)$, which need not be a maximum cut or nearest biclique:

- $H_n\subseteq K_{A_n,B_n}$;
- $|A_n|/n\to a\in[0.42,0.45]$;
- every missing degree is at most $10^{-4}n$.

Then $q(H)\le F(a)-D_{A,B}^2/2\le B_*-D_{A,B}^2/2$. If several cuts qualify, the minimum of the right-hand sides applies. *Proof:* Theorem M applied to that cut.

## A3. Exhaustive and random exact evidence (PROVED — COMPUTER-ASSISTED for $n\le7$)

All 7, 14, 38 and 107 triangle-free graphs on 4–7 vertices come from the graph atlas; the counts match OEIS A006785. We computed $Q^*(H)$ exactly over **all** chronologies (`qstar.cpp`, subset DP) and compared four rules: the best compatible cut (ADAPT0), the best cut allowing internal originals (ADAPT), the nearest biclique (NEAREST), and a maximum cut (MAXCUT). A failure means $Q^*(H)$ exceeds the rule's value $Q^*(K_{p,q})-m(m+1)/2$.

| $n$ | graphs | ADAPT0 (bipartite $H$) | ADAPT (all cuts) | MAXCUT | NEAREST (min edit) |
|---|---|---|---|---|---|
| 5 | 14 | 0 failures | 0 | 0 | 2 failures, surplus ≤ 3 |
| 6 | 38 | 0 | 2, surplus ≤ 2 | 2, ≤ 2 | 13, surplus ≤ 13 |
| 7 | 107 | 0 | 8, surplus ≤ 2 | 8, ≤ 2 | 36, surplus ≤ 30 |

**Theorem A4 (finite, exhaustive).** Every bipartite triangle-free $H$ on $n\le7$ vertices satisfies
$$Q^*(H)\le\max_{(A,B):\,H\subseteq K_{A,B}}\Big[Q^*(K_{|A|,|B|})-\tfrac{m(m+1)}2\Big].$$

Random exact tests on bipartite $H$ also found no failure: 150 samples each at $n=8,9,10$ (`random_adaptive.py`, seeds 8, 9, 10). At $n=8$, the nearest-biclique rule failed on 36 of the 150 samples.

All ADAPT and MAXCUT failures are nonbipartite: a 5-cycle plus extra vertices, with $j=1$. They show that internal originals must be charged explicitly. Proposition A1 supplies that charge as $\Psi_J$. The nearest-biclique failures are typically trees with a high-degree centre. For example, $H=\{01,12,13,14,25,26\}$ has $Q^*=68$:

- the nearest biclique is the star $K_{1,6}$ with edit 4 and value 38;
- the adaptive cut $\{0,2,3,4\}\mid\{1,5,6\}$ has $m=6$ and value $70\ge68$.

**Conjecture AFC (OPEN).** Theorem A4 holds for every $n$. Its continuum form,
$$q(H)\le\sup\{F(a)-D^2/2\}\ \text{over cuts compatible with }H,$$
would exclude every bipartite prefix with positive defect. Theorem M proves the capped case. We have not tested AFC against the isolated-class constructions of PR #9 in the continuum.

## Why not maximum cut or nearest biclique?

- **Nearest biclique** minimises edit but ignores aspect. A star-like nearest biclique has a much smaller profile value than a less edited but persistence-better cut; see the table above.
- **Maximum cut** coincides with ADAPT0 on connected bipartite graphs. It is undefined as a certificate on nonbipartite graphs unless $\Psi_J$ is added.
- PR #5 shows that maximum cut fails asymptotically arbitrarily close to the benchmark on nonuniform blow-ups. The adaptive rule may choose any cut and pays for internal originals explicitly.
