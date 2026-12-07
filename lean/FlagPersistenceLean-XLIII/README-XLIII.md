# Lean-XLIII — Witness closure dual for forced original-edge deaths

Scope: all finite triangle-free prefixes, arbitrary suffix orders, prefix-only lifetime score. The finite theorem is unconditional. The template numerical certificates use XLI's proved degree-profile bound and the previously imported static nontriangular-edge envelope. No new universal leading constant or unrestricted extremal proof is claimed.

## 1. Witness requirements and closure dual

Let H be a triangle-free graph with h0 edges on n vertices. For each original nonedge f=uv define the requirement set
 R_f = {uz,vz: z in N_H(u) intersect N_H(v)} subset E(H).
It may be empty. After j suffix insertions, let A be the inserted original nonedges, and P the original edges that are no longer in no triangle. Put q=|P|. Every f in A has R_f subset P: each original common neighbor witnesses a triangle in the current graph. Additional triangles with two suffix edges may also kill original edges. Consequently this is a necessary, not sufficient, condition for a prescribed dead set.

For any P subset E(H) define
 B(P)=#{f originally missing: R_f subset P},
 C_H(lambda)=max_{P subset E(H)} [B(P)-lambda*|P|], lambda>=0.
Then every state satisfies j<=B(P)<=C_H(lambda)+lambda*q. Thus for any positive rational lambda,
 q>=max(0,ceil((j-C_H(lambda))/lambda)).
Take the maximum over any set of prices and combine with XLI by maximum, not addition. This is a uniform bound over all protected sets and insertion orders. For a given lambda it is exactly computable by maximum-weight closure, as follows.

Use one node for each original nonedge (benefit 1), one for each H edge (cost lambda). Directed arcs f->e for e in R_f enforce the requirements. A closed node set has benefit minus cost at most B(P)-lambda*|P| for its chosen original-edge set P, with equality by selecting all eligible f. For rational lambda=a/b>0 scale weights by b: source->nonedge nodes of capacity b, H-edge nodes->sink of capacity a, requirement arcs of capacity 1+b*(number of nonedges)+a*h0. The empty closure is feasible, so no minimum cut crosses a requirement arc. The source-side closed set maximizes its weight. The cut cost is b*(number of nonedges) minus b times that weight. This gives C_H(lambda) exactly. The network has N+2 nodes for N=binom(n,2), and O(n^3) arcs. For fixed lambda this is polynomial time. It applies equally to nonbipartite H. Unlike XXXIX no nested protected chain is specified. The cardinality-constrained closure problem is NOT proved polynomial; the dual may be loose.

## 2. Exact reduction for complete blow-ups

The function B is supermodular on sets of original edges: each indicator 1_{R_f subset P} is supermodular, as can be checked by considering whether neither, one, or both of two sets contain R_f. Subtracting the modular cost preserves supermodularity. The union and intersection of two optimizers of B(P)-lambda|P| are therefore optimizers, since the sum of their two values is at least twice the maximum and neither can exceed it. The union of all optimizers is the unique inclusion-largest optimizer, hence invariant under every automorphism of H.

Now let H be a complete blow-up of a fixed triangle-free template T into nonempty independent classes V_i, of sizes n_i. The permutations within each class act transitively on each original complete edge block. The largest optimizer is a union of entire edge blocks. Thus the closure dual is computed by enumerating just subsets of E(T), independently of n. This is exact for C_H(lambda), not an assertion about exact Q* or exact q-budget closure. For a template nonedge i,j, i!=j, its whole missing block is eligible precisely when every template edge from either endpoint to a common template neighbor is selected. Within-class missing pairs i=i require all edge blocks incident to i in an invariant optimizer, provided n_i>=2; when n_i=1 the missing weight is zero. This follows directly from R_f and orbit invariance.

For fixed positive limiting masses p_i summing to 1, define e_ij=p_i*p_j for template edges; for missing types define w_ij=p_i*p_j when i!=j, w_ii=p_i^2/2. Let r_ij be the set of template edges from i,j to their common neighbors (for i=j, all incident edges). For a chosen subset D of template edges put q_D=sum_{e in D} e_mass and u_D=sum_{ij:r_ij subset D} w_ij. Define c(lambda)=max_D(u_D-lambda*q_D). Then C_H(lambda)/n^2 converges to c(lambda) whenever n_i/n->p_i, because the enumeration is finite and within-class weight binom(n_i,2)/n^2 tends to p_i^2/2. For exact class masses and n divisible by their denominators it is even bounded above by c(lambda) after normalization. Therefore the normalized death mass is at least
 d_dual(u)=max(0,max_lambda (u-c(lambda))/lambda)
for any finite positive price list and insertion mass u. Prices at slopes of positive segments of the upper concave hull of the finite points (q_D,u_D) give the complete positive-price envelope; the proof only uses those checked prices and does not require exact optimization over all prices. For every slope verify the supporting line against every D, with rational arithmetic.

## 3. Combination with XLI and integral

