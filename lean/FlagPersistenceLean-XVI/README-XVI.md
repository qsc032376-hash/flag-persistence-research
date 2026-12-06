# Lean-XVI — Rectangle-sensitive completion and the quadratic obstruction
Research draft. This establishes a signed comparison for a substantial restricted family of bipartite prefixes, not the conjecture for arbitrary triangle-free prefixes. All scores are prefix-only lifetimes. No new unconditional upper bound on the global constant, homological transfer, or Lean kernel certification.

## 1. Exact finite repair
Let H be a bipartite prefix on A,B, of sizes a,b, with h edges. Let K be the complete bipartite graph, D=ab-h the number of missing cross edges and M=binom(a,2)+binom(b,2). Define beta_A(k) as the largest common missing cross-neighbor count of k vertices of A; define beta_B(l) symmetrically. An empty family of k-sets has maximum zero. For integers k,l>=1,

 Q*(H) <= Q*(K) - D(D+1)/2 + h[a(k-1)+b(l-1)] + M[a beta_A(k)+b beta_B(l)].  (1)

Proof: fix an arbitrary suffix permutation. A vertex is active after its kth (in A) or lth (in B) internal incidence. Retain internal insertion events iff both their endpoints are active immediately after the event, in their original relative order; move all other internal insertions to the end. In K put all cross edges in the prefix and follow this order. At most R=a(k-1)+b(l-1) internal events are discarded from their original positions: charge each discarded event to an endpoint still inactive after that event; each such vertex is charged at most threshold minus one times. All D original missing cross insertion events disappear, losing at most hD. The prefix gain is hD+D(D+1)/2.

At each retained event, any original live edge whose endpoints are both inactive in the original filtration has neither endpoint incident to a retained internal insertion up to that time. It is therefore live in the new K filtration. If a vertex u in A is active, choose k distinct original internal neighbors. Every live cross-neighbor v of u is missing from the original H at all those k neighbors: otherwise the internal edge and the two cross edges form a triangle containing uv. Hence u has at most beta_A(k) live neighbors. Similarly in B. So at most E=a beta_A(k)+b beta_B(l) old live edges can be lost at a retained event. There are at most M retained events. The delayed events at the end have nonnegative reward. Comparing the two sums proves (1), then take the maximum over the original suffix. No assumption that suffix edges of H immediately create triangles is necessary, since only original edges count. Every internal suffix edge of K does immediately form a triangle if both parts are nonempty.

## 2. Signed comparison and necessary rectangles
Let R be the largest integer for which the missing cross graph contains a complete R-by-R rectangle (R=0 if D=0). Choose k=l=R+1. Both beta values are at most R. Equation (1) gives the sharper finite bound

 Q*(H) <= Q*(K) - D(D+1)/2 + (h+M)nR
         = Q*(K) - D(D+1)/2 + (binom(n,2)-D)nR.  (2)

Thus for convergent normalized parameters d=D/n^2 and rho=R/n,

 Phi(H) <= F(a/n) - d^2/2 + (1/2-d)rho + o(1).  (3)

Here F is the earlier complete-bipartite optimum. If rho=o(1), the last error vanishes; if d has a positive limit the upper is strictly below B=max F. The identity from Lean-XV gives sigma<=d, so the corresponding limiting inequality is Phi<=B-sigma^2/2. In particular a sequence attaining at least B must have rho>=(d^2)/(1-2d) in the limit (or the equivalent inequality with an o(1) term). This excludes dispersed defects at positive density. For example, independent missing edges at probability p in (0,1) have no r-by-r all-missing rectangle with probability tending to one for r=ceil(3 log n/(-log p)), by the union bound n^(2r)*p^(r^2). Their missing density concentrates by Chebyshev. This is an analytic example, not a claim of tested random asymptotic instances.

