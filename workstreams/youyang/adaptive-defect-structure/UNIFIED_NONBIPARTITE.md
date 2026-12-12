# A unified partition comparison for nonbipartite prefixes

**Goal.** Compare an arbitrary triangle-free prefix with a biclique through any chosen cut, with the same objects and the same ledger as in the bipartite case. [AFC_DISPROOF.md](AFC_DISPROOF.md) shows that no comparison of the form "same-cut fill-first bound" can be valid, even for bipartite prefixes. The unified comparison is therefore an **exact identity** plus **structural inequalities**, and it reduces to Theorem M where that theorem applies.

**Notation.** $H$ is triangle-free and $(A,B)$ is any cut, with $|A|=p$ and $|B|=q$. $X$ is the set of cross originals, with $c=|X|$. $J$ is the set of internal originals, with $j=|J|$. $M=K_{A,B}\setminus X$ is the set of holes, with $m=|M|$. $h=c+j$ is the prefix length, and $d_e$ is the death step of an original $e$.

## U1. Deleting internal originals is exact (PROVED — ANALYTICAL)

For every chronology $\pi$ of $H$, let $\tilde\pi$ be the chronology of the bipartite prefix $H\setminus J$ that inserts $X$, then $J$ (as its first internal steps), then the suffix of $\pi$. Then
$$
Q_H(\pi)=Q_{H\setminus J}(\tilde\pi)+\sum_{e\in J}d_e-\sum_{i=c+1}^{h}i .
$$

*Proof.* The two graph sequences coincide after $h$ steps, so every $e\in X$ has the same death step. The total birth index $\sum_eb_e=h(h+1)/2$ does not depend on the prefix order. ∎

Combining U1 with Theorem L for the bipartite prefix $H\setminus J$ gives the **unified ledger**, exact for every triangle-free $H$, every cut and every chronology:
$$
Q_H(\pi)=Q^*(K_{p,q})-\frac{m(m+1)}2-\sum_{\rm fills}\mathrm{Dead}_f+\sum_{\rm int}\!\Big[(p-\kappa_A)(q-\kappa_B)-|M\cap I_A\times I_B|+\mathrm{Res}_i\Big]-\mathrm{Reg}(\tilde\pi)+\sum_{e\in J}d_e-\sum_{i=c+1}^{h}i .
$$

- When $J=\varnothing$ this is Theorem L.
- The cost of the forced early internal steps $J$ is visible exactly in $\mathrm{Reg}$ and in the activity they create.
- This replaces the inequality of Proposition A1 by an identity.
- Every term is defined relative to the cut, and the cut is arbitrary. So the comparison is *adaptive*: any cut gives a valid identity, and the best certificate may be taken over all cuts.

## U2. Non-bipartiteness costs holes (PROVED — ANALYTICAL)

**Hole-codegree identity.** For every cut,
$$
\sum_{z}\deg_{\rm same}(z)\,\deg_{\rm other}(z)=\sum_{(a,b)\in M}\big|N_H(a)\cap N_H(b)\big| .
$$

*Proof.* Take $z$ with a same-side neighbour $a$ and an other-side neighbour $b$. Then $ab$ is a cross pair and triangle-freeness forbids $ab\in H$, so $(a,b)\in M$ and $z$ is a common neighbour. The correspondence between such $(z,a,b)$ and pairs (hole, common neighbour) is bijective. ∎

**Bound on internal originals.** Call a cut *locally optimal* if no single vertex move lowers $j$. Every cut becomes one after finitely many improving moves. At such a cut $\deg_{\rm same}\le\deg_{\rm other}$ for every vertex, so Cauchy–Schwarz over the vertex set $V(J)$ of $J$ gives
$$
4j^2\le|V(J)|\sum_{(a,b)\in M}\operatorname{codeg}_H(a,b)\le|V(J)|\,n\,m .
$$
In normalized masses this reads $j\le\frac12\sqrt{\zeta D}$, where $\zeta$ is the mass of $V(J)$ and $D$ the hole mass. **Internal-original mass is at most half the geometric mean of the exceptional mass and the hole mass.** A nonbipartite prefix therefore pays a fill-first loss of at least
$$D^2/2\ge 8j^4/\zeta^2 .$$

**Corollary U2′ (caps and non-bipartiteness are incompatible).** If $uw\in J_A$, then $N_H(u)\cap N_H(w)\cap B=\varnothing$. Hence $\deg_M(u)+\deg_M(w)\ge q$, and some endpoint misses at least $q/2$. Any cut satisfying the caps of Theorem M ($10^{-4}<1/2$) therefore has $J=\varnothing$. The nonbipartite part of any prefix lives on vertices of macroscopic missing degree.

## U3. When internal originals die (PROVED — ANALYTICAL)

An internal original $uw\in J_A$ dies at the first insertion that creates a common neighbour. That insertion always touches $u$ or $w$. It is either an internal edge at $u$ or $w$, or **the fill of a hole** at $u$ or $w$. A cross pair at $u$ that is not a hole is already present.

The shielding works both ways:

- $u$ and $w$ have disjoint $B$-neighbourhoods, so every $v\in N_H(u)\cap B$ gives a hole $(w,v)$. That hole shields the cross original $uv$ from the witness $w$ (Lemma W).
- Filling $(w,v)$ kills $uv$ and $uw$ at the same step.

So internal-original lifetimes and cross lifetimes are paid from the **same** delayed fills. In the unified ledger, the term $\sum_Jd_e$ is bounded by the fill times of the shielding holes, whose debits $\mathrm{Dead}_f$ appear with the opposite sign.

## U4. What the unified comparison proves, and what it does not

- **Bipartite prefixes.** The comparison reduces to Theorem L. In the capped window it gives Theorem M: $q\le F(a)-D^2/2\le B_*-D^2/2$, valid for whichever compatible cut is used.
- **Nonbipartite prefixes.** By U2′ and the codegree bound, any nonbipartite prefix has exceptional mass $\zeta>0$ with missing degree at least $b/2$. Its internal-original mass satisfies $j\le\frac12\sqrt{\zeta D}$. Its comparison is the identity U1 plus a bipartite ledger.
- **Not proved: a strict exclusion for nonbipartite prefixes.** That needs a version of Theorem M with an exceptional set of positive mass. At first order in small exceptional mass, PR #7 (exceptional-vertex rigidity) gives the derivative $4B_*-\lambda$. That theory classifies roots whose neighbours lie on one side. Endpoints of internal originals have neighbours on both sides, so they are a type it does not yet cover. Extending it to them, and any second-order or macroscopic statement, remains **OPEN**.

## Verification

`unified_check.py` checks U1, the unified ledger, U2 (identity and bound) and U3 in exact integer arithmetic. It covers 3000 random prefixes; 57% of them are nonbipartite. Odd cycles with attachments, bipartite cores with internal originals, and random triangle-free graphs are all included, with random cuts and random chronologies. Mutated versions of U2 (a shifted bound, an incomplete hole sum) fail at once.
