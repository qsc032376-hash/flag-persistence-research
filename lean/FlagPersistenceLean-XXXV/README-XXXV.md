# Lean-XXXV — Three-block ranked omission certificate

Scope: arbitrary triangle-free prefix H, arbitrary suffix, prefix-only Q*. The new theorem is finite and unconditional; no near-regularity or spectral hypothesis. It uses the horizon sum of XX and the protected-edge neighborhood identity of XXIV. The objective is not the Betti score on a prescribed order. No new global asymptotic constant is asserted.

## 1. Protected-edge identity with restricted witness set

Let J contain H and preserve a graph S of k original edges (every edge of S is in no triangle in J). For any witness set W subset V and any protected subgraph T subset S, put t=|T|, c_T=MaxCut(T), and b_W(v)=|W minus (N_J(v) union {v})|. Then

 sum_v d_T(v)b_W(v) >= |W|*(t+max(0,t-c_T)) - sum_{w in W}d_T(w).

Proof: for w in W, N_J(w) is independent in T. Its degree sum in T equals the size of a cut, hence at most min(t,c_T). The complement, including w, has degree sum at least 2t-min(t,c_T)=t+max(0,t-c_T). Sum over w and exclude diagonal pairs, obtaining the displayed inequality. This works for arbitrary W, including W containing only one endpoint of each edge. Replace c_T by any upper bound for it to obtain a weaker inequality. For W=V it recovers XXIV.

## 2. Three-block constraints

Fix any nontrivial cut A,B with sizes a,b. Split original edges into H_A (inside A), H_B (inside B), H_X (cross). Write h_A,h_B,h_X for their edge counts and d_j(v) for their degree functions. Let C_A,C_B,C be upper bounds on MaxCut(H_A), MaxCut(H_B), MaxCut(H), respectively; one may simply use the corresponding edge counts. A protected set S splits into S_A,S_B,S_X with counts x,y,z and x+y+z=k. Write M_A,M_B,M_X for the remaining missing pair counts in the same three blocks of J.

For a fixed feasible count split, let w_j(v)=min(k_j,d_j(v)), where (k_A,k_B,k_X)=(x,y,z). These upper-bound the respective S-degrees. For any chosen group of edge types G, the total protected degree is bounded by w_G(v)=min(k,sum_{j in G} w_j(v)). Let P_A^G(m) be the sum of the m largest weights w_G(u)+w_G(v) among originally missing internal A pairs uv. Define P_B^G analogously. For an originally missing cross pair uv with u in A,v in B, define the A-witness weight as w_G(v), and B-witness weight as w_G(u). Their ranked prefix sums are X_A^G(m),X_B^G(m). These are upper bounds for the actual weighted omission sums because J's remaining missing pairs are subsets of H's missing pairs. A zero-length prefix is zero.

Section 1 gives the following necessary rows:
 A witness, T=S_A: P_A^A(M_A)+X_A^A(M_X)>=(a-2)x+a*(x-C_A)_+.
 A witness, T=S_X: P_A^X(M_A)+X_A^X(M_X)>=(a-1)z.
 A witness, T=S: P_A^all(M_A)+X_A^all(M_X)>=a*(k+(k-C)_+)-2x-z.
 B witness, T=S_B: P_B^B(M_B)+X_B^B(M_X)>=(b-2)y+b*(y-C_B)_+.
 B witness, T=S_X: P_B^X(M_B)+X_B^X(M_X)>=(b-1)z.
 B witness, T=S: P_B^all(M_B)+X_B^all(M_X)>=b*(k+(k-C)_+)-2y-z.
 B witness, T=S_A: X_B^A(M_X)>=b*(x+(x-C_A)_+).
 A witness, T=S_B: X_A^B(M_X)>=a*(y+(y-C_B)_+).

The last two rows have no internal omission term since the protected edge degrees vanish outside their own side. In the cross rows we use c_T=z because S_X is bipartite. In the aggregate rows use MaxCut(S)<=C. All eight rows are necessary simultaneously. Although they may involve the same missing pairs, their right sides are NOT added to infer a missing-edge count. Instead the objective counts each of the three disjoint omission blocks once.

