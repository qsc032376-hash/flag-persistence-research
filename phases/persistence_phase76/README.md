# Phase LXXVI — log-convex interpolation and certified simplex volume
Research draft, not independently reviewed or formally verified. LXXI–LXXX has advanced, not completed. We use the fixed positive C5-prefix lifecycle objective Phi, and the previous rational bipartite lower benchmark L=0.0437272. For Betti persistence the separate Phase 30 fixed-template transfer is needed. The density exclusion at h<=389/2000 is inherited from Phase 10 (and its Phase 6/7 dependencies); this phase measures coverage by that result, rather than reproving it. The new interpolation theorem itself does not use Phase 75's symmetric local stability result.

## 1. Positive polynomial representation
For any finite positive five-class C5 prefix, with c_i vertices in class i, fix a suffix order. A successful unordered pair of disjoint edges means the earlier edge is in the prefix and is still nontriangular just after the later edge is inserted. Let N_beta count these pairs by class multiplicities beta, sum beta=4. Define P(w)=sum_beta N_beta prod_i (w_i/c_i)^beta_i. Its coefficients are nonnegative, and a nonzero monomial contains an adjacent pair of class indices, because the earlier edge is a prefix edge. All inclusive lifecycle scores differ from successful disjoint-pair counts by O(n^3), uniformly.

For arbitrary positive w, replace each original vertex of class i by a cluster of size asymptotic to m*w_i/c_i, perform the full blow-up prefix, then replace each original suffix insertion by the entire corresponding bipartite edge block; edges within an original vertex cluster are postponed to the end. A successful disjoint original pair remains successful for every choice of its four copies. Before and during the later block, a triangle on the earlier copied edge would project to a triangle already present in the original graph, except a third vertex in an endpoint cluster, which cannot witness a triangle because the intra-cluster edges are still absent. Thus P(w)<=Phi(w), using degree-four homogeneous extension if sum(w)!=1. Conversely take finite orders approaching the limsup at w, with class proportions approaching w. Every ratio w_i/(c_i/n) tends to 1, and their disjoint scores divided by n^4 approach Phi(w). Hence Phi is the supremum of these polynomials. This also supplies the same asymptotic bound for any rounding sequence of positive class masses, by the blow-up argument and continuity; the continuity modulus in Phase 12 is a separate route.

Hölder on the finite sum gives P(prod_j v_j^theta_j)<=prod_j P(v_j)^theta_j, for theta_j>=0 summing to one. Taking the supremum gives the same bound for Phi. More generally, if w lies in the ordinary convex hull of certified positive vectors v_j, write w=sum theta_j v_j. Set g_i=log(w_i)-sum theta_j log(v_ji)>=0. With M the set of 50 possible degree-four exponents containing an adjacent pair, the polynomial representation yields

  Phi(w) <= exp(max_{beta in M} sum_i beta_i*g_i) * prod_j U_j^theta_j,

where Phi(v_j)<=U_j. This uses the bound monomial by monomial before Hölder. No differentiability of Phi is assumed.

## 2. Exact lattice cell certificates
The cell C(D,b,k) has b_i/D<=w_i<=(b_i+1)/D, sum w=1, sum b=D-k, k=1..4. Its vertices are v_J=(b+1_J)/D, |J|=k, since a point with two nonintegral coordinates can vary along their difference and is not extreme. All interpolation cells have b_i>=1. For any convex representation let p_i=D*w_i-b_i=sum theta_J*1_{i in J}. Taylor's theorem for -log on [b_i,b_i+1] gives g_i<=p_i(1-p_i)/(2b_i^2), since the second derivative is at most 1/b_i^2. Thus a uniform gap bound is G=(2 max_i b_i^-2 + max_i (b_i^-2+b_{i+1}^-2))/8. If G<1, then exp(G)<=1/(1-G); max_J U_J/(1-G)<L certifies the entire cell. All comparisons are exact rational. Bounds at a lattice vertex can be obtained by coordinate dominance from previous centers, using Phi(v)<=max_i(v_i/u_i)^4 Phi(u); the code searches exact integer coordinate caps, then checks the rational bound. Dihedral symmetry is used only for C5.

