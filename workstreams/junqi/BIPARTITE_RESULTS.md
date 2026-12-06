# Results and reproducibility

The restricted optimum is given by Theorem 1 for every $1\le p\le q$ and every coefficient field. The unique limiting smaller-side proportion lies in $[0.4325840424700965,0.4325840424700966]$. The restricted leading coefficient lies in $[0.0437272942214410,0.0437272942214411]$. The interval endpoints are outward-rounded decimal rationals. The primary proof uses neither archived numerical data nor a floating-point root finder. [Finite and asymptotic proofs](BIPARTITE_OPTIMUM.md) · [Rational certificate](certify_constant.py)

## Independent investigation of unrestricted persistence at 12 vertices

Let $M_{12}(\mathbb F)$ denote the optimum over **all** edge orders. We obtain the all-fields certificate

$$
                    520\ \le\ M_{12}(\mathbb F)\ \le\ 565 .
$$

The lower bound is attained within the restricted family. The upper bound permits every filtration. A maximizing filtration can be taken in normal form. Any strict improvement over 520 must then have a normal triangle-free prefix with 28 through 34 edges. We have an exact solution for every prefix possibility with at least 35 edges. The seven intermediate prefix sizes remain unresolved. [Finite verifier](verify_bipartite.py)

### Normal orders and a layer bound

A free insertion creates no triangle. Swapping a triangle-creating insertion immediately followed by a free insertion keeps their types and weakly increases persistence. Indeed the former induces a surjection on $H_1$ (eliminate the new edge with a triangle boundary), and the latter an injection (no new triangle relation). Only the intervening stage changes. Sorting thus produces a triangle-free prefix $H$ followed by triangle-creating insertions; its suffix Betti numbers are nonincreasing. The prefix is connected since no suffix step can join components. Thus $11\le h=|E(H)|\le36$ by Mantel's theorem, and its final Betti number is $h-11$. [Normal-form proof](TRANSFER.md)

For $1\le m\le36$, use $U_m=m-s(m)+1$ where $s(m)$ is the least integer $s$ with $\lfloor s^2/4\rfloor\ge m$. During the triangle-free prefix, identify one vertex from each nontrivial component to obtain a connected simple triangle-free graph on $r+1$ vertices, where $r=12-c$. A cycle spanning multiple original components cannot arise from identification at a single vertex. Mantel then gives $s(m)\le r+1$. After the prefix the same upper bound holds up to 36 since $U_m$ is nondecreasing and $\beta$ is nonincreasing. Set $U_0=0$.

For later layers we compute a field-independent upper bound by deleting vertices. In a graph on $n$ vertices choose a maximum-degree vertex $v$, its $a$ neighbors $A$ and its $b=n-1-a$ nonneighbors $B$. Write $i,j,k$ for the numbers of edges within $A$, within $B$, and between $A,B$. The $a$ incident edges of $v$ are separate. Define $U(a,b,i,j,k)$ by the recursion below. It bounds $\beta$ for every graph with these parameters. When $b=0$ the clique complex is a cone and the bound is zero.

Delete $w\in B$ with $x$ neighbors in $A$ and $y$ neighbors in $B$. The remaining graph has parameters $(a,b-1,i,j-y,k-x)$ with the same maximum-degree vertex. Attaching back the star of $w$ gives, by reduced Mayer–Vietoris, an increase in $\beta$ of at most $\dim\widetilde H_0(\operatorname{lk}w)$. Its link has $x+y$ vertices. To bound its component count, enumerate all multisets of nonzero pairs $(s_t,t_t)$ summing to $(x,y)$, the possible sizes of component intersections with $A,B$. For a multiset of length $c$, the minimum missing edge counts between distinct link components in the three categories are

$$
 \binom x2-\sum_t\binom{s_t}{2},\qquad
 \binom y2-\sum_t\binom{t_t}{2},\qquad
 xy-\sum_t s_t t_t.
$$

They must fit the respective whole-graph budgets $\binom a2-i$, $\binom{b-1}2-(j-y)$, and $a(b-1)-(k-x)$. Take $L$ to be the largest $\max(0,c-1)$ among the multisets passing these checks, including the empty multiset for an empty link.

