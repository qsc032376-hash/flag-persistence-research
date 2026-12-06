# LXI–LXX continuation and LXXI–LXXX initial work: core rigidity and continuous deficit certificates

Research draft, 2026-12-05. The unrestricted symmetric C5 negative quadratic term (LXI–LXX) is NOT proved. The continuous-weight exclusion program (LXXI–LXXX) has begun, but full coverage is NOT proved. No global extremal improvement, external review, Lean formalization, or GitHub update. We work with the lifecycle score Q, counting nontriangular edges after each edge insertion. Its transfer to asymptotic first Betti persistence for fixed positive maximal-triangle-free blow-up templates uses the earlier Phase XXX–XXXIII audit theorem. We use the restricted bipartite limit B and the many-isolate repair lemma from the earlier drafts, explicitly as dependencies; the new continuous deficit certificate is independently proved below and uses only the constructive comparison benchmark 0.0437272 (Phase XXX–XXXIII rational lower certificate).

## 1. Finite bipartite rigidity lemma (new)

Let a full K_{p,q} prefix be followed by arbitrary internal edges, with p,q>=2, n=p+q. Write Q_opt(p,q) for the exact optimum of this class, Q for the actual score, and Delta=Q_opt-Q>=0. For j>=1 let k(j) be the least integer k with binom(k,2)>=j; k(0)=0. At every step the actual number of active (internally incident) vertices on each side is at least k(j), where j is the number of internal edges on that side. Replace both within-side orders by growing cliques, retaining the sequence of side choices. The canonical score is pointwise no smaller. Block i (i=1,...,p-1) consists of i edges that activate a new vertex (the first block activates two); after its first edge the active count is i+1. Pack each block immediately after its first edge. Moving its trailing edges before intervening opposite-side events cannot decrease the score: the moved edges see at least as many opposite untouched vertices, and the opposite events see the same active count on the moved side. Packing preserves the relative order of block starts. Both changes together increase Q by at most Delta.

Set f_p(i)=i(p-i-1). Let l_p=max(1,floor(3p/4)-1), and replace f_p(1),...,f_p(l_p) by their mean to define g_p (similarly for q). This mean maximizes initial-segment means of f_p, since the k-term mean is (k+1)(3p-2k-4)/6, with consecutive difference (3p-4k-8)/6. Thus g_p is nonincreasing, prefix-sum dominates f_p, and has the same total. In a packed order, each cross pair of blocks i,j contributes f_p(i) if the p block comes first, f_q(j) otherwise, up to an extra E>=0 bounded by sum f_p+sum f_q=binom(p,3)+binom(q,3). Indeed the number of untouched vertices on the opposite side equals the number of its remaining blocks, except when no block there has started, when it is one more. The multiplier of f_p along its own chain is nonincreasing; summation by parts proves that replacing f_p by g_p increases or preserves the cross-pair sum. Sorting the two smoothed sequences in descending order, keeping each initial plateau together (tie orders arbitrary at the plateau level), attains H=sum_{i,j} max(g_p(i),g_q(j)) in the unsmoothed pair formula. This follows because the opposite remaining-block multiplier is constant over each smoothed plateau. Hence Q_opt >= prefix + H.

For the actual sequence of block starts define its smoothed inversion loss I as sum over cross pairs of max(g_p(i),g_q(j)) minus the score of the block performed first. Combining the preceding facts gives the exact finite inequality

    I <= Delta + binom(p,3)+binom(q,3).                          (1)

Fix two checkpoints j1<=j2 in the q-side internal edge count (the first event reaching each positive count; for zero use prefix end). At checkpoint j2 let i_A=max(0,k(j_A)-1), where j_A is the number of p-side internal edges inserted by that point. Put k_B=k(j2), r_q=max(0,l_q-max(0,k_B-1)), gamma=g_q(1)-max_i g_p(i). If gamma>0 and r_q>0, every one of the i_A started p blocks precedes all r_q still-unstarted plateau q blocks. Each such inversion costs at least gamma. Therefore

    i_A * gamma * r_q <= Delta + binom(p,3)+binom(q,3).           (2)

