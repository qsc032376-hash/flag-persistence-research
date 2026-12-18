# Counterexample search and open problems

## Searches performed

Every search below is exact, over all chronologies (`qstar.cpp` subset DP).

| search | scope | outcome |
|---|---|---|
| hole patterns $K_{p,q}\setminus M$, all $M$ up to symmetry | $(p,q)\in\{(3,3),(3,4),(4,4),(2,5),(3,5)\}$, $m\le6$ | $Q^*(H)\le Q^*(K_{p,q})-m(m+1)/2$ fails in 9 of 195 classes. **Every** failure has an isolated vertex, so it is a cut change and not an interleaving gain. |
| capped hole patterns (missing degree ≤ 1 or 2) | $n\le10$ | no failure; equality for single holes |
| fill-first versus all chronologies | the same scans | fill-first was optimal in every scanned case. Not true in general: PR #8 has continuum counterexamples at skew aspect. |
| adaptive cut bound, all triangle-free graphs | $n\le7$ (159 graphs on 5–7 vertices) | no bipartite failure (Theorem A4) |
| adaptive cut bound, random bipartite | $n=8,9,10$, 150 each | no failure |
| adaptive cut bound, PR #8 skew family | all $(s,c,e,v)$ with $n\le40$; $n=130,260,390$ | **fails**: 1148 tuples, smallest $n=13$ (excess 1); certified limiting excess $\ge4.1\cdot10^{-4}$ |
| adaptive cut bound, local search over chronologies | 400 instances, $n\le24$ | one more skew violation ($n=18$); none at aspect $0.38$–$0.50$ |
| nearest-biclique rule | the same | **fails** 2/14, 13/38, 36/107 times at $n=5,6,7$, with surplus up to 30, and 36/150 at $n=8$ |
| cut rule ignoring internal originals | nonbipartite, $n\le7$ | **fails**, surplus ≤ 2, always with $j=1$ |
| lemma mutations | `lemma_check.py` | dropping the $+1$ in capacity or the $n+1$ in Lemma P fails at once, so the tests have power |

## DISPROVED

- **Conjecture AFC** (the adaptive fill-first cut bound for all $n$). The witness is $K_{2,11}$ with one vertex missing four opposite vertices, at $n=13$. A certified infinite family exists at $a=3/26$. See [AFC_DISPROOF.md](AFC_DISPROOF.md).

- **Nearest biclique as the comparison cut.** On $H=\{01,12,13,14,25,26\}$, $Q^*(H)=68$. The nearest biclique is $K_{1,6}$ (edit 4) with value $38$.
- **Cut bounds that ignore internal originals.** A $C_5$ plus isolated vertices has $Q^*$ exceeding every cut value by 2. An internal-original term such as $\Psi_J$ (Proposition A1) is necessary.
- **A cap-free version of Theorem M, $q\le F(a)-D^2/2$ for every bipartite $H\subseteq K_{A,B}$.** It fails already at small $n$ when holes isolate a vertex. At the continuum level, PR #9's isolated-class construction shows the loss in $D_*$ can be as small as $0.1598D_*^2$. Some cap or adaptive cut choice is necessary.

## OPEN

0. **AFC near $\alpha_*$ / cap-free Theorem M.** Theorem N settles activation-respecting chronologies, and Theorem N′ localises the rest on late holes. A residual estimate for late holes at macroscopic missing degree, exact to third order, is the missing piece (ACTIVATION_RESPECTING.md).
1. **Larger caps.** Theorem M needs both missing-degree caps at $10^{-4}$. The bottleneck is the regret of degenerate chronology paths, $c_0\approx4\cdot10^{-5}$. The early and late fill charging has a margin of about 10%. A one-sided cap, as in PR #8's $(10^{-52},1/8)$ theorem, is open with these tools.
2. **Conjecture AFC$_\alpha$**: the adaptive fill-first cut bound restricted to aspects in a window around $\alpha_*$, such as $[0.30,0.50]$. The unrestricted version is disproved.
3. **Nonbipartite exclusion.** The unified identity U1 and the codegree bound $j\le\frac12\sqrt{\zeta D}$ (UNIFIED_NONBIPARTITE.md) reduce this to a version of Theorem M with an exceptional set of positive mass. That version is open.
4. **Macroscopic exclusion.** No new fixed-positive-defect class is excluded beyond the capped one. The unrestricted bound remains $B_*\le C_*\le0.04535537919350359\ldots$ (PR #8). $C_*=B_*$ is **not** claimed.
5. **The O6 rows** have not been integrated into the 52-variable linear programs.
