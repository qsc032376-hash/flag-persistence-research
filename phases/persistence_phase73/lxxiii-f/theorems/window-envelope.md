# Uniform window envelope for designated-prefix lifetime

Let H be a triangle-free prefix on n labeled vertices, with h edges. For a
current graph J containing H, let L(J) count the original edges with no common
neighbor in J. A suffix scores the post-insertion L at each step, plus
h(h+1)/2 from the prefix. Let Q*(H) be the maximum over all suffix orders.

## A single batch

Fix a nonempty batch B of k new edges taking J to J'. For a live original
e = uv in J, let m_e be the number of common neighbors of u and v in J'.
For each such neighbor w, its witness mask is {uw, vw} intersected with B.
These masks are nonempty, have size one or two, and are pairwise disjoint for
a fixed e. The edge earns a post-insertion credit precisely while no mask
has been completed. After more than k-m_e insertions, fewer than m_e edges
remain, so a mask has necessarily been completed. The same original cannot
earn more than k-m_e credits. If all its masks have size two, it necessarily
earns a credit after the first insertion; if m_e=0 it earns all k.

Thus every order of B scores between the following two integer transition
weights, with sums and counts only over originals live at J:

    lo(J,J') = k L(J') + #{e : m_e > 0 and all masks have size two}
    hi(J,J') = k L(J) - sum_e m_e.

Since each dying original has at least one mask,

    0 <= hi(J,J') - lo(J,J') <= (k-1) [L(J)-L(J')].

No restriction on the number of masks or on the overlap between different
originals is used. An original earns at most one credit per insertion,
regardless of how many witnesses are completed then.

## Two DPs and the uniform error

Partition the suffix positions into consecutive batches of prescribed sizes
at most K (for example, into at most T nearly equal nonempty batches).
Use states J at batch boundaries and arcs for every possible batch of the
specified size. Run two maximum-path DPs, with weights lo and hi and the same
prefix offset. Denote the results L_H and U_H. Each actual suffix follows a
path, and each path can be lifted to an actual suffix by ordering edges inside
each batch arbitrarily. Consequently L_H <= Q*(H) <= U_H.
Evaluating the lower DP on an upper-optimal path and telescoping gives

    U_H - L_H <= (K-1)h.

Singleton batches are exact. Maximizing both bounds over all triangle-free
prefixes preserves the sandwich, with the gap bounded by the largest of
the individual gap bounds. For balanced batches take K=ceil((N-h)/T),
N=binom(n,2), and handle empty suffixes exactly. Then
(K-1)h/n^4 <= h(N-h)/(T n^4) <= 1/(16T).
This is a finite, computable envelope; it is not a polynomial-time claim.
Coarsening the graph states is not justified by the error bound in this proof.

## Sampling and lifting (continuum marked-prefix model)

Use the normalization q = Pr(marked e, b_e < b_f < d_e)/4 on an ordered
pair (e,f) of unordered edges on four independent sampled vertices. Assume
births can be ordered with marked births first, marked edges are triangle-free
almost surely, and d_e is a conservative death tag: a triangle containing e
cannot be completed strictly before d_e. The credited events use strict birth
inequalities. Ties in the sample order may be broken arbitrarily within the
marked or unmarked sets. A credited disjoint pair with b_f < d_e survives
at f in that order. Hence the expected finite score from the sampled order
is at least (n)_4 q, where (n)_4 = n(n-1)(n-2)(n-3). This proves
q <= U_{n,T}/(n)_4 for n >= 4.

Conversely, lift a finite order to n equal vertex blocks. Assign distinct,
ordered birth intervals to the cross-block edge types, and place all
within-block births after them. Mark exactly the original cross-block types.
Distinct block labels on all four vertices preserve the finite disjoint
credits. A witness repeating an endpoint's type needs a within-block edge,
so cannot kill these credits early. Each ordered pair of disjoint finite
edges that scores contributes 1/n^4 to q. Dropping the finite score terms
whose two edge events share a vertex (including the same edge) costs at most
N(2n-3)=O(n^3) terms. A finite suffix realizing at least L_{n,T} therefore
gives an admissible lift with q >= (L_{n,T}-N(2n-3))/n^4.
Together these give a uniform O(1/n+1/T) sandwich for the continuum supremum
in this model, with no claim about actual Betti persistence.