Let X be the actual number of touched p vertices at checkpoint j1. Throughout q-edge insertions j1+1,...,j2, actual touched p count >=X, canonical touched p count <=i_A+1, and canonical untouched q count >=q-k_B. Actual untouched q count is at most the canonical count. The pointwise canonicalization gain is at least max(0,X-i_A-1)*(q-k_B). Its total is at most Delta. Consequently

    max(0,X-i_A-1)*(j2-j1)*(q-k_B) <= Delta.                      (3)

These statements concern arbitrary internal suffix orders, not just clique-expansion inputs. The verification script checks (1)–(3) against exact two-dimensional optimum DP on 360 seeded sequences, including canonical and arbitrary within-side orders.

## 2. Application to arbitrary symmetric C5 suffixes (LXI–LXX progress)

Take limiting class masses (alpha-t,1-alpha-2t,t,t,t) in cyclic A,B,C,D,E order, 0<t<=0.002. By the Phase V restricted bipartite theorem B=F(alpha) and 0.432<alpha<0.433; the latter bracket is independently rational-checked in verify.py using the positive series for the derivative in that theorem. Write epsilon=3t, b=1-alpha-2t, R=3epsilon^2/4, eta=5 epsilon^(4/3)(1+log(1/epsilon))^(1/3). Suppose a sequence of arbitrary C5-prefix filtrations has liminf Q/n^4 >= B-kappa with kappa>=0 (or pass to a subsequence of such scores).

Define delta=3kappa+3R+eta. We show the following necessary conditions on the ORIGINAL core edge order:

    limsup # A vertices touched by AA edges at BB-count floor(|B|^2/32) / n
         <= 500 delta;                                           (4)
    limsup # AA edges at BB-count floor(|B|^2/8) / n^2
         <= (350 delta)^2/2.                                    (5)

The proof applies without a bound on early BD, BE, or other special edges.

Cloning argument (recalled from prior phases). Replace Q by its successful disjoint-edge-pair count, differing uniformly by O(n^3). Partition pair contributions by zero, one, or at least two endpoints outside A union B. The last type has count at most 3[binom(r,2)binom(n-r,2)+binom(r,3)(n-r)+binom(r,4)] <= (R+o(1)) n^4, r=|C|+|D|+|E|: each four-vertex set has three matchings. For a small vertex z, restrict the filtration to A,B,z, replace z by r independent copies, replacing every incident edge by its block of r copies at the corresponding position, and insert copy-copy edges at the end. Every successful old-core disjoint pair remains successful, and every successful pair with one endpoint z yields r successful copies. No additional triangle on such a pair can arise: projecting any potential third vertex back to z or a core vertex gives an original triangle, except if two clone endpoints would need a clone-clone edge, which has not yet been inserted. Original core order is unchanged. Thus the average over z of these n-vertex cloned scores is at least Q/n^4-R-o(1). A z in C (resp. E) gives a spanning K_{|A|+r,|B|} (resp. K_{|A|,|B|+r}) prefix; z in D gives the complete core plus r isolates, scoring old core edges only for the upper comparison. The C/E cloned scores are <=B+o(1), by the uniform restricted bipartite limit. The D cloned prefix-only scores are <=B+eta+o(1), by the Phase LV–LXX many-isolate lemma, with factor (1-epsilon)^(8/3) and logarithmic improvement discarded. The error is uniform over suffixes because the previous finite repair estimate is uniform. The three classes have limiting proportions 1/3 among small vertices; hence some z in C has cloned score >=B-delta-o(1) along the sequence (choose a maximizing z in C for each n). This also handles sizes approaching rather than exactly equal to the stated masses.

For this C-clone, the larger bipartite side is exactly B, the smaller is A plus the copies. Every original BB edge stays in its original relative order with the core AA edges, and every original AA-touched vertex remains touched in the clone filtration at the corresponding checkpoint. The p-side mass tends to alpha+2t in [0.43,0.44] and q-side mass to b in [0.56,0.57]. The exact optimum of the cloned bipartite prefix is <=(B+o(1))n^4; therefore Delta/n^4<=delta+o(1). Take j1=floor(q^2/32), j2=floor(q^2/8), with q=|B|. Then k_B/n -> b/2, r_q/n -> b/4, and gamma/n^2 -> 3(b^2-(1-b)^2)/16 >=0.0225. In (2), the coefficient gamma*r_q/n^3 has liminf >=0.0225*0.14=0.00315, so limsup i_A/n <=350 delta (a conservative constant). In (3) the coefficient (j2-j1)(q-k_B)/n^3 tends to 3b^3/64 >=0.008232, giving limsup X/n <=350 delta+delta/0.008232 <500 delta for delta>0 (for zero, both bounds give zero). At j2 the p-side edge count is <=binom(i_A+1,2), which also bounds original AA edge count. This proves (4),(5).

