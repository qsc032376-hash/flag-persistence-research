# Phase VIII — Induced-subgraph certificates and an improved temporal gap
Research draft, 2026-12-05. Not peer reviewed or formally verified.

## Scope
Let T(G) count edges in no triangle. Let Q_n maximize sum_i T(G_i) over all complete edgewise filtrations of K_n. The preceding Phase VI–VII arguments establish lim Q_n/n^4 = C_*, where C_* is the global degree-one Betti total-persistence limit, independently of coefficient field. This phase uses that identification, and the Phase VI static envelope from Gruslys–Letzter. The finite combinatorial arguments below do not depend on either theorem. We do not settle complete-bipartite global optimality.

## 1. Four-vertex sampling theorem
For an edge e let b_e be its insertion time and d_e its first triangle time. For n>=3, sum_i T(G_i)=sum_e(d_e-b_e). Define L(e,f)=1 if b_e<=b_f<d_e, otherwise 0. Let D(order)=sum_{e,f disjoint} L(e,f), and let D_n be its maximum. Each unordered pair of distinct edges can contribute at most once, and exactly n*binom(n-1,2) unordered pairs have a common endpoint. Hence

D_n <= Q_n <= D_n + n*binom(n-1,2) + binom(n,2).

For n>=k>=4, restrict the edge order to a k-element vertex subset S. Every contributing disjoint pair with its four endpoints in S still contributes in the restriction: the order of the pair is unchanged and deleting vertices cannot create a triangle. Summing over S gives D(order)*binom(n-4,k-4)<=binom(n,k)*D_k. Maximizing and dividing yields

D_n/(n)_4 <= D_k/(k)_4, where (n)_4=n(n-1)(n-2)(n-3).

Thus U_k=D_k/(k)_4 is nonincreasing. Also U_k<=1/8 because D_k<=3*binom(k,4). Since D_n and Q_n differ by O(n^3), C_*<=U_k for each k.

For the reverse direction, blow up a fixed D_k-maximizing template by replacing each vertex with s independent clones, and insert the s^2 clone edges for each template edge as a contiguous block in the template order. At any contributing disjoint pair (e,f), all s^2 clone edges for e are present and nontriangular throughout the whole block for f: the full template graph after f has no triangle containing e, and every clone triangle would project to a template triangle (no within-class edges yet). Hence each contributing pair yields s^4 terms in the objective, with no double counting across e,f. Append the remaining edges after all cross-class blocks. The lower bound C_*>=D_k/k^4 follows by s->infinity. Even without using Phase VI, the same upper and lower prove convergence of Q_n/n^4: for arbitrary large vertex counts use s=floor(n/k) with leftover isolated vertices until the final appended edges. Upper and lower differ by at most (1/8)(1-(k)_4/k^4)<=3/(4k). In particular U_k decreases to C_*, and its finite error is explicit. This is a finite hierarchy, not a practical fast solution at large k.

## 2. Stronger blow-up bound from Q_k
Choose a Q_k-maximizing order. Let B be the number of template edges that create no triangle at insertion. These edges form a triangle-free graph (if they contained a triangle, its last edge would create that triangle), so B<=floor(k^2/4) by Mantel. Blow up each template vertex into s clones. During the block inserting template edge f at time i, all clone edges of the T(G_i) surviving template edges other than f remain alive throughout. If f is triangle-free at insertion, its clone edges also survive as they are added. The block then contributes at least s^4*(T(G_i)-1)+(s^2)(s^2+1)/2, while a triangle-creating insertion contributes at least s^4*T(G_i). Summing gives

C_* >= (Q_k - B/2)/k^4 >= (Q_k - floor(k^2/4)/2)/k^4.

Consequently C_*(k)_4 <= Q_k <= C_* k^4 + floor(k^2/4)/2. This explicit finite-size statement concerns Q_k, not the Betti objective M_k; the previous asymptotic identification does not give an effective error rate for M_k.

## 3. Exact transition and finite calculations
Use a DP over isomorphism classes of graphs, with two independent objective values. When f is added to G, compute alive(G+f) (the bitmask of all nontriangular edges). The Q transition adds its popcount. The D transition adds the popcount of alive(G+f) intersected with the mask of edges disjoint from f. The reward is computed in the original labeling before canonicalizing G+f, and is invariant under relabeling the entire transition. Thus an optimal predecessor can be transported to any isomorphic graph and the recurrence is exact. Both maxima may be attained by different orders. sample_dp.cpp uses individualization/refinement with exact branching up to interchangeable twins; n=3..9 state counts match the known unlabeled graph counts. verify.py independently checks n<=6 by all labeled graph masks. At n=9, Q=254, D=164, U=41/756=0.05423280423..., which is weaker than the previously established analytic upper. No full n>=10 computation has been made. These are not M_n values.

