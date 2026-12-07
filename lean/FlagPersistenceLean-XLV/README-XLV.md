# Lean-XLV — A strengthened uniform leading-order upper bound

Scope: unrestricted prefix-only lifetime optimum Q_n, hence (by the sampling transfer theorem) degree-one total persistence over every coefficient field. This is a computer-assisted mathematical upper bound, not a proof of equality with B*. We use the previously stated Gruslys–Letzter static extremal theorem and the proved asymptotic transfer in the consolidated manuscript. No Lean kernel verification. The principal new ingredients are a sharper cut-repair estimate, preservation of the joint imbalance/omission budget in the suffix certificate, and summation of disjoint prefix and suffix area deficits.

## Theorem
Let C*=lim Q_n/n^4, equal to the unrestricted degree-one persistence leading constant by the transfer theorem. Then
 C* <= 1/48 + pi/128 - 4761/800000000
    = 0.045371074689503593... .
This improves the historical XII bound (subtraction 121/50000000) by 0.00000353125. The complete-bipartite lower benchmark remains B* in [0.0437272942214410,0.0437272942214411]. No global comparison with B* is proved.

## 1. Near-Mantel cut repair with a sharper quadratic bad-set budget

All vertex masses are counts divided by n, edge masses counts divided by n^2. Let H be triangle-free with h>=1/4-delta. Choose a maximum-degree vertex, and let A be its independent neighborhood of mass a, B the complement. For the internal mass I in B, summing degrees on B gives h+I<=a(1-a). Thus I<=delta, a>=1/2-sqrt(delta), and missing cross mass D<=2delta. Write p=1/2-sqrt(delta) or any positive lower bound. Let Z in B consist of vertices missing at least half of A. Then z=|Z|/n<=2D/p; B minus Z is independent (an internal edge requires disjoint opposite neighborhoods). The unchanged good sets A,B minus Z have missing cross mass D_g<=D-p*z/2. For any vertex of Z its neighborhoods in these two good sets form an all-missing rectangle, so the product of their masses is at most D_g. Assign it to the side where it has fewer good neighbors, giving at most z*sqrt(D_g) internal edges between bad and good vertices. By Mantel at most z^2/4 internal edges can lie among bad vertices. Thus the new I is at most z*sqrt(D-p*z/2)+z^2/4, maximized over feasible z. Retain the initial cut if better.

For two-sided repair, assume a cut with internal mass <=I0 exists. Exactly
 (a-1/2)^2+D=1/4-h+I<=delta+I0=e0.
Use p<=1/2-sqrt(e0), D0=e0. Mark on each side vertices missing at least half of the opposite side. The two unmarked sets are independent. The total bad mass z satisfies z<=4D0/p. If their separate masses are z_A,z_B, at least p*z/2 missing incidences touch bad vertices, and at most z_A*z_B<=z^2/4 are counted twice. Consequently
 0<=D_g<=D0-p*z/2+z^2/4.
Provided 4D0<=p^2, we have z<=p and the quadratic inequality gives
 z<=Z=p-sqrt(p^2-4D0).
This is sharper than separately bounding each z-dependent term by the crude 4D0/p. The same placement argument gives an internal mass bound
 max_{0<=z<=Z} [z*sqrt(max(0,D0-p*z/2+z^2/4))+z^2/4].
Retain the prior cut if better, then iterate. Each maximization is upper-bounded rigorously by dividing the interval into 1000 closed cells [l,r], using the right endpoint for z and z^2 and the left endpoint for the decreasing radicand (on [0,p]), rounding the square root up and the final value up. The initial one-sided case uses its corresponding linear decreasing radicand. The Python implementation uses fractions and integer square roots only. Eight two-sided iterations after the initial one give the stated bounds. This argument holds for finite graphs with no asymptotic error in the inequalities; the use of mass products and Mantel is an upper bound even with finite diagonal corrections.

## 2. Preserve the joint imbalance and missing-cross budget

