# Optimal bipartition ratio for degree-one total persistence

Research draft, 2026-12-05. Reference: Beers & Botnan, SoCG 2025, DOI 10.4230/LIPIcs.SoCG.2025.14, especially Proposition 5 and Conjecture 34. https://arxiv.org/abs/2502.21294

## Scope and result
Let B(p,q) denote the maximal sum of first Betti numbers among complete edgewise filtrations on p+q vertices containing the spanning K_{p,q}. Set B_n=max_{1<=p<=n/2} B(p,n-p). Every choice of maximizing p_n satisfies p_n/n -> alpha = 0.4325840424700965... . Moreover B_n/n^4 -> 0.0437272942214410... . These are theorems about the restricted class, not global optimality. All finite exact formulas below hold over any field. This draft has not received external or formal verification.

## 1. Exact prefix
At e edges of a subgraph of K_{p,q}, rank r of the graph incidence matrix is n-c. If e>0, identify one same-side vertex between any two nontrivial connected components, repeatedly, to obtain a connected bipartite graph on r+1 active vertices with e distinct edges and at most p and q vertices on its two sides. Thus e <= C(r+1), where C(s)=max{a(s-a): 0<=a<=p, 0<=s-a<=q}. Consequently beta_1=e-r <= e-s(e)+1, where s(e) is the least s with C(s)>=e. This upper bound is attained simultaneously: grow a complete bipartite graph by alternating sides until the smaller side fills, then grow only the larger side, connecting each added vertex to all existing opposite-side vertices. At every intermediate edge count the nonisolated component has precisely s(e) vertices. Summing yields the exact inclusive prefix P(p,q). Also P=(pq)^2/2+O(n^3), uniformly since 0<=r<=n-1.

## 2. Exact suffix and block merge
After K_{p,q}, Proposition 5 gives beta_1=(c_A-1)(c_B-1). At i internal edges on a side of size p, c_A-1<=p-k(i) where k(i)=min{k>=1: binom(k,2)>=i}. Indeed rank p-c_A=r implies at most binom(r+1,2) edges (concentrate all nontrivial components). The bound is attained simultaneously by expanding a single clique one vertex at a time. The analogous statement holds on the other side. Thus the exact inclusive suffix S is the maximum weight of an edge-by-edge grid path with weights (p-k(i))(q-k(j)). Within each clique expansion, only its first edge lowers the reduced component count; all following edges in that expansion can be moved immediately after the first edge without lowering the objective, since the opposite count cannot increase. Therefore an optimal path uses whole expansion blocks.

Label A blocks i=1,...,p-1 and B blocks j=1,...,q-1. A block i has i edges and lowers the reduced count from p-i to p-i-1. Its contribution is f_p(i) times the number of B blocks not yet performed, where f_p(i)=i(p-i-1). The B contribution is analogous. Consequently each cross pair (i,j) contributes f_p(i) if A precedes B, else f_q(j); add the initial (p-1)(q-1).

Define k_p to be the largest maximizer of the first-k mean of f_p. For p>=2 it equals max(1,floor(3p/4)-1), by the identity mean=(k+1)(3p-2k-4)/6 and difference of consecutive means=(3p-4k-8)/6. Replace the first k_p values by their mean, leaving the remainder unchanged, obtaining g_p. For p=1 take an empty sequence. The sequence g_p is nonincreasing: its first plateau dominates the next term by maximality of the mean, and the remaining quadratic terms are decreasing (k_p is at or beyond the discrete peak, or the remaining terms are decreasing in the small exceptional sizes). Its prefix sums dominate those of f_p and agree at the end of the plateau and thereafter. For any interleaving, the multiplier on f_p(i) is the number of opposite blocks remaining, nonincreasing in i. Summation by parts proves replacing f_p by g_p cannot decrease the score. This also holds for the other chain. The smoothed score is bounded above by sum of pairwise maxima. Merge the two smoothed sequences in descending order, treating each initial plateau as an indivisible group (break ties by placing a whole group before the other). This attains every pairwise maximum; the opposite-block multiplier is constant throughout each replaced plateau, so the smoothing bound is exact. Thus

