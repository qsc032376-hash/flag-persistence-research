# Field sensitivity of individual orders has exponent four

Fix a prime p. Let $\Delta_n(p)$ be the largest, over a **single** complete edge order, of its total in characteristic p minus its total in characteristic zero. The same lower bound below holds when the order must be normal (all free insertions first).

**Theorem.** For every fixed prime p and all sufficiently large n,
$$
 n^4\exp(-O_p(\sqrt{\log n}))\ \le\ \Delta_n(p)\ \le\ \binom n2^2.
$$
Thus the optimal polynomial exponent is four. For odd primes the upper bound improves to $o(n^4)$ uniformly over odd p. The latter argument leaves characteristic two open. These statements allow the maximizing order to depend on p.

This rules out a same-order power saving for field comparison, even on normal orders. It does not give a field-dependent global maximum. The difference of the separately optimized totals is bounded by $O(n^{7/2})$ from [the transfer theorem](SHARP.md). In particular one cannot generally compare a characteristic-p order against its own rational total and pay only the optimized transfer error.

## 1. A cyclic presentation with one missing cross edge per row

Take integers $k\ge4$, $r\ge2$, and $m=kr$. Use vertices $a_i$ indexed modulo m, $b_j$ indexed modulo k and one further vertex u. Join consecutive vertices of each cyclic list, join u to all a's, and include $a_i b_j$ exactly when $j\ne i\bmod k$. There are no other edges. We claim that integral first homology is precisely $\mathbb Z/r$.

Use the spanning tree of all u spokes, $a_0 b_1$ and the path $b_0,\ldots,b_{k-1}$. In the cycle lattice, chord coordinates give a unimodular basis by closing each chord along the tree. Thus one may present first homology by setting tree edges to zero in triangle relations. All a-cycle edges vanish by the triangles through u. Write $z_j$ for the oriented edge $b_j b_{j+1}$, so only $z_{k-1}=z$ survives the tree. Write $x_{ij}$ for the oriented cross edge from $a_i$ to $b_j$. For a fixed i the available b vertices form a path starting at $b_{i+1}$ with subscripts reduced modulo k. Relations give $x_{i,j+1}=x_{ij}+z_j$ along this path. Its starting value $y_i=x_{i,i+1}$ determines the row, with $y_0=0$.

Successive rows agree on the common path obtained by removing the two consecutive missing vertices. It suffices to impose agreement at its first vertex $b_{i+2}$, giving $y_{i+1}=y_i+z_{i+1}$. All other agreements follow by the path equations. These are all triangle types because each cycle has length at least four and u has no b neighbors. Propagate the equations around the a-cycle. Each $z_j$ occurs r times, leaving exactly $rz=0$. All eliminations used unit coefficients, proving the integral assertion.

Insert all cross edges including the u spokes first, then the b-cycle and the a-cycle. Every internal insertion has a cross witness. Every remaining missing cross edge has a witness through a neighboring b, and every missing u-to-b edge through an a. Remaining internal edges among a's share u, and any two b's have a common a. Thus every completion is normal. At the full gadget stage the characteristic-p gain is one if $p\mid r$. At every stage it is nonnegative by universal coefficients since integral $H_0$ is free.

For $k=4,r=2$, [the explicit order](winding13.json) scores 346 in characteristic two and 345 over the rationals and in characteristic three. The only discrepancy is stage 44. The integer certificate obtains one residual row of gcd two there. Each of the 13 vertex deletions has integral $H_1=\mathbb Z$ (a zero residual row after unit pivots). This is an irreducible torsion stage in a normal order. The [unrestricted optimum of 756](FIELD.md) excludes it from any optimal order. No assertion of minimality of this particular cyclic construction is needed.

## 2. A nearly quadratic packing

Here is the needed sphere construction in full. It uses the Behrend idea of restricting digit vectors to one sphere, with the Ruzsa–Szemerédi edge-disjoint triangle construction extended to fixed-size blocks. Put $K=4p+5$, the vertex count of the gadget with $k=4,r=p$. Choose positive integers d and m, base $B=Km$, and $L=B^d$. Among the vectors in $\{0,\ldots,m-1\}^d$, choose a largest class of equal squared norm. Interpret its vectors as base-B integers D. Then
$$
 |D|\ge m^d/(d(m-1)^2+1).
$$
For $0<a<b<K$, the equation $ax+(b-a)y=bz$ in D forces $x=y=z$. Neither side carries in base B, and a strict convex combination of different points of a Euclidean sphere has smaller norm.

