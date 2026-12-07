# LII — Exact block-capacity projection and fractional-knapsack dual

Scope: arbitrary finite triangle-free H, any suffix state J, surviving original edges. Finite inequalities are unconditional; the leading upper bound uses XLVI cut repair, the previously imported Gruslys–Letzter static envelope and Junqi's asymptotic transfer. No Lean kernel check or peer review. The asymptotic equality remains open.

Theorem: C* <= 1/48 + pi/128 - 2118657/125000000000 = .045360076683503586... . The subtraction is 16949256/10^12, improving LI by 6304887/10^12.

## 1. Exact projection of the four-rectangle live-count relaxation

Use notation of LI. Let p0=xy-d0, p1=ry-d1, p2=xs-d2, p3=rs-d3 denote present cross capacities. Let b1=d1+d3 and b2=d2+d3. Each live count l_i lies in [0,p_i] and the two bad-support constraints are l1+l3<=b1, l2+l3<=b2. The maximum total live mass in this relaxation, for fixed d_i and support masses, is exactly
 p0+min(b1+b2,p1+b2,p2+b1,p1+p2+p3).
Proof: all four are upper bounds by summing the indicated constraints. If b1<=p1 or b2<=p2, taking l3=0 and l_i=min(b_i,p_i) for i=1,2 reaches the minimum. If both b1>p1 and b2>p2, choose l1=p1,l2=p2,l3=min(p3,b1-p1,b2-p2), attaining the minimum. In every case l0=p0. All variables are nonnegative; the argument also holds with integer counts. Hence actual Lc satisfies all four bounds
 Lc <= xy-d0+d1+d2+2d3,
 Lc <= a*y-d0-d1+d2+d3,
 Lc <= b*x-d0-d2+d1+d3,
 Lc <= ab-D.
Only the first was used in LI. These inequalities are exact for the stated linear relaxation, not sufficient for realization by a graph.

For arbitrary real weights w1,w2,w3, maximize w1*l1+w2*l2+w3*l3 in the same relaxation. For fixed z=l3 in [0,min(p3,b1,b2)], choose l_i=min(p_i,b_i-z) if w_i>=0 and zero otherwise. The weighted maximum is therefore the maximum of
 (w1)_+ min(p1,b1-z)+(w2)_+ min(p2,b2-z)+w3*z
 at the two interval endpoints and the two clipped breakpoints b1-p1,b2-p2. Proof: on each intervening subinterval this is affine. This is a closed-form exact linear optimization of the relaxed live variables, including signed weights. The numerical global implementation below does NOT yet use the three additional projected inequalities or the weighted elimination; it uses a simpler complementary improvement, the individual missing capacities.

## 2. Exact missing-mass knapsack support function

For any valid LI master T<=base-K*Lc+sum C_i*d_i-P, with P=d1^2/(2y^2)+d2^2/(2x^2), add the LI support multiplier eta>=0 and quadratic tangents theta1,theta2>=0. With Lc>=L obtain
 T <= base-K*L+eta*(xy-L)+(theta1^2*y^2+theta2^2*x^2)/2 + sum w_i*d_i,
 w=(C0-eta,C1+eta-theta1,C2+eta-theta2,C3+2eta).
Unlike LI do not replace the last sum by D0*max(0,w_i). Instead, use
 0<=d_i<=m_i, sum d_i<=D0,
 m=(xy,ry,xs,rs).
Maximization of sum w_i*d_i over this polytope is exact fractional knapsack: sort positive w_i in descending order, greedily allocate min(remaining budget,m_i), ignore nonpositive weights. Exchange proof: moving mass from a smaller weight to an unsaturated larger weight cannot decrease the objective, and removing negative-weight mass cannot decrease it. The resulting value is also min_{lambda>=0} [lambda*D0+sum m_i*(w_i-lambda)_+] (the exchange threshold provides equality). This proves domination of LI's simple maximum for identical weights and parameters. Strictness holds, for example, if a unique positive largest coefficient has m_i<D0 and the other coefficients are strictly smaller. The improvement is essential when the dominant block is very small. This is exact for the missing allocation relaxation, not exact for T or Q*.

## 3. Rigorous numerical implementation

