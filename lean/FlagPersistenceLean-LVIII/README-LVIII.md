# LVIII — Four-block crossed-pair products and lifted mixed-omission relaxation

Scope: arbitrary finite graph J with designated live nontriangular edges. No maximum-cut hypothesis. No new global integral bound or Lean kernel verification.

## 1. Four-block theorem

Let U,V be nonempty subsets of one cut side, W,Z of the other, permitting coincidence or overlap on the same side. All counts are divided by n^2. Write l(P,Q),d(P,Q) for live and missing cross masses and m(P,Q) for ordered same-side missing-pair mass (including diagonals). Then

l(U,W) l(V,Z) <= m(U,V) m(W,Z)+d(U,Z) d(V,W).

Proof: sample u,v,w,z independently in their respective sets. If uw,vz are live and either uv or wz is present, both uz and vw must be absent, or a designated live edge lies in a triangle. Thus the two-live event is contained in the union of the both-internal-missing and both-crossed-missing events. Each product event uses disjoint independent coordinates, even when sampled vertices coincide. Multiply the probability inequality by |U||V||W||Z|/n^4.

Using LVII notation h_A=m(X,R),h_B=m(Y,S), the new constraint is
h_A*h_B >= P=max(0,l0*l3-d1*d2,l1*l2-d0*d3).
The capacities are H_A=xr,H_B=ys. Given prior independent lower bounds h_A>=a0,h_B>=b0, if a0*b0>=P the minimum sum is a0+b0. Otherwise P>0 and feasibility requires lo=max(a0,P/H_B)<=hi=min(H_A,P/b0), interpreting P/0 as infinity. Let z=clamp(sqrt(P),lo,hi). The exact minimum sum in this relaxation is z+P/z. Indeed an optimizer can reduce the product to equality without increasing either coordinate; on that hyperbola the sum decreases then increases about sqrt(P). It strictly improves the independent sum when a0*b0<P.

## 2. Lifted linear relaxation

At fixed support and omission parameters, add h_A,h_B to the eight LVII variables and keep the shared, LVI and LVII constraints. The three lower bounds on h_A are
r*l0/y-x*d1/y;
r*l0/y-r*d0/y-x*(d1-l1+d3)/y;
r*l0/y-r*(d0+d2)/y-x*(d1+d3-l1-l3)/y.
Obtain h_B bounds by exchanging sides (x,y), (r,s), (1,2). Add 0<=h_A<=xr,0<=h_B<=ys. The density objective is base-(mu_R+mu_S)/2-sum d-h_A-h_B, where base=(1-x^2-y^2)/2 and mu_R=r^2*t(k_R)^2,mu_S=s^2*t(k_S)^2.

For each four-block product with distinct live blocks, upper-bound the internal product by one mixed variable times the capacity of the other pair, or by its fixed omission if within a single block. When both are mixed use both inequalities. Live upper bounds are (xy,min(ry,D),min(xs,D),min(rs,D)), lower bounds (max(0,L-2D),0,0,0), by bad-support constraints. Use the four affine product lower bounds v_hi*w+w_hi*v-v_hi*w_hi, v_lo*w+w_lo*v-v_lo*w_lo, v_lo*w, w_lo*v. For distinct crossed missing variables, d_i*d_j<=D*(d_i+d_j)/4. Combine these inequalities to obtain valid linear rows. There are two new LP variables and no additional branching dimensions. These rows currently apply at fixed support and omission parameters, not outer interval integration.

For nonnegative constraint prices z, primal objective base+c^T v and constraints Av<=b, 0<=v_i<=cap_i, the exact certificate is base+b^T z+sum cap_i*(c_i-(A^T z)_i)_+. The solver proposes prices only; the replay checks with Fraction.

## 3. Executed tests

C++17 exhaustive census: all nonempty labeled triangle-free H on n=3..5, and on n=6 with >=6 edges; every suffix subset and cut modulo exchange. 2768 graphs, 1024494 states, 31070778 cuts, 979884 valid support cuts; 13500876 product checks, including 3197208 with both pairs mixed. In 30672 cuts even integer-rounded-up old independent mixed omission minima violate the new product constraint. All have positive missing cross mass. All integer assertions passed. These are conditional block comparisons, not exact Q* optimizations.

700 candidate tuples attempted; 325 exactly feasible old lifted witnesses, 72 strictly improved by certified new dual prices. Strongest recorded separation: a=53/100,x=9/50,y=2/25,D=7/250,L=6/125,k_R=61/100,k_S=51/100. Old lifted feasible value 2141631909164653322711728740439/6011409898241315526912724115000; new certified upper 81023830521442302249980513862473/233171869356028519800000000000000 = .34748544387113683. Same old d,l vector checked directly against original LVII branch, with feasible value 1073233978427498490151560049267/3005704949120657763456362057500 = .3570656456953572. Exact strict gap .009580201824220374. No assertion that this vector is realizable as a graph or that it excludes all support/omission parameters.

The earlier LVII 307-node/154-leaf fixed cover independently replayed from ZIP, exactly reproducing .386997375727095. No new global integral certificate, LII remains a reported bound pending complete independent reproduction. No paper update, no Lean kernel check. Next: uniform outer-box and inner-omission certification using these new linear cuts.
