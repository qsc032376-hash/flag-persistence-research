# Rectangle repair XX — exact twin-class compression and independent patch promotion

Scope: prefix-only lifetime objective Q from XIX, not total first-Betti persistence. The general conjecture and the high-density arbitrary-weight P4 comparison remain open. No new global upper bound or Lean kernel verification.

## 1. Canonical compression theorem

Partition a triangle-free prefix H into independent false-twin classes C_i (vertices in each class have identical H neighborhoods). Singleton classes are allowed. Set n_i=|C_i|, and let M_cross be the number of missing edges between distinct classes.

There exists an optimal suffix in which the edges INSIDE each C_i follow the canonical clique expansion: join vertices 1 and 2, then join vertex 3 to both earlier vertices, then vertex 4 to all earlier vertices, etc. Each individual expansion block is contiguous. The events between distinct classes remain unrestricted.

Proof. For any suffix, relabel each class by the order of first incidence to a within-class edge, breaking ties arbitrarily and putting never-activated vertices last. This preserves H. With j within-class edges present, the activated set is an initial segment of size at least the least k with binom(k,2)>=j (use k=0 at j=0). Replace all within-class insertion slots by the canonical edges in expansion order, leaving every interclass insertion unchanged. At every slot the new activated set is contained in the original one. If an old H edge touches an activated vertex, it is already dead: the internal neighbor is its false twin and shares its old opposite endpoint. If an originally live edge becomes dead in the replacement, its new triangle must use a changed within-class edge (otherwise the same triangle originally existed), and consequently one of its endpoints is newly activated. This contradicts original liveness. Thus every original live edge survives the replacement at every corresponding slot. Repeat simultaneously in all classes.

After the first insertion of an expansion block, all remaining block edges connect two already activated vertices. They cannot kill any live old edge, immediately or at a later time, since any original edge in a triangle involving such an insertion is incident to one of its endpoints. Moving them immediately after the first insertion therefore preserves all other event rewards and cannot decrease their own rewards (liveness is monotone in time). This proves the compression without requiring contiguous interclass blocks.

## 2. Exact dynamic program

A state consists of k_i in {0,2,...,n_i} (only 0 if n_i=1) and a subset S of the M_cross missing interclass edges. At such a boundary the within-class graph is exactly a clique on the first k_i vertices. Let L(k,S) be its number of old live edges. Actions are inserting one interclass edge or increasing k_i from 0 to 2 or from k_i to k_i+1. A transition of size b, namely one or the number of new clique edges, gives b*L(k',S') because after the first insertion no further original edge dies in that block. The backward recurrence is V(k,S)=max_actions [b*L(k',S')+V(k',S')], with V=0 when all old edges are dead or no actions remain. The prefix contribution is h(h+1)/2. This is exact by the compression theorem, with at most 2^M_cross times product_i n_i states, compared with 2^(M_cross+sum_i binom(n_i,2)) for the full suffix-mask DP. It is not a polynomial-time algorithm in general and can still be exponential in n^2 for positive limiting class masses. Unlike the previously refuted whole-block claim, this compresses only individual within-class clique-expansion steps.

## 3. Exact one-edge patch gain

Let H be triangle-free, P a set of absent edges such that J=H union P is triangle-free, and pi a full suffix of H. Let h=|H|, m=length(pi), t_f the original rank of f (0 for edges in H). For any e in J define its virtual death time
  d_e=min_{z not in e} max(t_{uz},t_{vz}) for e=uv,
using m+1 for an empty minimum. This is the first time its two endpoints have a common neighbor, regardless of whether e itself has been inserted. For old edges this is their actual death time. Let L(t) count old live edges at rank t.

Promote one f in P to the prefix and retain the rest of the original order. Let g(e,f) be the third edge of the potential triangle for old e sharing one endpoint with f. Then the exact gain is

  G_f=h-L(t_f)+d_f-1_{t_f<d_f}
       -sum_{e in H: |e intersect f|=1} (min(t_f,d_e)-t_{g(e,f)})_+.

