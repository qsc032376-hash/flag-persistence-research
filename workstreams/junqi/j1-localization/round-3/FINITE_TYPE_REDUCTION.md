# M09 · Effective one-sided reduction with the actual edit

Fix any triangle-free graphon $W$ and any $n\ge4$. For $0<\delta<1$
put $K=4^{\lceil\delta^{-2}\rceil}$ and
$$
 \epsilon=\delta+4\sqrt{K/n}+[4(4\delta+6/n)]^{1/4}.
$$
There exists a triangle-free **binary** equal-weight $n$-type
blow-up $U$ such that
$$
 \delta_\square(W,U)\le\epsilon,\qquad
 V_U\ge \frac{(n)_4}{n^4}\big(V_W-2/\sqrt n\big).
$$
In particular $V_W\le V_U+2/\sqrt n+3/(2n)$. Use e.g.
$\delta=(\log_4 n/2)^{-1/2}$ for large $n$.
If $V_W$ is replaced by a particular marked value, the lower bound
has a witness obtained from a **single** order on the types.
Here $n$ counts types. There is no uniform bound on the number
of types as the accuracy tends to zero.

### Proof

Use the compact marked representation in
[Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
at an optimum, on its actual probability space. Take the cut norm
as the supremum of absolute rectangle integrals. Refine a partition
from the trivial one whenever the residual $R=W-P$ to the block
average $P$ has cut norm above $\delta$. Cut every part by the two
witness sets, giving at most four children. The squared norm of
the orthogonal projection increases by more than $\delta^2$ since
the newly measurable rectangle indicator has norm at most one
and pairs with the increment by more than $\delta$ in absolute
value. As $\int W^2\le1$, at termination there are at most $K$
parts and $\|R\|_\square\le\delta$.

Sample $n$ independent vertices with the pair marks. Write $U$
for the adjacency step kernel of the sampled original graph with
zero diagonal blocks, $P_n$ for the corresponding sampled block
averages including diagonal blocks, and $S=U-P_n$. The sampled
graph is triangle-free almost surely. The expected sum of absolute
frequency errors of the parts is at most $\sqrt{K/n}$ by
binomial variances and Cauchy. This sum bounds the cut distance
between $P$ and $P_n$ by matching common portions of each part.
Only pairs meeting a leftover set of half that sum can change.

The signed four-cycle integral $t(C_4,S)$ is nonnegative and
dominates $\|S\|_\square^4$ by the fourth powers of the eigenvalues
of the symmetric step operator and the unit norm bound on indicators.
On four distinct indices its expectation is $t(C_4,R)$ by conditional
independence. For this last integral fix the two vertices off a
chosen edge, leaving on each endpoint a signed weight bounded
by one. Splitting signs and integrating indicator levels bounds it
by $4\delta$. The collision probability is at most $6/n$, all
entries being bounded in modulus by one. Thus
$\mathbb E t(C_4,S)\le4\delta+6/n$.

Let $Y$ be the average over ordered distinct quadruples of one
quarter the indicator that the first pair is original and its
birth and death tag strictly straddle the second pair's birth.
Its expectation is $V_W$ by independence and uniform birth of
the second pair. Its variance is at most $1/n$ since two sampled
quadruples overlap with probability at most $16/n$ and disjoint
terms are independent. By Chebyshev and Markov there is positive
probability simultaneously of $Y\ge V_W-2/\sqrt n$, frequency
error sum at most $4\sqrt{K/n}$, and four-cycle integral at most
$4(4\delta+6/n)$. This gives the distance bound.

Sort the sampled type pairs by birth breaking ties in one fixed
order. For each pair install its entire block before the next
pair, with all within-type pairs last. This is realizable by
finite equal blow-ups. In every counted comparison, a third
type witnessing death through the second step would contradict
the sampled triple constraint. A twin of either first endpoint
cannot witness it because of the late within-type blocks. Thus
all four-distinct-type credits counted by $Y$ survive, with the
factor $(n)_4/n^4$ and the quarter accounting for orientations.
Use increasing clone sizes and Theorem 1. No legal installation
is inferred just from a moment vector.

### Applying the estimate

On a common pullback with cut norm difference at most $\epsilon$
(up to arbitrary slack), $|h_U-h_W|\le\epsilon/2$. The squared
degree integrals differ by at most $2\epsilon$, by telescoping
the two-star and integrating levels. Thus $|\sigma_U-\sigma_W|
\le 5\epsilon/2$ and $|V(U)-V(W)|\le 7\epsilon/2$ for the degree
variance, using $h\le1/4$. The discrepancy at **each** prescribed
cut changes by at most $\epsilon/2+2\epsilon$ since it is
$h+a_*(1-a_*)-2\int_{A\times A^c}W$. Taking infima in both
directions gives the same bound for $s$. On pullbacks the
fractional target optimum is unchanged by conditional averaging
vertex membership, equivalently splitting coordinates on an
atomless extension. Endpoint slack can be sent to zero.

Consequently an upper on all such finite-type scores in these
**enlarged** constraints, plus the displayed score error, bounds
the original problem. This is a quantitative approximation from
one direction. It does not preserve a particular maximizing pivot,
a minimum degree, an exact boundary equation, or equality of
optimized envelopes. In particular no fixed finite-type extremizer
or universal equivalence to a fixed number of types follows.
