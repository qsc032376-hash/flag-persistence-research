# Phase VI — Global normal form and asymptotic bounds
Research draft, 2026-12-05. Not peer reviewed or formally verified.

## Definitions and scope
For a field F, let M_n(F) be the maximum of sum beta_1(X(G_i);F) over complete edgewise filtrations on n vertices. Let T(G) count edges contained in no triangle. The Phase V restricted lower constant is approximately 0.0437272942214410, conditional on the Phase V proof (not externally reviewed). This phase proves a global upper constant 1/48+pi/128 and existence of a field-independent global normalized limit; it does not establish the proposed complete-bipartite global optimality conjecture.

## 1. Triangle-free prefix normal form
Classify each edge at insertion by whether it creates a triangle. If f creates a triangle and the immediately following e does not, swap them. In G before the pair, inserting f induces a surjection on H_1: any cycle using f can be modified by a triangle boundary to avoid f. Inserting e in G creates no triangles, so it induces an injection on H_1. Thus beta_1(G+e)>=beta_1(G)>=beta_1(G+f). All other intermediate graphs are unchanged. Both insertion classifications remain unchanged after the swap, by monotonicity of common-neighbor sets. Bubble sort gives an optimal filtration with all triangle-free insertions first, followed by triangle-creating insertions. The prefix H is triangle-free and connected: otherwise the remaining insertions, each joining vertices with a common neighbor, could never connect it. The suffix Betti sequence is nonincreasing. This holds over every field.

## 2. Static approximation by nontriangular edges
Always beta_1(G)>=T(G)-n: the graph of nontriangular edges has cycle space of dimension >=T(G)-n, and its cycles inject into H_1 since no triangle boundary uses any such edge.

For a fixed delta>0 let L be edges of G with at most delta*n common neighbors. There exists a vertex sample S of size O(log n/delta) meeting the common-neighbor set of every edge outside L (sample with replacement and union bound). Each edge outside L not incident with S gives a triangle with third vertex in S. The boundaries of these triangles are independent because each has its own distinct edge outside S, and all other edges are incident with S. Hence beta_1(G)<=|L|+n|S|, uniformly in the field.

Use the ordinary triangle removal lemma on a tripartite graph with three copies of V(G). Between copies 1 and 2 use both orientations of L; between copies 1 and 3 and copies 2 and 3 use both orientations of all G edges. Its triangle count is at most 2|L|delta*n<=delta*n^3. Given eta>0, choose delta sufficiently small and then n sufficiently large. Removal of at most eta*n^2 edges in the tripartite graph destroys all triangles. Delete their corresponding original unordered edges D from G. Every surviving edge of L is nontriangular in G-D, so T(G-D)>=|L|-|D|>=beta_1(G)-eta*n^2-o(n^2). This statement, with |D|<=eta*n^2, is uniform over G and fields. No claim that the removal can be done efficiently.

## 3. Global upper envelope
Gruslys and Letzter, *Minimising the number of triangular edges*, arXiv:1605.00528, Theorem 3 (or the approximate theorem of Furedi and Maleki, Theorem 2 therein), identifies the asymptotic maximum number of nontriangular edges at fixed density above 1/4. With density t=e/n^2, the continuous envelope is

E(t)=t for 0<=t<=1/4;
E(t)=max{bc: a,b,c>=0, a+b+c=1, a^2/2+b(a+c)>=t} for 1/4<=t<=1/2.

The extremal construction consists of a clique A, independent sets B,C, and all edges from B to A union C. The approximate theorem yields T(G)/n^2<=E(e/n^2)+O(1/n) (use the integer parameters from the theorem; binomial rounding only weakens the relaxed constraint). The lower construction also attains the envelope asymptotically, but is not needed for the upper bound. For fixed t>1/4, the objective is maximized for a=sqrt(2(t-b+b^2)), and feasible b lies in [0,sqrt(1-2t)]. The value b(1-b-a) vanishes at both endpoints, is positive inside, and its derivative is (1-2b)(1+b/a)-a. At any stationary point b<1/2, write u=1+a/b>1. The derivative equation gives

b=u/(1+u^2), a=u(u-1)/(1+u^2), c=1/(1+u^2),
t=(u^4-u^2+2u)/(2(1+u^2)^2), E(t)=u/(1+u^2)^2.

