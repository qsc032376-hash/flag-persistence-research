# XLVIII — Quadratic bad-support omission penalty and improved uniform leading bound

## Scope and result
For a triangle-free prefix H and arbitrary suffix state J, count only original H edges not contained in any J triangle. The finite inequalities below are unconditional. The asymptotic bound imports XLV/XLVI cut repair, the Gruslys–Letzter static envelope, and Junqi's homological transfer. No Lean kernel certification or independent peer review. The unrestricted equality with B* remains open.

Theorem: C* <= 1/48 + pi/128 - 7103889/10^12 = .04536992205050359... . This improves XLVI by 587839/10^12. B* remains .0437272942214410... .

## 1. Four rectangles and new omission inequality
Use vertex masses in units of n and edge counts in units of n^2. Take any cut A,B of sizes a,b. Let l(v) be its live original cross degree and m(v) the currently missing cross degree. Write X={v in A:l(v)>m(v)}, Y similarly, with masses x,y>0. Let R=A minus X, S=B minus Y, masses r=a-x,s=b-y. These supports X,Y are independent in J: for any internal J edge uv, l(u)<=m(v), l(v)<=m(u), since all cross neighbors supporting a live edge must be missing from the opposite internal endpoint. Both strict inequalities l>m would be contradictory.

Use d0,d1,d2,d3 for missing cross masses on X times Y, R times Y, X times S, R times S respectively. Use l0,l1,l2,l3 for corresponding live cross masses, Lc=sum l_i, D=sum d_i, and K=r/y+s/x. By definition of the bad supports, l1+l3<=d1+d3 and l2+l3<=d2+d3. Hence l0>=Lc-2D and xy>=Lc-2D.

Lemma (quadratic omission bound):
 e_J(R)/n^2 <= r^2/2 - r(l1-d1)/(2y) - d1^2/(2y^2).
Proof. For every live edge uv with u in R,v in Y, each internal J-neighbor of u in R is a missing cross neighbor of v in R. Thus d_J[R](u)/n <= m_R(v), where m_R(v) is normalized missing degree into R. Write l_Y(u) and l_R(v) for the corresponding normalized live degrees. Summing over live edges (and normalizing the vertex sum by n) gives
 avg_{u in R} l_Y(u) d_J[R](u)/n <= avg_{v in Y} l_R(v)m_R(v).
Here avg over a set means sum divided by n, not by its size. Since live and missing neighbors are disjoint, l_R(v)<=r-m_R(v). By Cauchy-Schwarz, avg_{v in Y} m_R(v)^2>=d1^2/y. The RHS is therefore <=r*d1-d1^2/y. On the other hand l_Y(u)<=y and r-d_J[R](u)/n>=0. Consequently
 y*(r^2-2e_J(R)/n^2) >= avg_{u in R} l_Y(u)*(r-d_J[R](u)/n)
 >= r*l1-r*d1+d1^2/y.
Rearrange. The corresponding bound for e_J(S) exchanges r,y,l1,d1 with s,x,l2,d2. This includes the finite diagonal slack and has no missing O(1/n) term. QED.

## 2. Strengthened master inequality
For v in R write k for its normalized internal J-degree into X and m_Y for missing cross degree into Y. Every live edge in X times Y either has its X endpoint outside these k neighbors or its Y endpoint missing from v. Hence l0<= (x-k)*y+k*m_Y <= (x-k)*y+x*m_Y. Integrating gives e_J(R,X)/n^2 <= r*(x-l0/y)+(x/y)*d1. Symmetrically e_J(S,Y)/n^2 <= s*(y-l0/x)+(y/x)*d2. Add the two preceding quadratic bounds, these cross-internal bounds, zero internal edges of X,Y, and current cross density ab-D. Put t=e(J)/n^2, A0=r/(2y), B0=s/(2x), so A0+B0=K/2. This gives
 t <= (1-x^2-y^2)/2 - K*l0 + (x/y)*d1 + (y/x)*d2 - D
      - A0*(l1-d1) - B0*(l2-d2) - d1^2/(2y^2) - d2^2/(2x^2).
Replace l0 by Lc-l1-l2-l3. The coefficient of l1 is K-A0>=0, that of l2 is K-B0>=0. Apply l1<=d1+d3-l3 and l2<=d2+d3-l3; the remaining l3 coefficient is -K/2<=0. Thus
 t <= (1-x^2-y^2)/2 - K*Lc
      + (K+x/y-1)*d1 + (K+y/x-1)*d2 + (3K/2-1)*d3 - d0
      - d1^2/(2y^2) - d2^2/(2x^2).
This strictly strengthens the corresponding four-rectangle bound from XLV in any state with a nonzero d1 or d2, or d3*K>0. The missing-pair capacity is no longer treated as independent of the existing live neighbors. No double-counting: internal R,R and S,S omissions are separate from the R,X and S,Y edge counts.

## 3. Tangent certificates
Relabel sides so x>=y. Let L be a lower bound for Lc and D0 an upper bound for D, with L>2D0. Denote base=(1-x^2-y^2)/2. For arbitrary theta>=0,
 d1^2/(2y^2)>=theta*d1-theta^2*y^2/2.
