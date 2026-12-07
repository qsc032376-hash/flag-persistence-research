# Lean-XXXIII — Maximum-cut rigidity and necessary macroscopic missing rectangles

Scope: all triangle-free prefixes H, prefix-only Q*. The new graph inequalities are unconditional and finite; the score comparison uses Lean-XVI's established repair bound and the archived restricted complete-bipartite benchmark B. No claim of original Conjecture 34 resolution beyond the independently documented counterexample, or of a proof of the stronger generalized extremal conjecture.

## 1. Local cut optimality and exact defect decomposition

Take any cut A,B of a triangle-free graph H, both nonempty, that is stable under flipping any one vertex. Every maximum cut has this property. For u in A let c_u=d_H(u,B), i_u=d_H(u,A), x_u=|B|-c_u. Use symmetric definitions for B. Then i_u<=c_u. Write I_A=e(H[A]), I_B=e(H[B]), I=I_A+I_B, D=|A||B|-e_H(A,B). For an internal edge uv in A, c_u+c_v<=|B| because the opposite neighborhoods are disjoint. Also c_u,c_v>0 by local stability. Define
 E_A=D-2I_A.
 For vertices in A with c_u>0 define t_u=x_u*(1-i_u/c_u); for c_u=0 define t_u=x_u (then i_u=0). Exactly
 E_A=sum_{u in A}t_u + sum_{uv in E(H[A])} (|B|/c_u+|B|/c_v-4).
Proof: D=sum_A x_u and sum_{uv internal}(x_u/c_u+x_v/c_v)=sum_{c_u>0}i_u*x_u/c_u. Substitute x_u/c_u=|B|/c_u-1. The terms t_u are nonnegative by local stability. Each edge term is nonnegative because (1/c_u+1/c_v)(c_u+c_v)>=4 and c_u+c_v<=|B|. Thus D>=2I_A. Symmetrically D>=2I_B, hence I<=D and e(H)<=|A||B|. This last product bound applies to every locally stable cut, not just a maximum cut.

## 2. Refined rigidity: only doubly high-deficit missing pairs contribute to the quadratic error

Define A_bad={u in A: x_u>|B|/3} and B_bad={v in B:x_v>|A|/3}. Let D_bb be the number of missing cross pairs between these sets.
For a low-deficit vertex u in A (x_u<=|B|/3) incident to an internal edge uv, c_u>=2|B|/3 and c_v<=|B|/3. Thus the edge term in section 1 is at least |B|/c_u-1=x_u/c_u. An internal edge cannot have two low-deficit endpoints. Consequently the sum of all edge terms is at least sum_{u in A minus A_bad} i_u*x_u/c_u. Adding the t_u terms proves
 sum_{u in A minus A_bad}x_u <= E_A.
The symmetric inequality holds in B. Every missing cross pair outside A_bad x B_bad is counted at least once by these two low-deficit incidence sums. Hence
 D-D_bb <= E_A+E_B=2(D-I),
 equivalently 2I<=D+D_bb.
Moreover |A_bad|<=3D/|B| and |B_bad|<=3D/|A| by the defect sums, so D_bb<=min(D,9D^2/(|A||B|)). Therefore
 I<=min(D, D/2+9D^2/(2|A||B|)).
This is a genuine one-sided rigidity result for sparse cut defects. It does not assert I<=D/2 for all maximum cuts. In particular local stability alone does not imply that stronger inequality: the 2+2 mixed cut of K2,2 has I=D=2 and D_bb=2. If |A|,|B|=Theta(n) and D=o(n^2), the displayed bound gives I<= (1/2+o(1))*D, interpreted trivially when D=0. If 2I>D by a macroscopic amount, the doubly high-deficit block must contain at least 2I-D missing pairs. This guarantees concentrated omissions, not a completely empty rectangle in that block.

## 3. True missing rectangles from internal edges

Let R be the largest integer such that the missing cross graph of A,B contains an all-missing R by R rectangle (R=0 when there are no missing pairs). For each vertex u, its internal H-neighbors and its cross H-neighbors form an all-missing cross rectangle by triangle-freeness. Since c_u>=i_u, the rectangle contains an i_u by i_u subrectangle whenever i_u>0. Thus i_u<=R for every vertex, and
 2I=sum_u i_u<=nR.
This is independent of the defect estimates of sections 1-2. It uses local cut stability, which is essential to compare both dimensions of the rectangle.

## 4. New global necessary condition from the signed completion bound

Apply Lean-XVI sections 2-3 to the crossing subgraph H0, and then to H itself. With K the complete bipartite graph on A,B and N=binom(n,2), the finite result there is
 Q*(H)<=Q*(K)-D(D+1)/2+(N-D)nR+IN.
Using section 3, obtain
 Q*(H)<=Q*(K)-D(D+1)/2+nR*(3N/2-D).
This holds for any nonempty locally stable cut. It improves the previous necessary condition in the case where I is not separately controlled by an external hypothesis. When R is small, it controls both internal edges and the completion error simultaneously. For a sequence of cuts with normalized parameters d=D/n^2, rho=R/n and a=|A|/n tending to limits, the archived restricted asymptotic score F(a) gives
 limsup Q*(H)/n^4 <= F(a)-d^2/2+(3/4-d)*rho.
In particular a sequence attaining at least the restricted global benchmark B=max F must satisfy
 rho >= d^2/(3/2-2d)
 in the limit, since d<=1/4. More generally every such sequence with R=o(n) on a selected maximum cut has D=o(n^2) (take subsequences if normalized parameters do not converge; Q*(K)/n^4<=B+o(1) uniformly by the archived restricted optimum). Then I<=nR/2=o(n^2), so H is o(n^2) edits away from the corresponding complete bipartite graph. Equivalently any asymptotic extremizer that stays a positive edit distance from every complete bipartite graph must have a macroscopic all-missing cross rectangle on each maximum cut, quantitatively whenever D/n^2 stays positive. This excludes dispersed defects for arbitrary triangle-free prefixes, not just bipartite prefixes, conditional only on the prior signed comparison and restricted asymptotic benchmark. It leaves concentrated defects and the near-complete regime open. The quadratic penalty has not been shown sharp; no unrestricted upper constant is claimed.

## 5. Finite verification

Independently enumerated every nonempty labeled triangle-free graph on 3..6 vertices and every cut (one representative modulo exchanging sides), retaining all locally stable cuts. 6221 graphs, 26426 stable cuts. Verified D>=2I_A, D>=2I_B, 2I<=D+D_bb and |A||B|*D_bb<=9D^2 in integer arithmetic. There were 756 cuts with D>0 and 2I>D, and 606 nonzero-defect cases with equality 2I=D+D_bb (counts overlap). These are labeled cases, not isomorphism classes. The rectangle condition follows directly from the neighborhood argument; no new full suffix optimization or asymptotic numerical grid is claimed. See verify_rigidity.js for a reproducible independent enumeration including the rectangle check.

## 6. Status

The structural reduction is conditional on the restricted score benchmark and earlier repair theorem only when making objective comparisons; sections 1-3 are elementary independent proofs. The remaining hard case is a macroscopic empty rectangle or a graph already o(n^2)-close to a complete bipartite graph. The latter can give at most B+o(1) by earlier repair estimates, but the former has not been eliminated. No Lean kernel certification, external review, or claim of novelty relative to the literature. Main only; collaborator branches unchanged.
