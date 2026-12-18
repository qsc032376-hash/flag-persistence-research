# What can and cannot pay for an internal attachment

The first comparison uses the prescribed two-class band at the optimal aspect. It identifies a positive cubic contribution on a common chronology, even though the internal originals do not alter the optimized quadratic coefficient. The finite comparisons below optimize over *all* suffix orders. Finite scores count the live originals after every insertion, including the prefix. Asymptotic scores use whole-graph units $n^{-4}$ unless another normalization is stated.

## 1. A cubic benefit after optimal retiming on the same projection

**PROVED — ANALYTICAL, restricted class.** In the two-class band put $a=\alpha_*$, $b=1-a$, $m=r/2$, $d=\sqrt r$, $P=rd$, $I=m^2$, and $D_c=Lr^2$. Write $S_i\subset A$ for the disjoint original neighbor sets of $E_i$ and $W=A\setminus(S_1\cup S_2)$, of mass $w=a-2d>0$. The ordinary bipartite graph has cross mass $h_C=a(b-r)-D_c$. Apart from the internal originals $E_1\times E_2$, the total original mass is $h_0=h_C+P$. Let $H^-$ forget the internal originals.

For each sufficiently small $r$ there is an order $\pi$ on $H$ and a common projection $\sigma$ of its suffix on the nonpromoted pairs such that
$$
 q(\pi)-\max_{\pi^-:\, \pi^-|_{\rm common}=\sigma}q_{H^-}(\pi^-)
       =\frac{3a}{16}r^3+O_L(r^{7/2}) .
$$
Here $\pi^-$ places all $E_1\times E_2$ pairs anywhere in its suffix. If it defers them all until the end, the difference is $(ab/4)r^2+O_L(r^3)$. Thus even arbitrary retiming of the deleted pairs cannot eliminate their benefit on this projection. This statement does not compare the cubic coefficients of the two *globally* optimized prefix scores.

*Construction.* Install the designated originals. Fill the ordinary band. Next install $E_1\times W$ and then $E_2\times W$, in the latter block finishing one exceptional vertex's entire row before beginning the next. Make a clique on $E_1$ and a clique on $E_2$ separately. Only now insert $E_1\times S_2$ and $E_2\times S_1$. All crosses and the full exceptional clique are present in $\pi$. Finish a planted biclique optimal internal chronology, taking the exceptional vertices as the first larger-side clique. Within the initial exceptional block the specified two-clique order is allowed. Ordinary ranks can be counterordered against the band exactly as in the sharp lower construction. Take integer blow-ups followed by the graph-size limit at each $r$.

*Credits lost to promoted edges.* At every event of $\sigma$ the retained originals have **exactly the same** survival with the internal originals present as with the pairs absent throughout. An ordinary original has no endpoint in a promoted pair. A root original to $S_i$ cannot acquire a witness using $E_1\times E_2$ until an opposite root contacts $S_i$. Those contacts were deferred. Once the two own-class cliques have grown, each root original already has a witness of its own type, since its whole own class originally sees $S_i$. A finite realization requires at least two vertices per exceptional class, as is automatic in the stated limit. After this point the retained result is independent of the promoted pairs.

*Positive credits and exact accounting.* Let $T$ be the baseline integrated score with prefix $H^-$ and list $\sigma$, omitting the promoted pair events entirely. It is a bookkeeping subtotal. The actual order obtains the prefix increment $h_0 I+I^2/2$. Every promoted edge survives the band fills and all $E_1\times W$ insertions. During the $E_2\times W$ block, all its edges to $E_1$ die as soon as that $E_2$ endpoint makes its first contact. Averaging the unstarted rows gives precisely half its initial live mass over that block. Subsequently all promoted edges are dead. Consequently,
$$
 q(\pi)-T=h_0 I+I^2/2+I D_c+\tfrac32 I m w.                 \tag{1}
$$
The prefix diagonal and the first event in each finite row have vanishing normalized effect.

