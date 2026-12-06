# Phase XLIX–LII — Unsafe-special damage and initial-batch stability

Research draft. Not externally reviewed or formally verified. Sections 1–3 are independent finite combinatorial results. Section 4 uses the previous Phase V bipartite benchmark and Phase XXXIV early-block comparison. No unrestricted C5 stability theorem or new global bound is claimed.

## 1. Setup and damage certificate for arbitrary suffixes

Let A,B,C,D,E be the nonempty consecutive classes of a complete C5 blow-up H, of integer sizes a,b,c,d,e. Put p=a+c, h=ab+bc+cd+de+ea. Write J for AD, CE and edges within D or E; I for internal edges of A union C and B; U for BD and BE. Every suffix edge already has a triangle witness in H. Q is the sum of nontriangular edge counts after every insertion. The prefix contributes h(h+1)/2.

For an arbitrary suffix P, remove the unsafe U edges before the last J event (unsafe means its B endpoint has no BB incidence yet). Reinsert them immediately after that event, preserving their relative order, obtaining P0. At corresponding retained events up to the last J, the P0 graph is a subgraph of the P graph. Their core internal activation sets are identical; A0,C0,B0 denote the internally inactive subsets. The core edges in P0 have live count (|A0|+|C0|)|B0|: the only possible external triangle witnesses use a retained special edge, whose B endpoint is already BB-active. Define BD0 and BE0 as vertices of B0 with at least one D or E neighbor respectively in P. All A0 x BE0 and C0 x BD0 are dead in P.

For subsets X,Y in different core sides and a third class Z, with sizes m,k,r>0 (X,Y may be empty), let XZ and YZ edge counts be x,y. The number of X-Y pairs with a common neighbor in Z is at least

  L(X,Y;Z) = max(0, ceil((k*x+m*y-m*k*r)/r)).

Indeed if a_z,b_z are the X,Y degrees of z, (m-a_z)(k-b_z)>=0 gives a_z*b_z>=k*a_z+m*b_z-m*k. Count pairs with multiplicity at most r. An improved lower bound L+ is the maximum of L, max_z a_z*b_z, and ceil(sum_z a_z*b_z/r). These need not count all pairs.

Consequently at every retained event the difference in live core counts is at least

  P = |A0|*|BE0| + |C0|*|BD0|
      + L+(A0,B0\\BE0;D) + L+(C0,B0\\BD0;E).

All four pair sets counted here are disjoint: AB and CB are different edge blocks, and the rectangle terms exclude the directly killed B endpoints. Small-prefix-edge survival in P0 cannot be smaller, by monotonicity under deletion. After reinserting the removed edges, the two states coincide and the remaining suffix contributes equally. Let V_old,V_new be the sums of live counts at the removed events and their relocated positions respectively. This proves the finite bound

  Q(P)-Q(P0) <= V_old - V_new - sum_retained P.

Replacing P by the exact core difference gives a stronger version. In particular if this upper bound is nonpositive, cleaning costs nothing. It is always at most h*U_bad. Unlike the previous worst-case h*U_bad bound, it accounts for both the relocated event rewards and killed core edges. It does not assert that the bound is always nonpositive.

## 2. A no-loss exchange for large initial batches

Suppose P consists of an arbitrary initial batch S subset U, then all J edges (arbitrary order), then any remaining suffix. No I edges appear before J completion. Let R=|S|; BD,BE be the sets of B endpoints touched by batch edges to D,E; k_D=|BD|, k_E=|BE|; R_Donly be the count of batch edges incident to B vertices in BD\\BE (all such edges go to D). Put s0=ae+cd+de and j=|J|. Compare to P1 with J and S swapped, preserving the orders inside both, and the identical tail.

At a corresponding S event the original live core score exceeds the packed one by at most a*k_D+c*k_E: in the original, BE kills AB and BD kills CB, while after J any special kills the entire core neighborhood of its B endpoint. The original live small score is at most s0 and the packed one is zero. So the batch advantage is at most R*(a*k_D+c*k_E+s0).

At each J event in P1 all pb core edges are live. At corresponding J events of P the AB edges at all BE vertices are dead, accounting for a*k_E*j. For each B vertex in BD\\BE with r_v>0 D neighbors, at least max(0, i-a*(d-r_v)) AD edges to those neighbors have been inserted at the i-th AD event. At least ceil(max(0,i-a*(d-r_v))/r_v) distinct A vertices have such a neighbor. Their AB edges to this B vertex are dead. Summing over i=1,...,ad yields r_v*a*(a+1)/2. Summing over the BD-only vertices yields a*(a+1)*R_Donly/2 additional killed core contributions. These are disjoint from the BE penalty. Small-edge score at J events cannot decrease when S is removed, by monotonicity. At the end of both blocks the graph states coincide. Thus

  Q(P)-Q(P1) <= R*(a*k_D+c*k_E+s0)
                - a*k_E*j - a*(a+1)*R_Donly/2.             (1)

For d=e, j>=ad and R-R_Donly<=2d*k_E. The negative terms in (1) are therefore at least a^2*R/2. In particular the condition

  a*k_D+c*b+s0 <= a^2/2                                   (2)

