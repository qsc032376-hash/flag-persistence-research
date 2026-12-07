# LIII — Joint live/missing simplex dual and exact concave relaxation

Scope: arbitrary finite triangle-free prefix H and any suffix graph J. Count only original edges of H that are nontriangular in J. The new finite theorem is unconditional. This phase does NOT update the global leading constant; the previously reported LII bound is retained pending full reproduction of its inherited certificate. No Lean kernel check or peer review.

## 1. Bilateral unsimplified master

Use XLVIII–LII notation: A,B are a cut, X,Y the good supports defined by live cross degree strictly exceeding missing cross degree, R=A minus X, S=B minus Y. Their masses are x,y,r,s, with x,y>0. All vertex masses are divided by n and edge counts by n^2. The four cross blocks are XY, RY, XS, RS. Their areas are m=(xy,ry,xs,rs); live and missing counts are l_i,d_i. Let A0=r/(2y), B0=s/(2x), K=2(A0+B0), c=x/y, c'=y/x and base=(1-x^2-y^2)/2.

Choose 0<=gamma1<=beta1<=c and 0<=gamma2<=beta2<=c'. In each side combine the original RX (respectively SY) bound with its XLIX coupling and LI full coupling bounds using weights 1-beta1/c, (beta1-gamma1)/c, gamma1/c and the symmetric weights. These are nonnegative and sum to one. Relative to the unsimplified XLVIII master, the resulting correction is
 -beta1*l1-beta2*l2-(gamma1+gamma2)*l3
 +(beta1*r/x+beta2*s/y)*d0+gamma2*s/y*d1+gamma1*r/x*d2+(beta1+beta2)*d3.
This follows by subtracting the original RX bound from each of its coupling variants and multiplying by the indicated weights; add the symmetric SY correction. In particular no restriction on beta1+beta2 relative to K is needed, since the live variables are retained.