## 3. Finite certificate and objective bound

For each integer split (x,y,z) with 0<=k_j<=h_j and sum k, and each integer M_X from zero to the original cross defect D, first test the two cross-only rows. If they fail, discard the candidate. For each A-witness row with internal component, subtract the ranked cross prefix at M_X from the target, truncate at zero, and invert its nondecreasing P_A prefix by binary search to obtain the least necessary M_A. Take the maximum of the three required M_A values. If no admissible value exists, discard the candidate. Independently do the same for B. Minimize the resulting M_A+M_B+M_X across all remaining candidates; denote this minimum L_k^block. Any actual J protecting k edges gives one feasible candidate, hence M>=L_k^block. For at least k protected edges choose a subset of exactly k. H itself is always a feasible graph, so the relaxation is nonempty.

Let N=binom(n,2), h=|H|, m=N-h. The exact horizon interpretation of XX yields
 Q*(H) <= h(h+1)/2+h*m-sum_{k=1}^h L_k^block.
One may strengthen by replacing each L_k^block with max(L_k^block,L_k^XXV,L_k^XXXI), or by maximizing the block lower bound over independently selected cuts before this sum. This relaxation does not enforce a common completion across horizons, or mutual realizability of the ranked choices even within a block. Both omissions of constraints are valid for an upper bound. For a supplied cut and cut-cap values the algorithm is polynomial in n (count splits O(h^2), cross count O(n^2), sorted prefixes built per split); exact MaxCut itself is not claimed polynomial. Using edge counts as caps gives an unconditional polynomial procedure.

## 4. Maximum-cut corollary linked to XXXIII

For a locally stable cut let R be the largest balanced all-missing rectangle of H. XXXIII gives d_A(v),d_B(v)<=R on their respective sides. Thus the two cross-only rows imply, if R>0,
 M_X >= max(b*(x+(x-C_A)_+)/R, a*(y+(y-C_B)_+)/R).
In particular x<=R*M_X/b and y<=R*M_X/a. If R=0 then both internal graphs are empty. This couples the *remaining* cross omissions to the internal protected mass, not only the initial defect D. If a,b are both Theta(n) and R=o(n), the total internal live mass is o(n^2), uniformly in suffix time; if M_X=0 no internal protected edge can remain. For macroscopic R the inequalities retain nontrivial restrictions on the late suffix. This is not a proof that such rectangles cannot be extremal.

## 5. Executed exhaustive tests

Run python3 verify_blocks.py. For all nonempty labeled triangle-free graphs on n=3,4,5 and all labeled triangle-free graphs on n=6 with at least six edges, select one exact maximum cut (deterministic tie-break), compute exact internal and global cut caps by enumeration, then enumerate every suffix subset to obtain the exact static minimum omission count for at least k protected original edges. Independently recompute the XXV and XXXI bounds and compare their maximum and the new bound with the static optimum.

Recorded cumulative results (n, graphs, horizons, strict improvements over max(XXV,XXXI), block bound exact, joint bound exact, graphs with improved summed upper, maximum summed improvement):
3 6 9 0 9 9 0 0
4 46 105 0 75 101 0 0
5 433 1515 282 673 1110 222 2
6 2768 16425 3242 3349 6211 1322 5

All comparisons passed. Maximum individual strict improvement was one missing edge. Example: n=5, H={01,03,12}, k=2, old joint lower bound 2, new lower bound 3, exact static optimum 3. Summed improvement reaches five units of Q* upper bound in the test; that is a comparison of upper bounds, not an exact Q* optimization. The 47.76% improvement refers only to the tested labeled prefixes, not an asymptotic population. Counts include multiple labelings. No Lean kernel certification, external review, or claim of novelty relative to literature.

## 6. Remaining work

Optimize the three-block envelope over normalized count and degree profiles, with the XXXIII-XXXIV maximum-cut constraints. No macroscopic parameter region newly excluded here, no improved universal leading constant, no resolution of generalized bipartite optimality. The finite theorem is independent of Junqi's transfer and restricted constant. Only main updated; collaborator branches untouched.
