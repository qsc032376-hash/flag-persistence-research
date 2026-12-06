# XCIV continuation V — fixed-total-mass transfer and uniform-lift deficit

## Scope

The objective is Q, the sum of the numbers of live original prefix edges after every edge insertion, where a live edge is contained in no triangle. The prefix is a triangle-free graph H and every missing edge is subsequently inserted in an arbitrary order. We prove new results about a restricted but realizable class of block lifts of a finite order. They are lower constructions for the unrestricted objective, not upper bounds on it. In particular neither selective symmetrization for all graphs nor the full persistence conjecture is proved here. All statements about the asymptotic constant C below refer to this prefix-only Q model.

## 1. Fractional activation path formula

Let the base graph have k>=3 vertices. Fix its prefix H and an ordering of the remaining base pairs. Replace each vertex i by an independent class of size approximately N w_i, where w_i>=0. For now assume all weights positive. Complete the cross-class prefix first. For every suffix pair f=ij, insert all its cross edges in a single block. Insert edges within classes last. All original edges are dead at the end of the cross-class blocks.

Let L_f be the original base edges still live after the entire base event f; let X_f and Y_f be the sets of other endpoints of original edges killed by f that are incident to i and j, respectively. These lists depend only on H and the base order, not positive weights. Set h=sum_{ij in H} w_i w_j, ell_f=sum_{ij in L_f} w_i w_j, A_f=sum_{z in X_f} w_z, B_f=sum_{z in Y_f} w_z. For any monotone continuous path (s,t) from (0,0) to (1,1) giving the activated fractions of i and j, put c_f=int (1-s) d(st), d_f=int (1-t) d(st). Both are in [0,1/2]. A row or column can be activated and the corresponding available rectangle immediately saturated. Edges killed in the base event die on the first insertion incident to their corresponding endpoint copy. Edges in L_f remain live throughout the block. Consequently the limiting normalized Q of the lift is

    P(w) = h^2/2 + sum_f [w_i w_j ell_f + c_f A_f w_i^2 w_j + d_f B_f w_i w_j^2].

All coefficients are nonnegative, and P is homogeneous of degree 4. The fixed path formula also applies at zero weights as a lower bound, by deleting zero-mass classes and skipping their events: deletion cannot destroy an originally live edge, but may resurrect edges, so equality need not hold at the boundary.

For completeness the optimal block extra in physical coordinates a,b is I=int [A(a-x)+B(b-y)] d(xy). Integration by parts turns this into int xy(A dx+B dy). The difference for two monotone paths follows from integrating the curl By-Ax over the regions between them. A path along Ax=By, followed by the necessary boundary segment, maximizes this integral: below this path the curl is nonpositive, above it nonnegative, so replacing either excursion by the balanced path never loses score. For Aa<=Bb the fractional path is t=r s (r=Aa/(Bb)), then s=1. Its integrals are c=r/3 and d=1/2-r^2/6; reflect for Aa>=Bb. Thus I=B a b^2/2+A^2 a^3/(6B) in the first case and A a^2 b/2+B^2 b^3/(6A) in the second. Cases of zero coefficients are interpreted by continuity (I=0 if both vanish). This rederives the previous block result in the continuum setting.

## 2. Fixed-total-mass theorem

Let u,v be a nonadjacent pair in H. Freeze all other weights, and freeze the fractional paths for every suffix block other than uv. Put w_u=x, w_v=M-x. Then the score with the uv block optimized is G(x)=P_3(x)+I(x,M-x;A,B), where P_3 is a polynomial of degree at most three and A,B are constant. Proof: the prefix h is affine in x before squaring because uv is not a prefix edge. In a product w_i w_j ell_f, at most three factors counted with multiplicity are in {u,v}, since each original edge contains at most one of them. In a death term the same assertion holds: w_i^2 w_j A_f corresponds to the endpoints of f and an original edge incident to i, so at most three factors can be in {u,v}. If f=uv the killed-neighbor lists omit u and v, so A,B are constant. This proves the claim. At x=0,M the polynomial is a conservative construction score, not necessarily the actual score of the collapsed graph, as noted above.

For A+B>0 the switch is x*=BM/(A+B). Each piece is cubic or lower degree. The maximum of the formula is attained at an endpoint, the switch, or a derivative root in one of the two pieces (at most seven candidate locations, ignoring identically constant pieces whose endpoints suffice). Quadratic radicals suffice for the exact symbolic solution. The code uses floating approximations to derivative roots only to select rational witness locations; each reported gain is computed with Fraction exactly. It does not assert exact algebraic maxima or exact nonexistence of positive gains from a finite set of rational tests. The endpoint values themselves are computed exactly.

A useful stationarity obstruction follows from the derivative conditions G'=0 and G''<=0 at an interior maximum. The extra I is C^2 at the switch for positive A,B, with I''(x*)=M(A-B)^2/(A+B)>=0. Therefore an interior candidate at the switch must have P_3''(x*)<=-M(A-B)^2/(A+B). This is a necessary local condition for the unrestricted optimum as well if its score is achieved by this block lift and paths are held as in the construction; it is not a general condition on arbitrary interleaved schedules.

