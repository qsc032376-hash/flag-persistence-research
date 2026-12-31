# H21, route 5 · Joint restrictions on four-label comparisons

Here $q$ is the designated score with unit population. All upper
bounds hold for every chronological suffix. $J$ consists of credits
involving one or more external labels. We first evaluate the marginal
four-label bound exactly and then remove part of it by a joint argument.
The second argument uses the order of internal insertions common to
several four-sets.

## Marginal cap

For a four-set $U$ let $m$ be the number of its three perfect matchings
containing at least one original. The static cap in Round III equals
$$
 G_4(U)=m-2\,{\bf1}_{H[U]=K_{1,3}} .
$$
There is at most one credit per matching, earned by its earlier edge.
If $m=3$, originals selected from the three different matchings must
intersect pairwise, so form a triangle or a star. Triangle-freeness
forces a star without any further originals. The first inserted leaf
pair kills two spokes before their complementary insertions, leaving
at most one success. The rank calculation in L31 also checks that this
cap is attained separately for each of the 41 labelled triangle-free
patterns on four vertices. Attainment for different sets need not
use the same order.

On a domain of mass $c$ write $f$ for the internal original degree
in whole-population units and $h=\int f/2$. The integrated marginal cap is
$$
 U(c)=c^2 h/2-h^2/2-\tfrac13\int f^3 .
$$
Indeed the three matching indicators integrate on ordered quadruples
to $3(4hc^2-4h^2)$ by independence of the disjoint pairs. The star
indicator integrates to $4\int f^3$. Divide by $24$. Comparisons on
fewer than four labels vanish in the normalized limit. In particular
$J\le U(1)-U(c)$ by summing only the caps on sets meeting $E$.

For the requested classes $A_0,X,U,Y,V$ of masses
$.010,.022,.438,.022,.508$, the only missing cross bands are
$XV,UY,UV$ with masses $.00374,.00374,.00152$. Assume each band has
constant row and column integrals within its rectangle, with arbitrary
internal geometry. The exact table [four_labels.csv](light_checks/four_labels.csv)
lists all 70 unordered type multisets. The measure of a multiset
with multiplicities $r_i$ is $\prod_i (m_i^{r_i}/r_i!)$ with the factorial
taken for each class. The conditional cap is zero on one side only.
For a $1+3$ split, let $p,q,r$ be the three original block densities
incident with the singleton. Its cap averages to $p+q+r-2pqr$ by
conditional independence given the singleton and constant class degrees.
For a $2+2$ split add $p+q-pq$ for each matching of cross pairs with
densities $p,q$. These are integrations over independently sampled
labels, with no independence assumption on overlaps of two neighborhoods.

## An order-dependent discount for one external label

Fix $x$ on one side of a bipartite graph. Its same-side ordinary set has
mass $u$, and the opposite ordinary set $B$ has mass $v$. In $B$ write
$N,H_0$ for its original neighbors and holes, of masses $\theta,m$.
Let $\delta_s$ bound omissions from each same-side ordinary label into
$B$ and $\delta_o$ bound omissions in the other direction. Assume
$u>3\delta_o$ and $m>2\delta_s$. Define
$$
 S_*=\theta v^2/2-\theta^3/3,\quad
 p=(1-3\delta_o/u)^2,\quad
 p u^2(m-2\delta_s)\ge S_*,\qquad p u^2\ge\theta^2+\theta m/2.       \tag{1}
$$

**Claim.** Within the four-set bound for comparisons supported on
$x$ and three ordinary labels, subtract the entire $S_*$, per unit
of $x$ mass. This holds independently in both orientations. It is a
bound on the sum, allowing positive actual successes centered at $x$.

**Proof.** The sets with all three other labels in $B$ have integrated
cap $S_*$ by summing the spokes and deducting twice the full stars.
Let $S$ be their actual credits. It suffices to find at least $S$
unused cap among sets $x,a,a',b$ with $a,a'$ distinct ordinary labels
on the side of $x$ and $b\in B$.

