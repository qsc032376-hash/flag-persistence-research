# What choice of comparison cut can accomplish

Use $q(H)=Q^*(H)/n^4$ for the optimal designated-prefix lifetime and $b_H(A)=|E(H)\triangle E(K_{A,A^c})|/n^2$. Orient cuts so $x=|A|/n\le1/2$. Write $\alpha=\alpha_*$, $B=B_*$ and $D_\alpha(H)=\min_{|A|=\lfloor\alpha n\rfloor}b_H(A)$. Endpoints with an empty side have value zero. For every split $q(K_{A,A^c})=F(x)+O(1/n)$ uniformly. This follows from the restricted theorem and the $O(n^3)$ difference between the biclique Betti and live-edge schedules (at a suffix state their component-count and isolate-count factors differ by at most one on each side in clique growth). The same side path maximizes the leading reward. [Restricted theorem](../BIPARTITE_OPTIMUM.md) · [Finite near-cut comparison](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md)

## B1. Exact meaning of the adaptive statements

The unpenalized existence of a cut with $q(H)\le F(x)+o(1)$ uniformly is equivalent to $C_*=B$. One direction takes a maximizing prefix; in the other choose any cut of size $\lfloor\alpha n\rfloor$. Thus adjacency enters only through a defect term or a constraint on how the cut is selected.

Moreover the following two assertions are equivalent, allowing a change of positive universal constants and uniform errors tending to zero:
$$
 \begin{aligned}
 &\forall H\ \exists A:\quad q(H)\le F(x)-c\,b_H(A)^2+o(1),\\
 &\forall H:\quad q(H)\le B-c' D_\alpha(H)^2+o(1).
 \end{aligned}                                                   \tag{1}
$$
Indeed moving a vertex toggles at most $n-1$ pairs, hence $D_\alpha(H)\le b_H(A)+|x-\alpha|+1/n$. The strict nondegenerate maximum gives $B-F(x)\ge k(x-\alpha)^2$ uniformly by Taylor expansion and compactness. The sum of the two squared penalties is therefore at least $\min(k,c)D_\alpha(H)^2/2-O(1/n)$. For the converse take a best cut of the prescribed rounded size and use the uniform continuity of $F$. The diffuse-hole example at the optimal split in the inherited work has $B-V\sim b_{\min}^2/2$ and already uses an asymptotically nearest optimal-sized cut. It rules out powers less than two and gives coefficient at most $1/2$ in the fixed-optimal-size formulation. A positive coefficient remains unproved. [Sharpness example](../asymptotic-rigidity/COUNTEREXAMPLES.md)

## B2. A connected high-scoring obstruction to prescribing the nearest cut

There are connected four-class prefixes whose **unique nearest biclique is balanced**, yet a legal continuation exceeds the balanced biclique's leading value by order $e$ for all sufficiently small fixed positive rational $e$. As $e\downarrow0$ their optimal leading scores approach $F(1/2)=1051/24576$, about $97.8\%$ of $B$. The score comparison already fails without a penalty.

Let $|U|/n=1/2$, $|R|/n=e$, $|L|/n=p=1/2-e$, and $W\subset U$ of size $en$. Take $n$ divisible by all denominators. The originals are exactly $L\times U$ and $R\times W$. This is a connected blow-up of a four-vertex path. Relative to the balanced cut $(L\cup R,U)$ the disagreement graph is the single missing rectangle $R\times(U\setminus W)$, with isolated mass $1/2$. For a residual rectangle of masses $x,y$ and isolate mass $z$, all minimum-switch costs are obtained among $xy,xz,yz$. Splitting an independent residual twin class gives a strictly concave cost in the flipped count, so a minimizer takes whole classes. The three single-class flips and the empty flip then give the claim. Since $z>\max(x,y)$, this cut is uniquely nearest up to exchange. [Simultaneous relocation theorem](MINIMUM_EDIT_STRUCTURE.md)

Set $q=1/2+e$ and compare with the **other** biclique, $K=K_{L,U\cup R}$. Its edge mass is $h_0=pq$. The designated original mass of $H$ is $h=h_0-pe+e^2$. Insert $R\times L$ immediately after the prefix. Each insertion has a common neighbor in $W$. Throughout these $pe\,n^2$ slots every original in $L\times(U\setminus W)$ survives, with mass $p(q-2e)$. Compared with the reference prefix of $K$, the resulting loss through this stage is at most
$$
 \tfrac12(h_0^2-h^2)-pe\,p(q-2e)+O(1/n)
 \le 2p^2e^2+O(1/n).
$$
Now use the optimal biclique clique-growth interleaving, placing $R\cup W$ first in the larger-side clique. For fixed $p<q$, its initial pooled larger-side block grows to $(3q/4+o(1))n$ before the opposite side starts. This follows from the strictly larger initial mean, $3q^2/16>3p^2/16$. Take $2e<3q/4$. Skip pairs of $R\times W$ already inserted. Discard all rewards through completion of the $R\cup W$ clique in this replay; their reference counterparts contribute at most $2pq e^2+O(1/n)$. At that point the two graphs coincide. Every reference original missing from the designation in $H$ lies in $L\times R$ and has already died, since $R$ is activated. Hence all later reference live pairs are credited in the replay. Each internal insertion in this phase is legal since all of $K$ is present. Combining gives
$$
 \liminf_{n\to\infty} q(H)\ \ge\ F(1/2-e)-2p e^2
 \ \ge\ F(1/2-e)-e^2 .                                        \tag{2}
$$
The restricted theorem gives $F'(1/2-)=-27/1024$, so (2) exceeds $F(1/2)$ by at least $(27/1024)e+o(e)$ as $e\downarrow0$. At $e=1/1000$ the independent rational check below certifies an excess greater than $1/41000$ using the final, weaker right-hand side of (2). The previous near-cut upper comparison on the balanced cut also gives $q(H)\le F(1/2)+10[ep]^{4/5}+O(1/n)$, establishing the double-limit assertion. The same explicit schedule gives the same leading lower bound in degree-one total persistence over every field, by the schedule-wise $O(n^3)$ lower transfer. [Series and derivative](../BIPARTITE_OPTIMUM.md) · [Check](verify_ordered.py) · [Transfer](../TRANSFER.md)

This example rules out selection by edit minimization on a concrete high-score range. It leaves open an adaptive quadratic penalty near $B$. The older maximum-cut counterexamples can approach $B$ but their nearest cuts change the placement of an exceptional class. The present construction keeps the balanced cut uniquely nearest and does not approach $B$ as $e$ vanishes. Additional partial exclusions for odd cycles, paths, and general multi-class templates appear in the [weighted-template analysis](WEIGHTED_TEMPLATE_THEOREMS.md).