## 3. General cut extension
For any triangle-free H and any cut, let H0 be its crossing edges and I the number of internal original edges. For a fixed suffix of H, use the same suffix after H0 and append the I deleted prefix edges last. All crossing originals survive at least as long during the shared suffix, since deleting edges cannot create a triangle. The prefix difference is h0 I+I(I+1)/2; the extra original internal-edge reward over the shared suffix is at most I*(binom(n,2)-h0-I). Thus for integer I>=1 their sum is I*(binom(n,2)-(I-1)/2)<=I*binom(n,2); I=0 is trivial. Maximizing gives Q*(H)<=Q*(H0)+I*binom(n,2). Combine with (2), denoting i=I/n^2, d=(ab-|H0|)/n^2 and rho=R/n:

 Phi(H) <= F(a/n) + i/2 - d^2/2 + (1/2-d)rho + o(1).  (4)

A sequence at least B requires d^2 <= i+(1-2d)rho+o(1) for every cut. If i<d^2 by a fixed margin and rho tends to zero, it is excluded. This is a necessary condition, not a proof that every extremizer has a suitable cut.

## 4. Obstruction: no uniform signed power below 2
The Phase XVIII delayed-completion construction is reproduced by delayed_rectangle.py: start with K_{p,q} missing C x E, with p=a+c, q=b+e, choose seed b0 in B, and for each E vertex ej insert b0-ej, its missing C column, then its edges to earlier E vertices. The completed K order instead inserts all missing cross edges in its prefix and grows the same clique. The exact finite loss, with ell=ce, is

 Q_K-Q_H = ell(ell+1)/2 + cep + ca e(e+1)/2 + c binom(e+1,3) - c(c+1)/2.

The proof and direct independent simulation were given in Phase XVIII. To check the identity here: prefix gain is h*ell+ell(ell+1)/2; after the delayed column j, original live count is L_j=p(b-1)+a(e-j); in the first column c additional C-b0 edges die one at a time. Delayed column reward is c sum_j L_j+c(c-1)/2; shared initial clique-event reward difference is c sum_j j(e-j)-c. The later completion has the same state and live count. Subtract these terms to obtain the formula.

For normalized masses, loss tends to ce^2(p/2+e/6). The earlier restricted optimal K schedule starts growing the larger part for a positive-length plateau (first 3q/4 of its vertices when p<q), so for p=alpha (the optimizing smaller part) and sufficiently small e the construction can use the optimal K continuation. Therefore Phi(H)>=B-ce^2(alpha/2+e/6). The missing edge identity gives sigma=ce(1-c-e). Fix c=1/3<alpha and take e->0 after the graph-size limit. Then

 (B-Phi(H))/sigma^gamma <= O(e^(2-gamma)) ->0 for every gamma<2.

This refutes every uniform proposed bound Phi<=B-kappa sigma^gamma with kappa>0 and 0<gamma<2, conditional on the earlier restricted K optimum, including the proposed negative linear bound. It does not prove the sign of B-Phi(H). For gamma=2 a uniform coefficient, if it exists, cannot exceed alpha/(2c(1-c)^2)=27 alpha/8 at c=1/3. This sharper exponent obstruction uses the earlier exact construction but an asymmetric limit instead of equal defect masses. obstruction.csv illustrates the ratios using p=43/100, not the exact optimizing alpha.

## 5. Reproduction and limitations
Run python verify.py, then python delayed_rectangle.py. The first checks 13,134 filtered prefixes and cuts, 87,968 threshold pairs, and 332,588 retained events, all via integer bitset triangle detection. It includes every bipartite prefix on a fixed 2+3 cut, all suffix permutations when at most six suffix edges remain and 20 seeded orders otherwise; 750 additional random triangle-free prefixes and cuts are included. It separately checks original internal-edge deletion. The second repeats Phase XVIII's 1,001 positive integer quadruples, independently checking literal normal suffixes and the loss identity. These tests validate formulas and constructions, not the global conjecture. The five algebraic Lean drafts in RectangleRepair.lean are uncompiled; actual check.sh exits 127 because lake is missing. The full combinatorial proof is not formalized. Earlier Lean files are carried forward without their full experimental datasets. No GitHub changes. No new global constant; arbitrary concentrated defects and cuts without small internal edge count remain open. No claim of originality relative to published literature.