## 4. Improved analytic temporal bound
Use the Phase VII Q-normal form (triangle-free prefix H; every subsequent insertion creates a triangle; hence all suffix alive edges belong to H). Let delta=12/100000. If e(H)/n^2<1/4-delta, then T(G_i)/n^2<=min(i/n^2,1/4-delta), yielding a loss delta^2/2 below the static envelope on [1/4-delta,1/4].

Otherwise choose a maximum-degree vertex in H. Let A be its neighborhood, B its complement, a=|A|/n, b=|B|/n, a+b=1, s=a-1/2. Define I=e(H[B])/n^2 and D=(|A||B|-e_H(A,B))/n^2 (here D denotes the missing cross-edge density, not D_n). Because A is independent and the sum of H-degrees on B is e(H)+e(H[B])<=|A||B|, we have I<=delta-s^2. Also e(H)/n^2=ab-D+I, so D<=2(delta-s^2). In particular |s|<=sqrt(delta).

For a later G, missing cross-edge density is at most D. Put eta=47/2000. Define x,y to be the proportions of all vertices in A,B having internal G-degree greater than eta*n. The edges internal to A or B with a low-degree endpoint number at most eta*(1-x-y)*n^2; all other internal edges number at most (x^2+y^2)*n^2/2. Since at most n^2/4 cross edges exist, at density t=e(G)/n^2,

t-1/4 <= (x^2+y^2)/2+eta*(1-x-y) <= z^2/2+eta*(1-z), z=sqrt(x^2+y^2).

On t in [0.352,0.3522], take R=0.4204. Exact rational arithmetic verifies eta<t-1/4 and R^2/2+eta*(1-R)<0.352-1/4. The convex quadratic on [0,R] has its maximum at an endpoint; both endpoint values are too small. Thus z>=R.

Call a vertex bad if it misses more than eta*n cross neighbors. The bad vertex counts on each side are at most D*n/eta separately; the number of cross edges incident with bad vertices is at most (a+b)D*n^2/eta=D*n^2/eta. A surviving cross edge between two nonbad vertices requires both internal degrees <=eta*n (every internal neighbor of either endpoint must be a missing cross neighbor of the other, or there is a triangle). All surviving internal edges belonged to H and number at most I*n^2. Thus

T(G)/n^2 <= (a-x)(b-y)+D/eta+I.

Radially reduce (x,y) to length R; the product can only increase because 0<=x<=a and 0<=y<=b. Denote the reduced coordinates again by x,y. Then

(a-x)(b-y)=1/4-(x+y)/2+xy+s(x-y)-s^2.

The balanced part is convex in x+y on [R,sqrt(2)*R] since xy=((x+y)^2-R^2)/2. Hence it is at most max( (1/2)(1/2-R),(1/2-R/sqrt(2))^2 ). Also |x-y|<=R. Combining with the bounds on D,I and completing the square in |s| gives

T(G)/n^2 <= max((1/2)(1/2-R),(1/2-R/sqrt(2))^2)+2delta/eta+delta+R^2*eta/(8(1+eta)).

Replace R/sqrt(2) by the certified lower bound 0.2972 (its square times 2 is <R^2); both numbers are below 1/2. The right side is at most 249988735537/4810450000000 = 0.051967848233949... . From the Gruslys–Letzter feasible static construction with parameter u=12/5 (Phase VI), edge density 10068/28561>0.3522 and alive density 1500/28561=0.052519169496866... . Hence the static envelope is at least the latter value on this entire interval. The area loss exceeds 1.10264e-7, which is greater than delta^2/2=9/1250000000=7.2e-9. The low-prefix case above yields the same guaranteed minimum loss. Integrating the uniform static envelope outside the indicated loss interval proves

C_* <= 1/48 + pi/128 - 9/1250000000.

This is a factor 16 improvement in the guaranteed subtraction from the static upper, not a factor 16 reduction in the remaining gap to the bipartite lower. The absolute improvement is small. The proof uses the preceding normal form, asymptotic identification, and published static extremal result. The new constants are checked exactly in verify.py; that script is not a formal proof of the structural inequalities.

## Reproduction and limits
Compile: g++ -O3 -std=c++17 sample_dp.cpp -o sample_dp; ./sample_dp 3 9 > results.csv; python verify.py. The checked outputs are in results.csv and verification.txt. No n>=10 full-state computation, Lean proof, GitHub modification, external review or novelty certification. The next target is to improve the finite hierarchy via joint local ordering constraints or weighted templates; the complete-bipartite optimality conjecture and the exact C_* remain unresolved.

References: Beers and Botnan, *Extremal Betti Numbers and Persistence in Flag Complexes*, https://doi.org/10.4230/LIPIcs.SoCG.2025.14; Gruslys and Letzter, *Minimising the number of triangular edges*, https://arxiv.org/abs/1605.00528. See prior Phase VI–VII reports for the reduction and the static envelope.
