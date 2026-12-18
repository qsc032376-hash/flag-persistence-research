# Effective unrestricted local rigidity in prescribed-size edit distance

Let $H$ be an asymptotic triangle-free designated prefix in the ordered, marked flag-filtration model. The original edges are designated once. For an arbitrary chronological completion to the complete graph (further free insertions are allowed), $q(H)$ denotes its normalized credit score, computed from original-edge lifetimes in the **whole** order. The bound also applies to the supremum of these scores. As usual, the limit can be represented on an atomless vertex space with conditional pair marks, uniform edge birth ranks and conservative credited-death tags respecting triangles. Distinct endpoints are sampled for the limiting fourth-order objective. $D_*$ is the infimum of the unordered edit mass to a complete bipartite cut with smaller mass exactly $\alpha_*$, the maximizing proportion for the restricted biclique profile $F$. Fractions of vertex types can be placed on either side using an atomless lift. Write $B_*=F(\alpha_*)$. [Model and objective](../exceptional-vertex-rigidity/FIRST_VARIATION.md) · [Restricted extremum](../BIPARTITE_OPTIMUM.md)

**Theorem.** Put
$$
 \begin{gathered}
 d=10^{-1000000},\quad A=0.469796085885/2,\quad
 B=\tfrac12-10^{-15},\quad C=1+10^{-15},\\
 c=\frac{AB}{B+AC^2}.
 \end{gathered}                                                       \tag{1}
$$
Every such configuration with $0<D_*\le d$, and every admissible chronological suffix, satisfies
$$
                            q(H)\le B_*-cD_*^2.                       \tag{2}
