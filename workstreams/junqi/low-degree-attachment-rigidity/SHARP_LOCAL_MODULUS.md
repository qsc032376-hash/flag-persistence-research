# The sharp quadratic coefficient at the optimal biclique

**PROVED — ANALYTICAL.** Let $D_*$ be the unordered edit to a biclique with prescribed smaller proportion $a_*=\alpha_*$, in whole-graph mass units. Let $q(H)$ be the designated-prefix objective optimized over all suffixes, for an asymptotic triangle-free configuration. Set $b_*=1-a_*$ and $K=-F''(a_*)>0$. Then
$$
 \lim_{e\downarrow0}\ \inf_{0<D_*(H)\le e}
     \frac{B_*-q(H)}{D_*(H)^2}
   =\frac{K}{2(1+K)},\qquad
 0.1598167563505<\frac{K}{2(1+K)}<0.1598167563508.                 \tag{S}
$$
Consequently every strictly smaller coefficient holds throughout a sufficiently small fixed neighborhood. Formula (S) concerns the limiting sharp coefficient; it does not assert its exact inequality at each nonzero defect. An isolated population in a slightly misproportioned biclique attains the limit. This coefficient is for the optimized designated-original lifetime objective, without asserting equality of homological and lifetime scores on each prescribed finite prefix.

## Lower bound on the local ratio

Use the fixed two-sided absorption of the [unrestricted local theorem, §§1–3](UNRESTRICTED_LOCAL_RIGIDITY.md). With ordinary core mass normalized to one its quantities are ordinary omitted mass $D$, residual exceptional mass $t$, ordinary smaller proportion $a$, $p=a/(1+t)$, and $m=a-\mathbb E d_A$. They satisfy $m\ge\tau>0$ for a fixed absolute $\tau$, $T=D+t\to0$, and $p\to a_*$. Define
$$
              h=|p-a_*|,\qquad N'=\frac{D+tm}{(1+t)^2}.
