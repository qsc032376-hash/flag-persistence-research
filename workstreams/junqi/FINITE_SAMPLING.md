# Finite edit control under the partition transfer

**Finite sampling lemma and application.** The first comparison below is combinatorial. The Betti consequence uses the local reward theorem. The fixed-cut-limit argument in [the bridge](BETTI_BRIDGE.md) retains the full limiting coefficient. The finite estimate here gives a weaker coefficient and an explicit sampling error for arbitrary free graphs.

Let $H$ be any triangle-free graph on $n$ vertices. Use an arbitrary fixed partition, maximum part size $b$, and $\eta=b/n$. Take one independent uniform representative per part and expand the induced graph to the part sizes, obtaining $J$. Write $p=\lfloor\alpha_*n\rfloor/n$, $\gamma=1/2-p>1/15$, and $D(G)$ for least edit to a biclique with smaller size $pn$ in units of $n^2$. Allow the empty smaller side if $pn=0$. The gap $\gamma>1/15$ follows from $\alpha_*<.433$. Then
$$
                     D(H)\le 7\mathbb E D(J)+8\eta .                  \tag{A}
$$
There is no assumption that a cut minimizing edit on $J$ has the same labels as one on $H$.

## Proof of (A)

For a vertex $v$ put $x_v=\deg(v)/n$. Let $T$ count unordered triples inducing exactly one edge and put $f(x)=\min(|x-p|,|x-(1-p)|)$. The edit to the cut given by $N(v)$ is exactly the number of such triples through $v$ divided by $n^2$. Indeed incidences at $v$ are correct, no two neighbors are adjacent, and each other disagreement completes precisely one such triple. Average over $v$, adjusting the side proportion at cost $\le f(x_v)$. Conversely at any nearest target biclique each one-edge triple needs a discrepancy and $f(x_v)$ is bounded by the normalized number of disagreements at $v$. Thus
$$
 D(G)\le 3T(G)/n^3+\mathbb E_v f(x_v),\qquad
 T(G)/n^3\le D(G),\qquad \mathbb E_v f(x_v)\le2D(G).
$$

Use the auxiliary function $\phi(x)=2f(x)$ outside $[p,1-p]$ and
$\phi(x)=[x(1-x)-p(1-p)]/\gamma$ inside. On the middle interval $\phi=2f-f^2/\gamma$, so $f\le\phi\le2f$. The function is 2-Lipschitz and $\phi(x)+x^2/\gamma$ is convex. Its derivative is nondecreasing on the three pieces and jumps upward at both joins. The observable
$$
             S(G)=3T(G)/n^3+\mathbb E_v\phi(x_v)
$$
therefore lies between $D(G)$ and $7D(G)$.

A one-edge triple in $J$ uses three different parts, since a pair of twins is nonadjacent and has identical adjacency to the third vertex. Averaging gives exactly the count in $H$ restricted to three different parts, by cancellation of the sampling probabilities against the three part sizes. At most $\sum_i\binom{s_i}2(n-2)\le\eta n^3/2$ old triples use a part twice, where $s_i$ are the part sizes. This costs at most $3\eta/2$ in $S$.

For the degree term, choose a part with probability $s_i/n$ and condition on its representative $v$. Marginally this selects a uniform vertex of $H$. Its expanded degree fraction $Y$ is the sum of independent adjacency indicators to the other representatives weighted by $s_j/n$. Its conditional mean differs from $x_v$ by at most $\eta$ from omitted same-part neighbors, and its variance is at most $\sum_j(s_j/n)^2/4\le\eta/4$. Jensen for the convex modification and the Lipschitz bound give
$$
 \phi(x_v)\le\mathbb E[\phi(Y)\mid i,v]+2\eta+\eta/(4\gamma).
$$
In fact convexity gives $\phi(\mathbb E Y)\le\mathbb E\phi(Y)+\operatorname{Var}(Y)/\gamma$ under this conditioning. Averaging and adding the triple error gives $D(H)\le S(H)\le\mathbb E S(J)+(3/2+2+15/4)\eta$, implying (A).

## Local finite Betti consequence

Apply [partition transfer (6)](TRANSFER.md) to the stably sorted order with $H=H_f$. Refine a minimizing target cut into parts of size at most $b=\lceil\sqrt n\rceil$, separately on each side. There are $s\le n/b+2$ parts. The edit $X$ of $J$ to that fixed cut satisfies $\mathbb E X\le D(H)$, as only within-part originals disappear from the expected disagreement count. Replacing one representative changes $X$ by at most $s_i/n$, since only pairs touching that part can change. The bounded differences inequality gives
$$
       \Pr(D(J)>d/2)\le\Pr(X>d/2)\le\exp[-d^2/(8\eta)]
       \quad\text{if }D(H)\le d/4 .
$$
Indeed expose the representatives independently. Each conditional-expectation increment has conditional range length at most $s_i/n$ and their squared lengths sum to at most $\eta$. Applying the exponential moment bound for a centered variable of range length $r$, $\mathbb E e^{tZ}\le e^{t^2r^2/8}$, then optimizing $t$ gives the displayed tail.

Assume $n\ge2\cdot10^{1000000}$, $d=10^{-1000000}$ and $c=.1598167563$ as in [the PR #9 local theorem](effective-local-radius/EFFECTIVE_LOCAL_RIGIDITY.md). On the good event use $Q^*(J)/n^4\le B_*-cD(J)^2+3/n$. On the other event the trivial bounds $Q^*(J)/n^4\le1/4$, $D(J)\le1/2$ allow an extra $1/2$ on that same right side. Average over both events, then use $\mathbb E D(J)^2\ge(\mathbb E D(J))^2\ge(D(H)-8\eta)_+^2/49$.

**Theorem.** For any full order of $K_n$ with $n\ge2/d$ and $D(H_f)\le d/4$, let $h=|E(H_f)|$ and let $l$ count the triangle-creating insertions **among the first $h$ positions of the original order**. With $N=\binom n2$, $b=\lceil\sqrt n\rceil$, $\eta=b/n$ and $s\le n/b+2$ as above, apply [the sorting gain (1)](BETTI_BRIDGE.md) to conclude
$$
 \frac{P+l(l-n+1)_+}{n^4}
 \le B_*-\frac{c}{49}(D(H_f)-8\eta)_+^2+\frac3n
       +\frac{Nn(s+3b)}{n^4}+\frac12 e^{-d^2/(8\eta)} .
$$
This holds over all fields once the free graph is in the displayed domain. In particular the radius does not supply entrance into that domain. The tail is negligible as $n\to\infty$ at fixed $d$, but can be numerically useless even at the nominal lower threshold for $n$.

**Why the first $h$ positions matter.** Take the target biclique minus one pair $uv$ first, then all internal pairs avoiding $u,v$, then $uv$, then finish internally. For large $n$ the internal insertions all create triangles, while $uv$ remains free. Thus $l=1$. Counting *every* triangle-creating event shifted by sorting would instead give a displacement fraction tending to $(\alpha_*^2+(1-\alpha_*)^2)/2\ge1/4$. Its squared penalty alone exceeds $B_*$ even though $D(H_f)=0$.

## Independent finite checks

Run `python3 -BS verify_finite_sampling.py` here. The [log](finite_sampling_replay.log) covers every labeled triangle-free graph on one through five vertices, every set partition, every representative assignment and every aligned minimizing target. It tests the conditional moments, the convexity correction, the distinct-part triple identity, (A), the aligned expectation and the one-coordinate bounds. The concentration step uses the bounded differences theorem. Neither these small instances nor the tail estimate establish the local reward theorem.
