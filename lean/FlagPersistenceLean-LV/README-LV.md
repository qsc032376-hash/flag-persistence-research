# LV — Fractional survival penalty and certified local separation

Scope: arbitrary finite triangle-free prefix H and any suffix J. The new inequalities hold for any graph J with a specified set of live (nontriangular) edges. No new uniform global integral bound is asserted. The LII constant remains a previously reported bound, not fully replayed in this phase. No Lean kernel verification.

## 1. Fractional survival penalty
Let U,W be disjoint nonempty vertex subsets of masses u,w (counts divided by n). Let l and d be the live and missing cross masses between U,W (edge counts divided by n^2). Define M_U=u^2-2e_J(U)/n^2. Then
 w M_U >= u*l^2/(l+d), with 0/0 defined as 0.
Proof. Write k(v)=d_{J[U]}(v)/n, and for each z in W let a(z),b(z) be live and missing degrees into U divided by n. For each live vz, all internal U-neighbors of v are missing from z, so k(v)<=b(z). Sum over live edges, with vertex integrals understood as sums divided by n. Then
 integral_U l_W(v)*k(v) <= integral_W a(z)b(z).
Since l_W(v)<=w and u-k(v)>=0,
 w M_U >= integral_U l_W(v)(u-k(v)) >= integral_W a(z)(u-b(z)).
Disjointness of live and missing neighbors gives a+b<=u, hence a(u-b)>=u*a^2/(a+b). Indeed multiply by a+b and simplify to a*b*(u-a-b)>=0. The weighted Cauchy-Schwarz inequality gives integral a^2/(a+b)>=l^2/(l+d); zero-denominator terms are omitted. This proves the claim, with the diagonal included in M_U so no finite correction is required.

Compared with XLVIII's bound w M_U>=u(l-d)+d^2/w, the new RHS exceeds the old by
 d^2*(u/(l+d)-1/w)>=0,
because l+d<=uw. It is strictly stronger when d>0 and l+d<uw. The same argument applies to W=the entire opposite side or any subset. Several W estimates bound the SAME missing budget, so take their maximum, not their sum. For alpha in [0,1], the perspective has tangent l^2/(l+d)>=(2alpha-alpha^2)l-alpha^2 d, by a square. This yields a family of rational linear inequalities. No requirement that U or W be good supports.

## 2. Joint relaxation
Use LIV's nine extreme affine coupling forms, but remove XLVIII's internal R and S penalties: remove +A0 from q1, +B0 from q2, +A0 from k1, +B0 from k2. Here A0=r/(2y),B0=s/(2x); all remaining terms in LIV's master follow from the independently proved RX/SY bounds, the cross edge count, and trivial internal capacities r^2/2,s^2/2. For d,l feasible in LIII's shared simplex polytope introduce t<=F_ij(d,l) for all nine modified forms. Introduce p_R,p_S>=0. For each R penalty take W=Y,S,B, and for each S penalty take W=X,R,A. Require p_R and p_S to dominate the corresponding fractional penalty (u/(2w))*l^2/(l+d). Then T<=t-p_R-p_S in the upper-envelope sense: more precisely actual graph permits t equal to the minimum of modified forms and p_R,p_S equal to the largest respective fractional penalties, so its T is no greater than the maximum of t-p_R-p_S. The new exact perspective relaxation dominates LIV's quadratic relaxation by section 1. For computation replace each fractional penalty by its tangents at alpha=j/8, j=1..8, retaining zero via nonnegativity; this finite tangent relaxation need not dominate the old exact quadratic one everywhere. Their minimum is always valid.

The finite LP dual has nine nonnegative form weights summing to one, six shared constraint prices, and a nonnegative weight on each of the 24 tangents per side with sum at most one on each side. Combine forms with the indicated weights, subtract the weighted tangents and subtract the shared constraint left sides multiplied by their prices; add their right sides multiplied by the prices. Maximize separately over d_i+l_i<=m_i: the contribution is m_i times max(0, coefficient of d_i, coefficient of l_i). This is a valid exact upper bound for any such weights, not just optimizer outputs. For a nonempty LP it is also the exact dual optimum by linear programming strong duality. The cap on tangent-weight sums follows from p_R,p_S>=0 and objective coefficient -1.

