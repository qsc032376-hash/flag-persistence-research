# LXII — Continuous support-family cover and refined uniform defect integration

## Status
Both requested checklist items remain incomplete in their unrestricted form. This phase proves a new uniform support-family certificate and improves the cut-independent high-defect exclusion. It does not prove the unrestricted conjecture, complete all outer parameters, or change Junqi's audited global upper bound. No Lean kernel verification.

## 1. An analytic dual of the 52-variable relaxation
Use the notation of LXI, with good supports X,Y of masses x,y and complementary masses r=a-x,s=1-a-y, x>=y. The current mixed internal omission variables are ha,hb. For each fixed support and omission parameter, the robust 52-variable model contains the rows

    y*ha >= r*l0-x*d1,
    x*hb >= s*l0-y*d2,
    l1+l3 <= d1+d3, l2+l3 <= d2+d3,
    sum(l) >= L, sum(d) <= D.

Hence l0>=L-d1-d2-2*d3>=L-2D. Since l0<=xy, both x,y are positive when L>2D. Let K=r/y+s/x, c=x/y, c'=y/x, base=(1-x^2-y^2)/2. Dropping only nonnegative internal omission penalties, the full-model density objective satisfies

    T <= base-K*L - d0 +(K+c-1)*d1 +(K+c'-1)*d2 +(2*K-1)*d3.

This follows by summing the mixed omission rows and the objective T<=base-sum(d)-ha-hb. For a support box, lower K and upper c,c' can be substituted jointly: at fixed d the slope of the expression in K is -L+d1+d2+2*d3<=-L+2D<0. The positive coefficients use upper block capacities (xy,ry,xs,rs); the maximum over missing counts is the exact fractional-knapsack support function. Also use the separate bound on each mixed omission, ha>=max(0,(r_low*(L-2D)-x_high*D)/y_high), and symmetrically hb. Take the minimum of these two valid bounds. They are obtained from a subset of the robust 52-variable rows and therefore bound the entire 52-variable relaxation, irrespective of its remaining variables, moment constraints and k_R,k_S in [0,1]. This is not a claim of equivalence to the full LP optimum.

## 2. Full support coverage of a continuous outer family
Uniform conditions: h>=.2447, I<=.000833, D<=.001, L>=.057. Here I bounds original internal edge mass, D bounds current cross omissions, and L lower bounds current cross live mass. Original h, I, D, L may vary independently within these inequalities subject to graph feasibility; structural defect and variance budgets can be arbitrary nonnegative compatible values. Every such cut satisfies a(1-a)>=h-I, giving the rational outer root in support_cover.py. Swap sides to x>=y; shrink only by necessary support inequalities, including xy>=L-2D. Split the longest support interval at its exact midpoint. Both internal omission coordinates are covered in full by dropping their penalties. For each leaf evaluate the analytic dual above using Fraction.

Actual executed search and independent standard-library replay: 10335 nodes, 5168 nonempty terminal boxes, every leaf upper strictly below .344935. Maximum bound .3449349680559538. The proof also covers the boundary faces of the support domain (zero support infeasible here because L>2D; empty complements allowed). The fixed JSON gives all paths and exact fractions. No optimizer is needed. At v=2.3, T=.3449351811364343 and static E=.05813350992440116 > L+I=.057833. Thus this is nontrivial relative to the static envelope. Compared with LXI's separate threshold-support result, the allowable current D is 1000 times larger. If this current cross-omission budget holds at T(2.3), it persists thereafter; over [T(2.3),T(2.304)] the strict conditional loss is at least 57595810986592605975581/2987807961730568879032444880000 = 1.927694541426703e-8. This is NOT unconditional global integral credit. The D=.0015 query was attempted but not certified. All other outer parameter families remain unverified.

## 3. Refined cut-independent uniform integration
Use LXI's finite inequalities with f=deg_H/n, g=deg_live/n, m=1-deg_J/n, mu=1-2T, h=e(H)/n^2, ell=e(live)/n^2, V=Var(f). For any vertex m>=m0, the smaller root of (ell-2h*m)^2=V*m*(1-m), and R0=ell+2*m0*(h-ell). The necessary inequalities are ell<=mu*(1-mu) and

    (R0-2h*mu)_+^2 <= V*[mu*(1-mu)-R0-2*m0*(T-h)],

with nonnegative bracket. These remain valid for a fractionally thinned live graph: replace each live edge's credit by a common factor in [0,1], and use its weighted degree g. The vertex-cover proof, live-edge disjointness and f-g>=0 are unchanged. Thus rejection of a candidate real ell also rejects all larger attainable live densities, by thinning. This justifies the integer bisection without relying on numerical monotonicity of the relaxed predicate.

For finite sigma>=.041073, h<=.198190 (outward rounded upper root); h<=.1945 is handled by the static prefix cap (loss 413875643583/250000000000000). For remaining h, partition into 1845 cells of width <=2e-6. In each use 4000 capacity cells in v in [1,2], each split into four equal v subcells for lower integration. Use the left endpoint of the capacity cell for upper mu, B=mu(1-mu) and lower T. Use upper h and V and lower h for the indicated positive corrections in m0 and R0. Each subcell uses separately floored time width and right-endpoint E. All edge and vertex scalars are integer units 1e-9; accumulate products exactly in units 1e-18 (no per-summand product flooring). Prefix loss is included. Integer square roots are corrected in both directions to their exact ceiling. The largest fourth-degree intermediate is O(R^4) within signed 128-bit range for R=1e9; the complete certificate was rerun with GCC undefined-behavior sanitizer, with no diagnostic. The exact grid is independently regenerated by replay_integral.py.

Executed full result (including sanitizer replay): 1845 density cells, 4000 capacity cells, 16000 integration subcells per density cell. Minimal loss numerator 1649760859662366 in units 1e-18, at h_lower=.196582. Using pi<355/113 (Machin bracket) gives

    U=7411771784287228963/169500000000000000000
     =0.043727267163936455...
    B_lower-U=4586247020537/169500000000000000000 > 0.

For a sequence with limiting sigma>=.041074, eventually sigma>=.041073, so C(s)<=U for every s>=.041074 by the established approximation/transfer. The 0.000001 slack avoids any finite-to-limit boundary assumption. This improves LXI's .04115 threshold by .000076. The uniform integral uses the old LXI inequality, finer rational grids, and subcell integration; it is not evidence of a new structural theorem on small defects. Earlier coarse attempts at .041 and .0405 failed; .041075 on the 4000 single-cell grid failed but succeeded on the 16000 subcell grid. No exclusion for all 0<sigma<.041074 is claimed.

## 4. Additional joint moment attempt
For lambda>=0, set F_lambda=f+lambda*g and P=min(ell,E f^2). Since E(fg)<=ell and g^2<=fg, Var(F_lambda)<=V+2lambda(P-4h*ell)+lambda^2(P-4ell^2). Every current nonneighbor set covers the live graph, so its F_lambda integral is at least (1+lambda)*ell; Cauchy-Schwarz yields a new lower bound on every m. Also Cov(F_lambda,m)>=R0+lambda*ell-(2h+2lambda*ell)*mu. These are valid but the tested lambda=1,2,4 grid in joint_integral.py did not produce a meaningful additional integral improvement. No improved threshold is credited to this attempt.

## 5. Reproduction and remaining work
Run `python3 -S replay_support.py` and `python3 -S replay_integral.py`. Both require only Python standard library plus a C++17 compiler for the integral. The included fixed support tree and grid are replayed exactly; exploration scripts are separate. To regenerate the tree use `python3 support_cover.py .2447 .000833 .001 .057 .344935`; the result is written to support_cover.json. No full arbitrary-positive-defect certificate or full outer-parameter cover has been proved. Next target: cover nontrivial time bins uniformly over initial/current cut budgets and use new structural restrictions for the small-defect near-biclique regime, rather than relying on increasingly fine integration alone.