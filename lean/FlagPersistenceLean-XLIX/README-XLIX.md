# XLIX — Cross-neighborhood coupling and strengthened uniform upper bound

Scope: arbitrary finite triangle-free prefix H, arbitrary suffix J, original live edges. The new finite inequalities are unconditional; the global leading bound uses XLVI's cut repair, the Gruslys–Letzter static envelope and Junqi's asymptotic homological transfer. No Lean kernel check or independent peer review. The conjectured equality with the complete-bipartite benchmark B* remains open.

Theorem: C* <= 1/48 + pi/128 - 3960887/500000000000 = .04536910416550359... . The subtraction is 7921774/10^12. This improves XLVIII by 817885/10^12.

## 1. New coupling lemma

Use the notation of XLVIII: a cut A,B, X={v in A:l(v)>m(v)} and Y analogously, where l,m are normalized original live cross-degree and current missing cross-degree. R=A minus X, S=B minus Y. The vertex masses are a,b,x,y,r,s; assume x,y>0. Missing cross masses d0,d1,d2,d3 and live masses l0,l1,l2,l3 correspond to XY,RY,XS,RS, respectively. All edge masses are divided by n^2. Put K=r/y+s/x, c=x/y, c'=y/x.

Lemma: 
 e_J(R,X)/n^2 <= r*(x-l0/y) + [r*d0+x*(d1-l1+d3)]/y.
Combine with the old bound r*(x-l0/y)+x*d1/y by taking their minimum.

Proof: For v in R let k(v) be its normalized internal degree into X, mY(v),lY(v) its missing and live degrees into Y, and mS(v),lS(v) analogously. For any internal neighbor u in X and live cross neighbor w in Y, uw must be absent: otherwise vw is triangular. Thus k(v)*lY(v)<=d0, as that whole rectangle is missing in XY. Also lY(v)+lS(v)<=mY(v)+mS(v) by membership in R. Hence (lY-mY)_+<=mS. With integrals defined as sums divided by n over R,
 integral_R (mY-lY)_+ = d1-l1+integral_R (lY-mY)_+ <= d1-l1+d3.
Using k<=x,
 integral_R k*mY <= integral_R k*lY + x*integral_R (mY-lY)_+
 <= r*d0+x*(d1-l1+d3).
The earlier counting inequality l0<=(x-k(v))*y+k(v)*mY(v) follows because every live XY edge incident to an X neighbor of v must end at a missing Y neighbor of v. Integrating this and applying the last display proves the lemma. All finite inequalities include any necessary diagonal slack; no asymptotic error is used. The symmetric statement holds on the other side but is not required below.

## 2. Improved master inequality

