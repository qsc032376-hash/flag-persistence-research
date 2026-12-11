# Quadratic loss with positive minimum original column degree

**PROVED — ANALYTICAL, RESTRICTED CLASS.** Let $a\in[.432,.433]$, $b=1-a$, and take a bipartite designated prefix on parts $A,B$ of these masses, with no internal originals. All masses are in whole-graph vertex or unordered pair units. For any $0<d\le a$ suppose

* every vertex of $B$ has original degree into $A$ at least $d$,
* every vertex of $A$ has original missing degree into $B$ at most $\epsilon\le10^{-14}d^6$.

The pattern is binary and its total missing cross mass is $D\le a\epsilon$. Its omissions may touch every vertex of both parts. For every suffix the asymptotic normalized designated-original score satisfies
$$
 q\le F(a)-D^2/2+\frac{32\Lambda}{d^2}D^3
       \le F(a)-D^2/4,\qquad \Lambda=2(1+2(a-d)/d).               \tag{P}
$$
For finite graphs add $2/n$ to each upper bound, using the actual finite part masses and degrees divided by $n$. The constants are explicit. The result is uniform even along $d\downarrow0$ under its displayed degree condition; the ratio of the cubic error to $D^2$ is at most $64a\,10^{-14}d^3$. Bipartiteness matters since the column minimum may be less than $a/2$.

## Internal-clock comparison

At internal edge masses $i,j$ put $x=\sqrt{2i}$, $y=\sqrt{2j}$, $u=a-x$, $v=b-y$, $P=uv$, $dt=x\,dx+y\,dy$. Let $g,l$ be the excesses of the active row and column masses over $x,y$; active means nonzero internal degree. Pair capacity gives $0\le g\le u,0\le l\le v$. Let $\ell$ be the mass of live originals, $M$ the current missing cross mass, and $h=ab-D$. Each fill $f$ has nonnegative debit $h-T_f$, where $T_f$ is its post-insertion live mass. If $I$ is the regret of the full biclique's radial path relative to $F(a)$, then
$$
 q\le F(a)-D^2/2-I+\int(\ell-P)\,dt-\int (h-T_f)\,df.           \tag{1}
$$
The prefix plus fills at reward $h$ has area $(ab)^2/2-D^2/2$. Nested internal cliques on the full cross produce the path integral of $P$. This proves (1). [Internal-clock identity](RECTANGLE_INTERLEAVING.md)

Use
$$
 s=a-d,\quad R=.48,\quad \mu=d/16,\quad
 \eta=\min(.001,a\mu/(16b)),\quad K=8a/d,\quad \zeta=d/(4a).
$$
The following two restrictions can be imposed on any path that needs further analysis:
$$
 x_R\le d/128,\qquad x\ge a-\mu\quad\text{when }v<\eta .         \tag{2}
$$
Here $x_R$ is the $A$ radius accumulated before $y$ passes $R$, including early horizontal segments at $R$ if assigned there. Indeed the full regret satisfies $I\ge \gamma x_R$ with $\gamma=1/50000$. Any such early $A$ increment precedes the interval $[.48,.49]$ of $B$ increments where the ironed priority exceeds $3a^2/16$ by at least $.49(.567-.49)-3(.433)^2/16>.002$. For violation of the second restriction the $B$ interval $[b-2\eta,b-\eta]$ comes before all $A$ increments in $[a-\mu,a-\mu/2]$, giving regret at least
$$
 \iota=\eta\mu[(a-\mu)\mu/2-2b\eta]/2 .
$$
Both intervals are in the decreasing unpooled tails. These inversion counts follow from the double-integral ironing bound for the complete path. One has $\eta\ge d/500$ and the bracket is at least $11a\mu/32$, because $\mu\le a/16$ and $2b\eta\le a\mu/8$. Hence $\iota\ge d^3/(2\cdot10^6)$, and $\gamma d/128\ge d^3/(2\cdot10^6)$ as well.

