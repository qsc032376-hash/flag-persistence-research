# H4 · An upper density cutoff in the joint residual domain

**Theorem.** For every triangle-free original, every completion and
$n\ge1000$, in the [H3 normalization](VOID.md),
$$
 h\ge .24925\quad\Longrightarrow\quad
 q_n\le B_*-.000012+1/(8n^2).
$$
The same bound without the finite term holds at limiting densities
including equality. No condition on the prescribed edit or on the
original minimum degree is needed. This cuts off part of global row
66. It does not cover the entire row.

## Deletion with one density budget

Put $\delta=1/4-h$, $D_0=.00075$, $e_0=.011$, $c_0=1-e_0$.
Delete any vertex whose **current retained** degree in original edges
is below $.422n$. Let $d_j$ be that degree divided by the original
$n$. Each deleted edge is charged to its first removed endpoint.
At every intermediate deleted mass $e$, put $c=1-e$. Mantel gives
$$
 \delta\ge e/2-e^2/4-\sum_j d_j/n\ge e(.078-e/4).
$$
A first crossing of $.011$ must have $e\in[.011,.012]$ for $n\ge1000$,
where this last expression exceeds $D_0$. Thus $e<e_0$ at termination.

The residual core is bipartite. Indeed a shortest odd cycle of length
$m\ge5$ is chordless. Any outside vertex has at most two neighbors
on it. Otherwise the cyclic gaps are all at least two and some odd
gap is at most $m-4$, producing a shorter odd cycle. Hence the degree
sum on the cycle is at most twice the core size, contradicting
minimum degree at least $.422n$. Write $a\le b=1-a$ for core side
fractions **in core units**, $k=1/2-a$, and $D$ for cross omissions
**in original units**. Then
$$
 \delta=c^2k^2+D+\frac1n\sum_j(1/2-d_j-e/4).                    \tag{1}
$$
Thus $k<.028$, the absolute core missing degrees are at most
$.528-.422<.107$, and $D/c^2\le M=D_0/c_0^2<.007$.

## Restoring the deleted labels

Apply [the projection and overlap count (6)–(7)](../residual/heavy/README.md)
and its [core clock cost](../residual/heavy/CLOCKS.md).
Their counting proof uses only a fixed retained bipartite core with
at least two vertices, its density and degree caps, the actual
chronological restriction and the bounds $e\le e_0$, $W_j^+\le1/3$.
It does not require that the labels were picked by a mismatch
threshold. The chronology coefficient is at most one on $[.47,.5]$.
For the two core degrees $u,v$ of a removed vertex, normalized
by $cn$, put $w=u+v$. Then
$$
 (d_j-e_0)_+\le w\le d_j/c_0,\qquad uv\le D/c^2.
$$
Indeed at removal all core labels are still present and at most
$en$ later deletions are counted. Every pair in the product of the two
core neighborhoods is a hole by triangle-freeness. In (6) use
$u^3+v^3=w^3-3uvw$ and $v-u\le w$. The following upper suffices:
$$
 W_j^+=1/4+.028d_j/c_0-(d_j-e_0)_+^3/3+M(1+d_j/c_0)<1/3.
$$
For $0\le d_j\le.422$ the price is bounded by
$$
 .15843-c_0^3(1/3-W_j^+)\le1/2-d_j-e_0/4.
$$
Indeed after adding $d_j$ the left side has derivative at least
$1-c_0^3(.422)^2>0$, so check the right endpoint. The
[exact replay](dense.py) also recomputes all needed clock prices.

By [the split estimate](../ranks/README.md) the loss on the retained
split is at least $.2116(.067415-k)^2$. Substitution into (7),
using (1) to pay both restored labels and core omissions **once**,
gives with $A=.2116c_0^4$
$$
 B_*-q_n+1/(8n^2)\ge A(.067415-k)^2+c_0^2 k^2-\delta
 \ge \frac{A c_0^2}{A+c_0^2}(.067415)^2-D_0>.000012.
$$
For a limiting input with $\delta_n\le D_0+o(1)$ the strict checks on
the first crossing, $k$, caps, prices and charge still hold (allow
$M+o(1)$). Take the limsup in this same inequality. Marked envelopes
follow by the sampling argument in [H3](VOID.md).

## Where the cutoff applies

For a binary realization take sides $.49,.51$ with $z=.49\cdot.51$.
Delete a biregular fraction $(z-.24925)/z$ of the cross rectangle
using a cyclic mask on equal subdivisions in each side (omit the
specified number of consecutive subclasses modulo their common count).
Then $h=.24925$, $\sigma=h(z-h)/z$, $V=h-4h^2-\sigma$.
Flipping mass $.49-\alpha_*$ to reach the target gives the edit
upper in [dense.log](dense.log), with positive lower $h-\alpha_*(1-\alpha_*)$.
Here $V>5\cdot10^{-9}$ and $s^2/5<\sigma<31/800$.
Thus the new theorem extends the scalar tests on actual kernels.
This example does not assert failure of every specialized prior bound.

For a fixed annulus $s\ge\rho>0$, the remaining necessary conditions
for a score at least $B_*$ are
$$
 .1997<h<.24925,\quad V=h-4h^2-\sigma>5\cdot10^{-9},\quad
 s^2/5<\sigma<31/800 .
$$
Intersect $[\rho,1/4]$ with the [exact lower](../slopes/README.md)
and the [upper edit bounds](../README.md) in their stated domains.
Also discard the closed H1 strip and inputs where the certified
loss in [moments (6) or (9)](../residual/moments/README.md) is positive,
using the larger of (10),(11) inside (9). Apply [isolate tests](../residual/isolates/README.md)
and [perturbations](../residual/isolates/STABILITY.md) only with
an actual qualifying partition. Discard the H3 ball. Each comparison
is an alternative upper on the same score. The density and high-tail
inputs are from [the degree history proof](../../e6-chain/levels/README.md).
The listed intersection is necessary, not a realizability test.
The resulting annular interface is developed further in H7–H11.