For a hypothetical near-extremizer kappa=O(t^2), delta=O(t^(4/3)(log(1/t))^(1/3)). Thus the early touched A fraction is at most this order, and the early AA edge density is O(t^(8/3)(log(1/t))^(2/3)). The result rules out many mixed core schedules and provides a precise early-core rigidity constraint. It does NOT control all unsafe special edges, determine the quadratic sign, or prove unrestricted C5 stability. In particular the two-small-endpoint remainder R in the cloning argument is still of quadratic order and cannot be discarded in a proof of the exact coefficient.

## 3. Continuous capacity-deficit envelope (independent new certificate)

Let positive integers w_0,...,w_4 sum to D and consider C5 blow-ups with limiting weights u_i=w_i/D. First take class sizes s*w_i with integer s tending to infinity. Denote normalized (in units s vertices, not n vertices) directional activations x_i',y_i' in [0,w_i]. Every suffix edge is triangular at insertion. With j suffix insertions, j/s^2 is bounded by the continuous activation capacity C_c=sum_i x_i' y_{i+2}'+(1/2)sum_i min(x_i',y_i')^2. The surviving mass T/s^2 is bounded by L_c=sum_i (w_i-x_i')(w_{i+1}-y_{i+1}'). For a fixed activation box [x_i,x_i+1] x [y_i,y_i+1], with integer lower corners 0<=x_i,y_i<w_i (last cell includes endpoint), define

    C = sum_i [2(x_i+1)(y_{i+2}+1)+(min(x_i,y_i)+1)^2],
    L = sum_i (w_i-x_i)(w_{i+1}-y_{i+1}),
    P_i=max(0,y_i-x_i-1),
    R_i=max(0,x_{i+1}-y_{i+1}-1),
    Z_i=max(0,x_{i+3}+y_{i+3}-w_{i+3}).

Then C/2>=C_c and L>=L_c. The selected subsets of P_i*s, R_i*s, Z_i*s vertices exist respectively in Y_i\X_i, X_{i+1}\Y_{i+1}, X_{i+3} intersect Y_{i+3}, by the lower/upper corners and elementary set cardinality. Every potential chord to the selected witness vertices is counted in the capacity (actual activated-set products). The number of missing potential chord edges among these is at most C*s^2/2-j: all potential chord and internal edges, counted by the unrounded capacity bound, cover the actual suffix edges, so the aggregate slack dominates missing selected chord edges. A selected endpoint pair without a common selected witness requires at least Z_i*s missing-edge incidences, and each missing edge contributes to at most max(P_i,R_i)*s pairs. Thus at least

    max(0, P_i R_i - max(P_i,R_i)*(C/2-j/s^2)/Z_i) * s^2

pairs counted in the basic live upper bound have died, for Z_i>0. Pairs for distinct i are disjoint. In the time bin (k-1)/(2D^2)<j/n^2<=k/(2D^2), with n=sD and 1<=k<=C, a conservative integer loss for this box is

    d_i(k)=max(0, P_i R_i - ceil(max(P_i,R_i)*(C-k+1)/(2 Z_i)))

when Z_i>0 and zero otherwise. Hence the box supplies the rigorous live upper bound L-sum_i d_i(k), in units s^2. It is nonnegative: the selected pairs are disjoint subsets of the pairs counted by L even at the box level.

For each k=1,...,M=D^2-2h, h=sum_i w_i w_{i+1}, maximize this upper bound over all boxes with C>=k, to obtain B_k. Every possible time and state is covered. The functions of k for a given box are nonincreasing on its range, and vanish outside its range if extended by zero. Therefore B_k is nonincreasing. Summing the time-bin upper bound (each bin contains at most n^2/(2D^2)+1 edge events), and adding the prefix, proves

    Phi(u) <= U(u) = [h^2+sum_{k=1}^M B_k]/(2 D^4).               (6)

No order restrictions, numerical optimization, or floating point inequalities enter this certificate. For counts with sizes/n -> u, embed in a blow-up with class sizes s*w_i, s=ceil(max_i n_i/w_i), ratio sD/n -> 1. The embedding argument in section 4 then extends (6) to arbitrary approximating integer sequences.

