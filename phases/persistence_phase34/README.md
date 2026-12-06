# Phase XXXIV–XXXVIII — A quadratic gap for an early-block C5 family

Research draft, not externally reviewed or formally verified. This is a partial result on the symmetric positive-weight C5 direction, not an exclusion theorem for arbitrary suffixes. Uses the complete-bipartite benchmark F and its optimum B=F(alpha) from Phase V. The Phase XXXII optimized homological transfer concerns unrestricted suffixes and does NOT automatically transfer the new restricted-class upper bound to Betti optimization.

## 1. Finite comparison

Let A,B,C,D,E be the five positive integer classes of a complete C5 blow-up H in cyclic order, with sizes a,b,c,d,e. Let K be the complete bipartite graph with sides A+C and B+D+E, sizes p=a+c and q=b+d+e. Define s=d+e, m=ad+ce, z=de, r=binom(s,2), h=pq-m+z. Thus H consists of K with the two cross rectangles AD and CE missing and the rectangle DE added. All suffix edges are legal for both prefixes, as both are maximal triangle-free. Score Q is the sum of live (nontriangular) edges over states, including the initial prefix-end state once. Within the prefix the score is h(h+1)/2 or pq(pq+1)/2.

The early-block family for H requires its first suffix block to contain exactly AD, CE, all within-D edges, and all within-E edges, in any order. Afterwards the remaining suffix is arbitrary. Compare K with a canonical clique expansion on D+E for its first block, then the identical remaining suffix. Both graphs at the block end are K plus the clique on D+E. All prefix edges incident to D or E have become triangular, and the live prefix set in both graphs is precisely AB union CB. Since the prefixes are maximal triangle-free, no new suffix edge is ever live. The tails therefore contribute identical scores. The comparison is valid for every finite choice of positive sizes, irrespective of p/q.

Define

    L0 = de [a(a+1)+c(c+1)]/2,
    G = m(m+1)/2 - z(z+1)/2 - p*s*z + p*binom(s,3) + L0.

Then for any early-block order P, the comparison gap satisfies

    Q(K)-Q(P) >= G - (h-p*b)(r-z).                         (1)

There are explicit constructions with gaps

    Gap_CE = G + c*d*a*d + z*m - d*e*(e-1)/2,              (2)
    Gap_AD = G + a*e*c*e + z*m - e*d*(d-1)/2.              (3)

The K order in these formulas is the specified clique block followed by the same tail; no assumption that it is the finite optimal K order is needed.

## 2. Proof of (1)

At the kth AD insertion at least ceil(k/d) A vertices have received a D-neighbor. Each such vertex loses all e original AE edges through a triangle using an original DE edge. The CE insertions similarly kill at least d*ceil(k/e) original CD edges at the kth CE insertion. These are disjoint categories of old edges. Over the AD events alone the cumulative loss from h is at least e*d*a(a+1)/2; over CE events alone it is at least d*e*c(c+1)/2. The missing-event score is therefore at most h*m-L0. The other r-z events each score at most h. No restriction on interleaving is used.

On K, the clique expansion on s vertices has k-1 edges with k vertices internally activated for k=2,...,s. Its score is pq*r - p*sum_{k=2}^s k(k-1) = pq*r - p*s(s^2-1)/3. Combining the two prefix scores and subtracting h*m-L0+pb(r-z) gives exactly G: the prefix difference minus h*m is m(m+1)/2-z(z+1)/2-pq*z; the internal difference is p*binom(s,3)+pb*z. Replacing pb by the upper bound h on the other events yields (1).

## 3. Proof of constructions (2) and (3)

