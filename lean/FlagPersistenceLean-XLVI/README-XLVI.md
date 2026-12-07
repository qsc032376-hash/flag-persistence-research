# Lean-XLVI — Completing the square in cut repair and adding a third area deficit

Scope: unrestricted prefix-only lifetime optimum Q_n; by the previously proved sampling transfer, the leading constant C* is also the unrestricted degree-one total persistence constant uniformly over fields. We rely on the static Gruslys–Letzter envelope and the split-cell suffix inequality of XLV. The new finite cut-repair estimate below is elementary and independent of those dependencies. No Lean kernel check or peer review. We do not prove equality with B*.

## Theorem
C* <= 1/48 + pi/128 - 130321/20000000000 = 0.04537050988950359...
The subtraction is (.00361)^2/2. This improves XLV by 353/625000000 = 0.0000005648. The remaining absolute gap to the certified biclique benchmark is approximately .001643215668.

## 1. Two-sided cut repair with a completed square
Use vertex masses in units of n and edge masses in units of n^2. Let H be triangle-free, h>=1/4-delta, and suppose a cut A,B has internal edge mass at most I0. Set e=delta+I0, a=1/2+s, b=1/2-s. Its cross omission mass D satisfies D+s^2<=e by the exact edge-count identity. Call a vertex bad if it misses at least half the opposite side. Let z_A,z_B be their masses, z=z_A+z_B, t=(z_A-z_B)/2. Both good sets are independent, by disjoint opposite neighborhoods of every original internal edge. Let D_g be their mutual missing cross mass. Sum missing incidences at bad vertices, accounting for the at most z_A*z_B doubly counted pairs:
 D_g <= D - (b*z_A+a*z_B)/2 + z_A*z_B.
Substitute z_A=z/2+t, z_B=z/2-t. The right side is D-z/4+st+z^2/4-t^2. Since D<=e-s^2, completing the square gives
 D_g <= e-z/4+z^2/4 - 3*s^2/4 - (t-s/2)^2
     <= e-z/4+z^2/4.
This preserves the coupled imbalance/omission budget rather than substituting the smallest possible side size in both incidence terms. If p=1/2-sqrt(e)>0, the elementary incidence count also gives z<=4e/p. Assume 4e/p<=1/2 and 16e<=1 (checked for every use below). Then z<=1/2 and D_g>=0 force
 z<=Z(e)=(1-sqrt(1-16e))/2.
The branch condition is essential; the other root is not ignored without proof.

Reassign each bad vertex to the side on which it has fewer good neighbors. Its two good-neighbor sets have no edges between them by triangle-freeness, so their mass product is <=D_g; the smaller mass is <=sqrt(D_g). By Mantel, edges among all bad vertices have mass <=z^2/4. Thus some cut has internal mass at most
 R(e)=max_{0<=z<=Z(e)} [z*sqrt(e-z/4+z^2/4)+z^2/4].
The good sets have no internal edges. Retain the old cut if better. Iterate I_new<=min(I0,R(delta+I0)). All inequalities hold for finite graphs without an unaccounted diagonal correction. The upper root and radicand are evaluated with directed rounding; the true radicand is nonnegative in the feasible range. On z<=1/2 it decreases, so use left endpoints for its upper enclosure and right endpoints for the outside factors. The code bounds R in 200 cells, at scale 10^9. The slightly enlarged root enclosure stays <=1/2 (asserted). The new estimate uses the same placement argument as XLV, but the stronger exact incidence inequality.

## 2. Initial one-sided repair
Take A=N(v) for a maximum-degree vertex v, so A is independent and a>=2h. Write I for edges in B. Sum degrees in B, using maximality of d(v), to obtain h+I<=ab. Thus I<=delta-s^2 and D<=2(delta-s^2). Mark in B the vertices with missing degree at least a/2. They have total mass z<=2D/a; the unmarked B is independent, and D_g<=D-a*z/2. The same assignment gives internal mass <=z*sqrt(D_g)+z^2/4. In the implementation, partition |s| in [0,sqrt(delta)] into 32 closed cells [l,r] with outward endpoint. Use D0=2*max(0,delta-l^2), p=max(1/2-r,1/2-2delta)<=a. Both replacements weaken the constraints, so the corresponding 200-cell upper bound on z*sqrt(max(0,D0-p*z/2))+z^2/4 for 0<=z<=2D0/p is valid. Take the minimum with delta. Use eight iterations of section 1 thereafter. This differs from XLV both in the initial joint budget and the completed-square two-sided estimate.

## 3. Suffix bound and exact certificate
Reuse the proved XLV master inequality: for the good LIVE supports X={u in A:l(u)>m(u)}, Y analogously, x=mass X>=y=mass Y after relabeling, Lc=live cross mass, D=current missing cross mass, K=(a-x)/y+(1-a-y)/x,
 xy>=Lc-2D,
 density <=1/2-(x^2+y^2)/2-Lc*K+D*max(K+x/y-1,2K-1).