The C++ program enumerates all prod_i(w_i)^2 boxes. For each box update B_k backwards from C. If the current global B_k>=L, all smaller indices already have B>=L by monotonicity, and all scores for this box are <=L, so it may stop. Monotonicity is preserved by each backward update because the updated box's live bound is nonincreasing in k. This pruning does not omit any potentially improving score. Integer ceiling uses (numerator+denominator-1)/denominator. The program also computes the old static envelope, dropping d_i, at the same mesh. The Python verification independently enumerates all box/time combinations without pruning for 31 small cases and checks the inequalities at 15,737 actual finite graph states. The provided CSVs include exact numerator/denominator for the new upper; old plain_upper is printed to 12 significant digits, and verification recovers its integer numerator by rounding after multiplying by the exact denominator, checking the residual is <0.001.

## 4. From isolated centers to continuous neighborhoods

For any strictly positive normalized masses v and u with v_i<=lambda*u_i (lambda>=1),

    Phi(v) <= lambda^4 Phi(u).                                  (7)

Proof: given a C5-prefix sequence with class counts n_i/n -> v_i, enlarge its classes to ceil(lambda*u_i*n)+o(n) if needed (so all original vertices embed), with total N/n -> lambda. Insert old prefix edges first, then all extra prefix edges, then the original suffix edges in their original order, then all remaining extra edges. All old prefix contributions survive the original prefix; during the old suffix no triangle containing an old prefix edge can use a new vertex, since every edge involving new vertices is still an edge of the triangle-free enlarged prefix. Hence the enlarged lifecycle score is at least the old one. The enlarged limiting proportions are u. Divide by n^4 and take limsup. This also justifies section 3's extension to non-exact integer ratios. Relabeling by dihedral symmetry preserves all scores.

For every certified center u, choose the largest multiple lambda of 10^-6 in [1,2] satisfying lambda^4 U(u)<437272/10^7. `regions.csv` stores exact rational U and lambda. All 65 distinct centers have lambda>1, so each yields a relatively open nonempty neighborhood of u in the weight simplex on which the whole C5 class is strictly below the constructive bipartite benchmark. These are 65 certified regions (which may overlap), not a claim of 65 disjoint or previously unproved regions, and not a full covering of the simplex.

Example: u=(6,6,8,6,9)/35 has U=124803/3001250 and lambda=1012644/1000000, so every normalized positive weight vector v with v_i<=lambda*u_i, or a dihedral relabeling, is excluded. The same-mesh plain bound at that center is 0.0419008746356. The new certificate is smaller, 0.0415836734694. The equal center's best current new certificate is 124162/3001250 (not better than the earlier Phase XI equal-weight bound).

## 5. Executed sweep and reproduction

The density condition sum_i u_i*u_{i+1}>=0.1945 is used only to select the sweep targets (Phase X had previously excluded lower densities using a separate global theorem). All target compositions are canonical dihedral representatives. D=25 and D=30 include every positive integer composition meeting that density condition. D=35 includes all such representatives with max(w)-min(w)<=3, a deliberate initial refinement near the balanced region.

| D | Tested | Strict certificates | New vs same-mesh plain envelope | Box visits |
|---|---:|---:|---:|---:|
|25|359|2|1|626805441|
|30|776|46|6|7786436688|
|35|19|19|0|4812279089|
|total|1154|67|7|13225521218|

Deduplicating rational normalized weights yields 65 certified centers. All strict comparisons use the rational lower benchmark, not a floating estimate of B. The counts above are activation BOXES enumerated (not distinct graphs or full suffix permutations). The initial 14-case run is in continuum.csv; it is not added to the sweep count. The C++ run took about 22 s for D25/30 and 13 s for the selected D35 targets in this environment; timings vary. The proof does not depend on timing.

Run `bash reproduce.sh` from this directory, requiring C++17 and Python 3 standard library. This rebuilds and reruns the two sweeps, initial targets and verification, regenerating regions.csv. verification.txt records the actual successful run. The full continuous simplex, including near-degenerate weights, is not covered; the negative quadratic local coefficient still needs proof. This work should not be relabeled as completion of LXI–LXX or LXXI–LXXX. The existing global interval is unchanged.