Consequently
 T=e(J)/n^2 <= base + sum(q_i*d_i-k_i*l_i) - d1^2/(2y^2)-d2^2/(2x^2),
 q=(-1+beta1*r/x+beta2*s/y, c+A0-1+gamma2*s/y, c'+B0-1+gamma1*r/x, -1+beta1+beta2),
 k=(K,A0+beta1,B0+beta2,gamma1+gamma2).
All terms are valid for finite graphs, using the diagonal-inclusive upper bounds in XLVIII. No new asymptotic error is introduced.

## 2. Full joint relaxation

If L is a lower bound on total live cross mass and D0 an upper bound on total current missing cross mass, the following are necessary:
 d_i,l_i>=0, d_i+l_i<=m_i,
 sum d_i<=D0, sum l_i>=L,
 l1+l3<=d1+d3, l2+l3<=d2+d3.
Additionally the good-support conditions give
 l0+l2>=d0+d2, l0+l1>=d0+d1
 (strict for actual nonempty good sets, weakened to non-strict for the relaxation). This follows by summing the strict per-vertex degree inequalities on X and Y. These constraints may be retained, although the exploratory sample found no objective gain from the last two. This eight-variable compact polytope is a relaxation; its points need not be realized by graphs.

## 3. Exact joint simplex dual

For any nonnegative multipliers w,v,u1,u2,g1,g2 and theta1,theta2 set
 U=(0,u1,u2,u1+u2), G=(g1+g2,g2,g1,0), theta=(0,theta1,theta2,0).
Then
 T <= base +(theta1^2*y^2+theta2^2*x^2)/2+w*D0-v*L
      +sum_i m_i*max(0,q_i-theta_i-w+U_i-G_i,v-k_i-U_i+G_i).
Proof: linearize each negative square by its upper tangent: -d1^2/(2y^2)<=-theta1*d1+theta1^2*y^2/2, similarly d2. Add nonnegative slack terms w(D0-sum d), v(sum l-L), u1(d1+d3-l1-l3), u2(d2+d3-l2-l3), g1(l0+l2-d0-d2), g2(l0+l1-d0-d1). The remaining objective separates into four two-variable simplices d_i,l_i>=0, d_i+l_i<=m_i. The exact maximum of a linear form on such a simplex is its area times the largest of zero and the two coefficients. QED.

For a nonempty joint polytope, the infimum of this expression over all eight nonnegative multipliers equals the exact maximum of the concave quadratic relaxation in section 2, for fixed support masses and fixed beta,gamma. Proof: choose a maximizing point (compactness), and theta1=d1*/y^2, theta2=d2*/x^2. The tangent affine objective is maximized at that same point: along the feasible segment to any other point the directional derivative at the maximizer is nonpositive. The tangent value agrees with the quadratic value there. Linear programming strong duality applied to that tangent LP gives nonnegative multipliers for the six shared constraints and the four simplex capacity constraints. Eliminating the latter yields precisely the displayed simplex maximum, hence equality. Conversely every set of multipliers is an upper bound by the previous argument. This is an exact optimization theorem for the relaxation, not for the graph problem or Q*. A rational candidate dual can be evaluated exactly without trusting the solver's claim of optimality.

The formula generalizes the LII fractional knapsack: instead of optimizing missing weights after separately bounding live weights, it keeps the shared capacity d_i+l_i<=m_i in the objective itself. There is no double use of a block's area.

## 4. Strict rational separation, including the quadratic penalty

Set a=27/50, x=41/100, y=1/20, D0=1/125, L=3/100. Thus r=13/100,s=41/100. Choose beta1=23/10, gamma1=1/2, beta2=gamma2=0 (LI's full coupling at tau=1). Then
 m=(41/2000,13/2000,1681/10000,533/10000),
 q=(-111/410,17/2,-9/41,13/10),
 k=(18/5,18/5,1/2,1/2),
 base=4147/10000.
The LI master after eliminating live variables, with the same coupling parameters, has C=(-111/410,17/2,1181/410,22/5). Its LII missing-allocation relaxation retains the capacities and first projected live inequality. The allocation d=(0,13/2000,0,3/2000) is feasible in that relaxation. Its linear value is 7371/20000=.36855; subtracting both quadratic penalties gives 3601/10000=.3601. These are feasible objective values of the old relaxation, NOT scores of real graphs or lower bounds on Q*.

For the new joint dual take w=129/20,v=113/20,u1=0,u2=103/20,g1=g2=theta1=theta2=0. Exact evaluation gives 7043/20000=.35215, an upper bound even with the quadratic penalties dropped. Thus the old quadratic relaxation exceeds the new quadratic relaxation by at least 159/20000=.00795 at this parameter point. The linear comparison gap is 41/2500=.0164. This is a separation between two relaxations with the specified coupling parameters; it is not a claim against every optimized LII certificate or a uniform bound for all prefixes.

## 5. Executed experiments

The Python SciPy exploratory run (fixed seed 20261207) generated 2400 rational parameter tuples and compared 1871 feasible instances of the linear old LII allocation relaxation and the full joint LP. For each strict separation the old float candidate was converted to rational coordinates and all old constraints were checked exactly; the new proposed multipliers were converted to nonnegative rationals and the simplex formula evaluated with exact fractions. 58 exact strict separations resulted. The strongest linear gap was 41/2500. The explicit witness in section 4 independently certifies a strict gap even retaining the squares. The LP with the extra two good-support inequalities did not improve the floating-point optimal objective in this sample.

A separate seed-442 exploratory experiment generated 4500 candidate tuples targeted to late static-envelope parameters v in [2.2,3.3] and joint defect budget .007. 3800 comparisons had both LPs feasible; no strict crossing from an old value above the static time density to a new value below that density was found. This is a negative screening result only, not a proof of no crossing. No new uniform global area certificate was computed or claimed.

Node integer verification independently enumerated every nonempty labeled triangle-free H on n=3..5, every suffix subset and every nontrivial cut modulo exchange. Checked all joint constraints, the bilateral master with beta1=c/2,beta2=c'/2,gamma_i=beta_i/2, and the simplex dual for eight rational multiplier/tangent choices. Cumulative:
n graphs states cuts nonempty_support_cases dual_checks
3 6 18 54 9 72
4 46 590 4058 334 2672
5 433 42734 636218 25949 207592
All assertions passed. These are finite state inequalities, not Q* optimizations.

## 6. Reproduction and next target

python3 witness.py (standard library only, exact separation)
node verify.js (integer checks)
python3 experiment.py (SciPy proposes witnesses, exact rational verification)
python3 critical.py (negative exploratory screening; depends on experiment.py)

Next use the exact joint dual over closed support boxes with rigorous coefficient intervals and adaptive price selection. Full global coverage requires uniform certified integration, not pointwise LP sampling. No new global upper bound, no Lean kernel certification, no claim of external novelty or completion of the asymptotic conjecture. Main only; no collaborator branches changed.
