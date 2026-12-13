# Two uniform annuli from one fixed cut

This proves the score part of [J1 §3](https://github.com/qsc032376-hash/flag-persistence-research/blob/d2f954bc0827185f5c7b9c60a027de8ee6f9d1c6/workstreams/sicheng/lxxvi-j1/README.md).
All endpoint masses and scores use the [conventions here](README.md).
In particular $s=D_*$ is edit to the **prescribed** split $a=\alpha_*$.
The closest cut with no size prescription below is only an auxiliary cut.

**Theorem.** For any triangle-free designated prefix and every chronological
completion, in the limit,
$$
 \begin{aligned}
 \sigma\le s^2/15 &\implies q\le B_*-.101\,s^2,\\
 \sigma\le s^2/9  &\implies q\le B_*-.006\,s^2.                  \tag{1}
 \end{aligned}
$$
For the finite post-insertion score with fractional target add
$1/(8n^2)$ on the right. The same estimates hold with $s$ replaced
in **both** places by any $0\le\rho\le s$. For a nearest-integer target
use $\rho=(D_n-1/(2n))_+$, or subtract $1/n$ for a floor target.
In particular the second row gives a uniform gap on every annulus
$s\ge\rho>0$ subject to $\sigma\le\rho^2/9$. The hypotheses make no
assumption on the original density, minimum degree or exceptional sets.

## 1. Allocate each one-edge triple once

Use a finite graph of vertex mass $1/n$. Choose an integral cut minimizing
the unrestricted discrepancy $E$, the unordered mass of its mismatch graph.
By the [pivot calculation](LOCALIZATION.md), $E\le3\sigma$.
Every incident mismatch degree is at most $1/2$ by single-vertex optimality.
Keep the coloring fixed. With a threshold $K>0$, repeatedly delete a vertex
of remaining mismatch degree at least $K$, stopping when none remains.
The deletion order is auxiliary and has no effect on the chronological order.
Write $e$ for the mass deleted, $c=1-e$, $D$ for the remaining mismatch mass,
and $m_j$ for the remaining incident mismatch mass at deletion $j$, starting
at $j=0$. All these quantities use whole-graph units. Define $X=D+Ke$.
Then
$$
 X\le E=D+\sum_{j<ne}m_j/n,\qquad K\le m_j\le 1/2.
$$

We claim that if $K+2E/K\le1/2$, then
$$
 \sigma\ \ge\ (1-2e-K)D-2D^2/K+eK(1-e-K)
       \ \ge\ (1-K-2X/K)X.                                      \tag{2}
$$
Indeed, inside the retained core the parity of the original triple equals
the parity of its number of mismatches. The prefix has no triangles.
Thus the one-edge mass in the core equals
$cD-\int d^2+4T$, for remaining mismatch degree $d$ and unordered
mismatch triangle mass $T$. This is the parity identity from
[localization](LOCALIZATION.md), now at mass $c$. As $d\le K$,
$\int d^2\le KD+2D^2/K$.

Charge every other one-edge triple to its first deleted vertex. When
vertex $j$ is deleted, write $c_j=1-(j+1)/n$ and
$D_j=D+\sum_{\ell>j}m_\ell/n$ for the mass and discrepancy **after**
this deletion. The one-edge triple count at that vertex, divided by
$n^2$, equals the discrepancy of its neighborhood cut on the remaining
graph. Indeed a pair of neighbors is independent, a pair of nonneighbors
must be an edge to contribute, and a mixed pair must be absent. Relative
to our fixed coloring this neighborhood toggles $m_j$ mass, so the
discrepancy is at least $m_j(c_j-m_j)-D_j$. After summation with weight
$1/n$, the copies of $D_j$ subtract exactly
$eD+\sum_j j m_j/n^2$. The remaining summands are
$$
 \frac1n m_j(1-(2j+1)/n-m_j).
$$
The quadratic in $m_j$ is concave and its value at $1/2$ is at least
its value at $K$, since $(2j+1)/n\le2e\le2E/K$. Substitution of $K$
and summation give $eK(1-e-K)$. This proves the first inequality in (2).
The second drops $2eD+Ke^2\ge0$. In particular the same triple is never
assigned separately to two deleted vertices.

## 2. Compare the actual completion with its projection

Let $p\le1/2$ be the smaller fraction **within** the remaining core
in the inherited coloring, $t=|p-a|$, $g(t)=t(1-t)$. With $c>0$,
$$
 s\le g(t)+D+(1-p)e.                                             \tag{3}
$$
Extend the core split to the deleted mass in proportion $p$ using fractional
copies. On pairs involving a deleted endpoint the mismatch probability
is at most $1-p$. On two deleted endpoints this uses
$2p(1-p)\le1-p$ and $p^2+(1-p)^2\le1-p$. Those pairs have total mass
$ce+e^2/2\le e$. Now adjust the split to mass $a$ by nesting at cost
$g(t)$. This construction yields an upper bound on the actual infimum.

Project the given order by keeping exactly the insertions internal to
the retained vertex set, including the retained prefix. A successful
comparison of an original edge against an event on these labels stays
successful since projection can only remove triangle witnesses. This
keeps the two actual internal clocks and both sets of touched labels
along that projected order. No optimizers at different cuts are spliced.

For four distinct vertices there are at most two successful disjoint
edge-event comparisons, as in [PR 17, round 3](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/FOUR_POINT_CAP.md).
Each of the three matchings admits only the earlier-to-later comparison.
If each contains an original, the three chosen originals intersect
pairwise and form a star since triangles are forbidden. No leaf pair
is original. The first leaf pair inserted kills both incident spokes,
so only its own comparison can succeed. For three distinct labels the second of their three edge
events can credit the first at most once, and the third closes the
triangle so cannot credit either. For a single pair the only possible
comparison is the diagonal event. Thus **including** all repeated-label
comparisons, the deleted labels cost at most
$$
 \frac{T(n)-T(cn)}{n^4}\le\frac{1-c^4}{12},\qquad
 T(v)=2\binom v4+\binom v3+\binom v2.
$$
Indeed $v^4-12T(v)=4v^3-11v^2+8v$ has forward difference
$12v^2-10v+1\ge1$ on nonnegative integers. Here and only here $T$
is a polynomial, distinct from the triangle mass in §1.

Apply [the rank comparison (1), (1a)](ranks/README.md) to the projected
order. Define
$$
 J(p)=4.165(1-2p(1-p))-p(1-p)-1.27(1-2p).
$$
In core units an internal original of mass $i$ contributes in total at
most $i/2$ beyond the complete-cut score, since $i\le h_{\rm core}$.
An omitted cross mass $w$ costs at most $J(p)w+w^2$ by using the
signed lower bound $w(p(1-p)-3w/2)$ on the fill debit. The quadratic
$J(p)=1.8325-1.27(1-2p)+2.3325(1-2p)^2$ is greater than $1/2$.
After multiplication by $c^4$, as $D=c^2(i+w)$, the total error is at
most $J(p)D+D^2$. The rank correction is at most $c^2/(8n^2)$.
Consequently, writing $b_n=1/(8n^2)$,
$$
 B_*-q+b_n
 \ge c^4(B_*-F(p))-(J(p)+D)D-.15843\,e.                        \tag{4}
$$
Here $(1-c^4)(1/12-B_*)\le4e(1/12-B_*)\le.15843e$. Only the finite rank correction remains.

## 3. Rational certificate for every split and distance

The following is a fixed subdivision, with no input from a search
or previously rounded score. It uses
$L=.432584\le a\le U=.432585$, $B_*\ge.04372729$ and the
[split curvature theorem and its edit form (E)](../effective-local-radius/SPLIT_CURVATURE.md).
Write $R(p)=(B_*-F(p))/(p-a)^2$, continuously extended at $a$.
It is concave, $R(0)\ge.23367$, $R(a)\ge.23489$,
$R(1/2)\ge.21166$. Therefore
$$
 R(p)\ge
 \begin{cases}
 .23367 & p\le a,\\
 .23489-.345(p-a)&p\ge a .
 \end{cases}
$$
The second line is below the endpoint chord. Also
$B_*-F(p)\ge.23489\,g(t)^2$ by (E).

For each $N=15,9$ tile $[0,1/4]\times[0,1/2]$ in the variables
$(s,p)$ by closed squares of side $1/200$. The first range follows from
uniform fractional assignment of the split, giving
$s\le h+ab-4hab\le1/4$, $b=1-a$. Choose the threshold using the
$s$ interval $[l,u]$ **before** inspecting the core split. Put
$$
 d=u^2/N,\quad K=\max(.09+u/5,.85u),\quad A_0=1-K-6d/K,\quad
 A_{j+1}=1-K-2d/(KA_j).
$$
The checker verifies $A_0>1/2$. Since $E\le3\sigma\le3d$, (2)
applies and gives $\sigma\ge A_0 X$. In particular $e<1$. Inductively
$X\le d/A_j$ gives $\sigma\ge A_{j+1}X$. Take $A=A_4>0$, $Z=d/A$.
This retains the **joint** budget $D+Ke\le\sigma/A$.

On a core interval $[x,y]$, enclose $t$ by
$t_0=\max(0,L-y,x-U)$ and $t_1=\max(U-x,y-L)$.
Skip the cell only if $l>g(t_1)+\max(1,(1-x)/K)Z$, by (3).
Put
$$
 r=\max\left\{.23489,\ \frac{r_0}{(1-t_0)^2}\right\},
 \quad r_0=\begin{cases}
 .23367& y\le L,\\
 .23489-.345t_1& y>L .
 \end{cases}
$$
Then $B_*-F(p)\ge r\,g(t)^2$. On an interval straddling the
enclosure of $a$ one has $t_0=0$ and the first alternative suffices.
By (3), $g(t)^2\ge s^2-2s[D+(1-p)e]$ (also valid when the right
side is negative). Multiply by $c^4$, using $1-4e\le c^4\le1$ on
the positive and negative terms respectively. Use the maximum of
$J$ at the two endpoints by convexity. Equations (2)–(4) now imply
$$
 B_*-q+b_n\ge s^2\left[
 r-\frac{1}{NA}\max\left\{
 \max(J(x),J(y))+Z+2ur,\
 \frac{.15843+2ur(1-x)+4u^2r}{K}\right\}\right].                \tag{5}
$$
The maximum bounds the total cost under the single constraint on $X$. This step does not
allocate the entire budget to both the core and the deletions.

The [rational replay](verify.py) checks all cells, including faces.
The minimum lower coefficients in (5), rounded **down**, are
$.101246901$ and $.006144840$ respectively. These prove (1).
There is no division by $s$, so $s=0$ is included. For $\rho\le s$
apply the pointwise result and then decrease the distance in the gap.

For a sequence satisfying only the limiting hypothesis, pass to a
subsequence attaining the limsup and choose the threshold for the
**limiting** distance. Extract limits of the scalar cut and deletion
parameters. All needed inequalities persist, including the endpoint
relations in (2), since the bound on $K+2E/K$ has strict slack
(verified in the script). The core mass stays bounded away from zero.
Thus the same closed-cell argument applies at equality of the limiting
hypothesis, without presuming the finite graphs satisfy it. Equivalently
one can use the marked sampling transfer in the [Betti bridge](../BETTI_BRIDGE.md).
