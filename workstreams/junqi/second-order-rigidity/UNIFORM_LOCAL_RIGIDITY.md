# Exact unrestricted optimum for defects supported on a narrow cross rectangle

**PROVED — RESTRICTED CLASS.** Let the entire prefix be bipartite on parts of whole-graph masses $a\in[.432,.433]$, $b=1-a$. All pairs across the cut are original except a measurable binary set $H_0\subset X\times Y$, where $X\subset A$, $Y\subset B$, $s=|X|\le1/8$ and $e=|Y|\le10^{-22}$. Write $d(y)=|\{x:(x,y)\in H_0\}|$, $D=\int_Y d(y)dy$, and let $d^\downarrow$ denote the decreasing rearrangement on $[0,e]$ in vertex-mass units. Arbitrary suffix interleavings and arbitrary internal graphs are allowed. The exact supremal asymptotic designated-original score, with unordered pair counts per $n^2$ and lifetime per $n^4$, is
$$
 q=F(a)-D^2/2-\frac12\int_0^e r^2 d^\downarrow(r)\,dr.                 \tag{T}
$$
The threshold is sufficient and explicit. In particular the single missing rectangle of dimensions $1/8,e$ has unrestricted optimum $F(a)-(e/8)^2/2-e^3/48$. The same formula with $s e^3/6$ for the last term applies to a full missing rectangle of any width $s\le1/8$. There is no lower bound on $s/e$ or on $D$. This covers multiple overlapping omissions, Ferrers shapes and holes between exceptional populations contained in such a rectangle. A finite graph under the same size conditions has the upper in (T) with its empirical column profile and additive $2/n$.

## 1. Reference clock and the loss available at each fill

Use $x=\sqrt{2i_A}$, $y=\sqrt{2i_B}$ for the two internal edge masses and $u=a-x$, $v=b-y$. The internal clock is $dt=x\,dx+y\,dy$. Write $P=uv$, $g_A=|A_{\rm act}|-x$, $g_B=|B_{\rm act}|-y$, where active means positive internal degree. Pair capacity gives $0\le g_A\le u,0\le g_B\le v$. The two inactive masses are $u-g_A,v-g_B$. Let $h=ab-D$, $M$ be the **current** missing cross mass, and $\ell$ the surviving original mass. At a fill $f$ the lost mass relative to $h$ is $h-T_f$, with $T_f$ the post-fill live mass. The prefix and fill reward together are
$$
 (ab)^2/2-D^2/2-\int_{\rm fills}(h-T_f)\,df .
$$
Every active $B$ vertex loses its original edges to all of $A\setminus X$, since every one of these rows was full at birth. The transposed argument uses $B\setminus Y$. In addition, if a vertex of $B\setminus Y$ has a neighbor there, it has lost its originals to **all** of $A$. Edges of the internal $B$ graph touching $Y$ have mass at most $be$. Hence at each fill,
$$
 h-T_f\ \ge\ \max\{(a-s)y,(b-e)x,\ a\sqrt{(y^2-2be)_+}\}.            \tag{1}
$$

Define $L(x,y)$ as the infimum of *original* omissions in a rectangle of row and column masses $u,v$ chosen anywhere in the two parts. All such choices are admissible in this static infimum. We will prove that on paths near enough to optimal, at every internal cut
$$
 \ell\le P-L(x,y)+\lambda(x,y)M,                                  \tag{2}
$$
and that the integral of the error term is paid by (1). This retains the inevitable missing-original loss from the complete-cut comparison.

## 2. Two bounds on live neighbors

Fix a column with current missing degree $m$. Let $p$ be the mass of its live original neighbors that are active on $A$. Those $p$ vertices form an independent set internally, and all their internal neighbors belong to the missing set of this column. Write $q_A=|A_{\rm act}|-p$. Counting internal edges gives $x^2\le q_A^2+2p\min(q_A,m)$. If $p>g_A$, substituting $x=q_A+p-g_A$ gives $(p-g_A)^2\le2mg_A$. Indeed with $q_A\le m$ the right side can be replaced by $2q_Ag_A$; with $q_A\ge m$ use $q_A(p-g_A)\ge m(p-g_A)$. Thus
$$
                   p\le g_A+\sqrt{2m g_A}.                         \tag{3}
$$
Only columns in $Y$ can have such live neighbors. Its integral there is at most $e g_A+\sqrt{2e M g_A}$ by Cauchy–Schwarz. The transposed bound is $s g_B+\sqrt{2sM g_B}$. These bounds include edges with **both** ends active.

