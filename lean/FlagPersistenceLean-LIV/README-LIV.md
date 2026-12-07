# LIV — Optimized bilateral coupling and rational adaptive box certificates

Scope: triangle-free prefix H and arbitrary suffix J; original live edges only. This phase proves a stronger exact joint relaxation and a nonzero-width local static-envelope exclusion, not a new uniform global integral bound. Prior LII numerical bound is retained as a reported result, not independently replayed here. No Lean kernel check.

## 1. Exact optimization over all coupling weights

Use LIII notation and its eight-variable compact feasible polytope P for d,l. For each side the three extreme coupling choices are (beta,gamma)=(0,0),(c,0),(c,c) on the first side, and the corresponding choices with c'=y/x on the second. The nine combinations give affine forms F_ij(d,l)=base+q*d-k*l, with a common negative quadratic penalty P2=d1^2/(2y^2)+d2^2/(2x^2). All nine bound the density T from above after subtracting P2. The independent coupling triangles are the convex hull of their vertices, and the master is affine in the coupling parameters. Hence minimizing over arbitrary couplings is exactly taking the minimum of these nine forms at a fixed d,l.

The joint relaxation is max_{(d,l) in P,t<=F_ij(d,l) for all i,j} (t-P2).
If P is nonempty the maximum is attained: for each d,l choose t=min F_ij, a continuous function on compact P. At a maximizing point the tangent upper affine objective to t-P2 has the same maximum on the lifted polyhedron: the feasible segment to any other point yields a nonpositive directional derivative there. Set theta1=d1*/y^2,theta2=d2*/x^2. By LP strong duality for that tangent objective, the nine constraints on t have nonnegative multipliers lambda_ij summing to 1 (since t is unrestricted in sign). The remaining six shared constraints have nonnegative prices w,v,u1,u2,g1,g2. Eliminating the four capacity prices gives LIII's simplex formula with q,k replaced by their lambda-weighted averages. Thus the infimum over lambda in the 9-simplex, six shared prices, and two nonnegative theta equals the exact lifted quadratic relaxation. Conversely each such tuple is a valid upper bound by the tangent inequality and the shared constraints. No min-max interchange is assumed without proof. This strengthens fixed-coupling LIII, not an exact graph realization theorem.

## 2. Closed box certificate

Write box=(al,au,xl,xu,yl,yu), with positive lower supports, actual points x<=a,y<=1-a. Set rl=max(0,al-xu),rh=max(0,au-xl),sl=max(0,1-au-yu),sh=max(0,1-al-yl). Then A0 in [rl/(2yu),rh/(2yl)], B0 in [sl/(2xu),sh/(2xl)], c in [xl/yu,xu/yl], c' in [yl/xu,yu/xl]. For each extreme use indicator b1,b2 for nonzero beta and g1,g2 for full gamma, so q0=-1+2b1 A0+2b2 B0, q1=c+A0-1+2g2 B0, q2=c'+B0-1+2g1 A0, q3=-1+b1 c+b2 c'. The k coordinates are 2(A0+B0), A0+b1 c, B0+b2 c', g1 c+g2 c'. All positive dependencies permit upper q and lower k directly. Use upper base=(1-xl^2-yl^2)/2 and upper areas (xu yu,rh yu,xu sh,rh sh). Because d,l>=0 every rounded-up affine form is valid throughout the box. Replace tangent cost by its upper bound using xu,yu. The simplex formula using these intervals is uniform on the entire box. Replacing sum d by D and sum l by L has correct sign since w,v>=0. Solver is only a source of candidate prices: any nonnegative rational tuple with mixture weights summing exactly to one yields a valid certificate. No floating-point feasibility or optimum assertion is used in exact replay.

## 3. Executed strict separation and local uniform exclusion

Use a=1/2, x=.27, y=.26, D=.007, I=.001, gap=.00011. Let v0=61/20, v1=61001/20000, and T(v),E(v) the inherited static envelope parametrization. At center take L=E(v0)-I-gap. Both one-sided lifted quadratic relaxations (first-side only, second-side only, with arbitrary mixtures among their three choices) have explicit rational feasible points:
 first-side d=(0,0,7/1000,0), l=(35027078149/1698264100000,0,7/1000,0), t=93684431902949/238436279640000.
 second-side d=(0,7/1000,0,0), l=(35027078149/1698264100000,7/1000,0,0), t=31270147699723/79478759880000.
After subtracting the actual quadratic penalty their values are 2527316072916223/6437779550280000=.3925757403119375 and 31241342527873/79478759880000=.3930778811224829. Both exceed T(v0)=13333441/33965282=.39256088025413716. This is a separation from the two one-sided *relaxations*, not every previously optimized density inequality.

For the entire closed root box a in [.4996,.5004], x in [.2696,.2704], y in [.2596,.2604], use the weaker L=E(v1)-I-gap. D=.007 uniformly. The adaptive binary subdivision, splitting the longest side (ties a,x,y), has 43 nodes and 22 terminal certified boxes. On each, the exact rational dual upper is strictly below T(v0). Maximum of the 22 bounds:
83338688387562956368520351502827/212295581839078050012500000000000 = .3925596927906603.
Strict margin > .00000118746. Therefore for every v in [v0,v1] and every support tuple in this box, no suffix state with current cross omissions <=.007, density >=T(v), and live cross mass >=E(v)-I-gap exists, by monotonicity of T and E for v>=1. If original internal live mass is <=I, this proves the corresponding total-live exclusion on that local region. It does not exclude other support boxes or integrate a uniform global loss.

Actual exploratory random scan with seed 20261207, 1000 attempted tuples, 756 floating LP feasibility passes, 227 candidate bilateral improvements over the two one-sided proposed upper bounds by >1e-6, one candidate threshold crossing. These counts concern upper-bound comparisons, not 227 proved separations between optima. The exact center witness above was then adjusted from gap .00010 to .00011 because the first one-sided quadratic witness at .00010 failed the threshold by about 2.875e-6. Larger adaptive roots with half-width .0005 and .001 had unresolved leaves at depth 9; they are not certified. The half-width .0004 root was fully certified. The standard-library-only replay verifies the full binary cover and both primal witnesses without SciPy.

## 4. Reproduction

python3 -S replay.py
python3 cover.py (optional, proposes new rational prices using SciPy; replay.py checks them)
The committed cover is a fixed exact certificate, with all 22 leaves. No full global interval search, no new global upper constant, no change to collaborator branches, and no paper update. Next target: cover all feasible support tuples for a fixed density interval, using cheaper inherited bounds before invoking this dual. Do not treat the local gap as a global integrated loss.
