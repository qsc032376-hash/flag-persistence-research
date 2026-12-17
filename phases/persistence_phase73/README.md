# LXI–LXX continuation: exact isolate cloning and a cubic early-phase bound

[LXXIII-D follow-up: uniform local estimate and finite transfer](lxxiii-d/)

Research draft. The unrestricted C5 negative second-order term is still open. All statements below concern the old-core-edge lifetime objective, counting an edge after each insertion if it belongs to no triangle. The first theorem is independent of previous conjectural reductions. The last application to a symmetric C5 near-extremizer uses the earlier Phase 71–72 rigidity theorem as a dependency.

## 1. Exact reduction from r arbitrary isolates to one replicated isolate

Take a complete bipartite core K_{p,q} (p,q>=2) and r>=1 isolated vertices. Complete the graph by adding all missing edges in any order, scoring ONLY the original pq core edges. Include the prefix contribution h(h+1)/2, h=pq. Define J(p,q,r) as the maximum score. This is not the full C5 score.

Edges between isolates never affect a triangle containing an old core edge: its third vertex must be connected directly to both old endpoints. All isolate-isolate edges may therefore be inserted immediately after the old core, obtaining exactly h*binom(r,2) points, without changing other old-edge scores. No later placement can do better. Temporarily set these events aside.

Fix an arbitrary suffix. For each isolate z, retain the exact core internal-edge order and z's core connections in their relative positions; replace each z-to-core insertion by r consecutive insertions, one for each of r identical copies of z, omitting all other isolate connections. After the first insertion of any copy block, the old core edges that are killed by the copies are exactly those killed by z at that corresponding point in the single-isolate order. At a retained core event the old live count in the original sequence is no larger than in ANY of these copied sequences, because removing other isolates cannot create triangles. At a z-to-core insertion in the original sequence, the old live count is no larger than the corresponding live count after the first copy insertion. Sum over core events, average over the r choices of z, and sum over isolate events. The original old-core score is at most the average copied score. Conversely, every copied sequence is a valid r-isolate sequence. Hence the maximum is attained by a copied sequence. This accounts for premature losses both at core events AND at isolate events, unlike the previous repair relaxation.

## 2. Exact four-dimensional dynamic program

First reorder the core internal edges on each side into clique-expansion order, labelling the vertices by their first internal incidence in the original sequence. At any given number of internal insertions, the canonical activated set is an initial segment of minimum possible size; it is contained in the original activated set (since k activated vertices support at most binom(k,2) edges). Replacing internal edges in their existing slots therefore cannot decrease any old-core live count. Pack the rest of each clique expansion immediately after the first edge in its block. These remaining edges touch only already activated vertices, cannot kill any further old core edge, and moving them earlier does not reduce their scores or the scores of intervening insertions.

At any point, if x,y vertices have been internally activated and u,v are the total numbers of distinct connected core endpoints for the replicated isolate, the number of early connected endpoints on either side is at least max(u-x,0), max(v-y,0). Assigning each connection to the earliest not-yet-connected vertex in the internal-activation order simultaneously achieves these minima; the old-core live count at every insertion is then no smaller. Connections to already activated endpoints may be moved back to their activation, since they cannot kill a surviving old core edge and the live count is nonincreasing. Hence it suffices to use states 0<=x<=u<=p, 0<=y<=v<=q, x,y!=1, with exact live count

    L(x,y,u,v)=(p-x)(q-y)-(u-x)(v-y).

The first activation block on a side moves 0 to 2, length 1; subsequent blocks move x to x+1, length x. Four transitions, with scores at the new state:

* u -> u+1, reward r L(x,y,u+1,v).
* v -> v+1, reward r L(x,y,u,v+1).
* x -> X (X=2 if x=0 else x+1), U=max(u,X), reward [max(1,x)+r(U-u)] L(X,y,U,v).
* y -> Y (Y=2 if y=0 else y+1), V=max(v,Y), reward [max(1,y)+r(V-v)] L(x,Y,u,V).

