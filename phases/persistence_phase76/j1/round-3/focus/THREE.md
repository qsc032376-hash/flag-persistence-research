# J1 · Three clocks without a row-degree, moment or rectangle condition

**Theorem.** A designated triangle-free prefix of total unordered edge mass
$h\le .24013$ has a cut $A,B$ of masses $a\in[.495,.520]$, $b=1-a$.
Suppose each column (in $B$) has original cross degree at least $.96a$ and
each row (in $A$) has original internal degree at most $.04a$.
Then **every** completion satisfies, in the limit,
$$
q\le1399019963407/32000000000000<.04372<B_*.
$$
For finite graphs add $2/n$ to the displayed fraction. The second degree
condition is automatic on maximum cuts: any row with a cross neighbor has
all its internal neighbors missing at that column, and a row without cross
neighbors cannot have internal neighbors by the flip test. Two columns
share a cross neighbor so no column-column original is possible.
No lower bound on the row cross degree, density, or moment is required.
This covers, but does not require, the focused two-patch example.
It does not assert that all maximizing cuts have this column property.

This adapts Junqi's active/inactive estimates in
workstreams/junqi/e5-profile (7c808e7). Instead of pricing delayed fills,
we sort the starts of three clocks and debit holes as they actually vanish.
A further bound on inactive original mass is important.

## Normalization and clocks

Give each side mass $1/2$ by separately rescaling its vertex measure.
Relative to these new units the old cross mass multiplier is $g=4ab$;
the internal edge multipliers are $g t,g/t$ for $t=a/b$.
Compute rewards divided by $g$ and time divided by $g$ so that score
is divided by $g^2$. In the following all vertex degrees and cross areas
are in the new balanced units. Write $S=1/2,m=.02$, and $h_c$ for
normalized original cross mass. Then
$$
 .24=S(S-m)\le h_c\le .24013/.9984\le .240525=:H.
$$
Indeed $.9984\le g\le1$. Reorder all original crosses first, preserving
prefix reward by triangle-freeness; for conservative marks extend credits
through the prefix first. Start with $.24$ cross originals, worth $.24^2/2$.
Remaining cross insertions, including extra originals, form a clock of
length $D=.01$. The two internal clocks, including original internal
edges, have lengths $t x^2/2,t^{-1}y^2/2$ through radii $x,y$.
Both radii run to $S$.

Let $M$ be the currently missing cross mass. Each live internal original's
endpoint missing degrees sum to at least $S$, else it has a common neighbor.
Summing incidences and using the row internal cap $m$ bounds its class's
normalized reward by $t m M/S\le M/23$. During the extra original cross
insertions all credits per unit time are bounded by $h_c$, and there are
no internal events yet. **For estimates during these insertions only**,
evaluate cross credits at the state with all original crosses present,
both radii zero: its live cross mass is $h_c$ and its missing mass is at
most the clock remainder. This avoids applying the original column
degree hypothesis to an incomplete prefix.

## Live cross bound

We now switch to integer length units $1/R$, $R=2000$, using the same
symbols: $S=1000,m=40,D=40000,H=962100$ in their respective units.
Suppose the current radii are at least $i,j$ and $M\le Z$ (area units).
An active column has positive present internal degree; write $P$ for
active mass, $\nu=S-P$. By edge capacity $P\ge j$. Active columns each
have live degree at most $m$, because all their live rows must be missing
at any internal neighbor. Their total live mass $L_1$ satisfies
$$
 L_1\le mP,\qquad
 L_1\le m(1+C)^2(P-j)/(2C)+CZ \qquad (0<C\le1).
$$
Indeed let $p,z$ be a row's live and missing active-column degrees.
Counting ordered live/present pairs of active columns in each row gives
$\int p(P-z)\le m(P^2-j^2)$ since the pair lacks its internal edge.
For $P>0$, $p-Cz\le (1+C)^2p(P-z)/(4CP)$ by checking $p=0,P-z$;
at the latter endpoint the difference is a square over $4CP$.
Integrate and use $\int z\le Z$. At $P=0$ the claim is trivial.