For completeness, at arbitrary internal states the weighted activity estimate gives $\ell-P\le3\sqrt D$. In the estimate with both sides active each side with radius $x$ or $y$ costs at most $2a D/x$ or $2bD/y$. Switch off its weights if its radius is below $\sqrt D$, costing at most $b\sqrt D$ or $a\sqrt D$ in the product. This also covers zero radii. Thus the integrated excess is at most $3\sqrt D(a^2+b^2)/2<\sqrt D\le10^{-7}d^3$. A path violating either restriction already gives $q\le F(a)-D^2/2$ in (1). For a remaining path the regret $I$ is still available. [Weighted activity proof, Eq. (3)](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md) · [Priority inversion bound](CORE_ORDER_STABILITY.md)

## Live mass above the radial product

Every active row has at most $\epsilon$ live mass, since an internal neighbor's still missing cross pairs must contain all its live neighbors. Every active column similarly has at most $s$ live mass, and can have a live original only if its internal degree is at most $\epsilon$.

We recall the common choice of auxiliary inactive sets. Extend the inactive $B$ set by its $l$ lowest-degree active vertices to a set $B'$ of mass $v$; ties can be split on an atomless refinement. In a row with current missing mass $m$, write $q_0$ for the active column mass with internal degree $>m$ and $\beta=y+l$. The live mass outside $B'$ is at most $(y-q_0)_+$. All live active neighbors belong to the low-degree set. Counting internal edges gives $y^2\le q_0^2+2m(\beta-q_0)$, hence, if $q_0<y$, the fee is at most $2m(\beta-q_0)/(y+q_0)$. The analogous construction on $A$ extends the inactive set to $A'$ of mass $u$. All rows use the same $B'$ and all columns use the same $A'$. [Common trim and degree sums](MAXIMUM_MISSING_DEGREE.md)

**Early range $y<R$.** The inactive-rectangle slack is at least $\zeta v g+(1-\zeta)u l$, since it dominates each of $vg$ and $ul$ individually. Also $(1-\zeta)u\ge s+d/2$ by (2), and $\zeta v\ge\epsilon$. For $y\ge K\epsilon$, only the positive-degree columns of internal degree $\le\epsilon$ can support additional live originals. If their mass is $w$, then $y^2\le(\beta-w)^2+2\epsilon w$, so $w\le l/(1-2/K)$. Thus $s w\le(s+d/2)l$, since $s/(1-2/K)\le s+d/2$. The total active-row reward costs at most $\epsilon(x+g)$. We get $\ell-P\le\epsilon x$ here.

For $0<y<K\epsilon$ the same proof works when $s\beta\le(1-\zeta)ul$. Otherwise $\beta/y\le1+2s/d$. The common trim then bounds the live mass outside $B'$ by $2(\beta/y)M\le\Lambda M$. Inside $B'$, the inactive rows supply at most $(u-g)v$ and all active rows together give at most $\epsilon(x+g)$. At $y=0$ the actual $B$ set is inactive and the same upper holds directly. In all early cuts,
$$
              \ell-P\le\epsilon x+\Lambda M\,\mathbf1_{y<K\epsilon}.
                                                                    \tag{3}
$$
Under (2), $\int_{y<R}\epsilon x\,dt\le.256\epsilon x_R\le I$. Spend this regret once in (1).

**Remaining range $y\ge R$.** In the common column trim each row misses at most $\epsilon$, so $q_0\ge\sqrt{y^2-2b\epsilon}>.4799$. Its fee is less than $.38m$. Inside $B'$ the inactive rows supply at most $(u-g)v$. If $v\ge\eta$ and $g\ge\epsilon x/(v-\epsilon)$, the active-row contribution is covered by $vg$. Otherwise, in this same range, $\alpha=x+g\le1.001x$ since $\epsilon\le\eta/2000$, and $x>0$. In a column of current missing degree $m$ let $q_1$ be the active row mass of internal degree $>m$. For $x/2\le q_1<x$, its live mass outside $A'$ is at most $2m(\alpha-q_1)/(x+q_1)<.67m$. For $q_1<x/2$, the sum of internal degrees gives $x^2\le\alpha q_1+m(\alpha-q_1)$. Now $x^2-\alpha q_1\ge(x-g)(x-q_1)$, giving $x-q_1\le1.01m$. For $q_1\ge x$ the fee is zero. Inside $A'\times B'$ use capacity $P$.