Indeed the prefix gains h+1 and the removed insertion costs L(t_f). The new prefix edge contributes d_f-1-1_{t_f<d_f} further live rewards, since the old insertion slot is omitted. For an old edge sharing a vertex with f, the only new premature death witness is the triangle with third edge g; it loses one reward at each original rank from t_g through min(t_f,d_e)-1. Triangle-freeness of J implies g is not in H. All other old edge rewards are unchanged. In particular if t_f<d_f there can be no premature old death and G_f=h-L(t_f)+d_f-1>0 for a nontrivial insertion. A global maximizer over triangle-free prefixes must have G_f<=0 for each admissible single patch; this is a necessary condition, not a sufficient condition for global optimality.

## 4. Independent promotion polynomial and deterministic certificate

Use the same H,J,pi. For each original suffix event f_t at rank t and each potential prefix edge e in J distinct from f_t, discard the pair (e,t) if d_e<=t. Otherwise let W(e,t) contain each p in P absent at original rank t such that p and an already-present edge together witness a triangle containing e. Include f_t in W if f_t belongs to P (its event must remain a suffix event to contribute). This never includes e itself because f_t!=e and witness edges are distinct.

For any patch subset K of P, promote K into the prefix and replay all remaining suffix events in their original relative order. A retained pair contributes iff e is in H union K and W(e,t) is disjoint from K. To see completeness of the witness list, a newly created triangle must contain at least one promoted witness edge, but cannot contain two: e and both would belong to the triangle-free J. Thus the other witness is already present at rank t. If f_t is promoted the slot disappears, as encoded in W. This proves exactness for arbitrary triangle-free targets, not merely bipartite targets.

Independently promote each p with probability x_p. The expected score is exactly

  E Q(K) = h(h+1)/2 + (h+1) sum_p x_p + sum_{p<q} x_p x_q
          + sum_{retained candidate (e,t)} w_e product_{p in W(e,t)} (1-x_p),

where w_e=1 for e in H, w_e=x_e for e in P. The prefix formula follows by expanding (h+|K|)(h+|K|+1)/2. The suffix formula follows from independence and e not in W. This is a multi-affine polynomial in all probabilities and is exactly computable with rational arithmetic. Restricting x_p=x gives a univariate polynomial with derivative at zero equal to sum_p G_p, since the coefficient of x in the subset expansion comes only from no-promotion and singleton terms. A positive expected gain proves existence of a concrete improving patch. Sequentially fixing each probability to 0 or 1, choosing the larger conditional expectation, never decreases the expectation because the polynomial is affine in that probability. At the end the exact score of a deterministic repair is at least the initial expected score.

Neither the uniform polynomial nor conditional-expectation rounding is proved always to improve an optimal prefix. This family leaves interclass suffix order unchanged, so it is a restricted subset of the repairs from XVIII/XIX.

## 5. Executed checks

Run python verify.py in this directory (Python 3, NetworkX for the inherited previous.py). Results: 210 seeded random bipartite prefixes, 426 exact singleton marginal checks, 1050 sampled subset identities, 210 deterministic rounding checks. In addition all 35 ordered positive P4 compositions on 4..7 vertices matched the independent unrestricted subset DP exactly, with 60,934 compressed states visited. Each constructed optimal suffix has a strictly positive single-patch gain, positive full-patch replay gain, and positive half-probability conditional-expectation repair. The 13 instances satisfying h/n^2>=0.19 all have these three properties. The verifier also checks that reconstructed schedules have exactly the computed score. No assertion failed. These are finite checks of the formulas, not a proof of their positivity on all dense P4 graphs or all optimal schedules.

## 6. Remaining mathematical obligation

We need an analytic estimate for the negative witness sum in the singleton formula, or the product losses in the joint formula, that forces some improvement (possibly after repartition) for every high-density noncomplete bipartite extremizer. XIX gives a strict asymptotic counterexample to unrestricted same-cut completion, so that condition cannot be discarded. The new exact compression reduces some computational instances but does not itself prove uniform asymptotic bounds. No claims of novelty relative to external literature, original homological conjecture resolution, or Lean certification.
