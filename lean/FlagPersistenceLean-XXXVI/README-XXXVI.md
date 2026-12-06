# Lean-XXXVI — Coupled low-internal-degree support envelope

Scope: arbitrary triangle-free prefix H, arbitrary suffix, prefix-only Q*. New finite inequalities use every cut (not necessarily maximum). The uniform asymptotic certificates use local cut stability, with I<=D from XXXIII, and the horizon sum from XX. Comparison uses B0=0.0437272, which lies strictly below Junqi's certified restricted constant B*. No unconditional improvement of the global upper constant is claimed.

## 1. Finite support theorem

Take a nontrivial cut A,B of sizes A0,B0, with n=A0+B0. Let J contain H. Let S_X be the protected cross edges of H in J, with l=|S_X|. Denote the current missing pair counts inside A, inside B, and across the cut by M_A,M_B,M_X. These are disjoint blocks. Fix an integer t with 1<=t<=min(A0,B0). Let U consist of vertices in A having internal J-degree at most t, and V consist of vertices in B with internal J-degree at most t. Set u=|U|,v=|V|.

For any uv in S_X, every internal J-neighbor of u is a missing cross neighbor of v: otherwise that neighbor forms a triangle containing uv. Thus if an endpoint in A has internal degree >t, its opposite endpoint in B has missing cross degree >t. The number of such B vertices is at most M_X/t; each has cross degree at most A0-t. So the number of protected edges incident to A minus U is at most (A0-t)M_X/t. The symmetric argument gives (B0-t)M_X/t. Edges with both endpoints in U,V number at most uv. The union bound proves

 t*l <= t*u*v+(n-2*t)*M_X.                                    (1)

Each vertex in U has missing internal degree at least A0-1-t. Summing over U counts each missing internal edge at most twice and double-counts at most binom(u,2) edges. Consequently

 M_A >= max(0,(A0-1-t)*u/2,(A0-1-t)*u-binom(u,2)).             (2)

The symmetric inequality holds for M_B and V. These proofs do not need H to be triangle-free except for the usual prefix interpretation; protection itself suffices. The inequalities hold with the actual current M_X, not only with the initial defect D. This is an additional support-product constraint to complement XXXV's ranked weights.

## 2. Continuous envelope

Use normalized a=A0/n<=1/2, b=1-a, d=D/n^2, i=I/n^2 and h=|E(H)|/n^2=ab-d+i. For a locally stable cut XXXIII proves 0<=i<=d. Thus ab-d<=h<=ab. For eta in (0,min(a,b)), choose t=floor(eta*n), using sufficiently large n. Normalize remaining missing cross count m=M_X/n^2, and u,v by n as s_A,s_B. At a horizon with protected mass k (number of protected original edges divided by n^2), l/n^2>=k-i. Equations (1)-(2) give, with uniform o(1) finite-size errors for a bounded away from zero and fixed eta,

 s_A*s_B >= k-i-((1-2eta)/eta)*m-o(1),
 M_A/n^2 >= g_(a-eta)(s_A)-o(1),
 M_B/n^2 >= g_(b-eta)(s_B)-o(1),

where g_c(s)=max(cs/2,cs-s^2/2). This function is nonnegative and coordinatewise nondecreasing for c,s>=0: the quadratic branch dominates for s<=c and the linear branch for s>=c. Accordingly a potentially stronger continuous relaxation minimizes
 m+g_(a-eta)(s_A)+g_(b-eta)(s_B)
over 0<=m<=d, 0<=s_A<=a, 0<=s_B<=b, s_A*s_B>=max(0,k-i-((1-2eta)/eta)*m).
It may be maximized over a finite list of eta values. The present certificate uses the simpler bound below, not a numerical claim about this stronger relaxation.

If d<=d0, replace i,m by d0 and set L=max(0,k-d0-((1-2eta)/eta)*d0). For L>0, s_B>=L/a and s_A>=L/s_B. Thus the internal omissions alone are bounded below by

 f(a,eta,L)=min_{L/a<=s<=b} [g_(a-eta)(L/s)+g_(b-eta)(s)].

Set f=0 for L=0. This weaker version ignores the positive m contribution but retains the joint support-product constraint. Monotonicity guarantees validity when using a lower L. The horizon sum yields
 limsup Q*(H)/n^4 <= h/2-h^2/2 - integral_0^h f(a,eta,L(k)) dk
