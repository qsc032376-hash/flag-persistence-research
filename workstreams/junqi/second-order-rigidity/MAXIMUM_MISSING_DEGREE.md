# Uniform quadratic loss without a bound on the endpoint support of the holes

**PROVED — RESTRICTED CLASS (asymptotic, with a uniform finite upper).** Fix $a\in[.432,.433]$, $b=1-a$ and a cut of these whole-graph proportions. Every $A$ vertex misses at most $\epsilon=10^{-52}$ mass of $B$; every $B$ vertex misses at most $s=1/8$ mass of $A$. These are unconditioned vertex masses. The omissions may project onto **all** of both parts. Every triangle-free designated prefix satisfying these cross-degree conditions obeys
$$
                       q\le F(a)-D^2/2,                              \tag{M}
$$
where $D$ is the total cross omission mass. For finite graphs add $2/n$ on the right. Thus $q\le B_*-.1D_{\alpha_*}^2$ asymptotically, by the curvature and cut relocation calculation in (T). Every order is allowed. No relative bound on maximum versus mean missing degree is used. In particular this excludes arbitrary positive defects in the topology of small maximum missing degrees, at every rate at which their total edit decreases. The very small explicit threshold serves to separate two macroscopic path excursions from all competitive orders. Two vertices on the same side have intersecting original opposite neighborhoods, so no internal original is compatible with the hypotheses.

Use the notation, capacity estimates and inversion inequalities of [the patch proof](UNIFORM_LOCAL_RIGIDITY.md). In particular $M$ denotes currently unfilled mass, $D$ the original missing mass, $y$ the fast-side radius, and $g_A,g_B$ the excess of the internally active masses over $x,y$. We will use the **total** internal slack and each actual fill's debit only once.

**Macroscopic excursions.** If $D=0$, use the biclique theorem. Otherwise put $z_0=\sqrt D$ and remove for comparison all columns whose original missing degree exceeds $z_0$. Their mass $z\le z_0$. At every cut, the good columns active within good columns have mass at least $w=\sqrt{(y^2-2bz)_+}$. Such a column has at most $z_0$ live opposite mass, by choosing a good internal neighbor. Likewise every internally active row has at most $\epsilon$ live opposite mass, by choosing one internal neighbor. In the remaining good columns without good internal activity and in the inactive rows, the product bound is $(a-x)(b-z-w)$. The ignored columns contribute at most $az$. Adding these three upper errors gives
$$
 \ell-P\le a(z_0+\sqrt{2bz_0})+a\epsilon+bz_0 <10^{-12}.
$$
Here $D\le a\epsilon$; all bounds include boundary cases of a zero radius. A pattern with $x>.005$ while $y\le.49$, or $x<.31$ while $y\ge.52$, costs at least $10^{-8}$ of complete-biclique path regret $I$. This follows from the strict priority rectangles in (T), §3. Since the total clock is below $.256$, (M) already follows in either case. For the remaining paths, let $x_0$ be the $A$ radius accumulated through $y\le.49$. The first priority rectangle also gives the linear estimate $I\ge 2\cdot10^{-6}x_0$, including zero.

**Early cuts.** For $y\le.49$ we have $x\le.005$. An active $B$ vertex that has any live original has **internal degree at most $\epsilon$**, since its internal neighbors must be missing at the live edge's $A$ endpoint. Its own live degree is at most $s$ by choosing any of its internal neighbors. For $y\ge6\epsilon$, let $w$ be the mass of positive internal degree at most $\epsilon$ in $B$. The low-degree capacity estimate $y^2\le(R_B-w)^2+2\epsilon w$, with $R_B=y+g_B$, gives $w-g_B\le2\epsilon w/y$, hence $w\le1.5g_B$. The extra live mass incident with active vertices is at most $\epsilon(x+g_A)+1.5s g_B$. It is covered by $\epsilon x$ and the capacity slack, since the latter is at least $.02v g_A+.98u g_B$, with $.02v>\epsilon$ and $.98u>1.5s$.

