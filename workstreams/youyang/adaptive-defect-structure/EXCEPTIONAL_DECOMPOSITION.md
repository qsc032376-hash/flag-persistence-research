# LXXIII — exceptional sets: canonical decomposition, absorption, nonbipartite structure

**Setting.** As in PR #7 (`../../junqi/exceptional-vertex-rigidity/RESULTS.md`): a core $A\sqcup B$ with $H[A\cup B]\subseteq K_{A,B}$, missing set $M$, and an exceptional set $E$ of roots. A root $z$ has core neighbourhoods $N_A(z)$, $N_B(z)$ with degrees $d_A(z)$, $d_B(z)$, and arbitrary exceptional originals $H[E]$.

**Status labels:**

- A1–A2, B1–B3, C1 and C2 are **PROVED** (A2 also exhaustively checked);
- C3 is **exact computation**;
- C4 is the answer to the posed question, with its open part labelled.

## LXXIII-A. Canonical decomposition of arbitrary exceptional sets

**Theorem A1 (legal configurations).** $H$ is triangle-free if and only if all of the following hold:

1. the core is bipartite with respect to $(A,B)$;
2. each root's core neighbourhood is independent: $N_A(z)\times N_B(z)\subseteq M$;
3. adjacent roots have **disjoint** neighbourhoods, both in the core and in $E$;
4. $H[E]$ is triangle-free.

*Proof.* Classify a triangle by how many of its vertices lie in $E$:

- 0 vertices: impossible by (1);
- 1 vertex: it is a root together with a core edge inside its neighbourhood, which (2) forbids;
- 2 vertices: they are two adjacent roots with a common neighbour, which (3) forbids;
- 3 vertices: this is a triangle of $H[E]$, which (4) forbids. ∎

**Canonical type map.** Assign each root one type:

| type | condition | parameters |
|---|---|---|
| $0$ | $N(z)\cap(A\cup B)=\varnothing$ | — |
| $(A,d)$ | neighbours only in $A$ | $d=d_A$ |
| $(B,d)$ | neighbours only in $B$ | $d=d_B$ |
| $(AB,d_A,d_B)$ | both nonempty | allowed **only if** $N_A\times N_B\subseteq M$; forces $|M|\ge d_Ad_B$ |

At a complete core the mixed type is empty, and the types are exactly PR #7's pairs (side $S$, degree $d$), plus isolates. A legal configuration is then exactly:

- a type vector;
- a compatible exceptional graph, meaning one whose adjacent roots have disjoint neighbourhoods and which is triangle-free.

In the continuum this is a typed population whose exceptional graphon is supported on pairs of types with disjoint neighbourhoods.

**Degree bands.** For the analysis, the one-sided types split by degree as follows ($\rho$ is a cap, e.g. $10^{-4}$):

- **clone-like:** $d\ge(\text{side mass})-\rho$; handled by B3;
- **partial:** PR #7's $\lambda(S,d)$ regime;
- **low.**

**Theorem A2 (the decomposition misses nothing; PROVED, exhaustively checked).** The type map is total, and the bands partition each side's degree range. Assembling *type vector × compatible exceptional graph* counts every legal graph exactly once.

`exceptional_decomposition_check.py` enumerates **every** subset of root–core and root–root pairs for 55 combinations of $(p,q,k,M)$, with $k\le3$ roots and up to 2 holes. That is 66,452 legal graphs. It confirms the "if and only if" of A1, the totality of the type map, and an assembled count equal to the brute-force count.

## LXXIII-B. High-degree exceptional points: repartition and absorption

**Theorem B1 (exact repartition budget).** Place the roots as $Z_A\to A$ and $Z_B\to B$. The new cut $(A',B')$ has
$$
\begin{aligned}
m'&=m_{\rm core}+\sum_{z\in Z_A}(|B|-d_B(z))+\sum_{z\in Z_B}(|A|-d_A(z))+|Z_A||Z_B|-e(Z_A,Z_B),\\
j'&=\sum_{z\in Z_A}d_A(z)+\sum_{z\in Z_B}d_B(z)+e(Z_A)+e(Z_B),
\end{aligned}
$$
where $m'$ counts missing cross pairs and $j'$ counts internal originals. The aspect becomes $a'=(|A|+|Z_A|)/n$.

The identity is exact on 12,000 random placements of random triangle-free prefixes. Moving a single root $z$ changes $j'$ by $\pm(d_B(z)-d_A(z))$ plus its exceptional same-side degree difference. In particular, a one-sided root belongs opposite its neighbours.

