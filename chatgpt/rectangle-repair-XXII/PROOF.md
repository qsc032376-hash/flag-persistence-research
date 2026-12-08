# Rectangle repair XXII — overlap-aware capacity and a near-Mantel positive replacement theorem

Scope: Q is the prefix-only nontriangular-edge lifetime objective of XX/XXI. We prove a uniform positive complete-bipartite replacement for sufficiently large graphs with prefix density at least 1/4 - 1/2000000, allowing a different cut and a completely new order. This is not a same-cut monotonicity theorem, not a proof over the full high-density region, and not a new global upper bound on C*. No Lean kernel check.

## 1. Joint gain optimization with event deletion

Use XX's triangle-free H subset J, patch set P and original suffix f_t. Set x_f=0 outside P and independently promote p with probability x_p. Let S=sum_p x_p. At t, let D_t be the old live edges. For each e in D_t let R(e,t) be the set of absent patch edges whose promotion creates a triangle with e and an already-present edge. Triangle-freeness of J precludes a triangle with two promoted witness edges. The event edge f_t is already present at original rank t and therefore is not in R(e,t). For e in P with e != f_t and virtual death d_e>t define R(e,t) by the same witness rule. The two sets exclude e.

Set a_j(e,t)=sum over j-element subsets I of R(e,t) of prod_(p in I) x_p and A_j(t)=sum_(e in D_t) a_j(e,t). Then the old triangle-loss expectation ell_t=sum_(e in D_t) [1-prod_(p in R(e,t))(1-x_p)] obeys
max(0,A_1-A_2,A_1^2/(A_1+2A_2)) <= ell_t <= min(|D_t|,A_1,A_1-A_2+A_3).
The zero-denominator ratio is zero. Since event deletion is independent of the absent witnesses for that event, the total old loss is EXACTLY
D_old=sum_t [x_f_t |D_t|+(1-x_f_t) ell_t].
The new reward is EXACTLY
B_new=sum_t sum_(e in P, e!=f_t, d_e>t) x_e(1-x_f_t) prod_(p in R(e,t))(1-x_p).
In particular lower bound the product by max(0,1-a_1,1-a_1+a_2-a_3). Using the upper bound on ell_t and this lower bound for B_new gives a certified lower bound G(x) on the exact gain
E Delta Q=(h+1)S+(S^2-sum_p x_p^2)/2+B_new-D_old.
Here h is the integer prefix edge count. If G(x)>0, XX's individual-edge conditional-expectation rounding yields a deterministic improvement. Do not round whole tied probability blocks by the multiaffine argument.

These inequalities give a joint capacity optimization: retain the nonnegative signature variables and masked intersections of XXI, their product consistency in each vertex block, and the above moment/union constraints and objective. For uniform proofs over input instances, one must show that for every feasible input there exists x with positive gain (or allow a different replacement). A feasible moment relaxation alone does not prove this quantified statement; its graphical realizability is not established.

## 2. Global time-capacity projection

Now H is an arbitrary triangle-free prefix, not necessarily bipartite. Normalize vertex counts by n and edge counts/time by n^2. Write h=|H|/n^2 and delta=1/4-h. Let A be the H-neighborhood of a maximum-degree vertex, B its complement, a=|A|/n, b=1-a. A is independent. Let i be the normalized number of H-internal edges in B. Summing H-degrees over B gives h+i<=ab because every degree is at most an. Hence i<=delta, |a-1/2|<=sqrt(delta), and the initial missing cross mass D=ab-h+i<=2delta.

Fix a positive threshold tau. Mark a vertex bad if it misses at least tau*n opposite-side neighbors in H. Its good complement has missing degree less than tau*n at every later time. The total normalized bad mass z is at most 2D/tau<=4delta/tau by counting the two ends of each missing cross edge. Let c=max(a,b) and w=cz. At any time the normalized count of cross edges incident to bad vertices is at most w, and the count of internal edges incident to bad vertices is also at most w (each bad vertex has at most cn possible neighbors of the relevant type).

For each side call a good vertex active at time t iff it has a good internal neighbor in the current graph. Write u,v for normalized active masses in A,B. Let D_t^g be the currently live old cross edges with two good endpoints. For good witness vertices form the XXI rectangles using internal adjacency and currently absent opposite-side edges, masking to D_t^g. In this general cut the absent edges need not be an admissible triangle-free patch set; the rectangle identity is used only to bound the current graph's capacity. The union consists EXACTLY of D_t^g edges touching at least one active endpoint: if uv is live and u has a good internal neighbor w', then w'v must be absent, else a triangle kills uv. The converse is immediate from rectangle membership. If U denotes this union's normalized size, select one good internal neighbor for each active vertex. Its live opposite neighbors are a subset of that neighbor's missing neighbors, so
U <= tau(u+v) <= tau.
Count union edges, not multiplicities. If C_j are the unnormalized masked intersection moments, also impose XXI's bounds, in particular C_1^2 <= n^2 U(C_1+2C_2), and n^2 U<=C_1-C_2+C_3 and <=C_1. These can be imposed cellwise with signature constraints; the following analytic projection needs only the exact union identity and the upper bound tau(u+v). Unactivated good cross-live edges are at most (a-u)(b-v)n^2. Old internal live edges are at most i*n^2. Thus for the total old live density L(t),
L(t)<= min(h, i+w+U+(a-u)(b-v)).
All internal edges with two good endpoints lie in the active sets; their total normalized count is at most (u^2+v^2)/2. Since present cross mass is at most ab and other internal mass at most w, total graph edge density satisfies
t<=ab+w+(u^2+v^2)/2.
These joint constraints hold for every time and every original suffix, without disjointness or bounded witness multiplicity.