Drop the other square and use the maximum coefficient (including 0) for D0. The result is
 t<=theta^2*y^2/2+max(B1-D0*theta,B2,B3),
 B1=base-(L-D0)*K+D0*(x/y-1),
 B2=base-(L-3D0/2)*K-D0,
 B3=base-(L-D0)*K.
Here B3 bounds the d2 branch using y/x<=1, and also the zero-coefficient and d0 branches. At theta=0 the sharper max(B1,B2) suffices since B1>=B3. These are safe even when D<D0, because the coefficient maximum includes zero. In each closed rational support box, use the monotone lower K and outward base/ratio upper bounds of XLV, and the upper y for the tangent cost. Choose theta on a 1/1000 grid from box bounds, clipped to [0,100]. Any such nonnegative choice is valid; no assertion of optimality of the choice. The integer C++ implementation floors subtracted nonnegative quantities and ceilings positive additions, uses 128-bit intermediates and never credits an unfinished box. In particular B2's subtracted numerator is (2L-3D0)*K with denominator 2R, R=10^9. This replaces the older 2K-1 coefficient and adds a penalty even when the K+x/y-1 branch binds.

## 4. Uniform integral certificate
Use XLVI's completed-square cut repair with delta upper for prefix defect d=1/4-h. For the repaired cut internal edge mass <=I0; thus target total live T implies L=T-I0. Current D+(a-1/2)^2<=delta+I0, as before. Divide the full split interval into either 128 or 256 closed cells. Use integer scale 10^9 and the strengthened master bounds from section 3, with the same support boxes and rigorous branch exclusions of XLV. The static envelope E(t) and t(v) are exactly the preceding phase. For each interval in v in [2.2,3.3] of width .01 or .005, try gaps .001,.0007,.0005,.0003,.0002,.0001,.00005,.000025,.00001,.000005. Credit only largest successful gap times t(right)-t(left), where the target is E(t(right))-gap and density t(left). The support bound is uniform for all suffix stages with density at least t(left). All decisions use exact integer/fraction arithmetic. The following three actual completed runs are sufficient:
delta | cells | v step | I0 upper | successful intervals | boxes (including failures) | later loss numerator at scale 10^12
.00360 |128|.01| .000433320 |50|36774291|11421139
.00374 |256|.005| .000461713 |45|94143942|1075648
.00376 |256|.005| .000465836 |20|81269495|105983
The .00360 run predates addition of the .000025/.000005 gaps to the list? It used the full list shown here, as confirmed by the executed script. The areas are floored, never rounded to nearest. In this layer the prior XLVI late area was 349264/10^12; new lower bound is over 32 times larger (grid configurations differ, so not a controlled comparison of only the inequality). Additional attempted layers .00377,.00378,.00379 at 256 cells and .005 grid credited zero late intervals. No claim of their exclusion by that certificate.

As in XLVI, prefix loss is d^2/2. On [t(1),t(1.03)] the early suffix loss is at least integral max(0,E(t)-(1/4-d)) dt; use 300 rational right-endpoint rectangles for a lower bound, monotone in d. Prefix, early and later intervals are disjoint. The four-case exact check gives:
 d<=.00360: loss >=11421139/10^12;
 .00360<d<=.00374: loss >=7586430/10^12;
 .00374<d<=.00376: loss >=7134313/10^12;
 d>.00376: loss >=7103889/10^12 (prefix + early alone, with early lower numerator 35089 at d=.00376).
Each is at least 7103889/10^12. Apply the static upper integral 1/48+pi/128 and the uniform vanishing finite errors and Riemann sums as in XLV/XLVI. This gives the theorem. The exact transfer is needed only for the final assertion about unrestricted Betti persistence, not the lifetime inequalities.

## 5. Finite validation
Actual exhaustive validation over every nonempty labeled triangle-free graph on n=3,4,5, and all such n=6 graphs with >=6 edges. Enumerate all suffix subsets and nontrivial cuts modulo side exchange. After relabeling supports to x>=y, check both quadratic omission lemmas, independence, the master inequality and a tangent at theta=1/4 by integer arithmetic. Cumulative:
n graphs states cuts tested_nonempty_supports strict_four_rectangle_gain strict_theta_quarter_vs_old_max
3 6 18 54 9 0 0
4 46 590 4058 334 168 168
5 433 42734 636218 25949 19878 18348
6 2768 1024494 31070778 979884 883788 806028
All assertions passed. An initial validation loop swapped the loop's cut mask and stalled; fixed by separating the immutable enumeration mask from the working mask, then reran the full corrected enumeration. These are state/cut comparisons, not independent isomorphism classes or full Q* optimizations.

## 6. Reproduction and limitations
g++ -O3 -std=c++17 box.cpp -o box
python3 certify.py .0036 128 10
python3 certify.py .00374 256 5
python3 certify.py .00376 256 5
python3 global_check.py
g++ -O3 -std=c++17 verify.cpp -o verify
./verify
The final checker uses the recorded lower numerators; rerun the preceding three certificates for independent reproduction. The new bound is an incremental global improvement, not proof of asymptotic equality or resolution of macroscopic rectangles. Main only; no changes to collaborators' branches. The consolidated PDF has not been updated. No novelty or formal Lean check claim.