Here l is live cross degree and m missing cross degree; these good sets are independent in the current graph. The inequality follows by the four missing rectangles and the bound on internal neighbors of good supports, as proved in XLV section 2. For clarity, if target total live mass is T, then Lc>=L=T-I0; if D<=D0 and L>2D0, necessary inequalities are xy>=L-2D0 and density<=max(B1,B2) where
 B1=1/2-(x^2+y^2)/2-(L-D0)*K+D0*(x/y-1),
 B2=1/2-(x^2+y^2)/2-(L-2D0)*K-D0.
Substitution of D0 is valid for the maximum since K+x/y-1>=0, not necessarily for both branches separately. In each split cell [al,au], D0=e-min(a-1/2)^2 is rounded up, x<=au,y<=1-al. The lower bound for K is evaluated at upper support endpoints after enforcing upper y<=upper x, by monotonicity of the two-piece expression in XLV section 3. All integer rounding directions and failure exits are identical to XLV. The only change to box.cpp is 256 split cells instead of 64. The grid on static-envelope parameter v is [2,3.6] with width .005; try gaps .0004,.0003,.0002,.0001,.00005,.000025,.00001,.000005, crediting only the largest certified gap per interval. A failure is never credited. Each of the five runs below uses the completed-square repair and this identical grid.

## 4. Three disjoint deficits
The previously used static envelope is E(x)=x for x<=1/4 and
 x=T(v)=(v^4-v^2+2v)/(2(1+v^2)^2), E(T(v))=v/(1+v^2)^2, v>=1.
Its integral is 1/48+pi/128. It applies to every live original edge count since these edges lie in no triangle. The parameter T is increasing and E decreasing; derivative T'(v)=(v-1)(3v^2-1)/(1+v^2)^3. For actual prefix deficit d=1/4-h, the live count never exceeds h, including after density 1/4. Thus besides prefix loss d^2/2 on [h,1/4], there is an EARLY suffix loss on [T(1),T(1.03)] of at least
 A_early(d)= integral max(0,E(x)-(1/4-d)) dx.
This is increasing in d. The rational lower sum on 300 intervals [1+i/10000,1+(i+1)/10000] uses max(0,E(T(right))-h) times T(right)-T(left). For d=.00360 the sum is >=30782/10^12 (downward rounding). This interval is disjoint from both the prefix and the LATE suffix intervals beginning at T(2). Hence all three deficits may be added without double counting.

## 5. Executed certificates and global coverage
Actual runs (integer boxes include failed queries; areas floored to units 1e-12):
delta | repaired I0 upper | successful late bins | boxes | late area lower numerator
.00350 | .000413534 | 87 | 296074485 | 9407391
.00354 | .000421399 | 75 | 234428270 | 6284913
.00358 | .000429330 | 49 | 191644843 | 1341207
.00360 | .000433320 | 28 | 175792463 | 349264
.00361 | .000435321 | 6 | 165626236 | 10102
A trial .00362 produced no credited late bins. Earlier runs used different resolutions and are not needed. The late bound is uniform for d<=the tested delta. Set target A=(.00361)^2/2=6516050/10^12. For actual d in the following disjoint ranges:
 d<=.00350: 9407391/10^12>A.
 .00350<d<=.00354: (.00350)^2/2+6284913/10^12>A.
 .00354<d<=.00358: (.00354)^2/2+1341207/10^12>A.
 .00358<d<=.00360: (.00358)^2/2+349264/10^12>A.
 .00360<d<=.00361: (.00360)^2/2+(30782+10102)/10^12=6520884/10^12>A.
 d>.00361: d^2/2>A.
All possible triangle-free prefixes are covered. The final case requires the additional early suffix deficit; the late area alone plus the prefix deficit does not suffice. Exact arithmetic checks in global_check.py verify the table's case inequalities and early sum. As in XLV, apply uniform vanishing finite errors of the static envelope and Riemann sums to fixed disjoint intervals, then transfer the leading constant. This is a mathematical proof conditional on the stated earlier theorems and correctness of the finite certificates, not a completed formal verification.

## 6. Finite validation and reproducibility
Compiled and executed verify.cpp: every nonempty labeled triangle-free H on n=3..7 and every nontrivial cut modulo exchanging sides (not just maximum cuts). Assert the exact missing-incidence bound, the completed-square inequality, the weaker imbalance-free inequality, the placement cost via squared integer comparison, and the small-root branch whenever its crude sufficient condition holds. Cumulative:
n | graphs | cuts | strict improvement over the min-side bound with actual D in the square-completed expression | small-branch checks
3 6 18 15 3
4 46 298 171 18
5 433 6103 5961 88
6 6221 185531 127008 563
7 139721 8596031 8533581 3328
The strict-count comparison concerns a particular intermediate expression, not a persistence optimum. All assertions passed.

Compile box.cpp and verify.cpp using g++ -O3 -std=c++17. Run python3 certify.py .00350 (and the other four listed thresholds); actual output summaries in results.txt. Run python3 global_check.py to check the early sum and the final case inequalities; this last script uses the recorded lower bounds, so rerun certify.py to independently reproduce those. The five main runs visited 1,063,566,297 boxes including unsuccessful branches; this is not a count of different graphs. Main only; no changes to collaborator branches. The PDF has not yet been updated. This phase improves the unrestricted upper bound slightly but leaves the generalized equality and macroscopic rectangle elimination open. No external novelty or Lean certification claim.
