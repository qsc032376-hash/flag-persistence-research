# Phase LXXXVII–LXXXVIII — Robust-pair completion and bounded-template approximation

Research draft, 2026-12-06. The claims below concern the prefix-only nontriangular-edge lifetime objective. The general finite-template approximation is not a classification of exact extremizers, nor a proof of complete bipartite optimality. Earlier asymptotic identification with degree-one Betti persistence remains a dependency for conclusions about Betti persistence.

## 1. A robust-pair completion lemma

Let H be a triangle-free graph on n vertices, and let a complete edge order begin with H. Write N=binom(n,2), h0=e(H). The score Q_H counts (e,f) where e is an original H edge present and nontriangular immediately after insertion of f; equality or shared endpoints are permitted. Let V_1,...,V_k partition the vertices and let F be a triangle-free simple graph on the class indices. J is its complete independent-class blow-up on these vertices. Isolated classes are permitted.

Assume the following rectangle property for each ij in E(F): every X subset V_i and Y subset V_j of sizes at least eps |V_i| and eps |V_j| respectively have an H edge between them. Let H_g=H intersect J, B=H minus J, b=|B|. Then there is a complete order starting with J such that its prefix-only score satisfies

    Q_H <= Q_J + (b+eps*n^2)(N+h0).                       (1)

No assumption is made about the density of J minus H, the size or number of classes, or normality of the original suffix. In particular the error does not contain the number of classes.

Proof. For each original time t at or after the end of the H prefix, let L_t be the original live H_g edges. For u and class i let L_t(u,i) be the set of live neighbors in that class. A live edge uv in H_g is weak at t if either endpoint has fewer than eps times the size of the other endpoint's class in live neighbors there. At any time the number of weak edges is at most eps*n^2: charge each to a weak oriented endpoint and sum the upper bounds eps|V_i| over all u,i. This bound works also before the end of the prefix, although only suffix times will need it.

For each u and class j, let tau(u,j) be the last original time at or after the end of the H prefix at which there exists i adjacent to j in F with |L_t(u,i)| >= eps |V_i|. If no such time exists, define R_{u,j}=empty. Otherwise, choose such an i at tau and let R_{u,j} consist of all outside-J edges uz with z in V_j that have been inserted by tau. Since ui is represented by live H_g edges and ij is a template edge, triangle-freeness of F ensures u's class is not adjacent to j. Let Z be the set of endpoints z of these edges. There is no H edge between L_tau(u,i) and Z: every such H edge is already present at tau, and it would form a triangle containing a live H_g edge from u. The rectangle property implies |Z|<eps|V_j|. Consequently R=union R_{u,j} has size <=eps*n^2. This step uses the original full H prefix, including B; all witnesses are at or after its completion.

Construct a new complete order as follows: first insert H_g in original relative order; next insert J minus H_g; then insert all outside-J edges except B union R in original relative order; finally insert B union R. No edge is duplicated. The new prefix J is triangle-free.

For every original successful pair (e,f), discard it if e belongs to B, if f belongs to B union R, or if f is outside J and e is weak at its original insertion time. The number discarded by these three rules together is at most b*N + h0*(b+eps*n^2) + eps*n^2*N. Every other successful pair survives in the new order. Indeed if f is in J, triangle-freeness and the chosen prefix order ensure success: for f in H_g the original relative order is preserved, and for f in J minus H_g all H_g edges have already appeared. Otherwise f is after the original H prefix (since B is excluded). Any triangle on e=uv at f in the new order must use a newly present J edge vz and a retained outside-J edge uz (or the reflected case). If neither edge is newly present, this contradicts original success; two J edges cannot make a triangle with e in J. The retained edge uz occurred no later than f originally. The class i of v and class j of z are adjacent in F, and e is not weak, so tau(u,j) is at least the original time of f. Hence uz is in R, contrary to retention. This proves (1).

## 2. Application of the regularity lemma: arbitrary prefixes admit bounded-template approximation

Fix 0<eps<1/10. Apply the ordinary equitable Szemeredi regularity lemma to H, with k>=ceil(1/eps), k<=M(eps), exceptional set V_0 of size <=eps*n, and at most eps*k^2 irregular unordered pairs of equal-size clusters. The result is for sufficiently large n depending only on eps. Use a template F whose edges are the eps-regular cluster pairs of H-density >=3eps, treating V_0 as an isolated class if nonempty.

F is triangle-free: if three cluster pairs form a triangle, all but fewer than eps times the vertices of one cluster have at least (density-eps) times the other cluster size neighbors in each of the other two clusters (the usual typical-degree property of regular pairs). Choose a vertex typical to both. Its neighbor sets in the other two clusters have relative size >=2eps; regularity implies a positive edge density between them, giving an H-triangle. The same regularity condition implies the rectangle property in section 1 because density >=3eps and each rectangle has density >=2eps.