Sharper test: use log(U_J/L)<=U_J/L-1=d_J. For each beta, c_i=beta_i/(2b_i^2). Concavity gives p_i(1-p_i)<=r_i^2+(1-2r_i)p_i for any rational tangent point r_i. Therefore

  log(Phi(w)/L) <= max_beta max_J [d_J + sum_i c_i(r_i^2+(1-2r_i)*1_{i in J})],

where the tangent vector may depend on beta. If the RHS is negative, the cell is strictly excluded. Numerical Frank–Wolfe iterations only propose tangent points; every reported witness is rational and tested at every vertex for all 50 exponents. The independent checker reconstructs the exact inequalities without optimizing. Simple and tangent certificates are disjoint within each D. A positive or inconclusive bound is not evidence of a counterexample.

## 3. Exact maximum of prefix density on a cell
Let H(z)=sum_i z_i z_{i+1}, z=D*w. If two free coordinates correspond to nonadjacent C5 vertices, moving along their difference preserves the sum and makes H affine; move to an endpoint with no loss for a maximum (or minimum). Repeating until all free coordinates form a clique leaves at most two free coordinates, since C5 is triangle-free. If two remain, they are adjacent, and their fractional parts sum to one (all other coordinates integral). Parameterize the segment between two integral vertices by s in [0,1]. Then H(s)=(1-s)H(0)+sH(1)+s(1-s). Endpoint values are integers. The maximum is an endpoint unless they are equal, in which case the midpoint attains H(0)+1/4. The minimum is always an endpoint. Hence exact extrema are found by enumerating the at most ten vertices and adjacent-coordinate exchange midpoints whose endpoints have equal density. This proof includes b_i=0 and thus covers boundary cells as well. The program checks 4D^2 h_max<=4D^2*(389/2000), equivalently 500*max4<=389*D^2.

Relative 4-dimensional simplex volume of each cell is A(4,k-1)/D^4 with Eulerian numbers (1,11,11,1). To see this, use the first four coordinates, with the fifth determined by the sum; the fractional coordinates lie in the unit 4-cube with sum in [k-1,k]. Inclusion-exclusion for the sum of four uniform variables gives these slab volumes divided by 4!, and the total simplex has volume 1/4! in these coordinates. The constant Euclidean Jacobian cancels in the ratio. Cells have disjoint interiors. The complete weighted cell count is D^4, independently checked for all tested D.

## 4. Actual calculations
30 additional D=35 dihedral representatives (first 30 lines of targets.txt) were computed using the prior exact integer continuum-deficit code, with 6,488,956,037 activation boxes. 25 give strict certificates versus L; these are additional grid configurations, not a claim of 25 disjoint regions. Combining archived vertices, simple interpolation certifies 160 D=35 cells. The tangent test adds 110 D=35 cells and 5 D=30 cells, for 275 cells across the two grids. The D=35 cells have disjoint interiors and relative volume 32/42875. All have minimum density strictly above 389/2000, so none overlap the low-density exclusion region. The D=30 cells are not included in the combined volume because overlap with the D=35 grid has not been determined.

D=100 density scan: 16,675,000 cells, 11,022,020 excluded, relative volume 65,711,970/100,000,000. Combining with the disjoint D=35 interpolation cells yields the exact lower bound 2,256,480,571/3,430,000,000 = 0.6578660556851312 on relative simplex volume strictly excluded by these certificates and inherited density theorem. This is a geometric coverage lower bound, not a percentage of the mathematical proof or a probability distribution on extremizers. We have not proved that every point in the remaining volume is unresolved; other previous certificates may cover some of it. In particular there is no full coverage of high-density near-bipartite or nonsymmetric perturbations.

## 5. Reproduce
The archive preserves sibling directories of the input CSVs and continuum-deficit source. From this directory:

```
g++ -O3 -std=c++17 ../persistence_phase71/continuum_deficit.cpp -o /tmp/continuum76
head -30 targets.txt | /tmp/continuum76 > new.csv
g++ -O3 -std=c++17 density.cpp -o /tmp/density76
for d in 25 30 35 50 100; do /tmp/density76 "$d"; done > density.csv
python cover.py
python tangent.py   # NumPy, proposal search only
python verify.py
```

The current verifier passed 2,000 independent half-integral extrema comparisons and rational interior density checks, plus all 650 exact rational tangent witnesses across 13 canonical cells. The old input certificate values are imported, not independently recomputed in their entirety in this phase. There is no external review, Lean 4 formalization, or GitHub update. The global extremal constant interval has not changed.
