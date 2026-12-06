# Phase XCII–XCIII — Conflict-graph capacities and second-order marginal rigidity

Research draft. This phase concerns the original-prefix-edge lifetime objective Q_H. It proves an exact static capacity, a monotone temporal relaxation, and a second-order necessary condition for global asymptotic extremizers. It does not establish the conjectured complete-bipartite global optimum, nor a new unconditional global constant. The transfer to degree-one persistence uses the earlier Phase VI asymptotic identification; that result is not re-audited here.

## 1. Exact conflict graph

Let H be any triangle-free graph on n vertices, E=E(H), m=|E|, R=E(K_n)\E, M=|R|. Insert every edge of H before any edge of R, in any order, and count only H-edge lifetimes. At a suffix state S subset R, let L(S) be the subset of E whose edges belong to no triangle of H+S. For each e=uv in E and z outside {u,v}, put W(e,z)={uz,vz}\E. Triangle-freeness implies |W| is 1 or 2. An edge e is alive exactly when no W(e,z) is contained in S.

For a prescribed L subset E, let F_L be the union of singleton W for e in L. The conflict graph G_L has vertex set R\F_L; connect f,g whenever {f,g}=W(e,z) for some e in L. Constraints involving F_L can be dropped. Then

    L subset L(S) iff S is an independent set in G_L (viewed as a subset of R).
    C(L) := max_{S: L subset L(S)} |S| = alpha(G_L).

The first statement includes the requirement S avoid F_L. C is antitone under inclusion of L; C(empty)=M. The equality is a static feasibility statement, not an assertion that maximizing sets for different L can be nested.

## 2. A local matching bound

For each vertex z, let A_z={u : zu in R\F_L}. The conflict graph induced on suffix edges incident to z is exactly L[A_z] under the map zu -> u. Any feasible S gives an independent set in each such star, and each suffix edge is counted at both endpoints. Consequently

    C(L) <= floor( (sum_z alpha(L[A_z]))/2 )
         <= |R\F_L| - ceil( (sum_z nu(L[A_z]))/2 ),

where nu denotes maximum matching size. The last inequality uses the fact that an independent set omits at least one endpoint of every matching edge. This is a general double-witness penalty on top of the singleton exclusions, not dependent on template or minimum degree. In code, the first (stronger) star bound is evaluated exactly by independent-set recursion. The singleton bound is |R\F_L|. Both are monotone as L shrinks, since allowed sets expand and the conflict graph loses edges.

## 3. Temporal relaxation

Fix any of the three capacities c(L): singleton, star, or exact global conflict capacity. In a real suffix, refine the decreasing live sets L(S_j) into a chain E=L_m superset L_{m-1} superset ... superset L_0=empty, |L_k|=k. At E allocate c(E) virtual insertion slots of value m. When the chain removes one live edge and reaches L_k, allocate c(L_k)-c(L_{k+1}) further slots, each of value k. Every real event j has j<=c(L(S_j)); the j-th virtual slot is therefore at a live count at least |L(S_j)|. The virtual total is an upper bound on the real suffix total. Telescoping shows the virtual total is sum_{k=1}^m c(L_k).

The best chain is computed by

    D(E)=m*c(E),
    D(L)=max_{e in E\L} [D(L union {e})+|L|*(c(L)-c(L union {e}))],
    Q_H <= m*(m+1)/2 + D(empty).

There are 2^m live-subset states, separate from the cost of calculating capacities. In the exact-capacity version, finding alpha is itself potentially exponential in M. Therefore this is a structural reformulation and certificate method, not a polynomial-time algorithm. Pointwise tighter capacities imply tighter chain bounds by the telescoped formula. A small explicit counterexample to exactness: n=5, H={(0,3),(0,4),(1,2)}, exact Q_H=16, global conflict chain bound=17. This rules out claiming that static feasibility plus monotone live sets alone solves the full scheduling problem.

## 4. Universal second-order marginal rigidity

