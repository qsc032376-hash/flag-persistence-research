# The unrestricted 12-vertex flag-persistence optimum

**Theorem.** Over every coefficient field, the maximum degree-one total persistence of a complete edgewise flag filtration on 12 vertices is **520**. Every maximizing filtration has $G_{35}\cong K_{5,7}$. The maximum among filtrations avoiding this graph at stage 35 is **519**.

Here $G_m$ consists of the first $m$ edges on a fixed 12-vertex set. All cliques enter with their last edge. We sum $\beta(G_m)=\dim H_1(X(G_m);\mathbb F)$ after each insertion, which counts each half-open barcode interval once per index it contains. The upper bound below is a computer-assisted finite proof. The field-independent estimates, exhaustive recurrences, and small boundary cases are specified here. The class certificates and two replay procedures are in the companion record. [Results and reproduction](N12_RESULTS.md) · [Published filtration conventions](https://doi.org/10.4230/LIPIcs.SoCG.2025.14)

## 1. Attainment and normal orders

The witness starts with all 35 cross edges of a $5+7$ split. During this segment $\beta=m-12+c(G_m)$ since there are no triangle boundaries. During the continuation $\beta=(c_A-1)(c_B-1)$, by the reduced homology formula for the join of two nonempty complexes. In the recorded order the two segment sums are 370 and 150. Both computations are over the integers and apply to every field. The witness file gives all 66 edge insertions and their Betti numbers. [Complete witness](n12/witness.json) · [Exact restricted optimum, Theorem 1](BIPARTITE_OPTIMUM.md)

Call an insertion *free* if it creates no triangle and *legal* if it completes a triangle. A free insertion induces an injection on $H_1$, raising dimension by one if its ends were already connected. A legal insertion induces a surjection: remove the new edge from any representative cycle by subtracting a multiple of the boundary of one new triangle. If a legal insertion $f$ immediately precedes a free insertion $e$, swap them. The witness for $f$ was already present before the pair, and deleting $f$ cannot give $e$ a witness. Both insertion types persist. Only the middle graph changes, from $G+f$ to $G+e$, and its Betti number weakly increases. Stable sorting therefore yields a maximizing order with a triangle-free prefix $H$ followed entirely by legal insertions. These are the *normal orders*. Legal insertions never merge components, so $H$ is connected. Write $h=|E(H)|$. Then $11\le h\le36$ by connectedness and Mantel's theorem. [Normal-order proof](TRANSFER.md)

## 2. The boundary cases and the census

We use the field-independent stage envelope $U_m$ from the bipartite workstream. Through $m=36$ it is $m-s(m)+1$ with $s(m)=\min\{s:\lfloor s^2/4\rfloor\ge m\}$ for $m>0$, and $U_0=0$. During a triangle-free prefix, identifying one vertex from each nontrivial component to a common vertex gives a triangle-free graph on $r+1$ active vertices, where $r=12-c$ is the incidence rank. Thus $m\le\lfloor(r+1)^2/4\rfloor$. After the prefix, monotonicity of $\beta$ and of this envelope extends the bound through step 36. The later envelope is obtained by a vertex-link deletion recurrence that permits every graph. The verifier recomputes the full array, including its zero tail. [Layer recurrence and proof](BIPARTITE_RESULTS.md) · [Certified array](n12/envelope.txt)

- For $h\le27$, bound the prefix by $U_m$ and every suffix term by $\min(U_m,h-11)$. The largest sum is 518.
- For $h\ge35$, $H$ is bipartite. A shortest odd cycle of length $s\ge5$ in a triangle-free graph is chordless, and an outside vertex has at most $(s-1)/2$ neighbors on it. Adding Mantel's bound on the outside graph gives at most 31 edges at $n=12$ for $s=5,7,9,11$. Part capacities now leave $K_{6,6}$ at 36, or $K_{5,7}$ and $K_{6,6}$ minus one edge at 35. Their exact through-prefix optima are 519, 520, and 519 respectively. The first two follow from the restricted theorem. For the last graph the rooted-state recurrence allows arbitrary internal edges on either side before filling the missing pair. The verifier replays that recurrence. [Proof of the missing-edge case](BIPARTITE_RESULTS.md) · [Finite split formula](BIPARTITE_OPTIMUM.md)

For each $28\le h\le34$ we classified every connected triangle-free graph up to isomorphism. Here are the numbers of classes. In a connected bipartite graph the part sizes are unique up to exchange.

| $h$ | Nonbipartite | $4+8$ | $5+7$ | $6+6$ | Total |
|---:|---:|---:|---:|---:|---:|
| 28 | 150 | 15 | 164 | 224 | 553 |
| 29 | 47 | 6 | 78 | 98 | 229 |
| 30 | 11 | 3 | 33 | 49 | 96 |
| 31 | 4 | 1 | 16 | 20 | 41 |
| 32 | 0 | 1 | 6 | 10 | 17 |
| 33 | 0 | 0 | 3 | 4 | 7 |
| 34 | 0 | 0 | 1 | 2 | 3 |

The list was generated with nauty's connected triangle-free graph generator. A separate verifier reconstructs it as follows. Set $t_{12}=28$ and $t_{k-1}=t_k-\lfloor2t_k/k\rfloor$. Deleting a minimum-degree vertex of a $k$-vertex graph with $m\ge t_k$ edges leaves at least $t_{k-1}$ edges, since $m-\lfloor2m/k\rfloor$ is nondecreasing for $k\ge2$. Starting at one vertex, add a new vertex with any independent neighborhood that gives it minimum degree and meets the floor on the new number of edges. Keep disconnected intermediate graphs, and impose the final upper cutoff and connectedness at size 12. Induction by minimum-degree deletion proves completeness. Canonicalize by equitable partition refinement and individualization. At each branch only transpositions that preserve adjacency and the current cell are used to omit equivalent choices. The terminal key is a permuted adjacency matrix, so equal keys certify isomorphism. Comparing the resulting *sets of keys* also checks that the supplied list has no duplicates. [Representatives in graph6](n12/prefixes.g6) · [Independent generator](verify_n12.py)

## 3. A prefix-specific bound in any size

For a triangle-free prefix $H$ on $n$ vertices put $d_s=\max_{|S|=s}|E(H[S])|$. For each rank budget $r$ define

$$
 C_H(r)=\max\left\{\sum_j d_{s_j}:\ \sum_j s_j=n,\quad s_j\ge1,\quad
                   \sum_j(s_j-1)\le r\right\}.
$$

**Lemma 1.** The inclusive persistence through $H$ is at most

$$
 P_H=\sum_{m=1}^h\bigl(m-\min\{r:C_H(r)\ge m\}\bigr).
$$

*Proof.* Use the sizes of the actual components of $G_m$, including its isolates. Their incidence ranks sum to $n-c(G_m)$, and each component contributes at most $d_{s_j}$ edges. The displayed minimum is therefore a lower bound for the actual rank. Subtract it from $m$, the cycle-space computation for a triangle-free graph, and sum. ∎

The search finds $d_s$ by enumerating vertex subsets. Its knapsack either leaves a vertex isolated or spends $s$ vertices and $s-1$ rank units on one component. The verifier independently enumerates integer partitions of 12 to check $P_H$ for each representative. The maximizing vertex subsets for different parts are allowed to overlap in the bound.

## 4. Two all-fields certificates for a suffix state

If an upper bound on $\beta(G_m)$ is $b$, define the remaining-score bound

$$
 R(m,b)=\sum_{j=m+1}^{66}\min(U_j,b).
$$

Every later map in a normal suffix is surjective. Thus a path with inclusive score at most $S$ can finish with at most $S+R(m,b)$. When moving to a legal child one may also cap the child's Betti number by the parent's bound. This chronological restriction holds for each individual field and does not require identifying a common maximizing field.

**A. Integer triangle relations.** Fix an oriented spanning forest. Modulo coboundaries, a 1-cochain has a unique representative that vanishes on the forest edges: choose vertex potentials along forest paths, unique up to one additive constant per component. There are $d=|E|-n+c$ remaining coordinates. Being a cocycle imposes one signed equation per triangle. Hence $\beta_1=d-\operatorname{rank}T$ over any field, where $T$ has the triangle equations restricted to these coordinates. This uses equality of homology and cohomology dimensions over a field.

Process the integer rows of $T$, using the lowest remaining coordinate as pivot. Normalize its sign to $+1$. When a pivot already exists, subtract the stored row. If this subtraction would produce a coefficient of magnitude two, discard the candidate equation for the rank lower bound. Store each surviving new pivot row, with positive and negative supports in distinct bit masks. All stored rows are integer linear combinations of triangle rows. In their pivot columns they have an echelon submatrix with diagonal ones, independent over **every** field. For $k$ retained pivots, $d-k$ is therefore a simultaneous Betti upper bound. In particular, dropping a difficult row can only weaken this certificate.

**B. Vertex links.** Start with the clique complex of the induced closed neighborhood of one vertex. This is a cone. Attach omitted vertices one at a time. On attaching $w$ to an induced vertex set $W$, the new complex is the union of the old complex and a cone on $X(G[N(w)\cap W])$. By reduced Mayer–Vietoris, $\beta_1$ increases by at most $\max(c(G[N(w)\cap W])-1,0)$, also when the link is empty. Sum these costs. The implementation tries every initial vertex and greedily chooses a vertex of minimum current attachment cost. **Every** such vertex order gives an upper bound, so the choice affects only its strength.

## 5. Exact continuation once a spanning biclique appears

**Lemma 2 (arbitrary internal starting graphs).** Suppose the current graph on $n$ vertices already contains every cross edge of a nonempty split $A,B$. On one side order its current component sizes as $s_1\ge\cdots\ge s_c$. First fill all missing edges internal to the existing components. Next join the first two components and fill all their cross edges, then merge the resulting component with the third, and so on. This attains the largest possible component count after *each* number of additional edges on that side.

*Proof.* After $k$ component merges every component is a union of original components. Its edge capacity is $\binom t2$ for total size $t$. To maximize the sum of these capacities with $c-k$ groups, take two groups involving multiple original components and move one original component from the smaller group into the larger. The smaller retains at least one member. Moving mass $s$ from size $y$ to size $x\ge y$ increases capacity by $s(x-y+s)$. Repeating leaves at most one group with multiple members. Swapping a larger singleton with a smaller member of that group can only increase capacity: the gain is the exchanged size difference times the size of the rest of the group. Thus group the $k+1$ largest original components and leave the rest single. The proposed sequence fills the maximum capacity at every merge count; its first intercomponent edge effects the merge. Inverting these thresholds proves the claim, also for the initial partially filled components. ∎

Let $a_i,b_j$ be the attained component counts minus one on the two sides after $i,j$ further edges. The exact maximum *exclusive* future score is the maximum grid-path weight with $D(0,0)=0$ and

$$
 D(i,j)=a_i b_j+\max\{D(i-1,j),D(i,j-1)\},
$$

omitting nonexistent predecessors. Indeed the join formula gives the weight, Lemma 2 dominates every path coordinatewise, and a maximizing interleaving is attainable. Every internal insertion is legal because the opposite part is nonempty. A component of the complement supplies such a cut whenever the complement is disconnected. This termination rule applies even if the filtration first reaches a spanning biclique after some internal edges have entered.

## 6. Exhaustion and rigidity

For each representative start at $H$ with inclusive bound $P_H$. A legal child adds exactly one missing pair with a common neighbor. Both searches include all such children subject only to the proved bounds. After first checking for strict improvements over 520, we used the stronger integer ceiling **519** on these seven layers.

- The portable search uses the integer triangle equations and the actual vertex labels. At state $G_m$ with remaining allowance $L$, it succeeds immediately if $R(m,b)\le L$. For each legal child with bound $b'$, either $b'+R(m+1,b')\le L$, or it must prove the child's future is at most $L-b'$. A negative allowance fails. Memoization reuses a completed proof with allowance $L_0$ only if $L_0\le L$ for the identical labeled graph. Induction on the number of missing edges proves that a successful return certifies the requested bound. No graph isomorphism or complete-join shortcut is used in this search.
- The second search uses the vertex-link bounds and the exact join continuation. In edge-count order, retain the largest inclusive score bound reaching each isomorphism class. Any history reaching an isomorphic graph transports to the same set of legal futures, so keeping the largest is safe. Within a parent, vertices whose transposition is an automorphism may also be permuted within their twin class, so only one missing pair per pair of twin classes is needed (including two members of the same class). Every terminal upper bound is recorded; reaching a join with a bound above the ceiling would report that larger value. No search timeout supplies a terminal bound.

The portable computation checked all 946 classes at ceiling 519. The quotient computation independently bounded each by at most 519. The two programs share the prefix and stage relaxations; their per-state Betti estimates, traversal, and memoization rules differ. Combining the certificates with §2 proves that a maximizing *normal* order has $H=K_{5,7}$. [Class certificates](n12/certificates.csv) · [Search implementation](search_n12.cpp)

**Lemma 3 (strictness of normalization).** For a maximizing order let $H$ be the spanning graph of its free insertions and let $e$ be the last such insertion. If the ends of $e$ are connected in $H-e$, then the order visits $H$ at stage $|E(H)|$.

*Proof.* Stable sorting preserves all insertion types and the order of the free edges. If a legal insertion occurs before $e$, it must cross $e$ in an adjacent swap. At that swap all other free edges precede the adjacent pair. The graph before the pair therefore connects the ends of $e$. Putting $e$ first raises its Betti number by one; putting the legal edge first cannot raise it. This swap strictly increases the objective and all other sorting swaps weakly increase it, contradicting maximality. ∎

In an arbitrary maximizing order the sorted free graph must be $K_{5,7}$. Every edge of that graph belongs to a square, so Lemma 3 gives the original stage $G_{35}=K_{5,7}$ up to relabeling. This proves the theorem's necessity claim. The optimal balanced $K_{6,6}$ order scores 519 and cannot contain a spanning $K_{5,7}$ at 35 edges: a connected spanning subgraph would inherit the $6+6$ bipartition. Integrality now gives the exact optimum 519 under avoidance. Every optimum has 24 positive-length bars, since all births occur during the triangle-free connected prefix of cycle rank $35-12+1$, and the subsequent maps are surjections.

## 7. A further dense-prefix extension

Lemmas 1–3 and the two local field-independent bounds apply in every size, with a valid stage envelope for that size. There is also an exact Betti formula when **all missing cross pairs share an endpoint**. Suppose the missing pairs of a split are precisely $\{u\}\times D$, $u\in A$, $D\subset B$, with $A-u$ and $B-D$ nonempty. Write $X,Y$ for the internal complexes, $X'=X|_{A-u}$ and $Y'=Y|_{B-D}$. Denote their reduced component dimensions by $a,b,a',b'$ respectively, and let $k_A,k_B$ be the kernel dimensions of the deletion inclusions on reduced $H_0$. Then

$$
 \beta_1=a'b+ab'-a'b'+k_A k_B .
$$

Indeed the flag complex is $(X'*Y)\cup(X*Y')$ with connected intersection $X'*Y'$. Mayer–Vietoris identifies $H_1$ with the cokernel of the map from the intersection's $H_1$ into the direct sum. The join formula identifies its two components up to sign with $1\otimes g$ and $f\otimes1$, where $f,g$ are the two deletion inclusions on reduced $H_0$. Their common kernel is $\ker f\otimes\ker g$ by choosing bases adapted to the kernels. Taking dimensions proves the formula. The rank of either inclusion is the number of old components met by the deleted-vertex subcomplex minus one. All quantities are graph counts. Future insertions only shrink the missing set, so the formula gives exact, field-independent state weights throughout such a continuation, extending the one-missing-edge calculation. No extremal value in other sizes follows solely from the 12-vertex census.
