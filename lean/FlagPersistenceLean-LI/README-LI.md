# LI — Joint support-area budget and full cross-neighborhood coupling

Scope: arbitrary triangle-free prefix H, arbitrary suffix state J, original live edges. Finite lemmas are elementary and unconditional. The leading-order bound relies on XLVI's cut repair, the previously established Gruslys–Letzter static envelope, and the homological transfer. No Lean kernel verification or peer review.

Theorem: C* <= 1/48 + pi/128 - 10644369/10^12 = .045366381570503586... . Improvement over L is 16265615/10^13 = .0000016265615. Equality with B* remains open.

## 1. Full cross-neighborhood coupling

Use XLVIII–L notation: a cut A,B, good supports X,Y of masses x>=y>0 defined by live cross degree > missing cross degree; bad supports R,S of masses r,s. Missing masses d0,d1,d2,d3 and live original masses l0,l1,l2,l3 on XY,RY,XS,RS. Let K=r/y+s/x, A0=r/(2y), B0=s/(2x), c=x/y, c'=y/x, Lc=sum l, base=(1-x^2-y^2)/2.

For v in R let k be internal degree into X, and mY,mS,lY,lS the normalized missing and live degrees into Y,S. A live cross neighbor of v cannot be adjacent to an internal neighbor of v. Hence k*lY<=d0 and k*lS<=d2. Also mY+mS-lY-lS>=0. Therefore
 k*mY <= k*(lY+lS)+x*(mY+mS-lY-lS) <= d0+d2+x*(mY+mS-lY-lS).
Integrate over R and use the counting inequality l0<=(x-k)y+k*mY:
 e_J(R,X)/n^2 <= r*(x-l0/y)+[r*(d0+d2)+x*(d1+d3-l1-l3)]/y.
Compare with the XLIX coupling lemma, which does not use l3 and d2. The new lemma is valid without any finite-size error. Symmetry gives the SY version. Neither dominates the other pointwise.

In the L unsimplified master, convex-combine the original RX bound with the two coupling bounds, assigning combined coupling weight beta/c (0<=beta<=c), of which gamma/c is on the new bound (0<=gamma<=beta). The extra term is
 -beta*l1-gamma*l3+beta*(r/x)*d0+gamma*(r/x)*d2+beta*d3.
Take beta=min(c,K/2+tau*B0), 0<=tau<=1, gamma=max(0,beta-K/2). Since beta<=K-A0, coefficients of l1 and l2 are nonnegative. Substitute l1<=d1+d3-l3, l2<=d2+d3-l3. The residual l3 coefficient is -K/2+beta-gamma<=0. Thus, with P=d1^2/(2y^2)+d2^2/(2x^2),
 T <= base-K*Lc+C0*d0+C1*d1+C2*d2+C3*d3-P,
 C0<=K-1,
 C1<=max(K/2+c-1-tau*B0,K-1),
 C2<=K+c'-1+tau*B0*r/x,
 C3=3K/2-1.
Unlike L's surplus choice, C3 does not increase. C2 can increase more, so retain the minimum with L's valid certificate; no unconditional strict dominance is claimed. The test with this change alone produced no late bins at .00424 or .0043.

## 2. Joint support-area multiplier (main improvement)

Every live XY edge is present, so l0+d0<=xy. Bad support inequalities yield l1+l3<=d1+d3 and l2+l3<=d2+d3. Adding,
 Lc <= xy-d0+d1+d2+2*d3-l3 <= xy-d0+d1+d2+2*d3.
For every eta>=0, eta*(xy-Lc-d0+d1+d2+2*d3)>=0.
Add this nonnegative term to ANY valid four-rectangle master (including either L or section 1). If Lc>=L, D<=D0, and theta1,theta2>=0, use the quadratic tangent inequalities and obtain
 T <= base-K*L+eta*(xy-L)+(theta1^2*y^2+theta2^2*x^2)/2
    +D0*max(0,C0-eta,C1+eta-theta1,C2+eta-theta2,C3+2*eta).
The zero branch ensures a nonnegative coefficient when D0 replaces D. The penalty eta*(xy-L) is negative when xy<L. In particular, if xy<L-D0, the d1/d2 branches are reduced while the d3 branch may increase. This is a joint budget, not an independently additive loss. It is the actual source of the improvement in the executed certificates.