For $v<\eta$ we have $x\ge a-d/16$. The degree-sum estimate $x^2\le a q_1+s(a-q_1)$ yields $q_1\ge(x^2-as)/d\ge7a/8$. Thus the common $A'$ fee is at most $2m(a-q_1)/(x+q_1)<.60m$ when positive. In particular at every remaining-range cut,
$$
                       \ell-P\le1.39M .                             \tag{4}
$$
The upper counts allow an original with both endpoints active. They need only one capacity bound $uv$ for the common rectangle.

## Individual fill receipts

Assume $D>0$, since the complete case follows directly. Set $k=4D/d$. Columns whose original missing degree exceeds $d/4$ have total mass at most $k$. Each of the other active columns had at least $a-d/4$ original mass and has live mass at most $s=a-d$. Every active row accounts for at least $b-2\epsilon$ dead originals. Thus a fill at $x_f,y_f$ has debit at least
$$
           h-T_f\ge\max\{(b-2\epsilon)x_f,\ (3d/4)(y_f-k)_+\}.   \tag{5}
$$
For a later fill, all columns with internal degree $>\epsilon$ have lost all of their originals. Their total mass is at least $\sqrt{y_f^2-2b\epsilon}$ by the degree-capacity estimate for the low-degree complement. Their total original omissions are at most $D$. For $y_f\ge R$, this gives $h-T_f\ge a\sqrt{R^2-2b\epsilon}-D>.205$.

Integrate (3)–(4) by Tonelli. Each individual hole owes the integrated $M$-multiplier on prior internal steps. For an early fill its $A$-step bill is at most $\Lambda(d/128)x_f/2\le(b-2\epsilon)x_f/2$, since $\Lambda d=4a-2d$. The early $B$-step bill is at most $\Lambda(K\epsilon)y_f/2$. When $y_f\ge2k$ this bill is at most $(3d/8)(y_f-k)$, since $\Lambda K\epsilon\le3d/8$. Thus (5) pays both charges by taking half its two individual lower estimates. If $y_f<2k$ use instead $\Lambda y_f^2/2\le2\Lambda k^2$. Summed over even the entire mass $D$ of fills, the residual cost is at most $32\Lambda D^3/d^2$.

Every late fill has accumulated at most
$$
 \Lambda[(d/128)^2+(K\epsilon)^2]/2
    +1.39(a^2+b^2-R^2)/2 < .001+.195 <.205 .
$$
In the first term use $\Lambda d\le4a$ and $\Lambda K\epsilon\le3d/8$ with $K\epsilon<.001$; in the second use the stated aspect bounds. All of its costs fit in its own debit. The estimates sum debits from different fills once. This proves the first inequality of (P). Finally $32\Lambda D/d^2\le128a^2\epsilon/d^3\le 128a^2\,10^{-14}d^3<1/4$, proving the second.

**Finite transfer and structural scope.** Normalized finite graph counts satisfy the same capacity inequalities, with post-insertion radii. One can remove all discretization errors by taking arbitrarily large equal independent blow-ups of a fixed graph and playing its edge blocks in order, appending within-type pairs last. The fractions $d,\epsilon,D,a,b$ are preserved and successes on four distinct original labels are retained. At most $2n^3$ old credits have repeated endpoint labels. The ordered limiting inequality therefore gives the stated finite upper, including when the discreteness error exceeds $D^2$. Equivalently all single-radius sums pass to their radial integrals along these blow-ups. The comparison holds for every binary cross pattern satisfying the stated degree bounds. The next theorem allows same-side originals under triangle-freeness. [Blow-up justification](UNIFORM_LOCAL_RIGIDITY.md) · [Density and edit transfer](GLOBAL_EXCLUSION_BRIDGE.md)

**Rational checks.** The numerical comparisons can be replayed from the repository root with `python -B -S workstreams/junqi/second-order-rigidity/verify_positive_column_degree.py`. The checker factors the powers of $d$ before taking interval endpoints, so its comparisons range over the entire half-open interval $0<d\le a$. [Verifier](verify_positive_column_degree.py) · [Replay output](positive_column_degree_replay.log)