For each deletion candidate use $L+U(a,b-1,i,j-y,k-x)$. Children must have edge counts within their capacities, $x+y\le a$, $2i+k-x\le a(a-1)$ and $2(j-y)+k-x\le (b-1)a$. The last two inequalities sum the degrees in the smaller graph, allowing for edges from $A$ to $v$. Take three maxima of the candidate values. The first ranges over $bx\ge k$, the second over $by\ge2j$, and the third over $b(x+y)\ge k+2j$. Every actual graph permits each deletion rule by averaging the corresponding degrees over $B$. Hence the minimum of the three maxima is a valid upper bound by induction on $b$. Empty candidate maxima can be set to zero for impossible parameter tuples. Finally maximize over $a\ge\lceil 2m/n\rceil$ and feasible counts $a+i+j+k=m$ with the same degree-sum constraints on the parent. This defines the reported $U_m$ for $37\le m\le66$.

### From layers to a bound on the entire path

A nonbipartite triangle-free graph on 12 vertices has at most 31 edges. Indeed its shortest odd cycle is chordless of length $s=5,7,9$ or 11. Every outside vertex meets at most $(s-1)/2$ cycle vertices, since its neighbors on the cycle are independent. The outside graph is triangle-free. Thus the edge count is bounded by $s+(12-s)(s-1)/2+\lfloor(12-s)^2/4\rfloor$, whose largest value is 31.

If $h\ge32$, take a bipartition with sizes $p,12-p$ and deficit $d=p(12-p)-h$. The first legal suffix step must be internal, since a missing cross edge has no common neighbor in the bipartite prefix. The new edge has at least $p-d$ common neighbors for $p\le6$. Its triangle boundaries are independent (each has a private old edge), whereas the connected graph's cycle dimension increases by one. Thus the first step loses at least $\max(0,p-d-1)$ Betti units. Subsequent steps cannot recover them. For $h\le31$ use only monotonicity. A safe suffix cap is therefore

$$
 C_h=h-11-
 \begin{cases}
 0,&h\le31,\\
 \min_{1\le p\le6:\ p(12-p)\ge h}\max(0,p-[p(12-p)-h]-1),&h\ge32 .
 \end{cases}
$$

For $11\le h\le34$ sum $U_m$ through $h$, then sum $\min(C_h,U_m)$ thereafter. This computation gives at most 518 for $h\le27$. For $h=28,\ldots,34$ the respective upper bounds are 532, 543, 552, 559, 560, 562 and 565. These are upper bounds from a relaxation; their attainability is unknown.

### Exact treatment of 35 and 36 edges

A triangle-free prefix of size 36 must be $K_{6,6}$. At 35 it is $K_{5,7}$ or $K_{6,6}$ minus one cross edge, by bipartiteness and the two possible capacities. Formula (1) gives the respective complete-prefix values 519 and 520. For the remaining case let $u\in A,v\in B$ be the ends of the missing edge. The prefix optimum through 35 is 370: omit the final edge from the optimal balanced prefix, then relabel to the desired hole. The pointwise rank bounds of §2 in the main note give the matching upper bound at every prefix index.

While the cross edge remains missing, use the internal flag complexes $X,Y$ and their vertex deletions $X',Y'$ at $u,v$. The full complex is the union of $X'*Y$ and $X*Y'$ with intersection $X'*Y'$, since a simplex cannot contain both $u$ and $v$. The intersection is connected as both factors are nonempty. Write $a,a',b,b'$ for the reduced component dimensions of $X,X',Y,Y'$, respectively. Let $\kappa_A,\kappa_B$ be the kernel dimensions of the maps on reduced $H_0$ from each deletion to its full part. Then

$$
 \beta_{\mathrm{hole}}=a'b+ab'-a'b'+\kappa_A\kappa_B .
$$

