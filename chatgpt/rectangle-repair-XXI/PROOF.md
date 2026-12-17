# Rectangle repair XXI — arbitrary block consistency and multi-witness overlap

Scope: the prefix-only Q objective of XX. These are exact constraints and overlap estimates, not a proof of the universal dense repair inequality or C*=B*. No Lean verification or new numerical global bound.

## 1. Arbitrary partition of patch edges

Use XX's H,J,P, retained pairs (e,t), and W(e,t). Partition P arbitrarily into P_i of sizes n_i; put x_p=x_i independently for p in P_i. Write m_i(A)=|A intersect P_i| and S(A)=prod_i (1-x_i)^m_i(A), including 0^0=1.

For every A,B subset P, m_i(A)+m_i(B)=m_i(A union B)+m_i(A intersect B), hence S(A)S(B)=S(A union B)S(A intersect B), including boundary probabilities. For A subset B, S(B)<=S(A). The expected objective is exactly
Qbar=h(h+1)/2+(h+1) sum_i n_i x_i + ((sum_i n_i x_i)^2-sum_i n_i x_i^2)/2 + sum_(e,t) w_e S(W(e,t)),
where w_e=1 for old edges and x_i for patch e in P_i. XX proves e is not in its own witness set. If refining a block, assigning both children the parent probability leaves the polynomial unchanged by exponent additivity. Thus the optimal independent-edge expectation over a refinement cannot decrease; this does not imply a positive gain. The grouped polynomial need not be affine in x_i; use individual edge conditional expectations for rounding, not endpoint rounding of whole blocks.

For arbitrary witness sets A_1,...,A_k, introduce nonnegative integer signature counts n_(i,T)=number of p in P_i whose membership set is exactly T subset [k]. Then sum_T n_(i,T)=n_i and m_i(intersection_{j in I} A_j)=sum_{T superset I} n_(i,T). Conversely any such counts realize a set system on P_i by assigning distinct elements to signatures. Equivalently all Boolean-lattice Mobius inversions of the intersection counts are nonnegative integers. This is exact set-system consistency, not sufficient for graphical realizability.

## 2. Missing-edge rectangles for a fixed bipartite cut

Assume H subset J subset complete bipartite graph on L,R. At an original suffix rank t let M_t be the uninserted patch edges. For witness vertex v in L put U_v={u in L: uv present at t}, V_v={w in R: vw in M_t}. For v in R put U_v={u in L: uv in M_t}, V_v={w in R: vw present at t}. Define R_v=U_v x V_v. Let D_t be the set of old edges live at t, represented as ordered L x R pairs. An old edge in D_t acquires a new triangle upon promoting all P iff it belongs to union_v R_v. Proof: any new triangle has a promoted absent cross edge and an already present same-side edge, and conversely these two edges witness it. A removed patch event is accounted for separately (XX); these rectangles do not count that event-removal loss.

For any nonempty I, intersection_{v in I} R_v=(intersection U_v)x(intersection V_v). For arbitrary vertex partitions L=disjoint union L_a, R=disjoint union R_b, set u_(a,I)=|L_a intersect intersection U_v|, v_(b,I)=|R_b intersect intersection V_v|. Then raw rectangle intersection count on cell a,b is exactly u_(a,I) v_(b,I). For each side and cell all intersection counts satisfy the nonnegative integer signature constraints in section 1. This supplies joint product consistency for arbitrary vertex blocks and all witness intersections. The masked intersection c_(ab,I)=|D_t intersect (L_a x R_b) intersect intersection R_v| obeys max(0,u_(a,I)v_(b,I)+|D_t intersect cell|-|cell|)<=c_(ab,I)<=min(u_(a,I)v_(b,I),|D_t intersect cell|). In particular the masked count must NOT be replaced by a product of side counts without further assumptions.

## 3. Multi-witness overlap control

On any cell, or the entire D_t, let k(z)=number of rectangles covering z, C_j=sum_z binom(k(z),j), and U=|{z:k(z)>0}|. C_j is exactly the sum over j-subsets of witnesses of their masked intersection counts. Then
max(0,C_1-C_2,C_1^2/(C_1+2C_2)) <= U <= min(|D|,C_1,C_1-C_2+C_3)
with ratio zero if C_1=0. More generally alternating Bonferroni truncations bracket U and the full inclusion-exclusion sum equals U. Proof: apply the binomial identity pointwise; Cauchy-Schwarz gives C_1^2 <= U sum_z k(z)^2=U(C_1+2C_2). The exact duplicate charge C_1-U=sum_(k>=1)(k-1) is at most C_2. If k<=K for K>=2, it is at least 2C_2/K, since binom(k,2)<=K(k-1)/2. For K=1 duplicate charge is zero. The pairwise overlap itself is bounded by sum_(v<w) |U_v intersect U_w| |V_v intersect V_w| (or the sharper cellwise masked capacity). These bounds require no disjointness assumption.

For random independent promotions, each z in D_t has one distinct patch edge p(z,v) per covering witness v. The probability of at least one new triangle is 1-prod_v(1-x_{b(p(z,v))}). Put a_v=x_{b(p(z,v))} if v covers z, otherwise 0. Define A_j=sum_z sum_{|I|=j} prod_(v in I) a_v. Then A_1-A_2 <= expected union loss <= min(|D|,A_1,A_1-A_2+A_3); the Cauchy-Schwarz lower bound A_1^2/(A_1+2A_2) also holds by applying Cauchy-Schwarz on the product of the counting measure on z and promotion probability space. Distinct patch edges for a fixed z ensure the joint probabilities factor; no independence between different z is assumed. These are exact overlap-aware constraints for arbitrary patch-edge blocks.

Sharpness obstruction: in a bipartite prefix take disjoint L classes A,C and R class B, with all A-B edges old, no C-B edges, and insert all A-C edges before any C-B edge. For v in C all rectangles are A x B; every old A-B edge is still live. Hence U=|A||B|, C_1=|C|U, C_2=binom(|C|,2)U. With all classes macroscopic, multiplicity grows linearly and C_2 is quartic. No universal bounded-multiplicity or negligible-pair-overlap assumption is valid even for triangle-free prefixes. For a fixed old edge the witness count is at most n-2, which is sharp in order. This example is not claimed extremal or high-density.

## 4. Status

Established: arbitrary partition consistency for independent promotion probabilities; arbitrary vertex-cell raw rectangle product identities; masked intersection bounds; exact and truncated multi-witness overlap control.
Open: translate these into a uniformly positive repair gain in the high-density regime, including new-edge rewards and removed event contributions; graphical realizability of relaxed signature data; alternative-cut comparison. In particular overlap bounds alone do not establish the target global inequality. Proof is algebraic/combinatorial and has not been machine checked.