Fix $a,a'$ and call a label of $B$ good if originally adjacent to
both. Write $S_g$ for the part of $S$ on triples entirely good.
Let $D_{aa'}$ be the integrated unused cap over the good $b$ on
$x,a,a',b$. We prove
$$
                    S_g\le p u^2 D_{aa'}/2.                          \tag{2}
$$
Consider the first installation among $aa',xa,xa'$.

* If $aa'$ is first, every good $b\in H_0$ loses both possible
  credits. The spokes to $a,a'$ die at $aa'$ at the latest, before
  the two complementary $x$-edges. Hence $D_{aa'}\ge2(m-2\delta_s)$,
  proving (2) by $S_g\le S_*$.
* Otherwise suppose $xa$ comes first, at time $\tau$ (exchange
  $a,a'$ if necessary). Mark the endpoints of pairs **inside the
  good portion of $B$** installed before $\tau$. Let their masses
  in $N,H_0$ be $\alpha,\beta$. At a marked $b$ both ordinary spokes
  are dead before $\tau$ since a good witness is available. Also
  any original $xb$ dies by $\tau$ via $a$, strictly before $aa'$.
  Thus marked $b$ in $N$ loses its full cap one, and marked $b$
  in $H_0$ loses two. This gives $D_{aa'}\ge\alpha+2\beta$.
  Every good spoke $xb$ dies by $\tau$. A success counted by $S_g$
  therefore uses an earlier pair of marked endpoints. Counting
  the tested spoke and the two unordered endpoints gives
  $$
    S_g\le\theta(\alpha+\beta)^2/2
       \le \theta^2\alpha/2+(\theta^2+\theta m/2)\beta .
  $$
  The last inequality uses $\alpha\le\theta,\ \beta\le m$.
  This proves (2).

Average over two independent same-side ordinary labels with normalized
measure. Each triple in $S$ has at least $u-3\delta_o$ common original
neighbors there, so $\mathbb E S_g\ge p S$. On the other side
$u^2\mathbb E D_{aa'}/2$ is the available unused cap counted on
**unordered** ordinary pairs. Cancel $p>0$ in (2). This shows the
claimed saving. Every comparison charged has exactly one external
label, and a unique unordered ordinary pair on that label's side.
No credit on the core alone, nor any loss $L$, is used here.

## Five-class evaluation and limiting conventions

For $C=A_0\cup U\cup V$ use $(u,v)=(.448,.508)$ for $X$, the reversed
pair for $Y$. In both cases $m=.17$. Use
$(\delta_s,\delta_o)=(.00152/.438,.00152/.508)$ and its reverse.
The replay proves both strict inequalities in (1) in both orientations.
The saving is
$$
 .022\,(11527997+7776077)/375000000=106172407/93750000000.
$$
The marginal $J$ cap is $1138561643907710539/116034445350000000000$.
After the saving, the resulting bound is
$$
 J-L\le J\le5035759880460181631/580172226750000000000.
$$
This can be added to any valid bound on $c^4Q_C$. Using only marginal
caps for the core gives
$30355297711071533311/580172226750000000000$ for $q$, which by itself
does not separate the construction from the benchmark. The discount
is an alternative to any other charge on the same comparisons.

For finite labelled orders use counting measure divided by $n$ in the
proof. For each ordered $a,a'$ pair take zero on both sides of (2) when
$a=a'$. The lower probability $p$ becomes at least $p-1/(un)$ after
discarding the diagonal. The upper mass bound $S_*$ holds up to
$O(1/n)$ from repeated labels, uniformly in the order. The strict
slack in (1) absorbs these vanishing errors. Equivalently, take the
limit in the averaged inequality. Non-disjoint comparisons contribute
at most $O(n^3)$ counts in total. In the five-class marked limit, sample
independent labels with the classes and the given order marks. Conditional
on one vertex, each class degree concentrates around its prescribed
integral by independence of the other labels and their incident pair
marks. Hoeffding and the union bound give simultaneous error $o(1)$
in probability. The same holds for masses. Uniformity over orders at
each finite size therefore gives the displayed bounds for the marked
limit. In a sampled restriction, deleting witnesses can only increase
successes on a given comparison, so the upper bound transfers also
by expectation for the original marked order. A realization with only
the three total hole masses and no control of class degrees need not
satisfy these hypotheses.