There is also a simultaneous choice of an enlarged inactive set. Adjoin to the inactive $A$ set the $g_A$ lowest-degree active vertices, splitting ties on an atomless refinement. Call the resulting set $A'$; its mass is exactly $u$. For a column with missing degree $m$, let $w$ be the mass of active $A$ vertices of internal degree at most $m$, and $q_A=|A_{\rm act}|-w$. Every live original neighbor outside $A'$ belongs to this low-degree set. Thus its mass is at most $(w-g_A)_+=(x-q_A)_+$. Counting all internal edges and all internal degrees separately gives
$$
 x^2\le q_A^2+2mw,\qquad x^2\le a q_A+m(a-q_A).
$$
Consequently if $q_A\ge q_0$ and $x+q_0>0$, the live mass in this column outside $A'$ is at most $2(a-q_0)m/(x+q_0)$. The same $A'$ works for every column. The transposed construction produces $B'$ of mass $v$. Also $q_B\ge\sqrt{(y^2-2be)_+}$ for the transposed construction since each row misses at most $e$. No independence assumption on the entire low-degree set is used here.

## 3. Two forbidden excursions of a competitive path

For a complete biclique the internal reward of a nested-clique realization of a radius path equals $\int P\,dt$. The best such integral plus $(ab)^2/2$ is $F(a)$. Put $I=F(a)-(ab)^2/2-\int P\,dt$. After replacing $z(m-z)$ on $[0,3m/4]$ by its mean $3m^2/16$, the integral of inverted priority differences is a lower bound on $I$. This follows by writing the reward as a double integral over the two radial increments: an increment processed first receives its own priority. Replacing the two priorities by their pooled profiles increases each integral against a nonincreasing mass of later opposite increments by integration by parts. Merging the pooled lists in priority order achieves their pointwise maximum. [Biclique proof](../BIPARTITE_OPTIMUM.md) · [Chronology stability](CORE_ORDER_STABILITY.md)

Two order violations each force $I\ge10^{-8}$.
* If $x>.005$ anywhere before or at $y=.49$, the first $.005$ of $A$ precedes $B$ increments on $[.49,.491]$. Each inverted priority difference is at least $.491(.567-.491)-3(.433)^2/16>.002$.
* If $x<.31$ anywhere at or after $y=.52$, the $B$ interval $[.512,.52]$ precedes $A$ increments on $[.31,.32]$ inside its initial plateau. Each difference is at least $3(.432)^2/16-.512(.568-.512)>.005$.

For **every** schedule, projecting to $A,B\setminus Y$ bounds the live mass there by $(a-x)(b-e-\sqrt{(y^2-2be)_+})$. Each active row and each column active within $B\setminus Y$ has lost its projected originals. The remaining originals have mass at most $ae$. Hence $\ell\le P+a(\sqrt{2be}+e)$. The total internal clock is below $.256$. The resulting excess over $\int P\,dt$ is below $10^{-11}$ in the stated parameter range. An excursion therefore gives $q$ at most $F(a)-D^2/2-10^{-8}+10^{-11}$, already below (T), since $\int_0^e r^2d^\downarrow(r)dr/2\le De^2/2$. It suffices to treat paths with neither excursion. Statements about boundary points can use either adjacent interior region for an integral. A horizontal or vertical segment at a boundary uses its actual clock values.

## 4. Bound (2) at all remaining cuts

**Early, $y\le.49$.** Here $x\le.005$. Let $L_0$ count holes between the two actual inactive sets. Enlarging those sets by $g_A,g_B$ adds at most $e g_A+s g_B$ original holes, so $L_0\ge L(x,y)-e g_A-s g_B$. The original live mass in their product is at most $(u-g_A)(v-g_B)-L_0$. Add (3) on each side to bound all remaining live edges. Since
$$
 uv-(u-g_A)(v-g_B)\ge .02v g_A+.98u g_B
$$
(the subtracted $g_Ag_B$ is at most each of $vg_A,ug_B$), the excess over $P-L$ is at most
$$
 \sqrt{2eMg_A}-(.02v-2e)g_A+
 \sqrt{2sMg_B}-(.98u-2s)g_B.
$$
Maximizing each square-root expression separately yields (2) with
$$
 \lambda_1=\frac{e}{2(.02v-2e)}+\frac{s}{2(.98u-2s)}\le .373 .
$$
Indeed $v\ge.077$, $u\ge.427$, $s\le.125$. Vanishing $M,s,e$ need no division by any of them.

**Middle, $.49\le y\le.52$.** Use the enlarged $B'$ from §2. Its complement contains at most $.161 M$ live mass because $q_B\ge\sqrt{.49^2-2be}>.4899$ and $2(b-q_B)/(y+q_B)<.161$. Inside $B'$ first use the actually inactive rows. Enlarging them by $g_A$ can add at most $eg_A$ holes, so their product with $B'$ contains at least $L(x,y)-eg_A$ holes. The remaining active-row credits inside $B'$ are covered by (3). Thus (2) holds with
$$
 \lambda_2=.161+\frac{e}{2(v-2e)}\le.17,