If $0<y<6\epsilon$, the same conclusion holds when $s(y+g_B)\le.98u g_B$. Otherwise $R_B/y<1+s/(.98u-s)<1.43$. Use the common low-degree trim $B'$ from (T), §2. The live mass outside $B'$ is at most $2R_B M/y<3M$ by its rowwise inequality, even if omissions touch every row. On $B'$ the inactive rows contribute at most $(u-g_A)v$ and the active rows at most $\epsilon(x+g_A)$. At $y=0$ there is no $B$ activity. In all early cuts,
$$
            \ell-P\le \epsilon x+3M\,\mathbf1_{y\le6\epsilon}.
$$
The integrated $\epsilon x$ costs at most $.256\epsilon x_0\le I$. This is the only use of $I$ in these remaining paths.

**Middle cuts.** For $.49\le y\le.52$, $v\ge.047$. The common trim $B'$ pays at most $.161 M$ outside it since each row misses at most $\epsilon$. If $g_A\ge\epsilon x/(v-\epsilon)$ the incident live mass in active rows, $\le\epsilon(x+g_A)$, is covered by $v g_A$. The product estimate on $B'$ then gives $\ell\le P+.161M$. Otherwise $R=x+g_A\le1.001x$ with $x>0$. Trim the lowest $g_A$ mass of positive-degree rows as in (T). At a column with current deficit $m$, let $q$ be active mass of internal degree greater than $m$. The possibly live mass outside the enlarged inactive set is at most $(x-q)_+$. For $x/2\le q<x$ the pair-capacity bound gives
$$
                    x-q\le 2m(R-q)/(x+q)<.67m .
$$
For $q<x/2$, the sum of degrees gives $x^2\le Rq+m(R-q)$: no active vertex has degree exceeding $R$. Thus $x^2-Rq=x(x-q)-g_Aq\ge(x-g_A)(x-q)$ and $x-q\le Rm/(x-g_A)<1.01m$. When $q\ge x$ nothing needs to be charged. These are simultaneous bounds for a single choice of enlarged inactive rows. Together with $B'$ they prove $\ell\le P+1.18M$ on the whole middle interval.

**Late cuts.** At $y\ge.52$ we have $x\ge.31$. The two degree-sum trims in (T), §4 depended only on the maximum missing degrees $s,\epsilon$. They therefore apply unchanged and give $\ell\le P+1.44M$ at every such cut. In all three regions an edge with two active endpoints is included in an upper count.

**Payment at the fills.** A fill at radii $x,y$ forfeits at least $\max((a-2s)y,(b-2\epsilon)x)$ of the original mass. Each active column had original degree at least $a-s$ and has at most $s$ live mass, and the other side has the analogous property. It also forfeits at least $(a-2z_0)\sqrt{(y^2-2bz_0)_+}$ using the good columns active within good columns from the excursion proof. For $y\ge.49$ this exceeds $.20$.

Tonelli charges to a single fill the integral of the multipliers of $M$ in the earlier internal events. During the early window the charge is at most $3(\min(x,.005)^2+\min(y,6\epsilon)^2)/2$. For an early fill this is at most $1.5(.005+6\epsilon)\max(x,y)$ and is fully paid. Denote the early bound at the end of its window by $B_1=1.5(.005^2+(6\epsilon)^2)$. A middle fill incurs at most $B_1+1.18(.433^2+.52^2-.49^2)/2<.14$. For a late fill use the actual $A$ radius at the start of the late interval, $x_2\ge.31$. The combined charge is at most
$$
 B_1+1.18(x_2^2+.52^2-.49^2)/2+
           1.44(a^2-x_2^2+b^2-.52^2)/2<.19 .
$$
The right side is maximized at the smallest allowed $x_2$. Thus even the late fill's entire accumulated charge is paid by its one debit. Adding the prefix and fill reward from (T), §1 proves (M). The $2/n$ finite transfer follows by the same disjoint-credit blow-up; maximum missing degrees and the cut proportions are invariant under that blow-up. The constants can be checked without sampling any positive-defect parameter. [Rational replay](verify_patch.py)

**Scope.** The absence of an endpoint-support hypothesis matters when many near-clones miss different sets of neighbors. A small *mean* edit alone does not bound the maximum on either side, even after choosing the best cut of the prescribed size. Positive-density omissions incident to vertices beyond both maximum-degree thresholds, and nonbipartite prefixes without a suitable absorption, require additional arguments. [Multiscale estimates](MULTISCALE_DEFECT.md)