Define F_c(s)=max (c-u)(c-v) over 0<=u,v<=c, u^2+v^2>=2s, for 0<=s<=c^2, and F_c(s)=0 for s>c^2. It is nonnegative and nonincreasing. At t>=ab+w the actual state is feasible, hence
L(t)<=min(h, i+w+tau+F_c(t-ab-w)).
At earlier t use L(t)<=h. Replacing a,b by their common upper bound c is a relaxation; no equality with the actual optimum is claimed.

## 3. Exact integration of the relaxed envelope

Put c=1/2 first. The maximum is attained on the circle u^2+v^2=2s because reducing the coordinates increases the product. Put r=sqrt(2s), and m=u+v. The product equals 1/4-m/2+(m^2-r^2)/2, a convex function of m. Its maximum occurs at the endpoints of the feasible interval of m. For 0<=r<=1/2 these correspond to (r,0) and (r/sqrt(2),r/sqrt(2)); their difference (diagonal minus axial) is r(r-(sqrt(2)-1))/2. For 1/2<r<=1/sqrt(2) the lower endpoint has one coordinate 1/2 and zero product, and the diagonal maximizes. Consequently
F_(1/2)(s)=1/4-r/2 for 0<=r<=sqrt(2)-1,
and (1/2-r/sqrt(2))^2 for sqrt(2)-1<=r<=1/sqrt(2).
Integrating with ds=r dr gives
I_0=int_0^(1/4) F_(1/2)(s) ds = 23/32-sqrt(2)/2.
Scaling gives int_0^infty F_c(s) ds = (2c)^4 I_0.

The Q prefix score normalized by n^4 is h^2/2+h/(2n^2). The suffix sum is a right-endpoint Riemann sum of L(t) at step 1/n^2. Majorize L by h until t_0=ab+w, then by min(h,i+w+tau+F_c(t-t_0)); this is nonincreasing, so its right sum is bounded by its integral to 1/2. For the parameter range below t_0<1/2; the prefix ends no later than t_0. Bound the early length by delta+w and the late length by 1/4+delta, and extend the nonnegative F integral to infinity. Therefore
Q(H,pi)/n^4 <= 1/32 + (delta+w)/4 + (1/4+delta)(delta+w+tau) + (2c)^4 I_0 + 1/(8n^2).
Every term is nonnegative; using upper bounds for delta,c,z and w is valid. This applies uniformly to all suffix orders and arbitrary triangle-free H.

## 4. Strict high-density replacement

Take delta_0=1/2000000, tau=1/700, c_0=50071/100000 (sqrt(delta_0)<71/100000), z_0=4delta_0/tau=7/5000, w_0=c_0*z_0. Lower bound sqrt(2) by 141421356/100000000, as certified by squaring. Substitution gives the rational upper bound
U_0=95522405583297279266758487/2187500000000000000000000000
=0.04366738540950733... < 0.043668.
The exact arithmetic is checked by verify.py.

Use an explicit replacement complete bipartite prefix with limiting side masses p=7/16 and q=9/16. First expand a nested clique in the q-side up to mass k=1/2, then expand the entire p-side clique, then finish remaining edges. During the first expansion the old live mass is p(q-v) at activated mass v and the insertion measure is v dv. During the second it is (q-k)(p-u) and the measure is u du. Rounding these sizes to integers changes the limiting score by O(1/n) uniformly. The exact limiting Q score of this explicit order is
B_0=(pq)^2/2+p(q*k^2/2-k^3/3)+(q-k)p^3/6
=2863/65536=0.0436859130859375.
Thus B_0-U_0> 18/1000000. For every sufficiently large n and every triangle-free H of density h>=1/4-1/2000000, every suffix has strictly smaller Q than this explicit replacement. Equivalently there is an asymptotic uniform positive replacement gap (liminf normalized gain >= B_0-U_0). This is a genuine global replacement result for the stated small high-density band, including nonbipartite H, but it may delete original internal edges or change the cut and does not imply positivity of the same-cut promotion polynomial. It excludes these densities from any asymptotically extremizing sequence for Q_n. Via the repository's uniform global Q_n transfer it is relevant to asymptotic total persistence, but does not assert a finite fixed-prefix Betti comparison.

## 5. Remaining obligations

The overlap-aware gain and capacity constraints are now explicit and a nonempty near-Mantel band has a uniform strict comparison. The bound is deliberately conservative and uses a simple projection of the overlap system, not a solved full moment hierarchy. The remaining density range, especially around the optimal bipartite density alpha_*(1-alpha_*) about 0.24546 and the prior high-density repair region, remains open. Need additional control of bad-vertex masses and live-neighbor correlations (or an independent stability inequality) and a quantified optimization certificate. No Lean verification, external novelty claim, or proof of C*=B*.