Relabel sides so x>=y, thus c>=1 and c'<=1. Define A0=r/(2y), B0=s/(2x), so K=2(A0+B0). By XLVIII, the old unsimplified bound on normalized density T=e(J)/n^2 is
 T <= base-K*Lc+(K-A0)*l1+(K-B0)*l2+K*l3
     +(c+A0-1)*d1+(c'+B0-1)*d2-d0-d3
     -d1^2/(2y^2)-d2^2/(2x^2),
 where base=(1-x^2-y^2)/2 and Lc=l0+l1+l2+l3.
The new lemma replaces the old RX bound by another valid bound; take their convex combination with weight alpha=min(1,K/(2c)) on the new bound. This adds
 -beta*l1+alpha*(r/y)*d0+beta*d3
 to the right side, where beta=alpha*c=min(c,K/2). Now K-A0-beta>=0 since A0<=K/2, and K-B0>=0. Substitute l1<=d1+d3-l3 and l2<=d2+d3-l3 (bad-support conditions). The remaining l3 coefficient is -K/2+beta<=0. Discard it to obtain
 T <= base-K*Lc +(K+c-1-beta)*d1+(K+c'-1)*d2+(3K/2-1)*d3
       +(-1+alpha*r/y)*d0 -d1^2/(2y^2)-d2^2/(2x^2).
This is an exact necessary finite inequality. The d1 coefficient decreases by beta; the d0 coefficient may increase, so no pointwise strict dominance over every old state-specific bound is claimed. The d0 coefficient is <=K-1, d2 coefficient <=K, and d1 coefficient equals max(K/2+c-1,K-1).

Consequently, for Lc>=L and D=sum d_i<=D0 with L>2D0, a uniform upper bound is max(B1,B2,B3), where
 B1=base-(L-D0/2)*K+D0*(c-1),
 B2=base-(L-3D0/2)*K-D0,
 B3=base-(L-D0)*K.
This follows by bounding the maximum missing coefficient by max(K/2+c-1,3K/2-1,K), nonnegative because K>=0. Thus replacing D by D0 is safe for the maximum; not necessarily for each individual branch. Compared to XLVIII's linear envelope, B1 has lost D0*K/2, B2 unchanged, B3 is no larger than the old B1.

Keep the previous quadratic tangent: for any theta>=0, d1^2/(2y^2)>=theta*d1-theta^2*y^2/2. Then
 T <= theta^2*y^2/2+max(B1-D0*theta,B2,B3).
Indeed the alternative K-1-theta for the d1 coefficient is <=K, and d0,d2 remain bounded by K. This is valid for every nonnegative theta, including zero. No division by K is required when K=0.

## 3. Exact interval certificate

Use the repaired cut from XLVI and the same joint imbalance/omission budget, split/support boxes, lower K evaluation and outward integer rounding as XLVIII. For target total live mass, subtract I0 (the repaired internal-edge upper bound) to obtain L. The sole mathematical change in box.cpp is B1: the subtracted product is now (2L-D0)*K/(2R), with integer scale R=10^9; the zero-tangent comparison explicitly includes B3. The tangent uses the same nonnegative rational choice of theta (units 1/1000); B3 is retained when theta is positive or zero. Floors for subtracted positive quantities, ceilings for added positive quantities. The code is copied from XLVIII and these two lines changed. No failed box or time bin is credited.

The actual rational integration uses the same static envelope and v grid and gap list as XLVIII. In particular each disjoint parameter interval credits at most its largest successful gap. Three completed runs suffice:
delta | split cells | v step | repaired I0 | successful late bins | boxes (including failures) | lower area numerator in units 1e-12
.00380 |128|.01|.000474129|49|32357088|11451944
.00394 |256|.005|.000503671|54|89065941|1974879
.00397 |256|.005|.000510106|27|75600113|265362
Additional trials .00398, .00399, .004 at 256 cells and .005 step credited zero intervals; not claimed as successes. At .00376 the 128-cell .01 grid certified 17822778/10^12 late area; XLVIII's finer .005 grid at the same defect certified only 105983/10^12. This comparison concerns the complete certificates, not a controlled experiment of identical grid resolutions.

## 4. Global coverage

Let d=1/4-h be actual prefix density deficit. As in XLVI and XLVIII, the prefix loss is at least d^2/2; early suffix loss on [t(1),t(1.03)] is at least the integral of max(0,E(t)-(1/4-d)). These are disjoint from the late loss intervals beginning at t(2.2). The rational right-endpoint early sum uses 300 v cells of width 1/10000, and is monotone in d. At d=.00397 it has lower numerator 41324 in units 1e-12. Thus target A=(.00397)^2/2+41324/10^12=7921774/10^12.

The exact global checker obtains:
 d<=.00380: loss >=11451944/10^12.
 .00380<d<=.00394: loss >=9231102/10^12 (prefix + early at lower endpoint, plus late at upper endpoint).
 .00394<d<=.00397: loss >=8067554/10^12 (same method).
 d>.00397: loss >=7921774/10^12 (prefix + early).
Every case reaches A. Mantel ensures d>=0. Apply the static integral 1/48+pi/128 with uniform vanishing finite errors and Riemann sums, and use the established asymptotic homological transfer. This proves the claimed computer-assisted upper bound conditional on the stated earlier dependencies.

## 5. Actual finite checks

Compile verify.cpp with C++17 -O3. It enumerates all nonempty labeled triangle-free H on 3..5 vertices and those on six with at least six edges, every suffix subset and every nontrivial cut modulo swapping. It checks the previous master, the new coupling lemma, the relaxed state-dependent master, the linear uniform maximum and a tangent with theta=1/4. All assertions passed. Cumulative counts:
n graphs states cuts checked_nonempty_supports strict_linear_vs_XLVIII strict_fixed_tangent_vs_XLVIII_linear
3 6 18 54 9 0 0
4 46 590 4058 334 108 108
5 433 42734 636218 25949 7908 7908
6 2768 1024494 31070778 979884 421998 421998
The strict comparisons use the XLVIII linear maximum (not its optimized tangent). The counts concern state/cut inequalities, not exact Q* optima.

## 6. Reproduce

g++ -O3 -std=c++17 box.cpp -o box
python3 certify.py .0038 128 10
python3 certify.py .00394 256 5
python3 certify.py .00397 256 5
python3 global_check.py
g++ -O3 -std=c++17 verify.cpp -o verify
./verify

The checker combines recorded lower numerators; rerun the three numerical certificates to independently reproduce them. The three runs cover 197023142 boxes including failures. The new results do not prove equality with B*, eliminate general macroscopic rectangle defects, or prove SC-E. Main only; no collaborator branch modified. No Lean certification, external novelty or peer review claim; the consolidated manuscript has not been updated.