Extension: for an independent set S of classes, keep total weight on S fixed and freeze paths outside blocks with both ends in S. The resulting objective is a cubic polynomial in the S weights plus the sum of I(w_i,w_j;A_ij,B_ij) over pairs in S. The proof is the same count of occurrences of S in each monomial; killed-neighbor coefficients in an S-S block are constant. The hyperplanes A_ij w_i=B_ij w_j divide the simplex into regions on each of which the objective is cubic. Unlike the two-dimensional transfer (one scalar variable), this multivariate optimization is not solved here.

## 3. Exact finite uniform-lift deficit

For a base graph of n>=3 vertices with all weights 1, write Q for its exact finite prefix-only score. At a suffix event f let A_f and B_f be the integer numbers of original edges killed at its two endpoints, m_f=min(A_f,B_f), M_f=max(A_f,B_f). Every original edge dies exactly once, so sum_f(A_f+B_f)=h, where h=|E(H)|. At unit weights the optimal within-block extra is M_f/2 + m_f^2/(6M_f), interpreted as zero if M_f=0. The prefix term h^2/2 differs from the exact finite prefix contribution by h/2. Therefore the limiting unnormalized block-lift value P satisfies the exact identity

    Q-P = sum_{f:M_f>0} [m_f/2 - m_f^2/(6M_f)].

The deficit is nonnegative and at most h/6: for 0<=m<=M, m/2-m^2/(6M)<=(m+M)/6 is equivalent to (M-m)^2>=0. It vanishes precisely if no event kills original edges at both endpoints. At uniform normalized weights, the realizability of the lift proves

    Q/n^4 <= C + h/(6 n^4) <= C+1/(24n^2).

This strengthens the elementary finite-to-asymptotic comparison Q/n^4 <= C+1/(8n^2). It does NOT give an upper bound on C in terms of a finite optimum. No new numerical global constant is claimed.

### Explicit rounding control

For positive integer class sizes a,b, round the continuous activated counts up to integer counts along the fixed path. Insert new rectangles as counts increase, activating any zero-edge rows/columns only when they actually receive an edge. For the kth edge in a block, choose any path point where xy=k (or the first point if a constant-product segment is involved). The rounded rectangle has capacity at least k, so the kth edge is inserted no later in the rounded path. At that event the numbers activated are no greater than ceil(x),ceil(y). Therefore its live-edge reward is at least ell+A(a-x)+B(b-y)-(A+B). To compare to the integral on [k-1,k], apply the same argument at a path point of product s in that interval: the rounded integer capacity is at least ceil(s)=k, except at interval endpoints of measure zero. Summing gives finite Q >= P+h/2 - sum_f a_f b_f(A_f+B_f), with h now the number of prefix edges and P evaluated at integer weights. The sum is <= N^3 for total size N, since A+B<=2N and sum_f ab<=N^2/2. After uniform rescaling this error is O(1/N), and proves realizability of the continuous path value; boundary values are obtained as lower limits by continuity or deletion. A matching Riemann estimate for this construction follows by bounding the over/under-rounding of the two activation counts; only the lower bound is needed for the certificates. For positive weights scaled by a common integer, the normalized reward tends to the path integral: the rounded staircase converges in the activated coordinates, and the product-weighted integrals converge (or directly use the finite block sum and its Riemann interpretation).

## 4. Actual computations

`transfer.py` uses the exact suffix-mask optimizer from phase 91 to choose one maximizing finite base order per graph, then optimizes within each block at uniform weights. The atlas inputs consist of 88 connected triangle-free graphs on 3--7 vertices and the supplied 267 eight-vertex graphs. For the 340 non-complete-bipartite graphs, 5,199 unequal-neighborhood nonadjacent pairs are tested. 27,927 rational candidates are evaluated exactly. All 340 have a strict improving witness for the fixed-mass construction, compared to that order's uniform continuous block-lift score, not to the true unrestricted optimum of the blow-up. 336 have a positive endpoint value in the formula; the remaining four (EhEG, EhUg, FlhWo, GlhWtK) have positive interior witnesses. There are 2,526 pairs with strictly positive rational interior witnesses and nonpositive formula endpoint gains. This does not exclude improved endpoint schedules that resurrect edges or use a different order. Endpoint scores are only certified lower bounds. For example EhEG is the six-cycle. With base suffix (03,14,25,02,13,04,15,24,35), the pair (1,3) and total mass 2 has G(x)=81/2+10x/3-3x^2+x^3/2, baseline G(1)=124/3. At x=2/3 the gain is 11/54, while G(0)-G(1)=-5/6 and G(2)-G(1)=-13/6. The curve has G''=-6+3x, so it is strictly concave on (0,2), disproving a universal convexity claim for this frozen-path formula.

`check.py` independently builds expanded graphs and simulates their live-edge counts after each inserted edge. It checks 180 uniform-lift identities and 540 rounded positive-integer lifts, totaling 56,697 real suffix events. All assertions pass. The 8-vertex graph6 list is taken from prior exhaustive generation, not independently regenerated. There is no Lean certification or external review. All computational counts pertain to this turn's actual runs. No arbitrary-size ascent theorem, unrestricted cross-block reduction, global conjecture solution, or global upper-bound improvement is claimed.

## Reproduction

Python 3 with NetworkX and a C++17 compiler:

    g++ -O3 -shared -fPIC -std=c++17 exact.cpp -o exact.so
    python transfer.py
    python check.py

Data: `graphs.csv`, `transfers.csv`, `rounding.csv`, `verification.txt`, `rounding_verification.txt`.