For $V=\lceil\nu\rceil$, inactive live mass satisfies the extra bound
$$
 L_0\le h_c-(S-m)P\le (S-m)V+2100
$$
because each active column already accounts for at least $S-m$ originals.
For another bound let $r$ be row mass with no live inactive neighbors.
On each remaining row the present internal neighbors (degree $d$) and
live inactive columns (degree $l$) form a missing rectangle, so
$d\le m$, $l\le V$, $dl\le Z$.
Hence $V-l\ge (Vd-Z)_+/m=:f(d)$, including $d=0$.
Also $i^2\le r^2+2\int_{l>0}d$. For $r<S$ Jensen yields
$$
 D_r=(i^2-r^2)_+/(2(S-r))\le m,\quad L_0\le(S-r)(V-f(D_r)).
$$
At $r=S$ the bound is zero. For $u\le m$, the smallest $r$ satisfying
$D_r\le u$ is $R_u=0$ for $i^2\le 2Su$ and
$u+\sqrt{i^2-2Su+u^2}$ otherwise (take $r=S$ as feasible).
For $V>0$ put $u=\min(m,Z/V)$. The maximum is bounded by the largest of
$$
 (S-R_u)V,\quad(S-R_m)\min(V,Z/m),\quad
 SV-(i^2V-2SZ)_+/(2m)\text{ if }i^2\le2Sm.
$$
Indeed the first term suffices on $D_r\le u$; on $u\le D_r\le m,r\le i$
the expression is a convex quadratic and all boundary values are covered.
When $V=0$ take zero. The verifier rounds square roots and subtracted costs
down, $Z/m$ up. Take the minimum with the extra bound to get $W(V)$.

Put $v=S-j$. Upper bounds on cross rewards are $H$ and
$$
 \max_{0\le V\le v}\{W(V)+m(S-V+1)\},\quad
 \max_{0\le V\le v}\{W(V)+c(v-V+1)\}+\lceil Z/d\rceil
$$
for $C=1/d$, $c=\lceil m(d+1)^2/(2d)\rceil$ and positive integers $d$
listed in the verifier. The extra unit bounds rounding of $\nu$.
Take their minimum, then add $\lceil Z/23\rceil$, yielding $L(i,j,Z)$.
All bounds also hold for conditional pair kernels: products of a live
edge probability and two present witness probabilities vanish almost
everywhere, and support sizes dominate degrees.

## Integer path certificate

Split the radial clocks into unit radial blocks and the cross clock into
40 blocks of area $\Delta=1000$. Sort all blocks by first progress, with
arbitrary tie breaks preserving each clock. After $i,j$ radial starts,
including the current start if radial, each radius throughout the current
block is at least $(i-1)_+,(j-1)_+$ respectively. With $k$ cross blocks
started **before** the current start, at least $(k-1)_+$ have finished.
Thus use $Z=\min(D,D-k\Delta+\Delta)$, including at the final layer.
Take $L$ there with the indicated radial lower bounds. This accounts for
arbitrary interleavings even within unfinished blocks.

In units $1/(2R^4)$ the three block upper credits are
$t(2i-1)L$, $t^{-1}(2j-1)L$, $2\Delta L$, respectively.
For any fixed start word the unrounded sum is convex in $t$; the same
bounds on $L$ work throughout the aspect interval. Thus it suffices to
maximize at $495/505,520/480$, rounding individual positive costs up
at these endpoints. The verifier takes both predecessor maxima within
each layer, then charges the cross start to advance the entire layer.
Add $(S^2-D)^2$ for the prefix, then use $g^2\le1$.
Radicands are below $1.001\cdot10^{12}$ and all arithmetic fits signed
64-bit. Replay with assertions enabled:

~~~sh
c++ -std=c++17 -O3 -Wall -Wextra -pedantic -fsanitize=undefined -fno-sanitize-recover verify_three.cpp -o /tmp/j1-three
/tmp/j1-three
~~~

For the finite transfer replace each vertex by a cell of mass $1/n$,
play intercell pair blocks in order with independent continuous marks,
then append diagonal blocks. Successful comparisons involving four
distinct labels persist since a prior witness would project to a prior
finite witness. At most $2n^3$ comparisons repeat an endpoint.