In a comparison on $H^-$, no retiming gives more than $h_0 I$ above $T$: each inserted pair earns at most $h_0$, and its presence can only remove retained successes at common events. Insert them all just after the two own-class cliques. Every ordinary core original is then live since the ordinary side interiors and all exceptional-to-ordinary larger-side pairs are absent. All retained root originals are dead. These inserts earn $h_C I$ and alter no credits at the common events. Appending the pairs at the very end earns zero. Combining the two bounds with (1) leaves an uncertainty of at most $P I=O(r^{7/2})$ in the best retiming. Substitution of $I=r^2/4$, $m=r/2$, $w=a-2\sqrt r$ proves the claimed cubic coefficient. Equation (1) gives the separate quadratic coefficient for end deferral.

*Score of the projection.* These orders can have the optimal score through second order. Compare with full cross completion and the reference counterordered ordinary ranks in the lower bound for (C1). Until the early fills and the exceptional clique are complete, every ordinary core original survives every event in either order. For the reference on $H$ the only other originals are the root originals and internal originals, of total $P+I$. Reordering this early list of mass $O_L(r)$ changes their suffix score by $O_L(r^{5/2})$. Prefix areas agree. Subsequently the states and order in $H$ coincide. The sharp lower construction therefore transfers through $o(r^2)$ to $\pi$, and by (1) to the **best** retiming in $H^-$ (end deferral can lose at quadratic order). The effect is compatible with the signed quadratic loss of the fully optimized problem. It shows why one must specify the comparison chronology when claiming compensation by witness destruction. [Band theorem and construction](TWO_CLASS_RESIDUAL_MODEL.md)

## 2. Deletion and joint attachment are not monotone in general

**DISPROVED — EXACT FINITE.** All graphs here are simple and triangle-free. Let $Q$ denote the exact optimized designated-original score.

1. On the core with sides $01\mid23$ and original pairs $02,12,13$, add roots $4,5$ seeing $0,1$, respectively. Without the exceptional edge $45$, $Q=37$. Promoting it gives $Q=40$.
2. On the core with sides $012\mid34$ and original pairs $03,13,14,23,24$, add roots $5,6$ seeing $\{1\},\{0,2\}$ respectively. Without $56$, $Q=80$. Promoting it gives $Q=79$. Ordinary core holes, disjoint nonempty root neighborhoods and a single promoted exceptional edge occur in both cases.
3. Define the core-hole change in attachment reward by
   $$
   X(P)=Q(C+P)-Q(C)-Q(C^++P)+Q(C^+),
   $$
   where $C^+$ completes the ordinary core only, and $P$ specifies the additional vertices and all their originals. In example 1, the individual roots have $X(4)=X(5)=-1$, while $X(4,5)=0$ with $45$ original. Thus summing the two single-root core-hole losses would overcharge by two. The exact mixed term $X(4,5)-X(4)-X(5)$ has both signs in the catalogue, ranging from $-6$ to $7$.
4. The sign $X(P)\le0$ also fails. Take $C^+=K_{\{0,1\},\{5,6\}}$ and delete $16$ to obtain $C$. Add roots $2,3,4$, with root-to-core pairs $26,36,45$ and internal originals $24,34$. The four scores $Q(C),Q(C^+),Q(C+P),Q(C^++P)$ are $9,10,75,75$. Here the increase in the attachment reward exactly consumes the difference between the core optima. The example uses a connected defective core and two exceptional internal originals with overlapping neighborhoods among the nonadjacent roots.

These are counterexamples to unqualified finite signs. They do not scale automatically to asymptotic optimality or to the canonical local decomposition. [Exact witnesses](attachment_certificates.json) · [Triangle-free atlas](attachment_atlas_certificates.json)

## 3. A weighted obstruction outside the local regime

**PROVED — ANALYTICAL, restricted class.** In raw vertex mass units take $X,C_0,Y,V$ of masses $2,1,7,16$, respectively. The planted split is $XC_0\mid YV$. Start with the full biclique $H^+$ and delete $X\times Y$ to obtain $H$. Let the retained core contain $X,C_0,Y$ and $1/10$ mass of $V$. Thus both core prefixes are connected, and the remaining $15.9$ mass of $V$ attaches as identical vertices fully joined to the smaller side, with no internal originals. In unnormalized degree-four units,
$$
 Q(H)-Q(H^+)\ge79/2,\qquad Q(C^+)-Q(C)\ge60109/1000 .
$$
The change $X(P)$ in attachment reward exceeds the entire ordinary core repair deficit by at least $79/2$. In whole-graph units $X(P)\ge99609/456976000$.