$$
Then $N'\ge cT$ near the optimum for an absolute $c>0$. The signed square theorem gives
$$
        B_*-q(H)\ge \tfrac12 K h^2+\tfrac12(N')^2
                        +o(h^2)+o(T^2).                             \tag{1}
$$
For $T=0$ this follows directly from the biclique formula. For $T>0$ the signed upper is unconditional: on any putative subsequence exceeding it by a positive multiple of $T^2$, the competing orders must be within $O(T^2)$ of the completed reference from below, where the trimmed-clock proof applies. The second-order term in $h$ in (1) uses $F'(a_*)=0$ and continuity of $F''$. No common rate for the aspect and the omissions has been assumed.

The crude geometric comparison is $D_*\le h+O(T)$. On a subsequence with $T=o(h)$, (1) gives a lower ratio of at least $K/2$, which is larger than the claimed coefficient. If $T=0$ and $h>0$, use the same argument. On the remaining subsequences take $h=O(T)$. It suffices to consider sequences with the ratio bounded above by a fixed constant, since only those can violate the proposed lower bound. Thus $q(H)\ge B_*-O(D_*^2)\ge F(p)-O(T^2)$. Near-optimizing orders can be chosen with score shortfall $o(D_*^2)$. In particular they meet the competition condition of the signed theorem. If $D/t$ is bounded, the limiting maximizing rooted face then gives $\mathbb E d_B=o(1)$. If $D/t\to\infty$, the term $t\mathbb E d_B$ is already $o(T)$. For $t=0$ there are no exceptional incidences. As usual subselection covers all ratios.

The cut before correcting $p$ has at most $[D+tm+t\mathbb E d_B+t^2/2]/(1+t)^2$ discrepancies, including every internal exceptional original. Correcting its size costs at most $h$, hence $D_*\le h+N'+o(T)$. Because $N'\ge cT$, the error is $o(h+N')$. Cauchy–Schwarz gives
$$
            Kh^2+(N')^2\ \ge\ \frac{K}{1+K}(h+N')^2.
$$
All the error terms in (1) are $o((h+N')^2)$. Dividing first by $(h+N')^2$ gives a strictly positive lower limit, and $D_*\le(1+o(1))(h+N')$ yields the lower bound in (S). This division order also covers sequences where the chosen comparison cut overestimates the minimum edit by an unbounded factor.

## Construction and its exact edit

Take a parameter $h>0$ tending to zero, set $r=Kh/a_*$, and partition the vertex mass into
$$
        A=a_*+h,\qquad B=b_*-h-r,\qquad r .
$$
Use a complete bipartite designated graph between the first two classes and make every vertex of the last class isolated. For small $h$ both ordinary class sizes exceed the target smaller size $k=a_*$ and $B>A$. Consider an arbitrary candidate target smaller side, with masses $x,y,z$ from the first class, the second class, and the isolated population. Its constraints include $x+y+z=k$. The original edges that it cuts have mass
$$
                         x(B-y)+y(A-x).
$$
For fixed $z\in[0,r]$, put $y=k-z-x$. Every $x\in[0,k-z]$ is feasible since $A,B\ge k$. The displayed expression is convex in $x$ with quadratic coefficient $2$. Its larger endpoint value is $B(k-z)$, attained at $x=k-z$ because $B>A$. Maximizing over $z$ sets $z=0$. This checks every competing partition, including arbitrary splitting of the isolated vertices. The target has cross area $a_*b_*$ and the original has area $AB$, so the exact optimal edit is
$$
             D_* = AB+a_*b_*-2a_*B
                    = h+a_*r-h^2-hr.                                \tag{2}
$$

Fill all $Ar$ missing edges between the first class and the isolated population immediately after the prefix. Complete a nested-clique schedule optimal for the full biclique with side masses $A,1-A$, ordering all former isolates first in the larger class's activation ranks. The prefix and these fills lose precisely $(Ar)^2/2$ relative to complete designation, since every designated edge survives all those fills. For the ensuing internal events the physical graph states are exactly the reference states. The only unavailable designated-original credits are the originally absent $A$-to-isolate pairs. They all die by the first $r$ activation ranks of the larger class, and the full optimal path begins with a pure larger-side block of height bounded below. Thus their further missing credits cost at most $Ar\cdot r^2/2$ in whole-graph units. In particular
$$
       q(H)\ge F(A)-\tfrac12 A^2r^2-Ar^3/2 .
$$
Taylor expansion at $a_*$ gives $B_*-q(H)\le [Kh^2+a_*^2r^2]/2+o(h^2)$ in this family. By choice of $r$, $a_*r=Kh$; equality in the quadratic Cauchy–Schwarz comparison is reached to leading order, and (2) gives $D_*=(1+K)h+O(h^2)$. The resulting upper limit on the ratio is $K/[2(1+K)]$. This family exists at arbitrarily small positive edits, so together with the first part it proves (S). Rational block approximations and arbitrarily fine equal blow-ups give the same limiting example with finite graphs, taking the size error $o(h^2)$.

## Rational enclosure

The certified curvature interval is $469796085886/10^{12}\le K\le469796085887/10^{12}$. The map $K\mapsto K/[2(1+K)]$ is strictly increasing. Its endpoint images are $234898042943/1469796085886$ and $469796085887/2939592171774$. Integer cross multiplication with the stated decimal endpoints proves (S)'s enclosure. The source interval can be reproduced by running the curvature verifier from the repository root. [Curvature certificate](../exceptional-vertex-rigidity/verify_constants.py) · [Exact curvature replay](../exceptional-vertex-rigidity/verify_constants.log)

The endpoint conversion and the combinatorial edit calculation in the matching family also have a standalone finite replay. [Independent replay](verify_sharp_modulus.py) · [Output](sharp_modulus_replay.log)