In fact Mayer–Vietoris expresses $H_1$ as the cokernel of the map from the intersection's $H_1$ to the direct sum. By naturality of the join formula the two component maps are $1\otimes g$ and $f\otimes1$ up to sign, for the two deletion maps $f,g$ on reduced $H_0$. Their common kernel is $\ker f\otimes\ker g$, by choosing bases adapted to the kernels. This gives the formula over every field. The rank of $f$ is $a-\mathbf1_{\{u\text{ isolated internally}\}}$, since the deletion meets every internal component except the root component when the root is isolated. After filling $uv$, $\beta_{\rm full}=ab$.

Enumerate all internal labeled graph masks on six vertices and quotient by the permutations fixing the root. This gives 544 rooted graph types. A state consists of a type on each side and a bit indicating whether $uv$ is present. A transition adds an arbitrary missing internal edge or fills the unique missing cross edge. Every move of a representative transports to every graph of the same rooted type, so concatenating quotient transitions is exact. In decreasing internal edge count, the inclusive optimum at a full state is $ab$ plus the maximum of its internal successors, using zero at the terminal state. At a hole state it is $\beta_{\mathrm{hole}}$ plus the maximum of all internal hole successors and the same-index full state. This covers all suffix orders including those that add internal edges before $uv$. The initial hole state gives 173 inclusive, and the combined optimum is $370-24+173=519$, subtracting the double-counted prefix endpoint. These three prefix types therefore give an overall maximum of 520 for $h\ge35$.

The stagewise maximum of just the constructed $(5,7)$ and $(6,6)$ profiles already sums to 534. Thus even exact unrestricted bounds optimized independently at each edge count cannot by themselves certify 520 by direct summation. An exact resolution requires joint constraints on the remaining paths or an exhaustive search with valid pruning. The exact DP for the single missing edge supplies one such terminal calculation.

## Reproduction

From the repository root, run the following with Python 3.10 or newer, standard library only, and assertions enabled. The signed boundary-matrix and barcode cross-checks import the completed transfer verifier. All computations are deterministic.

~~~sh
python3 workstreams/junqi/verify_bipartite.py all
python3 workstreams/junqi/certify_constant.py
~~~

The finite checker compares the merged schedule and rational pair formula to an edge-at-a-time suffix DP for all splits through 32 vertices. A labeled edge-subset DP independently maximizes the prefix in 16 small splits. The reported signed-matrix checks evaluate the complete constructed orders over GF(2) and GF(3). For the secondary bounds the code also checks every labeled graph on five vertices and compares the rooted recurrence with an unrestricted labeled suffix DP on $K_{3,3}$ minus an edge. These small cross-checks supplement the proofs of the recurrences.

**Recorded output**

~~~
edge-grid suffix comparisons: 256 splits through n=32
labeled subset prefix comparisons: 16 splits, pq <= 15
signed-matrix and barcode checks: 72 split/field pairs through n=12
n=12 by smaller side: [0, 201, 362, 470, 520, 519]
upper bounds checked on 1024 labeled five-vertex graphs; one-hole DP checked on K(3,3) minus an edge over GF(2), GF(3)
K(6,6) minus an edge: rooted types=544, inclusive suffix=173, exact total=519
unrestricted layer upper bounds at m=37..66: [20, 18, 17, 17, 15, 13, 11, 11, 11, 8, 7, 7, 5, 4, 4, 3, 3, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
normal prefix h<=27: upper=518; 28<=h<=34: upper=565
upper bounds for h=28..34: [532, 543, 552, 559, 560, 562, 565]
h>=35: upper=520
sum of stagewise maxima of two attainable profiles: 534
terms=200 scale=10^40 bisections=60
r in [878959145394235895/1152921504606846976, 109869893174279487/144115188075855872]
10^21 D(l) in [136, 137]
10^21 D(u) in [-582, -581]
alpha in [0.4325840424700965, 0.4325840424700966]
B in [0.0437272942214410, 0.0437272942214411]
~~~

The finite formula and continuum uniqueness have mathematical proofs. The constant enclosures and the unrestricted finite bounds use the reproducible exact arithmetic above. No Lean kernel verification or external refereeing has been performed. [Finite verifier](verify_bipartite.py) · [Constant certificate](certify_constant.py)