The derivative dt/du=(u-1)(3u^2-1)/(1+u^2)^3>0 for u>1, and the endpoints of t are 1/4 and 1/2. Thus the stationary point is unique and maximizes, and E is continuous on [0,1/2]. Combining with section 2 and uniform continuity, letting eta tend to zero, yields beta_1(G)/n^2<=E(e/n^2)+o(1), uniformly over all graphs and coefficient fields. Summing along any filtration gives

limsup M_n/n^4 <= integral_0^(1/2) E(t)dt
=1/32+ integral_1^infinity u(u-1)(3u^2-1)/(1+u^2)^5 du
=1/48+pi/128=0.045377025939503593... .

The last equality follows by partial fractions and the integration recurrence for powers of 1/(1+u^2) (verified by verify.py).

## 4. Existence and field independence of global limit
We give details because this is independent of the bipartite optimality conjecture. Fix an integer K>=1 and eta>0. Take any optimal filtration G_i on n vertices over F, with N=binom(n,2). Partition the insertion indices into K intervals of size at most ceil(N/K). Apply section 2 at all right endpoints to choose deletion sets D_i of size <=eta*n^2. Let D be their union; move all D edges to the end of the original ordering, preserving order within each of the two groups. At each original right endpoint j, the cleaned graph G_j-D has at least beta_1(G_j)-K*eta*n^2-o(n^2) nontriangular edges. Indeed the light edges surviving D_i survive except for at most |D| additional edges, and deleting edges cannot make a surviving nontriangular edge triangular.

During an interval ending at j, every such nontriangular edge present earlier is still nontriangular earlier, and at most ceil(N/K) such edges are absent earlier. Dropping the |D| original insertion indices from the sum costs at most |D|*n^2. In the original filtration, every upward Betti increment is <=1, and the first and last Betti numbers vanish. The total variation is therefore <=2N. Approximating its sum by the sum of right-endpoint values times interval lengths has error <=2N*ceil(N/K). Thus for the reordered complete filtration H_i,

sum_i T(H_i) >= M_n(F) - O(n^4/K) - O(K*eta*n^4) - o(n^4)

for fixed K,eta as n tends to infinity. The constants are absolute except for the little-o depending on K,eta. Appending D edges only adds nonnegative terms.

Now fix such an n and filtration H_i. For every large vertex count v, set s=floor(v/n), replace each of the n vertices by an independent set of s clones, and leave any leftover vertices isolated. Replace each inserted edge by its s^2 edges between clone sets, in any order, and after all these blocks append all missing edges to reach K_v. At each step during block i, the clone edges corresponding to all nontriangular edges of H_i other than the current template edge are present and nontriangular. Hence over any field F' the Betti number is at least s^2(T(H_i)-1)-v. Sum over the s^2 steps of each block and divide by v^4. Let v tend to infinity for fixed template to obtain

liminf_v M_v(F')/v^4 >= (sum_i T(H_i)-N)/n^4.

Choose n tending to infinity along a subsequence realizing limsup M_n(F)/n^4, then let eta tend to zero and K tend to infinity. The inequalities give liminf M_v(F')/v^4 >= limsup M_n(F)/n^4. Taking F'=F establishes existence; exchanging F and F' gives equality of limits. Thus the global asymptotic constant is field-independent and lies between the Phase V lower constant and 1/48+pi/128. This does not establish field independence at each finite n.

## 5. Reproduction and remaining limitations
Run `python verify.py` (SymPy dependency for the symbolic check). It checks the normal-form restriction by independent labeled-state GF(2) DP for n=2..6 and verifies the exact upper integral identity. The asymptotic theorems are mathematical arguments, not exhaustive computations, and use the triangle removal lemma and the published nontriangular-edge extremal theorem. No n>=10 global DP has been performed here. No Lean proof, external review, novelty certification, or GitHub upload. The next research target is the temporal incompatibility between the different static extremizers, which must be exploited to sharpen the upper bound; alternatively, a filtration avoiding all spanning complete bipartite graphs could disprove the new conjecture.

References:
- Beers and Botnan, *Extremal Betti Numbers and Persistence in Flag Complexes*, SoCG 2025, https://doi.org/10.4230/LIPIcs.SoCG.2025.14 (especially Conjectures 34 and 36).
- Gruslys and Letzter, *Minimising the number of triangular edges*, https://arxiv.org/abs/1605.00528 (also states the Furedi–Maleki approximate theorem).
- Ruzsa–Szemeredi triangle removal lemma (standard form).