## 3. Interval certification
Use LIV's interval coefficients and upper areas. The tangent coefficient h=u/(2w) can be replaced by a nonnegative lower bound h_low: the actual penalty is nonnegative and >=h_low times the perspective, which in turn is >=h_low times any tangent, including when the tangent is negative. For R,Y use r_low/(2y_high); for R,S use r_low/(2s_high); for R,B use r_low/(2(1-a_low)); analogous on the other side. If opposite upper mass vanishes the corresponding live and missing masses vanish and the tangent is zero. Retain all six shared constraints. All evaluated prices are rational and independently checked, with no floating-point solver dependency in replay.

## 4. Actual executed results
C++ verifier enumerated all nonempty labeled triangle-free H on n=3..5 and those on n=6 with >=6 edges, every suffix subset, and nontrivial cut modulo side exchange. On both nonempty good supports, check R,Y; S,X; R,S; S,R; R,B; S,A whenever both subset sizes positive. Cumulative 2768 graphs, 1024494 suffix states, 31070778 cuts, 5150120 nonempty block checks. All integer inequalities and the five tangents alpha=0,1/4,1/2,3/4,1 (for positive l+d) passed. 193200 cut states have strict gain on at least one old penalty; 79200 individual such old-penalty blocks have positive l and strict gain. 60750 cut states have positive live mass on the bad-bad block. Counts are not exact full Q* computations.

Exploratory SciPy LP with seed 20261207 attempted 900 support/time tuples; 701 feasible comparisons, 141 exact point separations (old feasible quadratic values exceed new certified tangent-LP bounds), no crossing of the static time threshold in this initial screen. Max observed strict point separation .002272982920268094. Refined five promising support tuples over 56 time choices v=2.2,2.22,...,3.3 and seven gaps yielded 1599 feasible comparisons and 10 exact threshold crossings. Exact evaluation, not solver tolerances, determined those crossings.

Certified example: a=.46,x=.43,y=.14,D=.009, internal-live bound I=.001, gap=.005, v0=2.5, v1=2.50005. At center L=E(v0)-I-gap=17477/420500. Old full nine-endpoint quadratic relaxation has rational feasible value 12571633321833/34877766980000=.3604483431821185 (old vector in certificate.json). New tangent dual point upper .35888106327260405. Static time threshold T(v0)=605/1682=.35969084423305586 lies strictly between. This separates from the entire old nine-endpoint quadratic relaxation for this fixed center, not from every other earlier independent bound.

For the whole closed box a in [.4598,.4602], x in [.4298,.4302], y in [.1398,.1402], with D=.009 and weaker L=E(v1)-I-gap, new exact dual upper
83093724343600593326067580679692953903/231240486954410698827494000000000000000
=.3593389956836694 < T(v0) by .00035184854938649873. By monotonicity of the inherited envelope parameterization, this excludes every such support tuple and v in [v0,v1] with density >=T(v), cross live >=E(v)-I-gap, current cross omissions <=D. Total live exclusion follows if original internal live mass <=I. This is a local uniform exclusion, not a global integrated deficit. The half-width .0004 box was not certified by this single candidate search.

Independent replay executed with python -S, standard library only, validates all multipliers, the exact box bound and old feasible witness. Also independently replayed LIV's 22 leaf bounds and 43-node complete cover in JavaScript BigInt rational arithmetic, reproducing its maximum fraction exactly (this does not replay LII's global searches).

## 5. Reproduction and limitations
g++ -O3 -std=c++17 verify.cpp -o verify && ./verify
python3 -S replay.py
The committed certificate suffices for exact replay. The exploratory LP code is included for reproducibility; it uses SciPy only to propose dual prices and primal witnesses. No full global coverage, no updated global constant, no changes to collaborator branches, no paper update or formal Lean check. Next: integrate tangent-LP bounds into a uniform support-box search, and investigate weighted combinations of opposite neighborhoods before taking the maximum.