**Lemma B2 (clone-like roots are automatically independent).** Two roots on the same side that each see all but $\rho<|B|/2$ of $B$ share a neighbour, so they are not adjacent. Hence placing clone-like roots opposite their neighbourhoods creates **no internal originals** ($j'=0$), whatever $H[E]$ is.

**Theorem B3 (absorption; PROVED via Theorem M).** Suppose:

- every core vertex misses at most $r_c$ of the other core side;
- every root is clone-like with cap $\rho$: either $N_A(z)=\varnothing$ and $|B\setminus N_B(z)|\le\rho n$, or the symmetric condition;
- the exceptional mass $e$ satisfies $\max(r_c,\rho)+e\le10^{-4}$;
- the absorbed aspect satisfies $a'\in[0.42,0.45]$.

Then $H\subseteq K_{A',B'}$ by B2, every missing degree in the new cut is at most $10^{-4}n$, and Theorem M gives
$$
q(H)\ \le\ F(a')-\tfrac12D'^2\ \le\ B_*-\tfrac12D'^2 .
$$
By B1 the **budget change** is explicit and small:
$$
0\le D'-D_{\rm core}\le e\rho+e_Ae_B ,\qquad a'-a_{\rm core}=e_A ,
$$
where $e_A$ and $e_B$ are the masses absorbed into $A$ and $B$.

Absorption is therefore lossless in the sense of PR #7. It covers exactly the "complete clone" end of the classification, which has first-order derivative $4B_*$ and zero $\lambda$. It turns any such exceptional population, with arbitrary $H[E]$, into a capped multi-rectangle prefix with explicit edit.

High-degree **nonclones**, with deficiency in $(\rho,|B|/2)$, are not absorbable under these caps. PR #7 shows they can come within $De^2/6$ of $B_*-D^2/2$, so they remain in the open regime of Theorem M's caps.

## LXXIII-C. Nonbipartite exceptional structure

**C1 (weighted independent sets and odd cycles; PROVED).** Give each root a weight $w_z$, and give each root a unary cost when it is placed on the side of its own neighbours. Placing the roots is a weighted max-cut problem with these unary terms. For every placement:

- **Odd-cycle packing.** The internal originals inside $E$ meet every odd cycle of $H[E]$. So their number is at least the size of any edge-disjoint odd-cycle packing. By weak LP duality it is at least any fractional packing $y$ with $\sum_{C\ni f}y_C\le1$ for every edge $f$.
- **Independent sets.** The root mass that can be placed without creating any internal original is at most $2\alpha_w(H[E])$, where $\alpha_w$ is the maximum weight of an independent set. Two sides are two independent sets. Hence at least
$$w(E)-2\alpha_w(H[E])\ \ge\ w(E)\Big(1-\frac{2}{\chi_f(H[E])}\Big)$$
of mass is incident to internal originals when the weights are uniform on a vertex-transitive $H[E]$. For a uniform $C_5$ ($\chi_f=5/2$) this is at least $1/5$ of the exceptional mass.

Checked on 400 random exceptional graphs, with and without side preferences.

**C2 (internal originals force holes; PROVED).** By the hole-codegree identity U2 (UNIFIED_NONBIPARTITE.md),
$$\sum_z\deg_{\rm same}(z)\,\deg_{\rm other}(z)=\sum_{(a,b)\in M'}\mathrm{codeg}(a,b).$$
Consider an internal original $zz'$ on side $A'$. The root $z'$ must miss every neighbour of $z$ in $B'$, and conversely. So every root that carries an internal original has missing degree at least the largest other-side degree among its same-side neighbours. At a locally optimal placement this gives
$$4j'^2\le|V(J')|\sum_{M'}\mathrm{codeg}.$$
Non-bipartiteness that cannot be placed away (C1) is therefore always paid for in **holes** of the comparison cut.

**C3 (exact tests).** These use `exceptional_c_tests.py` with the exact $Q^*$ DP:

- **Every nonbipartite graph is strictly below the best biclique ($n\le7$, exhaustive).** The 1, 3 and 19 triangle-free nonbipartite graphs on 5, 6 and 7 vertices satisfy $Q^*(H)<\max_pQ^*(K_{p,n-p})$, with smallest gaps 3, 8 and 8.
- **A full core plus a $C_5$ of roots with legal neighbourhoods ($n\le9$, 40 configurations):**
  - all 40 have $Q^*(H)<\mathrm{BIC}(n)$;
  - in **29 of 40**, $H$ scores *higher* than every bipartite reduct obtained by deleting a cycle edge, by up to 7. The witness is $K_{1,2}\sqcup C_5$ at $n=8$.

**C4. Does nonbipartite structure necessarily cause a strict loss?**

- **Relative to its own bipartite reducts: NO** (C3, exact). An internal original carries positive lifetime.
- **At first order in the exceptional mass: NO.** PR #7 attains $V'(0+)=4B_*$ "even in the presence of exceptional original edges allowed by triangle-freeness". So no strict first-order loss can come from non-bipartiteness alone.
- **Relative to the biclique benchmark: yes in every exact test.** By C1 and C2, any such loss must come from the holes and the unplaceable mass that non-bipartiteness forces. That is the edit-distance loss question, at second order in the exceptional mass: the positive-$C_5$ quadratic term of phases LXI–LXXX together with Theorem M's open cap-free form. **OPEN.**

## Files

`exceptional_decomposition_check.py` checks A1/A2, the B1 identity, B2 and C1. `exceptional_c_tests.py` runs C3. The logs are `exceptional_decomposition.log` and `exceptional_c_tests.log`.