## Triangle-free prefixes with internal originals

**PROVED — ANALYTICAL.** Drop bipartiteness in (P). Assume that the entire original graph is triangle-free and keep the same cut, positive column degree, row omission bound and normalization. Set $\rho=\epsilon/a$. The unrestricted suffix on this designated prefix satisfies
$$
 q\le F(a)-\tfrac{1-\rho}{2}D^2+
          \frac{32(\Lambda+\rho)}{d^2}D^3
    \le F(a)-D^2/4.                                               \tag{P+}
$$
Again add $2/n$ for finite graphs. If $i$ denotes the original internal edge mass, its actual edit to the planted cut is $D+i\le(1+\rho)D$. In particular (P+) gives a quadratic penalty even in the planted edit, with coefficient $1/[4(1+\rho)^2]$. At $a=\alpha_*$ the edit minimized over optimally sized cuts is no larger than this planted edit. If the split varies in the stated interval, combine its curvature penalty with the usual vertex-relocation cost for correcting the aspect.

Two rows cannot form an internal original because their original neighborhoods intersect when each misses at most $\epsilon<b/2$. Every column has original internal degree at most $\epsilon$. Indeed it has an original neighbor on $A$, and every internal original neighbor of the column must be absent at that row by triangle-freeness. This uses only positive original column degree in the finite argument, or positive measure in the graphon argument.

At any state let $I_{\rm live}$ be the mass of original internal pairs already present and alive. For each such pair $ww'$ the current cross neighborhoods of $w,w'$ are disjoint, so their two current missing degrees sum to at least $a$. Sum this inequality over unordered live internal pairs. A column of current missing degree $m_z$ occurs in the sum with multiplicity its live original internal degree, at most $\epsilon$. Consequently $aI_{\rm live}\le\int_B m_z\deg_{I_{\rm live}}(z)\,dz\le\epsilon M$, giving the chronological estimate
$$
                         I_{\rm live}\le \rho M.                  \tag{6}
$$
It applies during insertion of the internal originals as well as throughout the later suffix. Immediately after the original prefix it gives $i\le\rho D$.

Sort all cross originals first and then all internal originals. The triangular original-prefix area is preserved and subsequent states are unchanged. In the very same physical order designate only the cross originals, treating the original internal block as the first internal steps of the suffix. Every cross-original credit is identical in the two designations, including during this block. Internal-original credits start at internal steps, so (6) bounds their entire additional normalized contribution by
$$
      \rho\int_{\rm internal} M\,dt+\rho\int_{\rm fills}M\,df
         =\rho\int_{\rm internal} M\,dt+\rho D^2/2.                \tag{7}
$$
In a finite order the last fill contribution uses post-fill states and is at most $\rho D^2/2$. This comparison keeps every original internal edge in its actual position as a witness. It does not replace the prefix graph by an edited state.

For a path violating (2), the cross-credit excess and the extra internal-step cost together are at most $(3\sqrt D+\rho D)(a^2+b^2)/2<2\sqrt D\le2\cdot10^{-7}d^3$. This is below the excursion cost. On the other paths (7) adds rate $\rho$ over the entire internal clock to each outstanding fill. In the early $A$-step receipt replace $\Lambda$ by $\Lambda+\rho$, so its coefficient $(\Lambda+\rho)d/256$ is still below $(b-2\epsilon)/2$. In the early $B$-step receipt at $y_f\ge2k$ the new bill is bounded by $(\Lambda K\epsilon+\rho R)y_f/2$, still at most $(3d/8)(y_f-k)$. When $y_f<2k$ it costs at most $2(\Lambda+\rho)k^2$. Finally the entire added charge at a late fill is at most $.256\rho$, within the unused slack beyond $.196$ in its debit $>.205$. The internal terms therefore contribute no more than $32(\Lambda+\rho)D^3/d^2$ after all fill debits, and the direct fill term in (7) gives exactly the additional allowance in (P+). All numerical slacks hold throughout $\epsilon\le10^{-14}d^6$. The accompanying rational verifier includes these inequalities and the internal incidence bound was checked on 327,184 suffix states of 380 triangle-free prefixes. The restriction on positive minimum degree remains in force.