For any fixed finite prefix-only filtration, count successful disjoint pairs (e,f) with e an H-edge present and alive immediately after f. Let p=Q_dis/n^4 and define the nonnegative squarefree quartic

    P(w)=sum_{successful pairs} prod_{i in support(e,f)} w_i,
    w_i>=0, sum_i w_i=1.

Multiplicity counts distinct successful matchings with the same support. By independent cloning and replacing each insertion with a complete cross-class block, P(w)<=C, the true global asymptotic unrestricted Q constant. This is the same cloning argument as Phase LXXXIV. It is valid because all clone triangles before within-class insertions project to template triangles, so disjoint successful pairs lift. P(uniform)=p.

For any vector z with mean zero and |z_i|<=1, define

    S_j = n^(-4) sum_{successful supports} sum_{I subset support, |I|=j} prod_{i in I} z_i.

For 0<lambda<=1, w_i^±=(1±lambda*z_i)/n are normalized and nonnegative. Exact expansion gives

    (P(w^+)+P(w^-))/2 = p+lambda^2*S_2+lambda^4*S_4.

Since |S_4|<=p and P(w^±)<=C, putting delta=C-p gives

    S_2 <= delta/lambda^2 + p*lambda^2.

If 0<delta<=p, optimize at lambda^2=sqrt(delta/p): S_2<=2sqrt(p*delta). When delta=0 the same bound follows by lambda->0. When p=0 S_2=0. Thus the pair-support quadratic form is asymptotically nonpositive on every uniformly bounded mean-zero direction of a globally extremizing sequence. This strengthens first-order vertex-marginal balance; it is not a sufficient condition for extremality.

### Cut variance consequence

Take A subset vertices, a=|A|/n, z_i=1_A(i)-a. Pick a successful disjoint pair uniformly and let X be the number of its four endpoints in A. Then for p>0,

    S_2/p = E[binom(X,2)] -3a E[X]+6a^2.

Phase LXXXIV proves V=n^(-1)sum_i (R_i/n^3-4p)^2 <= (512/143)(C-p), where R_i counts successful pairs containing i. Therefore E[X]=4a+o(1) uniformly in A on extremizing sequences, by Cauchy–Schwarz (the absolute error is at most sqrt(V)/p). The new quadratic condition yields

    E[binom(X,2)] <= 6a^2+o(1),
    Var(X) <= 4a(1-a)+o(1),

uniformly over cuts. This is the binomial variance benchmark for four independent uniform samples. In particular, a sequence with positive limiting excess of that cut variance cannot be globally extremal. The statement is about the distribution of successful pair supports, not necessarily about the degrees or the edge density of H. No connection forcing bipartiteness has yet been proved.

## 5. Computation and checks

Run `python verify.py` and `python rigidity.py` (standard library only). The former computes all three capacities for each live subset, independently enumerates all suffix masks, and verifies the exact global capacity for every L by taking the maximum over actual suffix states whose live set contains L. It also checks the DP upper bounds against the exact suffix-order optimum. Cases: every nonempty labeled triangle-free H on 3–5 vertices, 24 seeded random graphs on 6–7 vertices subject to the suffix-size cap, and five named examples (some labeled examples repeat up to isomorphism). Totals: 462 cases, 89,698 live states, 176,270 suffix masks. Star improves singleton in 434 cases; global improves star in 303; global chain equals exact optimum in 432, and the remaining 30 have gap 1. See results.csv. These counts concern prefix-only Q, not Betti scores. The latter script verifies 720 exact rational expansions and cut moment identities with 73,137 support occurrences. Initial test implementation accidentally divided a Python int into a float at degree zero; corrected by explicit Fraction conversion before division and rerun successfully. Random checks are supplementary, not formal proof.

No external review, Lean proof, GitHub update, general graph structure classification or new global constant. The next target is a structural theorem connecting the second-order condition and double-witness matching penalty to a forced near-bipartite prefix, or a competing construction. No coverage scans in this phase.