The H edges outside J are bounded by the sum of:
* exceptional-set incidence <=eps*n^2;
* within-cluster edges <=n^2/(2k)<=eps*n^2/2;
* irregular-pair edges <=eps*n^2;
* low-density regular-pair edges <=3eps*n^2/2.
Thus b<=4eps*n^2. Mantel gives h0<=n^2/4. Applying (1),

    Q_H <= Q_J + (15/4)eps*n^4.                         (2)

The bound is independent of n and of the potentially very large M(eps). No use of small missing-edge density or minimum degree is required. This is stronger in a different direction than the Phase LXXXIII square-root repair bound; the two hypotheses are not equivalent.

Define C_K precisely as the limsup over n of the maximum normalized prefix-only score among complete blow-ups of triangle-free templates on at most K classes (with arbitrary suffix). Let C be the unrestricted nontriangular-edge lifetime asymptotic optimum, which has a normal form with a triangle-free prefix and no new live suffix edges. Each prefix-only score is bounded by the unrestricted score. From (2), for K=M(eps)+1,

    C_K <= C <= C_K + (15/4)eps.

C_K is nondecreasing, so C=sup_K C_K. For any accuracy eta>0 choose eps<min(1/10,4eta/15). In particular any asymptotically extremal sequence has a replacement bounded-template sequence at that accuracy. This does NOT establish edit-distance closeness of the original graph to a complete blow-up, an effective small K, attainment at a fixed K, maximality of F, or a reduction to K2/C5. It bypasses the minimum-degree obstacle for approximate optimization, not for an exact structural theorem. The unrestricted suffix of J may contain new live edges not counted by Q_J; that is harmless for the lower bound C>=C_K. The proof is independent of prior speculative C5 local stability claims.

## 3. Additional high-degree-core classification (conditional graph structure, not score exclusion)

A separate structural approach uses the established Brandt–Thomasse theorem: every maximal triangle-free graph of minimum degree > m/3 is a blow-up of an Andrasfai or Vega graph. See *Strong Brandt-Thomassé Theorems*, arXiv:2406.10745, https://arxiv.org/abs/2406.10745 ; *Andrásfai and Vega graphs in Ramsey–Turán theory*, https://doi.org/10.1002/jgt.22682. The fixed-gap bounded homomorphism result is due to Luczak. The source theorem is invoked, not reproved or claimed as novel.

Repeatedly remove a vertex whose current degree is <=tau times the current graph size. Choose tau=17/50=.34>1/3. If the remaining induced graph K has m vertices and rho=m/n, counting removed edges gives

    h <= tau/2 + (1/4-tau/2)rho^2 + O(1/n).

Using the prior Phase X necessary extremal density h>=389/2000 asymptotically, rho^2>=49/160-o(1), so rho>=.55339859...-o(1). The core has min degree >.34m; any maximal triangle-free completion is therefore an Andrasfai or Vega blow-up. The original core is a spanning subgraph of that blow-up, not necessarily a complete template itself. If the completion is a proper blow-up of an Andrasfai graph Gamma_r (r-regular on 3r-1 types), averaging the weighted degrees uniformly over the types gives r/(3r-1), which must be >tau, hence r<tau/(3tau-1)=17. In particular r<=16 (the weak bound <=17 also holds). This argument does not bound Vega indices explicitly. Taking a fixed tau arbitrarily close to 1/3 from above gives a limiting lower bound sqrt(167/500)=.57792733... on the attainable core fraction, with template complexity depending on the gap. This extends the earlier core extraction approach but does not discard peeled vertices' score contributions or classify whole prefixes.

## 4. Verification and reproduction

Run `python verify.py` (Python standard library only). It constructs 120 deterministic incomplete triangle-free templates (K2, P4, C5, Gamma3, sometimes with an isolated class). Each retained template pair satisfies the rectangle condition by exhaustive checking of all subsets of the threshold size on one side and their common missing neighbors on the other. It adds outside-template prefix edges only when triangle-freeness is preserved. It uses arbitrary randomized suffixes, constructs the repair, checks every non-discarded original successful pair in the repaired order, and checks the exact finite error bound (1) using fractions. See tests.csv and verification.txt. These are tests of the repair lemma, not a computational proof of the regularity lemma or an exhaustive graph search. The illustrative eps=1/4,1/3 are allowed by the finite lemma; the application of the regularity lemma uses eps<1/10. No scan of C5 weights. No new numerical global constant, independent peer review, Lean formalization, or GitHub update. Remaining: prove fixed small-template sufficiency or establish a uniform comparison over all templates, and settle the residual C5 cases. In particular all low-degree vertices have not been excluded.