For any suffix graph J of a repaired H, let a,b=1-a be the fixed side masses, D the CURRENT cross omission mass. Then (a-1/2)^2+D<=delta+I0=e0. Let l(u) denote normalized degree in live original cross edges, m(u) normalized missing cross degree in J. Define good supports X={u in A:l(u)>m(u)}, Y analogously in B, masses x,y. If uv is an internal J edge, every live cross neighbor of u is missing from v, and conversely; hence both X and Y are independent in J. Write R=A minus X,S=B minus Y, and let D_gg,D_bg,D_gb,D_bb be the four missing cross masses. Let Lc be live cross mass and L' the portion between X,Y. Summing l<=m on the bad sets gives L'>=Lc-D_bg-D_gb-2D_bb, in particular xy>=Lc-2D. For a vertex v in R, if k is its J-neighbor mass in X and mY its missing degree into Y, the live edges from its X neighbors to Y can end only at missing Y-neighbors of v. Therefore L'<=k*mY+(x-k)*y, whence k<=x-L'/y+x*mY/y. Integrate over R and use independence of X:
 e(J[A])/n^2 <= (a-x)^2/2+(a-x)(x-L'/y)+(x/y)D_bg.
The other side gives the analogous bound. With K=(a-x)/y+(b-y)/x>=0, total density t satisfies
 t<=1/2-(x^2+y^2)/2-L'K+(x/y)D_bg+(y/x)D_gb-D.
Relabel sides if needed so x>=y. Substitute the lower bound for L' and use D>=0. Then
 t<=1/2-(x^2+y^2)/2-Lc*K+D*max(K+x/y-1,2K-1).
Indeed the other rectangle coefficients are -1 and K+y/x-1, both no larger than K+x/y-1>=0. This is the XII master inequality with the additional joint split constraint retained. For live target L_total>=T, use Lc>=L=T-I0, since all internal live edges are original. If D<=D0 and L>2D0, necessary conditions are xy>=L-2D0 and
 t<=max(B1,B2),
 B1=1/2-(x^2+y^2)/2-(L-D0)*K+D0*(x/y-1),
 B2=1/2-(x^2+y^2)/2-(L-2D0)*K-D0.
The substitution of D0 is valid for the maximum, whose coefficient of D is nonnegative, not necessarily for each branch separately. Strict violation excludes the target.

## 3. Exact split-cell certificate

Unlike XII, do not simultaneously maximize D and take the most unbalanced a. Partition the full interval [1/2-sqrt(e0),1/2+sqrt(e0)] into 64 closed intervals [al,au], using outward-rounded global endpoints on integer grid R=10^9. In each cell use D0=e0-min_{a in cell}(a-1/2)^2, rounded up. Then x<=au,y<=1-al. Lower bound K by choosing a=max(al,x), since K increases with a for x>=y. The resulting function is (al-x)/y+(1-al-y)/x for x<al, otherwise (1-x-y)/x. On the domain 0<y<=x, y<=1-al it is coordinatewise nonincreasing: both partial derivatives are nonpositive on each piece and the pieces agree at x=al. For a box intersected with x>=y, clip its upper y to upper x, then evaluate K at the upper corner, clipped below at zero. Monotonic comparison can increase x first and then y, so it stays in x>=y. This remains a lower bound even if the upper corner has x+y>1. Initialize x>= (L-2D0)/(1-al), y>=(L-2D0)/au. Discard impossible boxes using xy>=L-2D0, x+y<=1 and x>=y. Evaluate upper B1 and B2 using lower x,y in the negative squares, upper x/lower y in their ratio, and lower K (both K coefficients are negative). If max(B1,B2)<t0, exclude the box. Otherwise bisect the longer dimension. Inability to exclude at depth 30, resolution limit or 500000 boxes per split cell means FAILURE, not success.

Integer details: floor t0 and L to units of 1/R, ceil e0 and global upper a. Subtract floor of the minimum squared imbalance in the cell from the upper e0. Floor the two support lower bounds. Floor each nonnegative part of K; in the branch with possibly negative 1-x-y clip to zero before flooring. Round the base upward by flooring the subtracted square term, floor the subtracted K products, and ceil the positive ratio term. The C++ code uses 128-bit intermediates, integer arithmetic, and closed boxes covering their parent. Every accepted query must pass every split cell. The largest input scale is 10^9 and intermediate products fit within signed 128 bits. Failed queries are ignored in integration.

## 4. Static envelope and disjoint deficit areas

Use the Gruslys–Letzter static envelope E(t) as derived in Section 7 of the consolidated paper. E(t)=t for t<=1/4; for t=t(v)=(v^4-v^2+2v)/(2(1+v^2)^2), v>=1, E(t)=v/(1+v^2)^2. Here t is increasing (derivative (v-1)(3v^2-1)/(1+v^2)^3) and E decreasing. Its integral is 1/48+pi/128. All live original edges are nontriangular, so the static bound applies along ANY suffix, not just legal suffixes. The static finite normalized envelope has uniformly vanishing errors as established from the external theorem and compact class proportions.

For disjoint v intervals [u/1000,(u+10)/1000] (u=2000,2010,...,3590), let t0,t1 be the time endpoints. For each gap g in [.0004,.0003,.0002,.0001], test target T=E(t1)-g. If excluded at t>=t0, live mass is below E(t1)-g<=E(t)-g throughout the interval. Credit (t1-t0)*g to the area deficit, taking only the largest certified gap per interval. All times exceed 1/4. The prefix density defect delta_actual=1/4-h independently forces an area loss >=delta_actual^2/2 on [h,1/4] because the original live count is <=h there. This prefix loss and the later-time loss occur on disjoint intervals, so they ADD. This is important when a suffix certificate alone has less area than the target.

Actual 64-cell runs, all with exact arithmetic and rational comparisons:
delta    I0            successful time bins    all boxes (including failed queries)   conservative later-area lower (denominator 10^12)
.00335   .000455280    39                      22,823,493                             8,846,232
.00340   .000467545    31                      17,760,031                             5,877,823
.00345   .000479983     7                      13,585,846                               463,452
The displayed lower areas are floor(exact area *10^12)/10^12. No floating-point decisions are used. The third run does NOT pass the suffix-only area criterion. It is used only for its strictly positive area. Earlier 32-cell and single-cell experiments are not needed for the theorem.

Set target deficit A=4761/800000000=(.00345)^2/2.
Case 1: delta_actual<=.00335: later deficit >=8846232/10^12>A.
Case 2: .00335<delta_actual<=.0034: deficit >=(.00335)^2/2+5877823/10^12>A.
Case 3: .0034<delta_actual<=.00345: deficit >=(.0034)^2/2+463452/10^12>A.
Case 4: delta_actual>.00345: prefix deficit >=A.
This covers all triangle-free H by Mantel. Along any sequence of filtrations pass to the normalized Riemann integral: the excluded time intervals are fixed, strict finite cut certificates apply uniformly, endpoints create vanishing discretization error, and elsewhere the uniform static envelope applies. Hence limsup Q_n/n^4 <= the claimed bound. The transfer theorem yields the same leading bound for unrestricted Betti persistence uniformly over fields. No fixed-H finite equality of Q* and Betti persistence is asserted.

## 5. Reproduction and limitations

g++ -O3 -std=c++17 box.cpp -o box
python3 certify.py .00335
python3 certify.py .0034
python3 certify.py .00345

Outputs in results.txt are from actual runs. The first two individually pass the suffix-only criterion; the third fails it but contributes positive area, as explicitly described. All three are used in the four-case proof. The result improves the prior reported global upper constant; the remaining absolute gap to B* is about .001643780468. This is not a proof of the generalized conjecture, nor a claim of external novelty. The argument relies on the cited static theorem and sampling transfer, and has not received independent peer review or Lean kernel verification. Main only; collaborator branches unchanged. The new proof has not yet been incorporated into the existing PDF.
