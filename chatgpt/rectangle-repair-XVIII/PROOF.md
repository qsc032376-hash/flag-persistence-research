# Lean-XVIII research note — schedule-dependent minimum-cut repair and repartitioning

Status: new combinatorial results for the prefix-only lifetime objective Q, not a solution of Conjecture 34. No Lean kernel claim. The previous global numerical interval is unchanged and its reductions remain unaudited.

## 1. Definitions

For a triangle-free prefix H on n vertices and a permutation pi of its missing edges, Q(H,pi)=h(h+1)/2+sum of old H edges that are triangle-free after each suffix insertion, where h=|H|. Call an old edge live if it belongs to no triangle. Fix H subset J, both triangle-free. Write P=J minus H, D=|P|, T=the ordered list of suffix events not in J. Promote P into the prefix. Retain a subset K of T in its original order and append all dropped events at the end. This always defines a legal full suffix for J.

For each original successful pair p=(e,t), where t in T and e in H is live just after t in pi, let W(p) be the set of events g in T up through t such that e,g,f form a triangle for some f in P. Define N as the number of these successful pairs.

## 2. Exact survival characterization

For p=(e,t) to remain successful in the retained portion, it is necessary and sufficient that t in K and W(p) intersect K is empty.

Proof. If the latter intersection is nonempty, the promoted edge f and retained g complete a triangle by t. Conversely if e dies at the repaired t but was live at the original t, its triangle must use a promoted edge not yet present at original t, because all other retained edges were already present originally. The two witness edges cannot both belong to J, since J is triangle-free and contains e. Thus the other witness is a retained non-J edge g occurring no later than t. This gives exactly the stated condition. Original dead edges may be resurrected by delaying events; these are additional gains not counted here.

Hence the precise loss of ORIGINAL successful pairs is
L(K)=sum_p 1{t not in K OR W(p) intersects K}.
Let Z=sum_{f in P}(h-L_f), where L_f is the original live count after f. Moving P into the prefix gains hD+D(D+1)/2, and removing its original insertion rewards costs hD-Z. Appended events and newly live edges in J contribute nonnegative reward. Therefore
Q(J,repair(K))-Q(H,pi) >= D(D+1)/2 + Z - L(K).  (1)

## 3. Polynomial minimum-cut certificate

A self-blocked pair has t in W(p); it is inevitably lost, independent of K. Let b be their number. Remove these pairs. For each event t let c_t be the number of remaining pairs indexed by t. For the remaining pairs, use union bound:
L(K) <= b + sum_{t not in K} c_t + sum_{p not self-blocked} 1{W(p) intersects K}. (2)

Build directed network: source -> event t of capacity c_t; for each remaining pair with nonempty W, create pair node p -> sink of capacity 1; for each g in W(p), add event g -> pair p with capacity N+1. A minimum cut never cuts an N+1 arc because the all-dropped cut costs at most N. Let K be source-side events. For fixed K, the least cut cost is exactly the two sums in (2), since pair nodes must be on source side if any witness is kept and otherwise may be on sink side. Denote global minimum cut capacity by kappa. Then (1) proves the schedule-specific certificate
Q(J,repair(K))-Q(H,pi) >= D(D+1)/2 + Z - b - kappa. (3)

This does not require a bound on the largest missing rectangle. It is a sufficient certificate, not a proof that optimal schedules always yield positive certificates. The exact loss L(K) can be strictly below b+kappa because a non-self-blocked pair might be counted twice by (2). The actual repaired score can be larger again due to resurrected edges or appended events. The witness lists can be computed directly from the given finite schedule; network size is polynomial (at most O(n^4) pair nodes and O(n^5) witness incidences).

## 4. Exact independent-set representation

Remove self-blocked pairs. Make an undirected graph on the remaining pairs p,q, connecting them iff t_p in W(q) or t_q in W(p). The maximum number of original successful pairs retained by any K is exactly the independence number of this graph.

For any K, surviving pairs are independent. Conversely choose any independent set I, keep precisely the events t_p for p in I, drop every other event; since self-blocked pairs were removed, no witness in W(p) can be kept for p in I. Thus all pairs in I survive. This represents the optimal retained-old-pair loss exactly, not the optimal full repaired score. It allows exact branching or independent-set upper/lower certificates for the instances where the minimum-cut bound is weak.

## 5. Repartition without assuming a fixed cut

Let J be any triangle-free target, not necessarily containing H. Put H0=H intersect J and R=H minus J, i=|R|. The H prefix order can be chosen with R last, without changing Q(H,pi), as all prefix edges remain live. In H0's filtration insert R first, followed by pi. Original H0 edges receive exactly the same rewards; the removed R edges would have contributed i(i+1)/2 during the prefix and sum of live R edges during the original suffix. Thus
Q(H,pi)-Q(H0,R followed by pi)= i(i+1)/2 + sum_{t in pi}|L_H(t) intersect R|. (4)
Apply (3) to H0 subset J and subtract this exact deletion cost. This is a valid constructive comparison to any alternative complete bipartite cut, with no requirement that the original graph respect it. Taking the best certificate among candidate cuts improves the fixed-cut test.

## 6. Executed independent validation

Python 3 + NetworkX. See verify.py. Fixed seed 1818.
- 240 random triangle-free patch pairs and suffix permutations, 1,460 original successful pairs, 226 self-blocked pairs.
- 202 positive lower certificates in this mixed sample (including possibly trivial/sparse instances).
- 200 sufficiently small repair instances independently enumerated all subsets; the minimum-cut-selected K attained minimum exact retained-pair loss in 194/200.
- All 35 ordered positive P4 blow-up compositions with 4 through 7 vertices: independent subset DP computed an optimal H suffix, then (3) strictly certified improvement to the original complete bipartite cut in all 35. All seven distinct nontrivial cuts of the four intact classes were also compared using (4). Every one of the 35 had a strictly improving constructed schedule. Some alternative cuts strengthen the bound, but none was necessary to rescue a nonpositive original-cut certificate in this sample.
- All assertions passed. These are finite schedule checks, not a proof for arbitrary weights or n. A previous test assertion equating ALL repaired live pairs to surviving old successful pairs was corrected to an inequality plus an exact check on the original successful pairs, since delaying events can resurrect edges.

## 7. Remaining core problem

Prove that for every optimal schedule of an incomplete bipartite prefix some cut and some repair has nonnegative net gain, or find a counterexample. In particular, establish a uniform macro-rectangle bound controlling b+kappa by D(D+1)/2+Z plus possible repartition gains. This is not proved here. General nonbipartite extremizers and the original homological reduction remain unresolved. No additional Lean drafts are claimed.