Use K disjoint vertex parts, each labeled from 0 through $KL-1$. For each $0\le t<L$ and $s\in D$ take the block
$$
 \{(i,t+is):0\le i<K\}.
$$
Two vertices in different parts determine their slope and intercept uniquely, so no edge belongs to two blocks. Even if each block is filled to a clique, every triangle lies in one block. Indeed, for parts $i<j<l$ the three slopes obey the displayed equation with $a=j-i,b=l-i$. They agree, hence the intercepts agree too. This is why sharing vertices introduces no extra triangle relations.

Use $L|D|$ copies of the gadget on these blocks. For any graph, torsion in the cokernel of the integral triangle boundary map equals torsion in $H_1$, since the quotient by $H_1$ is the image of the integral incidence map and is free. Triangle columns are block-local and edge coordinates disjoint, so at completion of all gadgets the cokernel has at least $L|D|$ independent cyclic factors of order p. This avoids any assumption of disjoint vertex sets.

## 3. Turn that rank difference into persistence

For arbitrary large n take $d=\lfloor\sqrt{\log n}\rfloor$ and
$m=\lfloor(n/(2K^2))^{1/d}/K\rfloor$. The packing uses $K^2 L\le n/2$ vertices. Since the quantity being floored tends to infinity, $L\ge n/(2K^2 2^d)$ eventually. Also $m^d=L/K^d$ and $\log m=O(\sqrt{\log n})$. Therefore $L|D|\ge n^2\exp(-O_p(\sqrt{\log n}))$.

Use all remaining vertices as a filler star. First insert the bipartite portions of all gadgets and the star. This union is triangle-free by the block property. Join its connected components, including isolates, by one bridge per edge of a tree on the components. Each gadget's cross portion is connected, so its later internal edges stay within a component. No bridge belongs to a triangle during the construction. Now insert all internal gadget cycles as above, followed by all missing edges among the star leaves. These steps are legal, and filling the star preserves the gadget torsion throughout $\binom{n-K^2L-1}2$ steps. Complete the connected graph by repeatedly joining vertices at distance two. This is a normal order, and all other stages contribute nonnegative field differences. Multiplication gives the asserted lower bound. The trivial upper bound follows from at most $\binom n2$ edges at each stage.

## 4. Uniform upper bound for odd characteristics

For completeness, let G be any n-vertex graph. Write $r_0,r_p$ for the ranks of its signed triangle matrix in characteristic zero and p. Then $\beta_p-\beta_0=r_0-r_p$. We show this is $o(n^2)$ for odd p, uniformly over all G. This uses the [triangle removal lemma](https://www.cambridge.org/core/books/abs/surveys-in-combinatorics-2013/graph-removal-lemmas/09C09AB33F6DC2EC895C460F6A31A353).

Fix $\varepsilon>0$ and choose a removal threshold $\delta>0$ for deletion budget $\varepsilon n^2$. Sample $O_\delta(\log n)$ vertices S hitting the common neighborhood of every edge with at least $\delta n$ common neighbors, possible by a union bound. Delete from the matrix all rows for edges incident to S. This costs at most $n|S|$ in rank difference, since each of the two ranks drops by between zero and the number of deleted rows. Every remaining heavy edge now has a unit column from its witness. Projecting away all those edge rows subtracts exactly the same rank from both fields.

The remaining edge graph has fewer than $\delta n^3$ triangles by summing edge codegrees. Delete at most $\varepsilon n^2$ further rows by removal so the surviving graph is triangle-free. Every original triangle column now has at most two nonzero entries, each a sign. Over any field of characteristic different from two, the left kernel has the same dimension. Singletons force zero variables and pairs impose equality up to sign. In each connected component a spanning tree determines all values up to one scalar, and an inconsistent sign cycle forces that scalar to zero. Thus $r_0-r_p\le n|S|+\varepsilon n^2$. Let n tend to infinity and then $\varepsilon$ tend to zero. Summing over stages proves the claim, also for non-normal orders. In characteristic two an inconsistent sign cycle no longer forces zero, so this proof does not establish the same little-o bound there.

## Verification

Run `python -B winding.py` in this directory. [The log](winding.log) checks the integer presentations in seven examples, every single-vertex deletion in the 13-vertex case, signed stage profiles, finite slope equations and all 34,320 triangles in a 120-block test. The asymptotic arguments are written proofs. The examples do not certify any dependence of the unrestricted optimum.