for sequences with limiting a,h in the domain. One may instead use the finite cell certificate directly, as below; no exchange of a minimum and an integral is necessary. This is not an exact characterization of the horizon, since the optimizing support sets need not be realizable simultaneously.

## 3. Exact rational interval certificate

Scale R=10^6. Mass cells have width 500/R, horizon cells 250/R, B-support cells 500/R. Integer parameter d is an upper bound on normalized cross defect in units 1/R; eta is similarly scaled. For mass cell [p/R,q/R] with q<=R/2, use
 hlo=floor(p*(R-p)/R)-d,
 hhi=ceil(q*(R-q)/R),
 al=p-eta, bl=R-q-eta, b=R-p.
These give lower/upper scaled h and lower scaled g coefficients. Since h<=ab<=1/4, the baseline h/2-h^2/2 is increasing, so use hhi. Set loss=d+ceil(d*(R-2eta)/eta), rounding upward. For each complete horizon cell [k/R,(k+250)/R] up to hlo/R, take L=max(0,k-loss) in scaled units. If L=0, use zero penalty. Otherwise cover s_B by cells [y/R,Y/R] with Y<=b. Discard cells with q*Y<L*R, since they cannot satisfy the product requirement in the limit. In any retained cell the A support is at least floor(L*R/Y)/R. Use monotonicity of g, replacing B support by y/R and coefficients by al/R and bl/R. The integer expression
 max(al*x,2*al*x-x^2)+max(bl*y,2*bl*y-y^2), x=floor(L*R/Y),
 divided by 2R^2 is a lower bound in that cell. Minimize over retained boxes and sum over the complete horizon cells, ignoring any nonnegative penalty thereafter. Subtract this integral lower bound from the baseline. Denominator 2R^3. All integer bounds are outward-rounded. Finite graph errors vanish: for fixed grid and positive lower L any sequence of feasible support values has a convergent subsequence, whose limit is in a retained closed cell; rounded k and t change normalized values by o(1). At a boundary both closed cells may be retained. Strict discarded-cell inequalities cannot hold for a limiting feasible state. The certificate compares the resulting integer upper numerator to B0 using 128-bit arithmetic. Only displayed decimals use floating point.

An exploratory run used a stronger I cap that was not rederived in this phase. The reported certificate deliberately does not use that cap; it was rerun with just I<=D. No exploratory floating-point result is used as proof.

## 4. Executed certificate

g++ -O3 -std=c++17 certify.cpp -o certify && ./certify
All eight cases finished. Parameters (lo,hi,d,eta), all in units 1/R, with exact upper bounds:
250000 320000 30 11000: 34133622291181/800000000000000 = .04266702786397625 (excluded).
250000 350000 5 4500: 2688926268031/62500000000000 = .043022820288496 (excluded).
350000 380000 1 2000: 349043156724237/8000000000000000 = .04363039459052962 (excluded).
490000 500000 1 2000: 69891692916613/1600000000000000 = .04368230807288313 (excluded).
480000 500000 1 2000: 350961186448419/8000000000000000 = .04387014830605238 (not certified).
250000 300000 100 20000: 68714827072017/1600000000000000 = .04294676692001062 (excluded).
250000 320000 50 15000: 69214587803117/1600000000000000 = .04325911737694813 (excluded).
490000 500000 2 3000: 43876147533113/1000000000000000 = .043876147533113 (not certified).
609601 horizon cells, 414027543 evaluated support boxes. A failure of this relaxation is not a counterexample. The certified parameter boxes may overlap older results; no independent proof of genuinely new coverage beyond all prior theorems is made.

## 5. Independent finite validation

python3 verify.py
For every nonempty labeled triangle-free H on 3..5 vertices, every supergraph J, every nontrivial cut modulo swapping, and each integer t in the permitted range, check (1)-(2) directly using all live cross edges. Ignore cut-state combinations with no live cross edges. The cumulative results are:
n graphs (H,J) states threshold-cut checks
3 6 18 27
4 46 590 2125
5 433 42734 324050
All checks passed. The tests supplement the analytic proof.

## 6. Limitations

The defect densities certified are small. In particular no elimination of arbitrary macroscopic concentrated missing rectangles follows. The stronger envelope with the actual remaining M_X is available but not yet certified numerically here. The stagewise horizon relaxation may leave a gap even for complete bipartite prefixes near the optimal ratio. No new unconditional upper bound for Q_n/n^4, no proof of generalized complete-bipartite optimality, no Lean kernel certification and no external review. Main only; collaborator branches unchanged.