ensures the exchange is non-lossy. This permits arbitrary numbers of initial BE edges, plus all BD edges supported on sufficiently few B rows. At p in [.432,.433] and c=d=e=t (normalized), a=p-t, b=1-p-2t, c*b+s0=t(1-t). For t<=.002, every family with normalized k_D<=a/4 satisfies (2) with strict margin. These batches can have Theta(t*n^2) unsafe edges, much more than o(t^2*n^2).

## 3. A first-order obstruction to unrestricted simple exchange

Let S be all BD edges, inserted row by row in B. Insert AD row by row in A as the first part of J, followed by other J edges in any order. Compare to J then S, with identical tail. At batch events the AB advantage is a*d*b*(b+1)/2, because a B row killed in P1 is still live in P. The CB counts at batch events coincide. At AD events the AB loss is b*d*a*(a+1)/2, because each A row touched by AD loses all its B edges in P. Other J events number j-ad; their AB loss is at most ab each, and all J-event CB losses are bounded by bc*j. Small-edge score differences are bounded by s0*(R+j). This proves the finite identity with bounded remainder

  Q(P)-Q(P1) = a*b*d*(b-a)/2 + E,
  |E| <= s0*(R+j)+bc*j+ab*(j-ad).

For normalized c=d=e=t and fixed p<1/2, after n tends to infinity this is

  [p*(1-p)*(1-2p)/2]*t + O(t^2).

The positive leading coefficient proves that a universal order-preserving packing lemma is false even at first order. It is NOT a counterexample to complete bipartite optimality, nor to the proposed C5 quadratic coefficient. In this witness all core edges are dead at J completion, so the score tends to (p(1-p))^2/2, strictly below B at p=alpha. The witness identifies why one must use a comparison to optimal schedules instead of assuming the simple swap is harmless.

## 4. Initial-batch class: arbitrary batch sizes and supports

For p in [.432,.433], fixed 0<t<=10^-6, and normalized symmetric masses as above, consider ANY initial batch S subset U followed by J followed by any tail. This class is larger than the early-J block class. If k_D<=a/4 (normalized) then (2) applies for large n, allowing the Phase XXXIV comparison. We handle k_D>a/4 independently using a uniform gap.

After J and S, no small prefix edges remain live: AE is killed by AD using DE, CD by CE using DE, and DE by AD using AE. All core edges incident with any B vertex touched in S are dead because the entire cross partition has been filled and that vertex has a neighbor in D/E. The active B support k is at least k_D>a/4>=.1. Thus live core density at every subsequent I event is <=p*(b-k). There are no I events before J. At a state with i left and j right internal edges (integer counts), independently of the special edges, at least k(i) and k(j) vertices are internally activated, where k(i)=min{r: binom(r,2)>=i}, k(0)=0. The canonical clique expansion with the same I-side order has live core count (p_n-k(i))*(b_n-k(j)), which also bounds the original live core count at every I event. Here p_n,b_n are integer core sizes. Thus comparing to the canonical core-only order never loses on I events.

During the first r0*n^2 I events, r0=1/10000, each canonical activated mass is at most sqrt(2*r0)+o(1) and their total loss in cross-edge density is at most (p+b)*sqrt(2*r0)+o(1)<=.015+o(1). In contrast the original has lost at least p*k>=.0432. Therefore each of these events costs at least .028+o(1) relative to canonical core expansion. Enough I events exist because their total density tends to (p^2+b^2)/2. The resulting normalized loss is at least .0000028+o(1).

The extra prefix reward over the core-only K_{p,b} prefix is <=(h-pb)/4+o(1)<=t/4+o(1): both h and pb are at most 1/4 by triangle-freeness. The total density of non-I suffix events J union U is at most 2t, each scoring at most h<=1/4, so their additional contribution is <=t/2+o(1). Comparing the canonical core score to its optimum, bounded by B*(1-2t)^4<=B from Phase V, proves

  Phi_large_support <= B - .0000028 + 3*t/4 <= B-.00000205.

In particular the conservative bound B-.000002 holds throughout this stated t neighborhood. This is an exclusion for the large-support subfamily, not for interleaved arbitrary unsafe edges. Boundary rounding is harmless: subsequences with limiting k_D=a/4 satisfy (2) with strict margin.

At p=alpha, combining this fixed gap with Phase XXXIV's upper and constructive lower bound gives, for the ENTIRE initial-batch class,

  Phi_initial_batch(t) = B - alpha^2*t^2 + O(t^3) as t -> 0.

The lower construction uses an empty initial batch. The large-support subfamily cannot affect the asymptotic coefficient, and the small-support subfamily packs to the previous early-block class. This asymptotic conclusion is conditional on the prior Phase V and XXXIV research formulas; the new finite inequalities themselves do not require them.

## 5. Reproduce

Run `python verify.py` (standard library). Tests 600 seeded arbitrary suffixes (57,783 retained states), 503 initial batches, and four explicit positive exchange witnesses up to n=800. The 600 cases include 574 strict improvements over h*unsafe, and 79 nonempty-unsafe cases certified nonpositive by the new rectangle bound (205 actual nonpositive). 184 initial batches meet the numerical sufficient inequality (1). These are checks, not exhaustive optimization. All finite assertions use integers or fractions; CSV decimal witness ratios are for presentation. `verification.txt` is the actual run output. No GitHub update, external review or Lean certification. The fixed-prefix topology transfer from prior work does not automatically preserve this restricted class. The main unresolved step is controlling unsafe specials interleaved with core and J events, not only initial batches.
