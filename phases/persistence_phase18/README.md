# Phase XVIII — Missing rectangle: exact delayed-completion construction

Research draft. New result is a constructive lower bound, not a global upper bound. It uses the restricted bipartite asymptotic optimum from Phase V; it does not require the Phase XVI isolate-repair argument or the Phase XVII mixed-class inequality.

## 1. Setup
Use capital letters A,B,C,E for vertex classes, and a,b,c,e for their positive integer sizes in this section. Put p=a+c, q=b+e, n=p+q, l=ce. The P4 prefix H has edges AB, CB, AE; K=K_{p,q} additionally has M=C x E. For a complete edge ordering with a designated triangle-free prefix, score it by the sum over all states of the number of prefix edges present and still belonging to no triangle. When the suffix adds only edges immediately forming triangles, this is exactly Q for that ordering. For every ordering used here, this condition holds.

## 2. Exact construction and loss
Choose a vertex b0 in B and order the E vertices e1,...,ee. Use an arbitrary H edge order as the initial prefix for both constructions. In K, insert all M next. Then begin growing the clique on the right side in the order b0,e1,...,ee: in block j, add b0-ej first and then the j-1 edges from ej to earlier E vertices. Finish the remaining internal edges in any common order.

In the P4 ordering, do not insert M immediately after H. Instead, in each block j, insert b0-ej first, then all c edges C x {ej}, then the j-1 edges from ej to earlier E vertices. The right-side internal edges form triangles through A, the delayed rectangle edges form triangles through b0, and all remaining internal edges form triangles after K has been completed. Thus this is a legal normal-form suffix. After the first e blocks the two graphs coincide and all rectangle edges have entered triangles. The scores after this time coincide exactly.

Let Q_K, Q_H denote the scores of the two orders. The exact loss is

Q_K-Q_H = l(l+1)/2 + c e p + c a e(e+1)/2 + c binom(e+1,3) - c(c+1)/2.   (1)

Proof: let h=pb+ae be the size of H. The prefix difference is h*l+l(l+1)/2. After activation of ej, the surviving original H edge count, once its delayed column is inserted, is L_j=p(b-1)+a(e-j). In block 1 only, c additional C-b0 edges survive the first internal insertion, and are killed one by one by the c rectangle edges. Thus the extra contribution during delayed rectangle insertions is c sum_j L_j + c(c-1)/2. On the common internal insertion events of block j, K has j*p(q-j-1) total survival, while H has j*L_j, with an additional c for the first event of the first block. Their difference summed over blocks is c sum_j j(e-j)-c=c binom(e+1,3)-c. Subtract the extra rectangle-event contribution from the prefix and internal-event differences to obtain (1). This identity is independent of the common completion order. QED.

## 3. Consequence for the asymptotic optimum
Hereafter a,b,c,e are normalized class masses with sum 1, p=a+c, q=b+e. Suppose p<q, a,b>0, and 0<e<3q/4. Phase V's optimal clique-block merge for K has a first plateau on the larger side of length 3qn/4+O(1); its mean is strictly larger than that on the smaller side for all sufficiently large n. We may therefore label the first clique vertex b0 and its next en+O(1) vertices as E, and use the optimal restricted bipartite suffix as the common completion. The prefix Q and Betti objectives differ by O(n^3) since in a triangle-free graph beta_1=m-n+components; during clique expansion of a complete bipartite graph the surviving edge count is the product of isolated-vertex counts, while beta_1 is the product of (components-1), differing by O(n) at each state (and agreeing once both sides have a nontrivial clique). Hence the asymptotic Q score of this K ordering is F(p). Divide (1) by n^4; its limit is

ce^2(p/2+e/6).

It follows that

Phi(a,b,c,0,e) >= F(p) - ce^2(p/2+e/6).    (2)

The limiting inequality also holds with liminf of attainable normalized scores if existence of Phi has not yet been established. The strict conditions ensure the first plateau contains E and the seed is available. The formula extends to boundary c=0 or e=0 by the complete bipartite case. The symmetric construction applies when the other part is larger.

In particular take p=alpha, c=e=t>0, a=alpha-t, b=1-alpha-t. For sufficiently small t,

Phi(alpha-t,1-alpha-t,t,0,t) >= B-alpha*t^3/2-t^4/6.

Writing epsilon=2t, the loss is at most alpha*epsilon^3/16+epsilon^4/96. Thus liminf_(t->0+) (Phi-B)/t^2 >= 0. There cannot exist a uniform kappa>0 with Phi<=B-kappa*ce, or Phi<=B-kappa*epsilon^2, along this balanced-split family. This does not prove Phi<=B, or Phi>B, or even a signed cubic asymptotic. It disproves only the proposed strictly negative quadratic gap on this family. No general C5 exclusion follows.

## 4. Reproduction
Run `python verify.py`. The code constructs both literal edge orders and checks each state with adjacency-bitset common-neighbor detection, including a second invariant scanning every present prefix edge. It verifies the normal-form suffix condition and (1) on all 1001 positive integer quadruples of total size 4 through 14. The common completion used in these finite tests is arbitrary and is not asserted optimal. Large-size examples in verification.txt are calculated from (1) only. No new global upper bound, external review, Lean proof, GitHub changes, or originality claim.