Keep LI's old checks, followed by the new block-capacity check. In a closed box use upper r=max(0,au-xl), upper s=max(0,1-al-yl), upper x=xu,y=yu. Round all four product capacities upward and clip by D0. Use the two coefficient families from LI sections 1–2, including L's surplus family, with tau in {0,1/4,1/2,3/4,1}. C0<=K-1, C1<=max(K/2+c-1-tau*B0,K-1), C2<=K+c'-1+tau*B0*(r/x) (new) or K+c'-1+tau*B0 (old), C3<=3K/2-1 (new) or 3K/2-1+tau*B0 (old). Here B0=s/(2x), c=x/y and c'=y/x.

The joint use of K_lower is safe even though K also occurs positively in the coefficients: for fixed d the combined expression -K*L+sum C_i(K)*d_i is nonincreasing in K, because each coefficient is nondecreasing with slope at most 3/2 (the maximum of the two affine terms in C1 is 1-Lipschitz), sum d_i<=D0 and L>2D0. Other coefficients (B0, ratios) are bounded separately in the appropriate direction. Therefore first jointly replace K by its lower bound, THEN round each positive contribution upward. Evaluate base with lower x,y, support area with upper x,y. Use exact integer scale R=10^9, ceil capacity products, ceil positive terms, and floor subtractions, including signed eta*(xy-L) rounded upward. Greedy multiplication uses 128-bit products. The square tangent numerator is divided by 2R^3 using 128-bit denominator (not 64-bit). In executed grids e<=.007R, theta1<=min(100R,ceil(e R^2/yu^2)) and theta2=0, so theta1*yu<=sqrt(100e R^3)+R< R^2+R, keeping the squared numerator within signed 128-bit range. Parameter choices for eta and theta are heuristic, but every choice provides a valid certificate. Only completed successful boxes are credited.

## 4. Actual global certificate runs

All use 64 split cells and v grid step .020 on [2.2,3.3]. Prefix repair and early loss exactly as LI. Areas below are floored in units of 10^-12. Nine runs used in global coverage:
delta | I upper | successful bins | boxes including failures | area floor
.005 | .000753557 |22|30518640|19244622
.0053|.000832819|15|29825763|9066782
.00545|.000873884|12|29656597|4899758
.0056|.000915913|8|28112382|2226853
.00565|.000930138|6|27268476|1606012
.0057|.000944472|6|26826340|927145
.005725|.000951679|5|27070025|880696
.00575|.000958913|4|26379916|474082
.0058|.000973464|3|26461119|345485

The .00465 run (28 bins, 30831180 boxes, area floor 30108250) is an additional completed trial. At .00585 there are two positive bins but the existing density subdivision does not certify coverage through that endpoint. Initial global check failed due to wide intermediate density intervals; added .00545,.00565,.005725 and reran the exact checker. No failed case is credited.

Let actual prefix deficit d=1/4-h. Use disjoint prefix loss d^2/2, early loss on [t(1),t(1.03)] (300 rational right endpoint rectangles), and late loss on [t(2.2),t(3.3)]. At d=.0058 the early lower numerator is 129256. Target A=.0058^2/2+129256/10^12=2118657/125000000000. For each interval ending at the next delta above, use its uniform late loss plus prefix and early lower losses at the previous delta. For d<=.005 use just late, and d>.0058 use prefix+early at .0058. The exact checker verified all nine intermediate/lower cases and final case. Minimum bound equals A. Apply the inherited static envelope integral and uniform finite errors; then the homological transfer gives the same leading bound for arbitrary fields.

## 5. Finite checks

Actual JavaScript enumeration: all nonempty labeled triangle-free graphs on n=3..5, all suffix subsets, all nontrivial cuts modulo swapping. 433 graphs, 42734 states, 636218 cuts, 25949 with both supports nonempty. Check the four projection inequalities, exact minimum formula against direct integer enumeration of l3, and weighted four-breakpoint formula for weights in {0,1,2,3}^3, 1660736 comparisons. All passed. 13038 support states strictly improve the LI support-area-only bound (maximum improvement 3 edges). This is a comparison of the projection, not the complete optimized LI density certificate. No general-n proof by enumeration is claimed.

## 6. Reproduction

g++ -O3 -std=c++17 box.cpp -o box
for d in .005 .0053 .00545 .0056 .00565 .0057 .005725 .00575 .0058; do python3 certify.py "$d" 64 20; done
python3 global_check.py
node verify.js

The exact integration checker uses the recorded late lower numerators, so rerun the nine searches for independent reproduction. No external novelty claim, no Lean certification, no changes to collaborators' branches, and no update to the PDF. The complete asymptotic equality is still open.
