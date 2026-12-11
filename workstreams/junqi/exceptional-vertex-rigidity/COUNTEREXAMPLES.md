# Partial vertices with zero first-order loss

**DISPROVED.** A positive uniform first-order deficit need not hold even if every exceptional vertex has positive original core degree bounded away from the two full clone degrees, all exceptions have macroscopic neighborhood discrepancy from every core clone, and the distance to *every* complete bipartite prefix is at least a constant times the exceptional mass. The examples below also admit maximal triangle-free prefixes with a legal suffix. They concern the ordered lifetime of designated original edges.

## Finite comparison

Let the reference biclique have sides $A,B$ with $|A|=p<q=|B|$. Choose $r$ exceptional vertices in $B$. For exceptional vertex $v_i$ delete any $s_i$ original pairs to $A$. Number the exceptional vertices so $s_1\ge\cdots\ge s_r$ and write $M=\sum s_i$. The resulting triangle-free designated prefix is $H$. Comparison uses the following schedule.

1. Insert $H$, then its $M$ missing cross pairs, then the internal edges of the reference biclique.
2. On $B$ grow a single nested clique with $v_1,\ldots,v_r$ first in that order. Use a reference schedule with no internal $A$ edges until those $r$ vertices have activated. For $r=1$ require that its first activation is the first internal event.

**PROVED — ANALYTICAL.** On that *same* edge order, the difference between the total with all reference cross pairs designated and the total with only $H$ designated is exactly
$$
 {M+1\choose 2}+\sum_{i=1}^r s_i {i-1\choose2}
 \ \le\ {M+1\choose2}+\frac Mr{r\choose3}.                  \tag{1}
$$
For $r=0$ the difference is zero. During the missing-cross block the extra scores of the full designation are $1,2,\ldots,M$. Afterwards each missing pair at $v_i$ was live in the reference until its first incident internal edge. Both of the first two vertices activate at the first edge. For $i\ge3$, exactly $\binom{i-1}{2}$ internal events precede its activation. No $A$-edge can kill it earlier. After its first incident internal edge it is in a triangle because every cross pair is present. All original pairs common to the two designations see identical graphs. This proves the identity, including the after-insertion endpoint convention. The upper bound follows since the $s_i$ decrease while $\binom{i-1}{2}$ increases, and $\sum_{i=1}^r\binom{i-1}2=\binom r3$. In particular the bound is an equality for constant $s_i$ regardless of overlap.

Consider $p/n\to a<1/2$, $q/n\to b=1-a$, $r/n\to e$ with $0<e<3b/4$. One can take the reference suffix from the restricted optimum. The higher initial plateau of the larger side exceeds every value on the smaller side for all sufficiently large $n$. The first $3q/4+O(1)$ expansion blocks can therefore be taken on $B$. During that schedule the reference lifetime is at least the exact restricted Betti optimum: the triangle-free prefix has lifetime $k$ at step $k$, at least the Betti rank there for any other cross prefix. On a suffix of nested cliques the number of isolated vertices on each side is its reduced number of components if there is an internal edge and exceeds it by one otherwise. The live cross pairs are the product of these two isolated-vertex counts, dominating the join Betti number. Thus the reference reaches at least $F(p/n)-O(1/n)$ in units of $n^4$, with lower limit at least $F(a)$. Equivalently, the continuum nested-clique schedule has score $F(a)$. [Restricted construction and error bound](../BIPARTITE_OPTIMUM.md)

Writing $D=\lim M/n^2$, (1) yields a feasible lower bound for an *arbitrary* family of missing neighborhoods among the fast vertices,
$$
 q(H)\ \ge\ F(a)-D^2/2-De^2/6.                               \tag{2}
$$
Here and below $q(H)$ means the optimized limiting normalized designated score, or the lower limit along the indicated graph sequences if an ordinary limit has not been established. All double-limit comparisons first send $n$ to infinity at fixed positive masses. The finite construction also gives diagonal sequences by taking $n$ large enough at each mass.

## A high-degree nonclone with edit distance of order $e$

Set $a=\alpha_*$ in *whole graph* units. Take one common missing set $S\subset A$ of mass $s=1/8$ and $r/n\to e$, $0<e<1/8$. Every exceptional vertex sees $A\setminus S$ and no core $B$ vertex. Its core degree is $a-1/8>0.30$. Its neighborhood differs from the full $A$ neighborhood by mass $1/8$, and from the full opposite clone neighborhood by at least $a-1/8$. There are no internal originals. Its designated core split is $a/(1-e)$.

**Exact nearest-cut check.** For any finite graph differing from a planted biclique by a defect set $P$, a competing cut is obtained by flipping a set $U$ of $k\le n/2$ vertices, up to swapping sides. The two bicliques differ on exactly $k(n-k)$ pairs, so the increase in editing cost is
$$
 k(n-k)-2|P\cap (U\times U^c)|\ \ge\ k(n/2-2\Delta(P)).
$$
Here $U\times U^c$ refers to unordered crossing pairs. If the maximum defect degree $\Delta(P)<n/4$, the planted unordered cut is the unique minimizer. For this example $P=E\times S$, $\Delta(P)=\max(|E|,|S|)<n/4$ for all sufficiently large $n$. Hence unrestricted minimum edit and edit to an optimally proportioned cut both tend, after division by $n^2$, to $D=e/8$. At finite $n$ one takes the closest admissible integer split to $\alpha_* n$.

