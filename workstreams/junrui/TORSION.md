# A uniform subquadratic bound on odd and higher-power torsion

For a graph G on n vertices put $T(G)=\operatorname{Tor} H_1(X(G);\mathbb Z)$ and $g(G)=\beta_1(G;\mathbb F_2)-\beta_1(G;\mathbb Q)$. Write $T[2]$ for the subgroup annihilated by 2, of order $2^g$. The following bound applies to **every** stage, with no ordering hypothesis:
$$
 \boxed{\quad \max_{|V(G)|=n} \log |T(G)/T(G)[2]|=o(n^2).\quad}
$$
It controls the full odd part and all powers of two beyond the first in each even cyclic summand. It allows a potentially large elementary binary contribution. The proof uses integer elimination and the [triangle removal lemma](https://www.cambridge.org/core/books/abs/surveys-in-combinatorics-2013/graph-removal-lemmas/09C09AB33F6DC2EC895C460F6A31A353).

### Matrix estimate

Let A be an integer matrix of rational rank r and binary rank $r_2$. Assume every column has Euclidean norm at most L, and outside d exceptional rows each column has at most two entries, all signs. Let t be the order of the torsion of its cokernel. There is some $0\le j\le\min(d,r)$ with
$$
 1\le t/2^{r-r_2}\le \binom rj(2L)^j. \tag{1}
$$
Choose $r_2$ columns independent modulo two, extend to r independent columns over the rationals, and within this submatrix do the same for rows. This gives a nonsingular minor M of size r with full binary rank $r_2$. Let j be its number of exceptional rows. Smith normal form shows $2^{r-r_2}\mid t$ and $t\mid |\det M|$.

Expand along those j rows. Each exceptional determinant is bounded by $L^j$ by Hadamard. Every complementary minor B is a square matrix with at most two signs per column. If nonsingular, its determinant in absolute value is $2^{\dim\ker_{\mathbb F_2} B}$. To see this, transpose and view two-sign rows as identifications up to sign between variables and one-sign rows as forcing zero. Eliminate a spanning forest by unit pivots. In each connected component one generator remains with relations drawn from $0,\pm1,\pm2$. Finiteness eliminates free generators and the resulting cyclic order is one or two. This proves the identity via the cokernel, including disconnected matrices.

Removing j rows and j columns lowers binary rank by at most $2j$. Hence
$$
 \dim\ker_{\mathbb F_2} B\le (r-j)-(r_2-2j)=r-r_2+j.
$$
Summing absolute values of the $\binom rj$ Laplace terms proves (1). The empty determinant convention covers rank zero.

### Application to flag complexes

Work in all edge coordinates of the signed triangle boundary. Cokernel torsion equals first homology torsion since the image of incidence is free. Fix $\varepsilon>0$ and a triangle-removal threshold $\delta$ for budget $\varepsilon n^2$. Choose $O_\delta(\log n)$ vertices S hitting each common neighborhood of size at least $\delta n$ by the union bound. Designate rows incident to S exceptional. For each edge disjoint from S with at least $\delta n$ common neighbors choose a triangle witnessed in S. On the heavy outside rows these columns form a signed identity. Normalize signs and clear those rows from all other columns by integer column operations. Clear the remaining entries in pivot columns by integer row operations. Deleting the resulting identity block preserves cokernel torsion and rational-minus-binary rank gap. Each remaining column has norm at most 9, since at most three pivot substitutions were made, each replacing one coefficient by two signs on incident rows. Row clearing in the pivot columns does not change the other columns.

Among the remaining outside rows the edge graph has at most $\delta n^3$ triangles by codegree counting. Designate at most $\varepsilon n^2$ more rows exceptional by triangle removal. On the other rows the entries are still original triangle signs, with at most two per column. Thus $d\le\varepsilon n^2+O_\delta(n\log n)$ and $r\le\binom n2$. By (1) the log excess is at most $j\log(18er/j)$ for $j>0$, and zero for $j=0$. Divide by $n^2$, let n tend to infinity and then $\varepsilon$ tend to zero. The bound is uniform in G.

### Consequences and sharpness

* For any fixed $c>0$, for all sufficiently large n every prime $p\ge\exp(cn^2)$ has the same first Betti numbers as characteristic zero simultaneously on all n-vertex graphs. This improves the fixed positive constant in the earlier exponential cutoff to an arbitrarily small one. There is no effective small threshold claimed here.
* If $g_p$ is the prime-p rank gain, then $\sum_{p\ \mathrm{odd}} g_p\log p\le \log|T/T[2]|$. Along any filtration the sum of the weighted odd-prime gains over **all** stages and odd primes is $o(n^4)$. This is a simultaneous bound on one order. Summing maxima taken over different orders would require another argument.
* In the [packing construction](WINDING.md) take any fixed odd prime, for example three. Its full gadget stage has $\log |T/T[2]|\ge n^2\exp(-O(\sqrt{\log n}))$. The same conclusion holds for blocks of cyclic order four, since each contributes one extra factor of two. Thus no bound $O(n^{2-\varepsilon})$ for any fixed positive $\varepsilon$ is possible.
* The theorem does not bound the elementary binary part by $o(n^2)$ and does not by itself imply equality of all finite optimized scores.

### Verification

[determinants.py](determinants.py) uses exact fraction-free Bareiss determinants and modular ranks. It exhausts all square two-sign-column matrices through order three and checks every Laplace term in 1,656 further nonsingular examples with exceptional rows. See [the execution log](determinants.log). [FieldBounds.lean](FieldBounds.lean) checks the residual-nullity inequality, binary-factor cancellation and two other elementary budget inequalities under Lean 4.8.0. The determinant identity, topological reductions and removal argument remain written mathematics.
