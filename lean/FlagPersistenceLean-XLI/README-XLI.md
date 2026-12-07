# Lean-XLI — Multithreshold forced-death degree profile

Scope: arbitrary triangle-free prefix H and arbitrary suffix, prefix-only Q*. The finite theorem is unconditional. Asymptotic certificates import the same static nontriangular-edge envelope as XL. The external envelope and homological transfer are not reaudited here. No new unrestricted global constant is established.

## 1. Finite joint threshold theorem
Let P be the graph of dead original edges after j insertions into H, q=|P|. Fix integer thresholds 0=t_0<t_1<...<t_l. Write W_i for the number of H-nonedges with fewer than t_i common H-neighbors. Put r_i=(j-W_i)_+, or use the actual number of inserted nonedges having at least t_i common H-neighbors. Define s_i as the least nonnegative integer with binom(s_i,2)>=r_i. Every such inserted pair has both endpoints of P-degree at least t_i, by XL. Thus at least s_i vertices have P-degree at least t_i.

Let G(s)=sum_i (t_i-t_(i-1))*min(s,s_i). The sum of the s largest P-degrees is >=G(s): for each threshold at least min(s,s_i) of the top s vertices meet it, and the degree contributions in the disjoint threshold intervals add. In particular 2q>=G(n). For any top-s vertex set U, its degree sum is <=q+e_P(U)<=q+s^2/4, by triangle-freeness and Mantel. Consequently
 q >= ceil(max(G(n)/2, max_{s=0,...,n}(G(s)-s^2/4))).
No dependence assumptions on witness sets, no double-counting of thresholds. This dominates every individual XL threshold bound: G(n)>=t_i*s_i and G(s_i)>=t_i*s_i, since s_j>=s_i for j<=i. It can be strictly stronger even than their pointwise maximum.

## 2. Continuum relaxation
For normalized insertion density u=j/n^2, thresholds gamma_i, weak-pair caps w_i, use z_i=sqrt(2*(u-w_i)_+) (at most 1 on the feasible suffix), and
 P(s)=sum_i (gamma_i-gamma_(i-1))*min(s,z_i).
The normalized death lower bound is
 f(u)=max(P(1)/2, max_{0<=s<=1}(P(s)-s^2/4)).
For finite sequences choose the top floor(ns) vertices; rounding vanishes. This is continuous and nondecreasing in u and nonincreasing in each w_i. For fixed ordered thresholds and ordered weak budgets, P(s) is piecewise linear with slopes among gamma_i and zero; the maximum of P(s)-s^2/4 occurs among 0,1,z_i,min(1,2*gamma_i). Thus an exact finite candidate list suffices. This also proves coordinatewise monotonicity of the optimum in support lower bounds. The single-threshold special case is XL's function.

For h=|H|/n^2, the total live upper integrand for x<=1/4 is min(x,max(0,h-f((x-h)_+))); at x<h this equals x. On [1/4,1/2] use the minimum of the imported static envelope E(x) and max(0,h-f(x-h)). Increasing h to a box upper endpoint H only increases this integrand, since f is nondecreasing and f(0)=0. Hence integrate with H, upper weak budgets W_i, and fixed thresholds (or assume those fixed thresholds have the stated weak caps). The static envelope is as in XL: t(v)=(v^4-v^2+2v)/(2(1+v^2)^2), E(t(v))=v/(1+v^2)^2 for v>=1, t increasing and E decreasing. The suffix bound is decreasing in x. This is a uniform asymptotic upper bound, not an assertion about exact fixed-prefix Betti persistence.

## 3. Executed rational certificate
certify.py uses rational arithmetic, square-root supports enclosed at scale 10^10, clipped to 1; all products and integrations exact before per-cell outward rounding at 10^15. For the new upper use lower supports, evaluate at left endpoints. For the old single-threshold envelope (pointwise maximum of XL deaths) compute both a lower integral using upper supports and right endpoints, and an upper integral using lower supports and left endpoints. Tail v>20 is bounded above by E(t(20)) times the remaining time, below by zero. Prefix exactly H^2/2 before outward rounding. The old lower integral is a lower bound on the *old relaxation's value*, not a lower bound on Q*. Thus when this lower integral exceeds the upper endpoint of B*, the old relaxation cannot certify that box by itself. The new upper is compared against B0=.0437272.

12 boxes tested, 10 passed; 8 of those have old lower integral strictly above .0437272942214411. Two failed. Parameter boxes may be infeasible or covered by earlier theorems; no claim of new coverage relative to all prior phases. See results.txt.

## 4. Realized nonbipartite profile
A complete C5 blow-up with masses (6,5,5,1,3)/20 in cyclic order has h=81/400. For n divisible by 20 every cross-class distance-two pair has codegree equal to the intervening class size; same-class pairs have codegree equal to the sum of adjacent class sizes. The thresholds in units 1/20 are (1,3,5,6,7,8,11); corresponding limiting weak-pair masses in units 1/800 are (0,30,42,112,167,176,213). Finite within-class pair counts are <= limiting counts times n^2, so these budgets hold exactly for such n. All five classes have positive mass, so the blow-up is nonbipartite and stays a positive edit distance from bipartite graphs (a maximum cut can be chosen unsplit by separate affinity; minimum removed cycle-pair mass is 3/400).

Using a fine rational grid (5000 early cells and 19000 v cells of width 1/1000) gives:
 new upper 43717223671976/10^15 = .043717223671976 < B0;
 old lower 43755987012257/10^15 = .043755987012257 > upper endpoint of B*;
 old upper 43769821459943/10^15.
This is a strict improvement over the combined single-threshold XL envelope for an actual macroscopic nonbipartite family. Not a claim that this family was unresolved by every prior theorem. The example was found by exploratory floating-point search of fifths-of-twentieths C5 class compositions (positive integer parts summing to 20); only the rational fine-grid certificate is used for proof.

## 5. Actual finite verification
verify.py exhausts every nonempty labeled triangle-free H on 3..5 vertices and every such H on six vertices having at least six edges, then every supergraph J. Compute dead edges by triangle masks. For all integer thresholds 1..n-2 jointly, verify both the weak-budget bound and the actual-inserted-strong-pair bound against exact death counts, and compare with the pointwise maximum of single-threshold XL. Cumulative:
 n | graphs | states | checks | strict budget improvements | strict actual-count improvements | max budget gain
 3 | 6 | 18 | 36 | 0 | 0 | 0
 4 | 46 | 590 | 1180 | 0 | 0 | 0
 5 | 433 | 42734 | 85468 | 10 | 70 | 1
 6 | 2768 | 1024494 | 2048988 | 2455 | 53815 | 1
All passed. Example n=5 H mask 126, inserted missing-pair mask 897 (lexicographic pair indexing), old 5, new 6, exact deaths 6. These are labeled states and two bound comparisons per state, not independent isomorphism classes.

## 6. Limits
No universal lower bound on the threshold profile has been proved for all near-extremizers. Weak-codegree budgets may be large, especially in bipartite graphs with macroscopic missing cross rectangles. No new unconditional leading upper constant, no Lean kernel check, no external peer review or originality certification. Main only; collaborator branches unchanged. Next: derive structural constraints on the weak-codegree distribution, not merely optimize arbitrary profile boxes.