S(p,q)=(p-1)(q-1)+sum_{i=1}^{p-1}sum_{j=1}^{q-1}max(g_p(i),g_q(j)).

The exact total is B(p,q)=P(p,q)+S(p,q)-(p-1)(q-1).

## 3. Uniform asymptotic and unique optimum
Write x=p/n, y=1-x. The normalized smoothed profiles converge uniformly (up to endpoint rounding) to
h_x(u)=3x^2/16 for 0<=u<=3x/4; h_x(u)=u(x-u) for 3x/4<=u<=x.
Indeed k_p=3p/4+O(1) and its mean=3p^2/16+O(p). At grid points g_p(i)/n^2=h_x(i/n)+O(1/n) uniformly in p,i. The limiting functions are uniformly Lipschitz, so the Riemann sums converge with uniform O(1/n) error, including the omitted endpoint strips. The prefix estimate gives
F(x)=x^2 y^2/2 + integral_0^x integral_0^y max(h_x(u),h_y(v)) dv du,
B(p,q)/n^4=F(x)+O(1/n) uniformly. Hence all accumulation points of maximizing p/n maximize F (compare to nearest grid point to any proposed optimum).

For 0<=x<=1/2 set r=x/y. The integral of h_y is y^3/6 (smoothing preserves the mean). The excess over x*y^3/6 is the layer-cake integral of length{h_x>t} times length{h_y<t}, from 0 to 3x^2/16; the lengths for almost every such t are (x+sqrt(x^2-4t))/2 and (y-sqrt(y^2-4t))/2. After rescaling,
F(r/(1+r))=[r^2/2+r/6+J(r)]/(1+r)^4,
J(r)=r^3/4 integral_0^{3/16} (1+sqrt(1-4u))(1-sqrt(1-4r^2 u)) du.
Let D(r)=1/6+r/2-r^2+(1+r)J'(r)-4J(r). The derivative with respect to r has sign D. Expand 1-sqrt(1-z) in its positive-coefficient Taylor series, uniformly on 0<=z<=3/4. Then J=sum_{k>=1} c_k r^{2k+3}, c_k>0, and
D=1/6+r/2-r^2+sum_{k>=1} c_k r^{2k+2}[(2k+3)+(2k-1)r].
Hence D'(0)=1/2 and D'''(r)>0 for 0<r<=1. In particular D' is strictly convex, so its negative set is a single interval, and D increases, then decreases, then possibly increases. D(0)=1/6>0. At the symmetric point x=y=1/2, differentiate from the left using the normalized unit-square integral x*y*max(x^2 h_1(u), y^2 h_1(v)). By symmetry all unequal-score pairs cancel in the derivative, and equal-score pairs have measure (3/4)^2 (both in the plateau), giving F'(1/2-)=-27/1024. Thus D(1)=32*(1/4)*(-27/1024)=-27/128<0. These endpoint signs and the single decreasing interval force exactly one zero r* in (0,1), giving the unique maximum. Therefore p_n/n -> r*/(1+r*). Numeric quadrature and root finding give r*=0.7623755319699462..., alpha=0.4325840424700965..., F(alpha)=0.0437272942214410..., F(1/2)=0.0427652994791667..., and difference=0.0009619947422744... . These decimals are numerical, not interval-certified.

## 4. Scope of implications
The restricted optimum improves on the balanced optimum by (F(alpha)-F(1/2))n^4+O(n^3), since F is locally smooth at its unique interior maximum and the uniform approximation is O(1/n). This is stronger than the cubic-order gains of the previous near-balanced family. A globally optimal filtration may avoid every spanning complete bipartite graph. The equality of the global optimum with B_n is a new working conjecture, not established here. No claim of minimal counterexample size, novelty or peer review.

## Reproduction
- `g++ -O3 sweep.cpp -o sweep && ./sweep > results.csv`: exact block-grid DP over all p for n=4..120 and multiples of 20 through 1000.
- `python check.py`: independent rational pairwise-max formula against full edge-grid DP for 400 partitions n=2..40, and independent prefix capacity formula vs C++ maxima n=4..40.
- `python asymptotic.py`: SciPy numerical quadrature and root search.