For the first estimate grow $Y$ as a clique, add $V\times Y$ one $V$ row at a time, and grow $C_0$ and $V$ as cliques. With $s,c,e,v$ denoting the four raw masses, $p=s+c$, $q=e+v$, $h=pv+ce$, the attained subtotal is
$$
 h^2/2+pve^2/2+ce^3/6+ev^2(s+c/2)+svc^2/2+sv^3/6 .
$$
It counts the unaffected $V$ crosses and inactive $Y$ endpoints in the first stage, unaffected $X$ rows and as-yet unstarted $V$ rows in the second, and surviving $X\times V$ in both final stages. The full biclique score is at most $(pq)^2/2+qp^3/6+pq^3/6$: use internal radii on each side and bound opposite-side residual mass by its full size. The difference gives $79/2$. For the core, use $p=3,q=71/10$, $h=pq-14=73/10$. A single larger-side clique after full core completion attains $(pq)^2/2+pq^3/6$ as an original-biclique prefix order. On the defective core, after the prefix every event earns at most $h$, giving an upper of $h(p+q)^2/2-h^2/2$. Their difference proves the second estimate. The combined graph has total mass $26$. The first construction was already known; the core split makes its implication for attachment inequalities explicit. This comparison concerns a macroscopic skew split and has no bearing on a locality radius around the optimal split. [Earlier family](../asymptotic-rigidity/COUNTEREXAMPLES.md) · [Rational replay](attachment_independent.log)

## 4. Scope of the finite search and reproduction

**PROVED — COMPUTER-ASSISTED, FINITE.** The first catalogue uses all connected incomplete $2$-by-$2$, $2$-by-$3$, and $3$-by-$2$ core supports modulo permutations preserving sides. Each root chooses a binary subset of either single side (including the empty subset); an optional edge between roots requires disjoint neighborhoods. Root pairs are unordered. A second ordinary core is $K_{3,3}$ minus a perfect matching, whose omissions meet every row and column; in this core roots choose subsets of the first shore. Equivalent marked configurations may occur across representatives or orientations. Across 726 records, $X$ for both roots ranged from $-27$ to $0$; promoted-edge effects ranged from $-1$ to $9$. The 1,134 labelled graphs are listed with complete optimal suffix orders. Prefixes may use lexicographic order.

The atlas test uses *all* triangle-free graphs through seven vertices, allowing arbitrary internal exceptional graphs. Generate by adjoining a vertex on each independent neighbor subset, then identify isomorphic graphs by minimizing the pair bitset over all orderings grouped by vertex degree. Deleting one vertex proves exhaustive generation by induction; the class counts for orders 1 through 7 are $1,2,3,7,14,38,107$. In each full graph inspect all induced spanning biclique cores on four or more vertices with at least one exception. Delete each nonempty subset of core edges that leaves the core connected. Counts are marked decompositions of the chosen graph representatives. There were 772 tests with four core vertices and three exceptions. Four had positive $X$, with maximum $1$. No positive $X$ occurred for one or two roots in this atlas. The latter finite counts supply no all-size sign. [Atlas output](attachment_atlas.log)

The producing solver is the earlier finite chronology DP. For suffix mask $S$, compute the live-original count $L(S)$ and take $d(S)=L(S)+\max_{f\in S}d(S\setminus\{f\})$ with the exact triangular prefix subtotal as initial value. The producer plays every maximizing order directly. The independent C++ program instead changes graph adjacency one edge at a time along a Gray code, recounts common neighbors at every state, and propagates the optimum **forward** through all labeled insertions. Repeated isomorphic graph computations may share results after explicit permutation minimization. The independent check verifies 209 distinct graph optima involved in the two archives, reconstructs all 726 first-catalogue comparisons, reclassifies the marked atlas completions, tests zero witness loss and the retiming bounds on a 16-vertex finite band analogue, and replays the raw-mass calculations. From this directory run:

~~~sh
python -B attachment_search.py
python -B attachment_atlas.py
python -B verify_attachment.py
~~~

Python 3.10+ and a C++20 compiler suffice. No random search or floating comparisons enter the optimum or the analytic constants. [Profile generator](attachment_search.py) · [Atlas generator](attachment_atlas.py) · [Independent verifier](verify_attachment.py) · [Independent integer DP](independent_optima.cpp) · [Search log](attachment_replay.log)