For the actual template codegree profile, each missing type has normalized codegree gamma_ij=sum_{z common} p_z. List distinct positive thresholds g_i in increasing order and weak budgets w_i=sum of missing-type masses with gamma_ij<g_i. For rational class masses and n divisible by their denominators the finite codegree thresholds are integral and the weak budgets upper-bound finite counts (within-class counts are smaller). For general sequences the same limiting lower death bound follows either with thresholds slightly below g_i and then continuity, or by taking limits of the exact type counts and codegrees. Let f_XLI(u) be the XLI piecewise-linear-degree-profile lower death envelope. The new death bound is max(f_XLI(u),d_dual(u)). It is continuous and nondecreasing. Let h=sum template edge masses. The upper bound for limsup Q*/n^4 equals the following upper integral:
 h^2/2 + integral_h^(1/4) live(x) dx + integral_(1/4)^(1/2) min(E(x),live(x)) dx,
 live(x)=max(0,h-max(f_XLI(x-h),d_dual(x-h))).
Here E is the previously imported static envelope, parametrized by t(v)=(v^4-v^2+2v)/(2(1+v^2)^2), E(t(v))=v/(1+v^2)^2. The upper bound follows by the pointwise finite death inequalities, monotonicity, and Riemann sums; all finite template counts converge, and the profile is continuous. No claim about arbitrary fixed-prefix Betti orders is necessary.

## 4. Actual rational certificates for C5 families

Exploratory floating-point screening (scan.py) considered 322 cyclic-representative positive compositions of 20 into five classes having edge density at least .19 (the float threshold may affect boundary inclusion). 43 approximate separations were found; these are heuristic candidates only, not proofs. Five were selected for independent rational certification. The exact code enumerates all 32 edge-block subsets and verifies every supporting inequality, then uses directed integer square roots (scale 10^10), 1500 early cells, 3800 v cells of width 1/200, and outward rounding per cell at scale 10^15. On the tail v>20 use E(t(20)) times remaining interval length for the upper bound; use zero for the lower bound. For the old XLI relaxation alone compute a rigorous LOWER integral with right endpoints and upper support enclosures. This is a lower bound on the value of that relaxation, NOT a lower bound on actual Q*. For the combined envelope use left endpoints and lower support enclosures. See certificate-output.txt.

Class weights in units of 1/20 | h | old XLI relaxation lower | new upper | strict separation
(1,2,2,10,5) | .2025 | .043733632059453 | .043099302349444 | yes
(1,2,2,6,9) | .2025 | .043832238784682 | .043242825353821 | yes
(1,2,3,10,4) | .205 | .043737616552774 | .043320213198393 | yes
(1,2,8,5,4) | .205 | .043751368394437 | .043320213198393 | yes
(1,5,8,3,3) | .2025 | .043724876764327 | .043356474891365 | not certified

All five new upper bounds are strictly below B0=.0437272, itself below the certified B*. For the first four the old lower bound exceeds the upper endpoint .0437272942214411 of B*, so the old XLI relaxation itself cannot certify the family. This does not establish that the families were not excluded by other earlier methods. All five have positive class masses and are genuinely macroscopically nonbipartite: by separate affinity a maximum cut may take each class unsplit, so its minimum internal mass is the smallest adjacent class-product. For (1,2,3,10,4)/20 the only positive hull slope is 59/41, c=0. Hence q/n^2 >= (41/59)*u in the limit. This simple explicit line is verified against all 32 subsets.

## 5. Independent finite verification

Executed verify.py with Python and NetworkX 3.6.1. All nonempty labeled triangle-free graphs on n=3,4,5, and those on n=6 with at least six edges. Enumerate all dead-edge subsets to compute exact closure capacity by budget, and all supergraphs of H to compute actual dead original edges by triangle masks. Verify requirement containment and both the closure-dual and XLI weak-budget bounds. Independently compare minimum cuts with exact subset maximization at four fixed prices and the hull slopes on every n<=4 graph and a deterministic sample of larger ones. Cumulative results:
n graphs states strict_dual_improvements_over_XLI flow_comparisons max_gain
3 6 18 3 27 1
4 46 590 67 218 1
5 433 42734 4269 277 3
6 2768 1024494 454594 666 4
All assertions passed. Example n=6, H mask 700, inserted mask 32066 (lexicographic pair bits), XLI bound 2, closure dual 6, exact deaths 6. Counts are state comparisons, not distinct isomorphism classes or actual Q* optima. Reproduction uses exact rational arithmetic except the explicitly exploratory scan.

## 6. Status and next target

The witness closure captures overlapping requirements across all weak and strong missing pairs, without choosing a cut. It supplies an independent finite polynomial-time dual at each fixed price and provably excludes several actual nonbipartite macroscopic template families beyond XLI's relaxation. It does not supply a uniform bound on C_H(lambda) for every triangle-free H, nor settle concentrated missing rectangles with many zero-codegree pairs. The uniform global upper constant is unchanged. Next seek cut-/degree-dependent upper bounds for C_H(lambda), using the structural budget of XLII or a partition into macroscopic types; combine with the existing repair inequalities. No Lean kernel certification, external review or novelty claim. The external static envelope is a dependency, not independently reaudited in this phase. Main only; collaborators' branches unchanged.