Equation (2) now gives $q(H)\ge B_*-D^2/2-De^2/6$. Since $F'(\alpha_*)=0$ and $F$ is twice continuously differentiable nearby, the exceptional gain relative to the actual core satisfies
$$
 q(H)-(1-e)^4F\big(\alpha_* /(1-e)\big)\ \ge\ 4B_* e-O(e^2).
$$
This lower bound contradicts a uniform $4B_*-\varepsilon$ first-order coefficient. If the *intrinsic core* is required to have split exactly $\alpha_*$ instead, take whole-graph $a=(1-e)\alpha_*$. Then $F(a)=B_*-O(e^2)$, the nearest *unrestricted* edit remains $es$, and the edit to the optimal split is between $es$ and $O(e)$. The same first-order contradiction follows. With the *whole-graph* split fixed optimally, any putative universal bound $q(H)\le B_*-cD_{\alpha_*}(H)^2$ must have $c\le1/2$, by dividing (2) by $D^2$ and taking $e\downarrow0$. Whether any $c>0$ works remains open.

## Positive defects invisible at second order in exceptional mass

Keep whole-graph $a=\alpha_*$. Choose $r/n\to e$, $s=e$, with the common missing set still on $A$. Now the planted cut is again uniquely nearest and $D_{\alpha_*}=e^2>0$. The schedule certifies
$$
 q(H)\ \ge\ B_*-\tfrac23 e^4 .
$$
There is also a fixed typed pattern with exceptions that are **exact clones on all regular core vertices**. Take exception mass $e/2$ from *each* side and omit only all pairs crossing between these two exceptional classes. In (1) both the fast exceptional mass and the slow missing mass are $e/2$, giving $D_{\alpha_*}=e^2/4$ and $q(H)\ge B_*-e^4/24$. This version puts all genuine holes inside the exceptional set.

**DISPROVED.** A universal negative quadratic loss in exceptional mass, even when the prefix is genuinely defective at every $e>0$. For a fixed $e$ in the fast-side construction the missing mass $s>0$ may also tend to zero, in which case (2) approaches $B_*$. Thus no positive modulus of $e$ alone holds for arbitrary such profiles. These examples allow a quadratic loss in actual edit distance. They provide one-sided achievable scores. A second-order Taylor expansion of the optimized defective score or its exact Hessian would require an upper comparison.

## Enforcing an entirely legal suffix

The filling step above is allowed for a designated prefix. The same asymptotic obstructions also occur when *every* suffix edge must already create a triangle when inserted. For a **common** missing set $S$, add one new vertex $w$ and declare its original neighbors to be exactly $E\cup S$. Assume $E,S,A\setminus S,B\setminus E$ are all nonempty. The neighbors of $w$ are independent in the old prefix, so the new prefix is triangle-free. It is maximal triangle-free as well:

- Each hole $uv\in E\times S$ has witness $w$.
- Each pair within $A$ has a common neighbor in $B\setminus E$, and each pair within $B$ has one in $A\setminus S$.
- The absent pairs from $w$ to $A\setminus S$ have a witness in $E$, and those from $w$ to $B\setminus E$ have one in $S$.

Put all originals first, then follow the old order of missing pairs among the old vertices, and leave all nonoriginal incidences of $w$ to the end. The new witness can create a triangle at an old original pair only if its two endpoints both belong to $E\cup S$. Those endpoints were independent. Hence every old credit at every old event persists, and the normalized $O(1/n)$ change of size vanishes. Before the old suffix one may insert the $w$ originals after all old originals. No old original dies during these insertions because the enlarged prefix is triangle-free. The true distance to every cut remains at least the old unrestricted edit by restriction to the old vertices, and an optimal-size extension of the old cut costs at most $O(n)$ extra edits. In the high-degree example $w$ itself has core degree $1/8+o(1)$, and its distance from both full clone neighborhoods is bounded away from zero.

The limiting construction can have a positive-measure witness class at each fixed $e$. Replace $w$ by an independent class of identical originals of relative mass $\eta$; any two of its vertices have a common neighbor in $S$. The old gain and edit accounting change by $O(\eta)$ in total normalized units since the old subgraph retains its credits and its relative size is $1-O(\eta)$. In particular the *lower* score changes by at most $O(\eta)$ downwards. Take $\eta=o(e^2)$ for the fixed $s$ example, or $\eta=o(e^4)$ in the quartic examples. This preserves the first-order contradiction, the ceiling $1/2$ on a quadratic edit constant, and the failure of a quadratic loss in exceptional mass under a legal-suffix requirement.

## Reproduction

Run `python3 -B -S workstreams/junqi/exceptional-vertex-rigidity/verify_counterexamples.py` from the repository root. It independently counts the live originals after every edge in each explicit order and enumerates all unordered vertex cuts. It also checks maximal triangle-freeness and recomputes the score after adding the witness. The finite examples use full fast-side growth followed by slow-side growth. The finite identity holds for this order as well. [Finite output](counterexamples_replay.txt)