First insert CE row by row, completing the neighbors of one C vertex before moving to the next. Then insert AD row by row. Finally fill within D and E. All insertions are legal already relative to H. Throughout both missing-edge stages, AB and CB stay live, because B has no suffix neighbors yet. AE dies exactly at the first AD insertion for its A endpoint; CD dies exactly at the first CE insertion for its C endpoint. Each DE edge dies when its E endpoint receives its first C-neighbor or its D endpoint receives its first A-neighbor. During the first CE row all DE edges die: at its kth insertion exactly d*k DE edges are dead. All subsequent missing events have all z DE edges dead. The total additional losses beyond L0 are cd*ad (CD dead during all AD events) and z*m-de(e-1)/2 (DE loss). After all missing insertions only pb old edges are live, and the remaining r-z events preserve those edges. This proves (2). Reversing the roles of the two rectangles proves (3); now AE contributes ae*ce and DE contributes z*m-ed(d-1)/2. These formulas include finite endpoint corrections.

## 4. Asymptotic symmetric perturbation and explicit radius

Use normalized masses p=alpha, q=1-alpha, a=p-t, b=q-2t, c=d=e=t, with fixed t>0 and then n->infinity. All finite counts can be rounded, and each polynomial divided by n^4 converges to its degree-four homogeneous part. Here m/n^2 -> pt, z/n^2 -> t^2, s/n -> 2t. The homogeneous part of G is

    G/n^4 -> p^2*t^2 - (5/3)*p*t^3 + t^4/2.

The correction in (1) converges to (pt+t^2)t^2. Both explicit gaps in (2),(3) converge to p^2*t^2 + p*t^3/3 - t^4/2. For 0<t<=p/4, the initial clique block on D+E can be embedded in an asymptotically optimal K order: the larger side q>p has a first plateau of length 3q/4, and 2t<=p/2<3q/4. Relabel its first 2t mass as D+E. Hence writing Phi_block for the limsup of the restricted early-block objective (the limit is not needed), we have

    B-p^2*t^2-p*t^3/3+t^4/2 <= Phi_block(t)
        <= B-p^2*t^2+(8/3)*p*t^3+t^4/2.                  (4)

The lower bound actually holds for the liminf, and for the unrestricted C5 optimum Phi. For the upper bound, every H order has a comparison K order whose score is at most the complete-bipartite optimum. Thus both liminf and limsup of the restricted optimum have the same quadratic expansion B-p^2*t^2+O(t^3). The upper bound gives strict exclusion for t<=p/4: the gap is at least p^2*t^2*(1-2/3-1/32) = (29/96)*p^2*t^2. Using alpha approximately 0.4325840424700965, alpha^2 approximately 0.18712895379977026, the radius is approximately 0.108146. No claim about arbitrary delayed suffixes follows from (4).

The unrestricted lower bound shows that the first-order deficit cannot be strictly negative on this direction. In particular, if the earlier Phase XVI first-order upper bound is accepted, the first directional derivative is zero. The unrestricted sign of the quadratic term remains open. The next theoretical task is to bound the gain from processing core internal edges before completing the early block, or find a genuinely better construction. The isolated-class safe scheduling from Phase XV has a first-order coefficient equal to 4B in one orientation, so a crude linear penalty for the D class would not be justified.

## 5. Verification

Run `python verify.py` (Python standard library). Direct common-neighbor tests check the two exact row-order formulas and random early-block permutations for all 792 positive labeled compositions of sizes n=5..12. An independent exact subset DP optimizes the restricted block for n<=9 and at most 12 block edges. It visits 57,252 states across 118 instances; 43 strictly improve on both explicit row orders. Of the 118 comparison gaps, 110 are positive, 3 zero, 5 negative; these are gaps against the specified K clique block and not against the global optimal K order. Some weights in this finite test set are outside the local symmetric theorem. All asserted exact inequalities pass. `exact.csv` and `verification.txt` contain actual outputs. The finite tests are checks of the formulas, not proofs of unrestricted optimality.

No new global numerical upper bound, unrestricted C5 exclusion, Lean certification, external review or GitHub update. The restricted lifecycle upper bound does not transfer to the corresponding restricted Betti family by the Phase XXXII theorem without further work, because the cleaning reorder may leave the prescribed block class.