$$
using $v\ge.047$. This estimate does not prescribe the structure of the $X\times Y$ survivors.

**Late, $y\ge.52$.** Now $x\ge.31$. In §2 the degree-sum inequality implies $q_A>.136$ since $.31^2\le .433q_A+.125(.433-q_A)$ would fail for $q_A\le.136$. Thus the live mass outside $A'$ is at most $1.34 M$. With $q_B>.5199$ the corresponding term for $B'$ is below $.094 M$. Within $A'\times B'$ at least $L(x,y)$ original pairs are absent. Adding the two outside bounds, counting a jointly outside edge at most twice in this upper bound, gives (2) with $\lambda_3=1.44$. Both trimmed sets were selected before considering individual original edges.

## 5. Each fill pays once

By Tonelli, $\int\lambda M\,dt$ equals the integral over individual missing pairs of the accumulated $\lambda\,dt$ before their fill. This is the only charge to that pair. For an early fill it is at most $.373(x^2+y^2)/2\le .373(.005+.49)\max(x,y)/2$, covered by (1). For a middle fill it is at most $b_1+b_2$ and for a late fill at most $b_1+b_2+b_3$, where
$$
 b_1=.373(.005^2+.49^2)/2,\quad
 b_2=.17(.433^2+.52^2-.49^2)/2,\quad
 b_3=1.44(.433^2+.568^2-.31^2-.52^2)/2 .
$$
These bound the internal clock lengths of the successive phases times their multipliers. A middle fill loses at least $(.432-.125).49>b_1+b_2$. A late fill loses at least $.432\sqrt{.52^2-2(.568)10^{-22}}>.22>b_1+b_2+b_3$. Thus $q\le (ab)^2/2-D^2/2+\int(P-L)\,dt$. [Rational checks](verify_patch.py)

## 6. Optimize the remaining internal clock

Put $z$ equal to the $A$ radius accumulated strictly before $B$ first reaches $e$. For a fast step at radius $y<e$, deleting any $x$ rows lowers each outstanding column deficit by at most $z$. Deleting $y$ columns can discard at most the largest $y$ ranks of the original missing-degree profile. Hence
$$
 L(x,y)\ge\int_y^e d^\downarrow(r)\,dr-z(e-y).
$$
Other internal steps have nonnegative $L$. Integration in $y\,dy$ gives $\int L\,dt\ge\int_0^e r^2d^\downarrow(r)dr/2-ze^3/6$. The $z$ early $A$ increments are inverted with the $B$ ranks in $[e,3b/4]$, costing at least $z(3b/4-e)3(b^2-a^2)/16\ge ze^3/6$. This proves the upper (T). For attainment fill all holes first, run the optimal full-biclique nested-clique order, and activate $Y$ first in decreasing missing degree. The fast side grows alone past $e$. Its inactive missing mass at rank $y<e$ is precisely $\int_y^e d^\downarrow$ and it is zero thereafter. This attains every term. [Completion-first construction](../exceptional-vertex-rigidity/SECOND_ORDER_RIGIDITY.md)

These arguments use deterministic edge and vertex masses and survive refinement to atomless rank spaces. Alternatively apply the counts to finite graphs with mesh $1/n^2$ and pass to subsequences. The internal step radii differ by at most $\sqrt 2/n$, endpoints converge to $a,b$, and the path integral estimates for continuous pooled priorities and $P$ pass by monotonicity. For the finite uniform upper, blow up all vertices into independent equal clone classes, run the old insertion blocks and append within-class pairs. Every old success on four distinct vertices survives throughout its event block. At most $2n^3$ old credits have fewer than four distinct vertices, yielding the stated $2/n$ after normalization and arbitrarily large blow-up. This preserves the side fractions and the empirical $d^\downarrow$. The continuum construction in the previous paragraph can equally be read as the limit of rounded clique-growth blocks. No sampling error divided by $e$ or $D$ enters (T).

**Actual edit.** At the target split the planted cut is uniquely nearest since the maximum degree of the discrepancy set is at most $n/8<n/4$; flipping $k\le n/2$ vertices gains at most $2k\Delta$ against $k(n-k)$ changed pairs. At a varying split $D_{\alpha_*}\le D+|a-\alpha_*|+1/n$. Since $F''\le-.4511$ on the whole certified interval, $B_*-F(a)\ge.22555(a-\alpha_*)^2$. Thus (T) implies $q\le B_*-.1 D_{\alpha_*}^2$ in the limit throughout this class, with a uniform finite $O(1/n)$. The estimate uses the actual edit even when all holes are between two exceptional classes of total mass of order $\sqrt D$. [Curvature](../exceptional-vertex-rigidity/CONSTANT_CERTIFICATE.md) · [Remaining classes](REGIME_COVERAGE.md)
