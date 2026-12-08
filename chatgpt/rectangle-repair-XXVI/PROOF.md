# Phase XXVI — weighted death clocks for arbitrary interleavings

Scope: finite prefix-only Q, bipartite H on fixed cut, J its spanning complete bipartite completion. We prove exact death-clock and canonical-replay identities, a weighted sufficient positive repair certificate, and a new unrestricted-in-time local-deadline class with strict quadratic penalty. We also show that raw replay surplus need not vanish even at arbitrarily small missing density near the benchmark split. No universal sign for unrestricted schedules, global C* bound, or Lean check.

## 1. Exact internal-slot clocks

Write P=J minus H, M=|P|, h=|H|. Remove the patch events from an arbitrary full suffix pi, leaving N internal events numbered j=1,...,N. For internal edge g let r(g) be its rank. For cross edge p let k_p be the number of internal events before its insertion; k_p=0 for p in H. For vertex v let s(v) be the rank of its first incident internal event, or N+1 if none. For any cross edge e=uv set s_e=min(s(u),s(v)).

For e in H, each possible triangle consists of e, an internal edge g and another cross edge p. At the j-th internal slot both witness edges are present iff j>=max(r(g),k_p+1). Thus the first dead internal-slot index is d_e=min over all such witnesses of max(r(g),k_p+1), with empty minimum N+1. In particular s_e<=d_e<=N+1. The original H old edge receives d_e-1 internal-slot rewards; in the complete-cut raw replay it receives s_e-1. Total surplus R=sum_(e in H)(d_e-s_e) is nonnegative. In raw J replay a promoted edge p receives s_p-1 internal-slot rewards. Define B=sum_(p in P)(s_p-1). At original patch slots define Z=sum_(p in P)(h-L_H(after p)). From XXV, exactly
Q(J,raw)-Q(H,pi)=M(M+1)/2+Z+B-R.

## 2. First-witness charge and net delay

For e=uv in H with s_e<=N choose the endpoint first activated (ties arbitrary) and its first internal edge g. Let p(e) be the third edge of the triangle with g and e. If p(e) is already in H, d_e=s_e. Otherwise d_e-s_e<=(k_p-s_e+1)_+. If k_p>=s_e, then at the patch insertion p(e) the old edge e is already dead or dies at that event. Therefore Z counts at least one such pair per assigned old edge, since for each p the assigned e are distinct and each appears in the dead-old count at its own p slot. Subtracting yields
R-Z<=W=sum_(p in P) sum_(e:p(e)=p)(k_p-s_e)_+.
No independence, witness disjointness or sparsity assumption. The bound holds for all original schedules. For each p=xy, the number of e assigned to p is at most the number of vertices on x's side whose first internal neighbor is x, plus the analogous number for y. This follows directly from the chosen first witness. Also s_e>=s_p for each assigned pair. Thus W<=sum_p w_p(k_p-s_p)_+, with w_p the number of assigned old edges. This is a computable weighted missing-edge bound, not necessarily small.

## 3. Canonical replay and signed certificate

Replace the internal subsequence on each side by canonical nested clique expansion, keeping the side word. Write S for the sum over internal slots of canonical J live counts minus raw J live counts. S>=0 since the number of activated vertices for each side count is minimal under canonical expansion and J live edges are exactly the cross pairs with both endpoints unactivated. Then exactly
Q(J,canonical)-Q(H,pi)=M(M+1)/2+B+Z+S-R.
In particular
Q(H,pi)<=Q*(J)-M(M+1)/2-B-S+W.
The weighted penalty M(M+1)/2+B+S-W may have either sign; positivity certifies strict repair. A coarser certificate substitutes sum_p w_p(k_p-s_p)_+ for W. This preserves the nonnegative new-edge and canonical-compression credits, unlike a raw replay estimate. It is a sufficient, not necessary, test for improvement.

Local-deadline theorem: if each missing p is inserted before the first internal incidence of either endpoint, i.e. k_p<s_p, then for every potential triangle using p, p is already present at its internal witness slot. Hence d_e=s_e for every old edge and R=0. Even if patch and internal events interleave globally, Q*(J)-Q(H,pi)>=M(M+1)/2+B+Z+S. More generally W=0 suffices for the same lower bound with Z omitted, allowing even some late patches. For example one may perform all internal insertions among vertices incident to no holes before inserting the holes, and then finish the suffix; this is not completion-first. For fixed normalized D=M/n^2 the local-deadline theorem implies a negative quadratic D^2/2 penalty against F(a)+O(1/n). Arbitrary interleavings satisfying W<=B+S also have the same quadratic penalty.

## 4. Obstruction to controlling raw surplus by D

Fix nondegenerate limiting side masses a,b (including a=alpha*). Let T subset B have mass t with 0<t<b. Let S0 subset A have small positive mass s<a. Delete precisely S0 x T from J. H is connected for sufficiently large n. Choose v in S0. As a suffix begin with the full internal star from v to every other vertex in A; then insert all internal edges on B minus T. Do not insert any missing cross edge during these events. Finish arbitrarily. In raw J replay every A vertex is activated after the star, so all J old edges are dead during the subsequent B-clique events. In original H all (A minus S0) x T edges remain live throughout these events: their A endpoint has only v as internal neighbor, and vT is absent; their T endpoint has no internal neighbors. Hence
R/n^4 >= (a-s)t(b-t)^2/2+o(1).
First take n to infinity at fixed s, then let s tend to zero. D=st tends to zero while the lower bound on normalized raw surplus tends to a*t*(b-t)^2/2>0. The example also works with just one star center as S0 and D=O(1/n). This invalidates any universal raw-surplus bound tending to zero with D, including O(D) or O(D^2). It does NOT contradict XXIV's optimal-score comparison: canonical expansion for the same side word activates far fewer A vertices at the star slots and recovers a large compression credit S. The example does not refute the conjectured global quadratic penalty against optimal J in the dense regime.

## 5. Verification and limits

A seeded local Python check of 1000 random finite bipartite prefixes and full suffixes verified the exact raw identity, nonnegative R and S, the first-witness net bound R-Z<=W, the canonical signed bound and the local-deadline implication. It certified strict improvement via the weighted lower bound in 787 cases, and 372 cases satisfied the local-deadline condition (including empty patches). No assertion failed. Random tests are not a proof of universal positivity. The remaining target is a uniform upper bound on W relative to B+S+M(M+1)/2 or a sharper bound on R-Z for optimal schedules near the benchmark density. The unrestricted same-cut comparison is already false at low density (XIX), so a global strictly positive penalty without qualifications cannot hold. No new density exclusion or general nonbipartite comparison claimed.