The automatic connections in a core transition are to newly internally activated endpoints. Such connections cause no additional loss. A core transition counts all edges in its clique expansion, including the first one. All four transitions are realizable; the ordering and replication arguments show every original order is dominated by one of them. The initial state is (0,0,0,0); terminal state is (p,q,p,q). Let the maximum path reward be D. Then

    J(p,q,r)=h(h+1)/2 + h*binom(r,2) + D.

The exact number of possible states is O(p^2 q^2), with four outgoing transitions. Restricting states to (u-x)(v-y)=0 computes the best lossless copied schedule. Code columns mixed and safe include the old-core prefix but exclude isolate-isolate events; with_isolate_edges is J. The relaxed.cpp comparator omits loss during isolate insertions; it is not the exact recurrence. No claim of a uniform asymptotic bound follows from finite tests alone.

## 3. A rigorous cubic bound during the early B-only activation phase

This theorem concerns the early-interval part of the potential difference, NOT the entire suffix. In an arbitrary core clique-block path let W be the live count ignoring isolates. By moving late isolate connections to their endpoint activation, the potential (sum of W at isolate insertions) minus the pure A-first potential decomposes over core blocks as

    sum_j (W_before-W_after)*(a_j+b_j-A_j),

where A_j=p-x_j is the pre-block untouched A count, and a_j,b_j are the isolate's connected untouched counts before the block. This follows by writing each early connection bonus W(insertion)-W(activation) as a telescoping sum of W drops. All A-first connections are at the beginning; B-first-to-activation connections have no bonus. The true isolate insertion reward is at most this potential; premature losses at core events must additionally be subtracted. With r isolates, use the average of the r individual core-loss counts (the union loss at every event is at least their average).

First suppose all A vertices remain untouched until B rank K, with 2<=K<=q. Let H=2r+2. Assume

    2p >= q+2H+1,
    2p(K-H) >= K(2q-K+1).

For a single isolate, multiply its potential difference by r and subtract the individual core loss. For each A vertex v, let k in [0,K] be the B rank at which v is connected, truncated at K. Split the first B activation (two vertices, one edge) into virtual ranks 1 and 2, with weights 0 and 1; no insertions occur between those two ranks. Later B activations at rank i have weight i-1. In this initial phase W drops by p per virtual B activation. Distribute the B-side early bonus equally across all p untouched A witnesses. The A-delay cost for this particular v is r p k.

For a B vertex of activation rank j, truncate its rank to J=min(j,K), and let u<=J be its connection rank truncated to J. Its share of B bonus at witness v is r(J-u). Its overlap loss at v is at least

    sum_{i=max(k,u)+1}^{J-1} (i-1),

where an empty sum is zero. We drop the last possible overlap event even for an endpoint still untouched at K. Different witness pairs represent distinct old core edges, so their losses can be summed. The sum is also valid for the virtual first rank of weight zero.

If k+H<K, split B endpoints into J<=k+H and J>k+H. The first class has at most k+H vertices with distinct actual ranks, and its total bonus divided by r is at most (k+H)(k+H+1)/2. Subtracting p k leaves at most H(H+1)/2: indeed k<=q and p>=q/2+H+1/2. For a long endpoint J>k+H:
* If u<=k, the overlap sum is (J-k-1)(J+k-2)/2 >= H(J-2)/2 >= rJ, since H=2r+2 and J>=2r+2. This pays the whole bonus.
* If u>k, the overlap sum is at least r(J-u-1) whenever u<J, since J+u-2>=2r. Thus net bonus is at most r (also when u=J).
Summing all long endpoints adds at most rq. If k+H>=K, ignore losses and bound the entire B bonus by r[K(K+1)/2+(q-K)K]; the second assumed inequality ensures this is at most r p k. Consequently the net advantage attributable to each A witness is at most r[H(H+1)/2+q]. Summing witnesses and averaging the individual-isolate bound proves that the arbitrary mixed early-phase contribution minus pure A-first and its premature core-loss budget is at most

    r p [H(H+1)/2+q].                                      (1)

