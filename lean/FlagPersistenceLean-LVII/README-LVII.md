# LVII — Joint two-sided omission products and low-degree support rectangles

Scope: arbitrary finite graph J, with any designated live edges not lying in a triangle of J. Applies to original live edges of any triangle-free prefix. No maximum-cut assumption. No new global integral upper bound and no Lean kernel check.

## 1. Joint omission product theorems

Let U,W be disjoint nonempty sets, normalized vertex masses u,w. Let l,d be their live and missing cross masses (in units n^2). Normalize within the block by p=l/(uw), q=d/(uw), M=(u^2-2e_J(U)/n^2)/u^2, N=(w^2-2e_J(W)/n^2)/w^2. Internal omission fractions include ordered diagonals. All averages below use uniform probability on the indicated set, not on all vertices.

For a random vertex i in U, write A(i) for its internal nonneighbor fraction, a(i),b(i) for live and missing cross-neighbor fractions. Use B(j),a'(j),b'(j) on W. Then a+b<=1, E a=p,E b=q on either side. For every live ij, A(i)>=1-b'(j) and B(j)>=1-b(i): any internal neighbor must be missing from the opposite endpoint. Since the product is nonnegative on all pairs,
 MN=E_{i,j} A(i)B(j)>=E_{live ij}(1-b(i))(1-b'(j))>=p-E_i a(i)b(i)-E_j a'(j)b'(j),
 where the subscript live means multiply by the live indicator without conditional renormalization. Now a b<=ab/(a+b) with zero convention. By Cauchy-Schwarz E[a^2/(a+b)]>=p^2/(p+q), so E[ab/(a+b)]<=pq/(p+q). Consequently
 MN (p+q) >= p(p-q).
This retains joint information even when each single-side LVI omission constraint is satisfied. No extra penalty is added to either side; the inequality couples the SAME two budgets.

Independently sample i,i' in U and j,j' in W. If ij and i'j' are live and either ii' or jj' is an internal edge, then both ij' and i'j are missing, by the nontriangle condition at both live edges. Hence the event of two sampled live edges is contained in the union of (both internal pairs absent) and (both crossed pairs absent). The two events each have probability MN and q^2, respectively, by independence of the underlying sampled coordinates. Thus
 MN+q^2 >= p^2.
Sampling with replacement is legitimate, and diagonals are absent. Neither product inequality is asserted to subsume the other.

## 2. Low-degree support rectangle theorem

For 0<=tau<1 put c=1-tau. Let s be the fraction of U with internal degree at most tau in normalized U units. Every such vertex has internal nonneighbor fraction >=c. Thus M>=cs. Counting missing ordered pairs incident to the low-degree set in both directions, and subtracting its self-intersection (at most s^2), also gives M>=2cs-s^2. If M<c^2, the first inequality forces s<c, so the increasing quadratic on [0,c] gives
 s<=S(M,tau)=c-sqrt(c^2-M).
Otherwise use S(M,tau)=min(1,M/c). This piecewise function is nondecreasing in M, including at the boundary M=c^2.

For positive tau_U,tau_W, any live edge with U endpoint of internal degree >tau_U must have W endpoint with missing fraction b'>tau_U. Its live fraction into U is <=1-b'<=((1-tau_U)/tau_U)b'. Thus the total mass of these live edges in block probability is <=((1-tau_U)/tau_U)q. Symmetrically bound those having high-degree W endpoint, then count remaining live edges inside the low-degree rectangle:
 p <= S(M,tau_U) S(N,tau_W) + [ (1-tau_U)/tau_U+(1-tau_W)/tau_W ] q.
The two off-rectangle bounds may overlap; the union bound is safe. If q=0, all live endpoints have zero internal degree, giving the stronger clean formula
 p <= (1-sqrt(1-M))(1-sqrt(1-N)).
This is sharp for q=0: take a fraction z of U and z' of W isolated internally, make the complementary parts cliques, fill all cross edges, and designate exactly the isolated-to-isolated rectangle as live. In finite graphs the diagonal contribution gives O(1/|U|+1/|W|) slack; equality is attained in the continuum limit. No double counting or assumption of disjoint forced rectangles.

Strict logical separation: M=N=9/25, p=1/10,q=1/1000. Both LVI chords hold (t=3/5,k=1/3,A0=1/5,slope=1), and both product inequalities hold. With tau_U=tau_W=1/10, S<=23/100 because 2*(9/10)*(23/100)-(23/100)^2>=9/25 and 23/100<9/10. New upper p<=529/10000+18/1000=709/10000<1/10. This is a certificate for a block-mass relaxation, not an actual graph. For another example p=1/5,q=1/100,M=N=9/25 satisfies LVI but violates the first product inequality.

## 3. Rational integration in LVI's inner branches

For R,S set M<=t(k_R_hi)^2 and N<=t(k_S_hi)^2, with t(k)=2k/(1+k^2). In the existing LVI inner branch keep its nine coupling forms, shared constraints and subtracted lower internal omissions. Add the following linear constraints on (d3,l3) only. For alpha in {1/2,5/8,3/4,7/8,1}, use
 [1-2(1-alpha)^2] l3 <= rs M N + 2 alpha^2 d3.
Indeed pq/(p+q) <= (1-alpha)^2 p+alpha^2 q by completing a square, and the positive coefficient allows division. Use upper M,N in the product. For the second product use l3<=sqrt((rs*t_R*t_S)^2+d3^2), with d3<=dmax=min(D,rs). This convex function is bounded above by its chord on [0,dmax]; round the right endpoint up using integer square root. For the low-degree theorem use tau in {1/8,1/4,1/2,3/4} on either side. Round the square root DOWN in S to obtain a valid upper cap. All three families are linear inequalities at fixed support tuple and branch endpoints. They preserve every graph and require no new optimization variables. They can be added with independent nonnegative prices to the existing simplex dual. No claim of full global support-box implementation in this phase.

## 4. Actual finite verification

Compiled C++17 verifier with g++ -O3. Same census as LVI: all nonempty labeled triangle-free H for n=3..5, and n=6 with at least 6 edges; all suffix subsets and nontrivial cuts modulo exchange, restricted to nonempty X,Y. Test blocks RY,SX,RS,RB,SA,AB whenever both sets are nonempty. Raw counts u,w,l,d and mu=u^2-2e(U),mw=w^2-2e(W) now unnormalized. Check mu*mw+d^2>=l^2 and mu*mw*(l+d)>=u*w*l*(l-d). For l>0 compute an UPPER dyadic approximation to the LVI individual minimum omission fraction on the k=j/1024 grid. A strict improvement is counted only if substituting this upper approximation on one side and its ACTUAL omission on the other contradicts a new constraint. Thus this is a certified strict conditional lower-bound gain, not merely a comparison of two lower approximations. Threshold support caps are rounded up to units 1/1024 via integer quadratic search. Test every pair of four positive thresholds for d>0 and include tau=0 for d=0. Cumulative: 2768 graphs, 1024494 states, 31070778 cuts, 5330702 blocks. First product yields 3430 strict gains (970 with positive d), second product 34198 strict gains; low-degree bounds checked 40950780 times and yield 98524 strict gains (all these gains occurred at d=0 in this finite census). Overlapping gain counts are not added. All assertions passed.

## 5. Strict full-branch separation and deeper local replay

Actual scan.py run: 1200 candidate tuples (seed 20261207); 570 feasible exact old primal witnesses, 5 strict exact separations with the full LVI inner branch relaxation. Strongest among these five: a=51/100,x=y=23/50,D=7/250,L=11/200,k_R=37/100,k_S=19/50. Old feasible value 16922234397991365153/60834240906314157500=.27816956611740934. New exact upper 11771220297158635309012928976155326367/42319471934827240000000000000000000000=.27815139837487884. Difference >.0000181677. The rational primal vector and dual prices in separation.json are independently replayed without scipy. Fixed branch only, not a uniform statement over both omission parameters.

Reproduced prior LVI point a=1/2,x=3/10,y=1/10,D=1/100,L=7/250. Both the old and new constraints succeed at target .388 with 141 nodes/71 leaves, same maximum .3879857425421226. Deeper search target .387 succeeds with 307 nodes/154 leaves, exact max 18375871197818665571390354157807/47483193298905117211993437500000=.386997375727095. Standard-library replay checked the entire cover. Crucially OLD and NEW give identical results here; this is an improvement from deeper branching, NOT attributable to the new inequalities. Target .386 remains unresolved at depth 16 in both modes. No extrapolation to global integrals. The previous LII reported global constant is unchanged and not fully independently reproduced here.

## 6. Reproduction

g++ -O3 -std=c++17 verify.cpp -o verify && ./verify
python3 -S replay.py
python3 scan.py
python3 generate_cover.py
python3 -S replay.py

The optimizer is only a source of candidate nonnegative rational prices. Every credited leaf is evaluated by Fraction, then complete binary coverage is checked separately without SciPy. No paper update, no collaborator branch changes, no formal Lean proof. Next: use these joint constraints on all support blocks where nontrivial internal omission bounds are available, and connect the inner certificates with an efficient uniform outer search.
