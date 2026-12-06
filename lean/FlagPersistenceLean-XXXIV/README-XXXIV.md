# Lean-XXXIV — Degree-concentration rigidity of global maximum cuts

Scope: all finite triangle-free H. This phase derives structural inequalities, not an unrestricted Q upper constant. It complements XXXIII and does not depend on the homology transfer or on the numerical bipartite benchmark. No claim that the conjecture is solved.

## 1. Exact moment control

Use XXXIII notation: nonempty cut A,B, sizes a,b, crossing degree c_u, internal degree i_u, missing cross degree x_u, internal edges I_A,I_B, total I, missing cross pairs D. Assume local flip stability i_u<=c_u. Let E_A=D-2I_A, E_B=D-2I_B, and E=D-I, so E_A,E_B>=0 and E_A+E_B=2E.

For u in A with c_u>0 put r_u=c_u/b. XXXIII gives the exact decomposition
 E_A = sum_A t_u + sum_{uv in H[A]} (1/r_u+1/r_v-4),
 where t_u=x_u(1-i_u/c_u) for c_u>0 and t_u=x_u otherwise. Internal edges have both cross degrees positive, and r_u+r_v<=1 by triangle-freeness.

For an internal edge uv,
 1/r_u+1/r_v-4 >= (2r_u-1)^2/r_u+(2r_v-1)^2/r_v,
 since subtracting the RHS gives 4(1-r_u-r_v)>=0.
Summing over internal edges proves
 E_A >= sum_A t_u + sum_{u:c_u>0} i_u*(2r_u-1)^2/r_u.
As 0<r_u<=1 this bounds sum_A i_u*(2r_u-1)^2 by E_A (vertices with c_u=0 have i_u=0). Also
 x_u*(2r_u-1)^2
 = x_u*(1-i_u/c_u)*(2r_u-1)^2 + x_u*(i_u/c_u)*(2r_u-1)^2
 <= t_u+b*(i_u/c_u)*(2r_u-1)^2.
For c_u=0 the left side is x_u=t_u. Thus
 sum_A x_u*(2c_u/b-1)^2 <= E_A,
 sum_A i_u*(2c_u/b-1)^2 <= E_A.
Both conclusions hold symmetrically in B. These are weighted concentration inequalities, not an assertion that the unweighted degree distribution is concentrated.

## 2. Parameterized finite band constraints

For 0<gamma<1/2, let U_A={u in A: |c_u/b-1/2|<=gamma} and K=1/(4gamma^2).
The two inequalities bound the total missing cross degree and total internal degree of vertices outside U_A by K*E_A each. Thus
 D <= (1/2+gamma)*b*|U_A|+K*E_A,
 |U_A| <= D/((1/2-gamma)*b).
The number of internal edges incident to vertices outside U_A is at most their internal degree sum. Mantel on H[U_A] implies
 I_A <= |U_A|^2/4+K*E_A.
Combining these with I_A=(D-E_A)/2 gives
 D <= (1/2+gamma)*a*b+K*E_A,
 D/2 <= D^2/[4*b^2*(1/2-gamma)^2]+(K+1/2)*E_A.
Both inequalities also hold with A,B swapped. These are necessary for every locally stable cut, require no regularity, and can be optimized over gamma. They can also be combined with XXXIII's D_bb inequality by taking the minimum of independently valid upper bounds on I.

## 3. A strict uniform improvement for global maximum cuts

Claim: for every nonempty maximum cut of a triangle-free graph with D>0,
 I < (1993/2000)*D.
The constant is a sufficient one, not asserted optimal. Proof by contradiction: suppose E=D-I <= epsilon*D, epsilon=7/2000. Then E_A,E_B<=2epsilon*D. Set gamma=1/8, K=16 in section 2. Rearrange to get
 D >= L*max(a^2,b^2), L=4*(3/8)^2*(1/2-33epsilon)=6921/32000,
 D <= U*a*b, U=(5/8)/(1-32epsilon)=625/888.
Therefore max(a,b)/min(a,b)<=U/L and, writing p=a*b/n^2,
 p >= (U/L)/(1+U/L)^2 = 1920577500000/10681333869361 > 179/1000.
Also D/n^2 >= L/4=6921/128000 > 54/1000. Since D<=a*b, the original edge count h=a*b-E >= (1-epsilon)*a*b.

Here is the place where global cut optimality is essential. For every vertex w, its neighborhood in H is independent. The cut determined by that neighborhood has size sum_{v in N(w)} deg_H(v). Average this over w and use Cauchy-Schwarz to obtain C=MaxCut(H)>=sum_v deg_H(v)^2/n>=4h^2/n^2. As C=a*b-D,
 D/n^2 <= p-4*(1-epsilon)^2*p^2.
This quadratic decreases for p>=179/1000 (its derivative is 1-8*(1-epsilon)^2*p<0). Hence
 D/n^2 <= 51731577991/10^12 < 52/1000,
 contradicting D/n^2>54/1000. All comparisons are exact rational. D=0 implies I=0 by XXXIII. In particular, for every maximum cut,
 I <= min((1993/2000)*D, D/2+9D^2/(2*a*b)).
The strict constant does not follow for merely locally stable cuts: the mixed cut of K2,2 has I=D.

## 4. Implications for the global extremal program

For D>0 and global maxcut, the normalized deficit ratio E/D is bounded away from zero by 7/2000. If an optimizing sequence has macroscopic D, then its edge count falls below its cut product by at least (7/2000)*D. If E_A or E_B is small, section 1 constrains where internal edges and missing cross pairs may be concentrated, and section 2 bounds the size of the corresponding middle-degree support. This is additional information on macro-rectangle candidates beyond just their total defect mass. It does NOT eliminate all such rectangles. The observed bound I/D<=1/2 on the tested small maximum cuts is not a general theorem and is not assumed. The proof gives no new unconditional numerical bound on Q_n/n^4. Further work should use these degree-moment inequalities in capacity estimates rather than simply add overlapping omission counts.

## 5. Actual verification

The companion JS enumeration checks every nonempty labeled triangle-free graph on 3..6 vertices and every nontrivial cut modulo side swapping. It retains all locally stable cuts, checks the two integer moment inequalities on both sides and the gamma=1/8 band conditions, then checks the strict global bound on every maximum cut with D>0. Recorded run: 6221 graphs, 26426 locally stable cuts, 13028 maximum cuts, 12972 maximum cuts with positive D; no failure. The largest observed I/D among positive-D maximum cuts was 1/2. Finite tests are supplementary to the proof. The exact rational arithmetic in section 3 was separately checked with Python Fraction.

No Lean kernel verification, external review, or originality claim relative to graph-theory literature. Only main updated, other branches unchanged.
