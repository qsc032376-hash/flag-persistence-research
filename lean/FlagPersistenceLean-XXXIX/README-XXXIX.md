# Lean-XXXIX — Exact nested protection via maximum-weight closure

Scope: prefix-only lifetime Q*, arbitrary triangle-free H. The exact polynomial subproblem fixes a nested chain of protected subsets whose union is bipartite. This is not a polynomial algorithm for unrestricted Q*, nor a new asymptotic exclusion.

## 1. Nested completion problem

Let H be a triangle-free graph on n vertices, E0 its missing pairs, m=|E0|. Fix a chain S1 superset S2 superset ... superset Sr of subsets of H's edges (empty sets allowed), and positive rational weights w1,...,wr. Seek nested supergraphs H subset J1 subset ... subset Jr such that every edge of Sj is nontriangular in Jj. Maximize sum_j wj |E(Jj) minus E(H)|. All such chains can be realized as successive graphs in an arbitrary suffix order, but we require only protection, not that exactly the prescribed edges are live or that an insertion is legal in the normal-form sense. These relaxations are intentional.

Assume S1 is bipartite and fix a cut A,B containing all its edges. H itself need not be bipartite. For missing pair f let x_jf=1 if inserted at layer j. Nesting gives x_jf<=x_(j+1)f. For every protected edge uv in Sj and witness z distinct from u,v, the two witness pairs uz,vz cannot both be present. If one is in H this forces the other missing pair variable to zero; both cannot be in H by triangle-freeness. If both are missing, impose x_ja+x_jb<=1. These constraints characterize protection exactly. Since uv crosses the fixed cut, one of a,b crosses and the other is internal.

## 2. Exact minimum-cut reduction

For crossing missing pairs set y_jf=x_jf; for internal missing pairs set y_jf=1-x_jf. Every binary witness constraint becomes y_cross<=y_internal, every nesting constraint becomes y_jf<=y_(j+1)f for cross pairs or y_(j+1)f<=y_jf for internal pairs. Unary constraints fix y to zero or one. Thus every constraint is an implication or a forced value. The objective becomes K+sum_jf c_jf*y_jf, where K=sum weights over internal pair variables, and c_jf=wj for cross pairs, -wj for internal pairs.

Scale rational weights to integers if necessary. Introduce one node per variable, source and sink. Positive weight c has source->node capacity c; negative weight -c has node->sink capacity -c. Add infinite-capacity arc u->v for y_u<=y_v (infinity means 1+sum absolute objective coefficients); force y=1 by source->node and y=0 by node->sink with infinite capacity. Duplicate arcs may be merged using the larger capacity when one is infinite. All-zero x is feasible because H is triangle-free, so a cut of finite objective cost exists. Any minimum cut avoids infinite arcs, and its source side is a feasible assignment. Conversely each feasible assignment determines a cut. The cut cost is sum positive weights minus sum c*y, including the forced values (an overwritten finite arc can never cross a feasible cut). Hence the exact optimum equals K+sum positive weights-mincut. This is a polynomial-time algorithm in the size of the chain and graph. There are rm+2 nodes and O(r(m+n|H|)) arcs before merging. It can recover a realizing completion chain. This proof is independent of all numerical results.

## 3. Horizon upper bounds and nonbipartite prefixes

For a suffix let tau_k be the number of suffix insertion indices with at least k original edges live, k=1,...,h. Since the live count is nonincreasing, this is the last such suffix index, or zero. Residual reward=sum_k tau_k. For any selected descending list k1>...>kr, choose nested protected sets Sj of exactly kj edges by sorting original edges by their death indices (breaking ties arbitrarily). At J_j after tau_kj suffix steps every Sj is live. Thus sum_j wj*tau_kj <= max over nested protected chains of the fixed-chain completion optimum. For bipartite H every chain satisfies the cut hypothesis. The maximization over protected subsets remains combinatorial; the polynomial subproblem does not eliminate that search. Partition the horizon indices into disjoint groups and sum their respective bounds. In particular use singletons and consecutive pairs, minimizing the sum by a 1D dynamic program. This bound weakly improves the exact independent horizon sum. There is no claim that the maxima for different groups are compatible.

For general H choose any cut, restrict the live reward to crossing original edges, apply the same grouped-horizon upper bound with H unchanged and S subsets of crossing edges. The internal reward can be bounded separately (for example I*m); adding is valid since these are disjoint reward contributions. One can minimize such a bound over cuts. This is valid even for nonbipartite H, but may be loose. No new uniform asymptotic constant follows here.

## 4. Strict example

H on vertices 0,...,4 has edges 03,04,12. S=H and T={03,04}. Their independent completion capacities sum to 7, whereas the maximum nested sum equals 6. In fact the full independent horizon sum is 11, the adjacent-pair bound is 10, and the exact suffix optimum is 10. Add h(h+1)/2=6 if reporting the full Q* score. Thus incompatibility occurs even for bipartite protected sets. See verifier for exhaustive mask-based confirmation.

## 5. Actual executed verification

Python 3, NetworkX 3.6.1. Run verify.py and verify_multi.py. Exhaustively enumerated all 433 nonempty labeled triangle-free prefixes on n=3,4,5; every proper nested pair of nonempty protected subsets with bipartite first subset. Compared the independent capacities against exact nested completion capacities by subset-max transform. 27408 chains, 570 strict losses. Compared minimum cut against independent exact nested optimization for 2424 weighted instances (every chain on n<=4, every 101st chain on n=5, all strict cases, weights (1,1) and (2,3)). All passed. Among 421 bipartite prefixes, independent horizon sum was exact on 391; optimized adjacent-pair grouping was exact on all 421 and strictly improved 30. Exact reference was an independent suffix subset DP. This is not asserted beyond the tested sizes.

Also tested 180 seeded dense bipartite prefixes on n=5,6,7 with chains of 3 or 4 layers and integer weights 1..5. Independent multi-stage subset-max DP and minimum cut matched in every instance. Actual console output recorded in results.txt. Tests supplement the proof.

## 6. Limitations and next step

The chain-selection search is still exponential in general; for a fixed chain the polynomial algorithm is exact. The universal leading coefficient remains open. No Lean kernel certification, external review, or originality claim. The next target is a dual flow lower certificate uniform over macroscopic nested protected chains, or a tractable relaxation of their selection. Main only; collaborators' branches unchanged.