$$
The constants also work with $c$ replaced by $0.1598167563$. The optional optimized split of the two $D/t$ regimes raises the certified coefficient to $c_1\in(0.1598167563502947897905096859272976852581,\,0.1598167563502947897905096859272976852582)$ at the same radius. [Exact formula and transition optimization](EFFECTIVE_SIGNED_SQUARE.md#joint-choice-of-transition-scale) The input graph has no minimum-degree or original bipartiteness assumption, and internal original edges in the removed population are unrestricted subject to triangle-freeness. The stated radius is a sufficient radius. At distance zero the upper is $B_*$ as well.

**Finite version.** On $n$ vertices let $D_n$ be the least normalized number of edge edits to a spanning biclique with smaller side $\lfloor\alpha_* n\rfloor$; use $n^2$ in the denominator. For
$$
           n\ge 2\cdot10^{1000000},\qquad D_n\le d/2
$$
the prefix-only lifetime optimum satisfies
$$
                    Q^*(H)/n^4\le B_*-cD_n^2+3/n .                  \tag{3}
$$
Nearest-integer rounding works with the same constants. These estimates concern the local original-prefix objective. A global extremal upper for inputs at arbitrary edit distance would require control away from this neighborhood.

## Actual edit supplies all structural hypotheses

Set $s=D_*$, and take a prescribed-size cut with cost $s_0\le2s$ when $s>0$. Choose $\tau=10^{-54}$. By $2s\le\tau^2/16$, marking opposite missing degrees above $\tau$ removes mass at most $2s_0/\tau\le\tau/8$. The two old unmarked parts both have mass greater than $2/5$. Reabsorb vertices missing at most $\tau$ of one of these parts onto the opposite side. Two almost-complete same-side vertices share a neighbor, so their mutual pair is nonoriginal. A remaining exceptional vertex misses both parts by more than $\tau$. With $r$ the final residual mass and $v$ the mass reabsorbed on the opposite side from its old one, the disjoint missing pairs to old unmarked endpoints give $\tau r+(2/5)v\le s_0$. Now normalize ordinary mass to one. With $a$ its smaller-side proportion, $t=r/(1-r)$, $D$ the ordinary missing area, $p_0=a/(1+t)$ and $h=|p_0-\alpha_*|$, one has
$$
 \begin{aligned}
 t&\le16s_0/(15\tau),&D&\le4s_0,& h&\le r+v,\\
 |a-\alpha_*|&\le h+r,&\max(\text{ordinary missing degrees})&\le2\tau .
 \end{aligned}                                                        \tag{4}
$$
These bounds give $t,D,|a-\alpha_*|\le U=10^{-500000}$ and $h\le10^{-13}$. In particular the old smaller side remains the smaller side within the core. Every retained exceptional root misses at least $\tau$ on both normalized sides. Define $m=a-\mathbb E_\nu d_A\ge\tau$, $N=D+tm$ and $N'=N/(1+t)^2$ as in the signed theorem, with its $t=0$ convention. All independent parameters in that theorem now follow from the actual minimum edit. [Proof of the marking, reabsorption and cut bounds](EFFECTIVE_EDIT.md)

## Curvature, performance test and the refined edit estimate

The certified enclosure for $K=-F''(\alpha_*)$ has lower endpoint $.4697960858862$. The outward-rounded series certificate gives $|F'''|<2$ throughout $[.432,.433]$. Since $[\alpha_*-10^{-13},\alpha_*+10^{-13}]$ is inside that interval, the mean value theorem gives $-F''\ge .469796085885=2A$ on this entire neighborhood. Twice integrating from the stationary point proves
$$
                       F(p_0)\le B_*-Ah^2 .                          \tag{5}
$$
A larger, independently certified neighborhood of half-width $10^{-3}$ has $-F''\ge .4682744263499$. [Series, tails, continuous-interval proof and directed arithmetic](SPLIT_CURVATURE.md)

Place all residual exceptions on the larger side of the comparison cut. Original disagreements comprise ordinary holes, missing smaller-side root pairs, present larger-side root pairs and internal root originals. Changing the side proportion by $h$ costs at most $h$ unordered pair mass, also for a fractional cut, by moving any suitable mass $h$. Consequently
$$
       s\le h+N'+\frac{t\mathbb E_\nu d_B+t^2/2}{(1+t)^2}
                 \le h+\tfrac52N'.                                  \tag{6}
$$
The second bound uses $a d_B\le D+b(a-d_A)$ from the absent neighborhood rectangle, $a\ge.432$ and $t\le\tau/15$. This argument constructs a cut of the prescribed size so it gives an **upper** on the true minimum. Moving an exceptional vertex is allowed in the adjustment.

Put $V=(1+t)^4q$ and $G=(1+t)^4F(p_0)$. An order with $q\ge B_*-cs^2$ must satisfy
$$
 F(p_0)-q\le c(h+5N'/2)^2-Ah^2
       \le \frac{25Ac}{4(A-c)}(N')^2 < 8(N')^2                       \tag{7}
$$
when $N'>0$; the last bound is non-strict when $N'=0$. Here $c<A$ and the maximum in $h$ of the concave quadratic gives the middle expression. Thus it suffices to consider orders with $V\ge G-8N^2$. Every order outside this test satisfies (2) using (4)–(7), without any conclusion about its exceptional contact times. For orders inside the test, the signed proof gives $R<2U$, the ordinary radius corridor, the nonnegative shared receipt, the individual clock projection and (when $D\le Mt$) the good-root fraction $1-\beta\ge1-w$. All these estimates are effective. [Signed theorem, equations (2)–(10)](EFFECTIVE_SIGNED_SQUARE.md)

For the same $M=10^{15}$, $w=10^{-150}$, $\delta=10^{-500}$, the following sharpens (6) throughout the test. At $0<t$ and $D\le Mt$ the mean is at most $\delta+bw$. Thus
$$
 t\mathbb E_\nu d_B+t^2/2\le
        \frac{\delta+bw+t/2}{\tau}\,tm \le 10^{-15}N .
$$
At $D>Mt$, $\mathbb E_\nu d_B\le b$ trivially and $(b+t/2)t\le 10^{-15}D$. At $t=0$ no discrepancies of these two kinds occur. Hence in each case $s\le h+C N'$. This is a comparison with the actual target-size edit, valid for the same order for which the refined score estimate is used.

Dividing the signed-square inequality by $(1+t)^4$ gives $B_*-q\ge Ah^2+B(N')^2$ by (5). The exact identity
$$
  (B+AC^2)\{Ah^2+B(N')^2\}-AB(h+CN')^2=(AC h-BN')^2
$$
proves (2) at the stated $c$. The choice of $c$ is optimal for combining just these two quadratic penalties and the linear edit bound. The endpoint $s=0$ can be handled by taking a target cut of error at most any $\epsilon>0$, using the same structural bounds with $s_0=\epsilon$ and then (1) of the signed theorem and $F(p_0)\le B_*$. This also covers an unattained zero infimum and does not require dividing by $s$ or $N$.

## Finite transfer

Use the equal independent blow-up $W$ of the given triangle-free finite prefix; its ordinary marks specify the finite prefix exactly on every pair of distinct vertex blocks. At any integer target mass $k/n$ the minimum edit of $W$ equals the finite normalized minimum. Indeed the objective is separately affine in each split fraction $x_i$ apart from the fixed total cut area, and is concave as two fractional blocks move by opposite amounts. One may round one fraction to an endpoint without increasing cost and repeat, ending with an integral cut. Moving mass between target sizes costs at most the mass moved. Hence $|D_*(W)-D_n|\le1/n$ for either specified rounding. In the finite domain $D_*(W)\le d$. [Exact cut formula and chronological lift](EFFECTIVE_EDIT.md)

Replay an optimal finite edge order by equal-length blocks for all distinct-label pairs, then play the within-label pairs. Give each original the conservative death tag at the start of its first finite triangle block. Every triple of distinct labels obeys the triangle bound by definition of that block; a repeated-label triangle contains a within-label pair. If there are $h_n$ originals, the resulting marked continuum value is exactly $(Q^*(H)-h_n/2)/n^4$. This accounts for the half-block birth correction and all repeated labels, including an original tested at an incident edge in the base order. The interval $[0,1/2]$ contains both edit densities, so $|D_n^2-D_*(W)^2|\le1/n$. Applying (2), including its zero-distance endpoint, gives the stronger finite allowance $c/n+1/(4n^2)$ and proves (3). All proofs use pair counts and order inequalities, with no coefficient-field hypothesis.