For the max alternative in C1, the K-1 branch also gets +eta-theta1. In the implementation it is safe to cover it by the d2 branch *only if* the d2 branch before shift is >=K-1. For both section 1 and L surplus choices this is true: c'>=0 and the extra amount is nonnegative. Thus use the same shifted d2 branch for that alternative. The C0 branch itself may be bounded by the unshifted K-1 branch, a weakening. Keep the zero branch. Set theta2=0 in this implementation.

## 3. Exact interval certificate

Retain L's cut repair, split/support boxes, floor/ceiling directions and previous checks. For each tau=1/4,1/2,3/4,1, first test L, then section 1. For the latter the additional C2 contribution is bounded by upward-rounded tau*B0*(a-x)/x using upper B0 and upper (a-x)/x. Both C3 choices are tested with the support multiplier. Let mass=ceil(xu*yu*R)/R in real units (code uses integer grid units); only if mass<L-D0, select eta>=0 on the 1/1000 grid capped at 100. The heuristic selects eta from the difference between the larger unshifted competing branch and the d3 branch, divided by D0. No optimality of this heuristic is needed. With v=ceil(D0*eta*R) in integer units, add v to d1,d2 branches, 2v to d3, subtract floor(eta*(L-mass)*R) from the final bound. Leave C0 and zero branches unshifted (safe). Then apply the previous nonnegative theta tangent choice. This is valid for every choice of the multipliers, not merely an approximate minimizer. All comparisons use exact integer arithmetic. Only fully excluded boxes are credited.

## 4. Executed global certificate

Use the same static-envelope parameter grid [2.2,3.3], gap list and XLVI repair as L. The completed runs used for the bound:
delta | split cells | v step | repaired I0 upper | successful bins | boxes | late loss floor in 1e-12
.00440 |128|.01|.000606396|52|70217231|13573391
.00455 |256|.005|.000641776|75|176529715|4797610
.00460 |256|.005|.000653776|47|149652903|1119910
Total boxes 396399849 (includes failed branches). Other completed runs are recorded in results.txt; .00465 fine run timed out and is not credited.

Prefix and early suffix losses are as in XLIX/L, on disjoint intervals from the late certificates. Early uses 300 rational right endpoint rectangles on [t(1),t(1.03)]. At d=.0046 its lower numerator is 64369 in units 1e-12. Target A=(.0046)^2/2+64369/10^12=10644369/10^12. The exact coverage checker yields
 d<=.00440: loss >=13573391/10^12
 .00440<d<=.00455: loss >=14533921/10^12
 .00455<d<=.00460: loss >=11533447/10^12
 d>.00460: loss >=10644369/10^12.
All four cases reach A. Integrating the prior static envelope and invoking its uniform asymptotic errors and the transfer proves the stated upper bound conditional on those established dependencies.

## 5. Executed finite validation

Compiled C++17 -O3 verifier. All nonempty labeled triangle-free prefixes on n=3..5 and those on n=6 having at least six edges; every suffix subset and every nontrivial cut modulo exchange. All assertions passed. 2768 graphs, 1024494 states, 31070778 cuts, 979884 cases with both supports nonempty. New full-neighborhood lemma checked directly, along with the support budget, both surplus families for four tau values, four positive eta values (1/4,1/2,1,2) with both choices of surplus bound and theta=0 or 1/4: 62712576 support-multiplier inequalities. 14520 multiplier comparisons improved the running old linear bound (not necessarily the fully optimized old tangent). In the finite sample the new full-neighborhood linear maximum alone did not strictly improve the best L linear maximum over the chosen four tau values. This negative finding is important. The support multiplier is the main improvement. No full Q* optima computed in this phase.

## 6. Reproduction

g++ -O3 -std=c++17 box.cpp -o box
python3 certify.py .0044 128 10
python3 certify.py .00455 256 5
python3 certify.py .0046 256 5
python3 global_check.py
g++ -O3 -std=c++17 verify.cpp -o verify
./verify

The global checker uses recorded certified area numerators; rerun all three searches to independently reproduce them. The unrestricted asymptotic conjecture remains unresolved; no claim of SC-E, formal Lean certification, or full exclusion of macroscopic defects. Main only; collaborator branches unchanged. Existing PDF not updated.