This is O(r^3 m + r m^2), m=p+q, not an O(r^2 m^2) term. In the exact score, extra isolate insertion losses only decrease the possible advantage.

### Allow X early A activations

At the checkpoint K, remove from the witness set the X A vertices already internally activated; p0=p-X remain untouched throughout the prefix. In the potential telescoping expression, ignore A-activation blocks (their total positive contribution is at most r q m X). At B activations, replace A_j by p0 and retain only connected untouched witnesses in this fixed p0-set. Each unit B activation changes the potential difference by at most 2r m X, because the removed A count is at most X and the magnitude of the bracket is at most m. The total change is at most 2r m^2 X. Discarding losses outside the retained witness set is conservative. Provided the two displayed inequalities hold with p0, the early-phase upper becomes

    3 r m^2 X + r p0 [H(H+1)/2+q].                         (2)

For p/n->alpha, q/n->1-alpha, r/n=O(t), K/q->2/3, the assumptions hold for all sufficiently small t and large n whenever X/n=o(t); this uses alpha/(1-alpha)>2/3. The earlier Phase 72 rigidity estimate supplies X/n=O(t^(4/3) log(1/t)^(1/3)) for a near-extremizing symmetric C5 family, at its early BB checkpoint. Passing to the canonical core can only reduce the number of A activations before reaching B rank floor(2q/3)-O(1): packing internal blocks changes no first-activation order, and the minimum clique capacity reaches that rank by the original checkpoint. Thus for the isolated-D clone comparison, taking n->infty first, then t->0, the early-phase excess divided by n^4 is

    O(t^3 + t^(7/3) log(1/t)^(1/3)) = o(t^2).

This bounds the early mixed contribution, not the full score: the late core activation phase and the second-order contributions with two small-class endpoints in the original C5 still need independent bounds. The previously proved global error estimate is not replaced by this partial result.

## 4. Executed computation and limitations

* exact_clone.csv: 45 exact mixed and safe optima, with core size 12..200, r=1,2,3,4,6, p=round(alpha*m), q=m-p. All J values are strictly below the best complete bipartite lifecycle score on m+r vertices. The maximum tested core plus isolates has 206 vertices. The 4D allocation for (87,113) is (88*114)^2=100,641,024 cells; only a subset are reachable. Except for the smallest case, the observed gap to best lossless is r*p (the smallest case differs for some r). These are finite calculations, not proofs for all sizes.
* sweep.csv: 1,425 exact global core-order optimizations, 2<=p<=20, p<=q<=25, r in {1,2,4,8,16}. In every case mixed-safe <= r*max(p,q). This is a new conjectural uniform finite bound, not a theorem. It would imply an asymptotically lossless isolate repair. The data also include cases with r comparable to core size.
* fixed.py: The uniform gap conjecture does NOT hold for an arbitrary fixed core order. E.g. p=13,q=14,r=1 and side sequence [0,1,1,1,1,1,0,1,0,1,0,1,1,0,0,0,1,1,0,0,1,1,0,0,0] has mixed 7790 and safe 7751 (suffix only), gap 39>14. Therefore a proof of the observed global bound must exploit optimization over the core order. Another fixed-order example with large r is verified in verify.py.
* results.csv and relaxed.cpp: initial relaxation ignoring isolate-insertion losses; its large gap is not the exact mixed gap. no_core_penalty.csv is a negative ablation experiment ignoring the premature loss at core events; it also has much larger gaps. Neither is used as an exact certificate.
* Independent verification: 7 full graph subset DPs (111,491 memoized states), 60 independent clone recurrence comparisons, 4,896 random prefix inequalities under the explicit conditions, 826,914 long-interval charges. See verification.txt. All executed assertions passed.

Reproduce using `bash reproduce.sh` (C++17, Python 3). No new continuous-weight sweep, no Lean 4 or independent academic review. The unrestricted negative quadratic C5 term is OPEN; do not mark LXI–LXX complete. The exact isolate reduction and early-phase result narrow the remaining task substantially, but do not establish the full asymptotic coefficient or global conjecture.
