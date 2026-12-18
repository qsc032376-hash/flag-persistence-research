# Contact accounting with five-percent caps

**Theorem.** Suppose a triangle-free designated prefix has a cut
$A,B$ with masses $.42\le a\le .5$ and $b=1-a$. Almost every vertex
misses at most $K=1/20$ of its opposite side. In unordered units write
$z=ab$, $\kappa$ for the missing fraction of the crossing rectangle,
$D=z\kappa$, $h=z-D$ and $S=a^2+b^2$. All originals cross since
two vertices on either side share an opposite original neighbor.
For **every** suffix in the limiting model,
$$
 q\le F(a)-D^2/2-\frac{D^3}{6a^2}.                              \tag{1}
$$
Here $F$ is the optimized complete biclique coefficient. Use
$q=q_n-h/(2n^2)$ for a finite graph on the specified integral cut
with post-insertion credits. The limiting version permits arbitrary
correlations of omissions, contacts and time, and no lower bound
on individual positive kernel weights. The degree cap here counts
the actual weighted omissions. A [support-only variant](#5-mixed-supports-and-early-contact-rates)
allows unrestricted weighted missing degrees and up to .05 additional
mean omission inside the capped support.

This builds on the [two-percent argument of PR 17](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/support/MAX_HOLE_2_PERCENT.md),
its [early cubic debit](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/support/MIXED_SUPPORT.md),
the [pooled clock identity](../ranks/README.md) and the
[two-trim price](../../e6-chain/tail/README.md). The new allocation
uses the loss from splitting a pooled block on the **opposite**
clock, a separate integral of priority inversions, and the
integrated trim price on the lagging part of the path and a fixed trim bound on the leading tail. The
bounds are sufficient in this range without an assumption of
fill-first optimality.

## 1. Actual clocks and two distinct sources of order loss

Use probability measure on each side separately. Installed internal
masses in whole-graph units are $a^2x^2/2,b^2y^2/2$ with $0\le x,y\le1$.
Throughout the order retain each side's actual internal pairs, their
endpoint union, and all fills. The unions are nested. Between two
column insertions, for example, row insertions and fills cannot change
the column union. Write $U=1-x,V=1-y,P=UV$ and
$dT=a^2x\,dx+b^2y\,dy$. Divide crossing masses by $z$ and write
$\ell$ for live originals, $M$ for current holes, and
$W=1-\kappa-\ell$ for dead originals. In a finite insertion
interpolate its one clock and use the post-state for all counts.
Actual internal masses are then at least the interpolated masses.
Finish both radii to 1 by appending zero-credit increments after
all fills. On these appended slots set $\ell=0$ and use
$\ell-P\le0$ directly, independent of endpoint activity.
Prefix credit and the provisional full $h$ per fill
give $z^2/2-D^2/2$ after subtracting the finite self correction.
Thus
$$
 q\le F(a)-D^2/2+z\left[
     \int(\ell-P)\,dT-I-z\int W\,d(-M)\right],
 \qquad I=\frac{F(a)-z^2/2}{z}-\int P\,dT.                       \tag{2}
$$

For clarity, put $p_a(u)=a^2u(1-u)$ and $\pi_a=3a^2/16$ on
$[0,3/4]$, $\pi_a=p_a$ thereafter. Define
$$
 H_a(x)=\int_0^x(\pi_a-p_a)=a^2x(3/4-x)_+^2/3
$$
and analogously on $B$. Then $I$ equals
$$
 \int H_b(y)\,dx+\int H_a(x)\,dy+
 \int J_A^\to(x,y)\,dx+\int J_B^\to(x,y)\,dy,                  \tag{3}
$$
where
$$
 J_A^\to=\int_y^1(\pi_b(v)-\pi_a(x))_+\,dv,\qquad
 J_B^\to=\int_x^1(\pi_a(u)-\pi_b(y))_+\,du .
$$
Indeed each pair of ranks contributes the earlier rank's $p$.
Replacing by $\pi$ adds the $H$ terms by integrating the earlier
opposite ranks, which form a prefix. Replacing the resulting value
by the larger $\pi$ adds the $J^\to$ terms, now assigning each
inverted pair to the **earlier** rank. This is the same total
inversion price as [ranks (4)](../ranks/README.md), where it was
assigned to the later rank. Descending merge of the $\pi$ functions
with the initial pools intact attains the maximum, giving (3).
The curve itself has product area zero, including flat intervals.
In these formulas $p_a$ uses the relative rank $x$, while the
linked identity uses the whole-space rank $ax$. The outer factor
$z$ in (2) is the Jacobian for the rank rectangle.

At a marked limit use internal conditional pair probabilities and
positive internal degree for the endpoint unions. On a window of
unchanged internal clock the corresponding increasing pair kernels
agree almost everywhere by equality of their integrals. An original
with credit past a given time and two present witnesses have joint
probability zero on almost every triple. Conditional independence
of pair marks implies each exclusion of a witness used below.
Fubini gives these inequalities at almost every time. The clocks
for fills and internal pair masses are absolutely continuous by
uniform total birth time. Their square root radii are absolutely
continuous as well, by monotonicity and integrating the square root
derivative away from zero, then passing down to zero. Death tags
below the prefix end may first be raised to it by triangle-freeness.
Integrate against the actual clock derivatives. This proves the same
upper for every marked realization, hence also for finite sequences
approaching a kernel satisfying the stated assumptions by the
[marked representation](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).

## 2. A central bound with an ordered allocation

Write $\alpha=x+t$, $\beta=y+s$ for active fractions on $A,B$,
where capacity gives $0\le t\le U$, $0\le s\le V$. An active row
can have live fraction at most $K$, since each internal neighbor
misses all its live columns. A strong row, having internal degree
strictly greater than $K$, has none, since each live column would
miss more than $K$ of the rows. Denote by $w,v$ the strong and
weak active row fractions. Thus $w+v=x+t$. Counting the strong
square, all weak incidences and the weak-to-strong incidences once
again gives
$$
 x^2\le w^2+(K+\min(w,K))v .                                   \tag{4}
$$
Also, at every fill, the original incidence of each active row is
at least $1-K$ and at most $K$ is still live. The same holds on
columns. Taking the larger of the two death bounds gives
$$
 W\ge(1-2K)\max(x,y)=.90\max(x,y).                             \tag{5}
$$

For $x\ge.15$ we have $v\le c(x)t$ where $c$ takes the values
$2,1.7,1.25,1.15$ on the intervals with respective left endpoints
$.15,.2,.5,.8$ through 1. If $w\ge x$ this is immediate. Otherwise
put $p=K+\min(w,K)$, so $x-w\le pv/(x+w)$. For $x\ge K$ the ratio
$p/(x+w)$ is maximized at $w=K$, giving $2K/(x+K)$ as an upper.
Use $v=t+(x-w)$. These estimates also give $v\le1.5t$ when
$x\ge.25$.

Let $L_A$ be live mass on active rows in cross units. For any $x$
one has
$$
 L_A\le 2Kt+M .                                                \tag{6}
$$
Indeed let $d(u)$ be active row $u$'s internal degree, $l(u)$
its live degree. In $\alpha L_A$, the terms $(\alpha-d(u))l(u)$
integrate to at most $K(\alpha^2-x^2)$. For the $d(u)l(u)$
terms, at each column every live row has all internal neighbors
among its holes, hence degree at most the column's missing mass.
At most $\alpha$ rows contribute, giving at most $\alpha M$
after integration. Divide by $\alpha$ if positive. This is the
only charge to current holes in (6).

Two further bounds will be useful. First, suppose $y\ge.8$ and
$x\le.5$. Put $r=(x-w)_+\le x$. Assign originals active at both
ends to columns. Using $v\le t+r$ gives
$$
 \ell\le(U-t)(V-s)+v\min(K,V-s)+1.15Ks\le P+Kr,                \tag{7}
$$
since $U\ge.5$. Second, select the $1-y$ fraction of lowest-degree
columns, splitting ties if necessary. The [two-trim argument
(4)](../../e6-chain/tail/README.md) bounds total live mass outside
this selection by $C(y)M$ where
$$
 C(u)=\begin{cases}
 2/u-1,&0<u^2\le2K-K^2,\\
 (u-K-\sqrt{u^2-2K+K^2})/K,&u^2>2K-K^2.
 \end{cases}                                                   \tag{8}
$$
The first branch is an upper relaxation of the cited fee.
Indeed at a row with $m\le K$ current holes, live columns are
of internal degree at most $m$. Applying (4) with threshold $m$
and active upper one gives at most $m C(y)$ live mass outside
the selection as derived there. On the selected columns bound
inactive rows by $(U-t)V$ and active rows by $L_A$. Alternatively
also select the $1-x$ lowest-degree rows and count the rectangle.
This gives
$$
 \ell-P\le L_A-tV+C(y)M,\qquad
 \ell-P\le [C(x)+C(y)]M                                       \tag{9}
$$
when the displayed arguments of $C$ are positive. The second
estimate charges a current hole by the **sum** of both prices.
Both selections are state estimates only. $C$ is nonincreasing
on $(0,1]$, with a downward jump at $\sqrt{.0975}$. Its values
at $.5,.8,.85,.90$ are less than $1.19,.28,.20,.13$ respectively.

### The central window

Set $R=.90$. Use the central estimates up to the first time
$\max(x,y)=R$. Any subsequent plateau at $R$ belongs to §3.
Besides the $H$ terms, the only charges required are
$M$ on increments whose own radius is below $.15$, an additional
$.28M$ up to own radius $.2$ when the opposite radius is at least
$.8$, and $.20M$ on increments whose own radius is at least $.85$.

* When both radii are at most $.8$, estimate a **row** increment
  by $L_A\le 2Kt+M{\bf1}_{x<.15}$, from (6) or the bound on $v$.
  Use $L_B\le2Ks+Ky{\bf1}_{y<.15}$, using $v_B\le s+y$ at small
  $y$. Combining the inactive rectangle and the two strips gives
  $\ell-P\le M{\bf1}_{x<.15}+Ky{\bf1}_{y<.15}$.
  Indeed for nonnegative $c,d$,
  $$
   (U-t)(V-s)+K(ct+ds)\le P
            \quad\text{if}\quad K(c/V+d/U)\le1                \tag{10}
  $$
  by the four corners of the rectangle $0\le t\le U,0\le s\le V$.
  Here $c=d=2$ works. For $y\le.2$ the cost $a^2xKy$ fits inside
  $H_b(y)$ since $.58^2 K\le .42^2(.75-.2)^2/3$.
  Transpose on column increments.
* For the other states name the larger radius $y\ge.8$ by symmetry.
  For $x\le.2$ a column increment uses (7), paid by $H_a(x)$.
  A row increment uses the first bound of (9) with (6), giving
  at most $(.28+{\bf1}_{x<.15})M$ as $V\ge2K$ and for
  $x\ge.15$ the stronger estimate $L_A\le2Kt$ holds.
* For $.2\le x\le.85$, use (10) on both increments, with
  $c=c(x),d=1.15$. Taking upper endpoints of $x$ on
  $[.2,.5],[.5,.8],[.8,.85]$ in the denominators and $y\le.90$
  gives respectively $.965,.9125,23/24$ as upper bounds on the
  left side $K(c/V+d/U)$.
* For $.85\le x\le y\le.90$ use the first bound of (9) with
  $L_A\le1.15Kt$ and $V\ge 2K$. This costs at most $.20M$.

At boundaries take either applicable estimate. No inversion price
has been used. Put $Z=\max(x,y)$ at a fill. The cumulative central
charge per unfilled pair is at most
$$
 S\left[\min(Z,.15)^2/2+
    .28(.2)^2{\bf1}_{Z\ge.8}/2+.2(Z^2-.85^2)_+/2\right]
                                                                    \tag{11}
$$
for a central fill. This is at most $.90zZ$ by $S\le.5128$,
$z\ge.2436$, testing $Z<.8$ by $\min(Z,.15)^2\le.15Z$
and $Z\ge.8$ by the value at $R$. The entire central charge
at $R$ is at most $.01312768$.

## 3. After the first radius reaches .90

Call the first side to reach $R$ the column side for this section,
interchanging sides if needed, and allowing a tie. The masses still
lie in $[.42,.58]$. All subsequent increments have $y\ge R$.
Appended slots always have nonpositive excess. If the crossing
occurs there, no real increments remain to be bounded.

### Leading column increments with $x\le.5$

Use (7) and the lower bound
$$
 J_B^\to(x,y)\ge(.75-x)[3a^2/16-b^2 y(1-y)] .
$$
The bracket is at least $.00279$ throughout this region and
$.0055$ for $y\ge.91$. We check that $H_a(x)+J_B^\to$ covers
the cost $b^2yKr$, except when a direct use of (10) already
gives $\ell\le P$.

For $x\le.2$, $H_a(x)\ge b^2Kx$ as above. For $.2\le x\le.25$
the sum is at least
$.0588(.2)(.5)^2+.00279(.5)>.58^2K(.25)$.
For $.25\le x\le.5$ and $y\le.91$ use (10) with $1.5,1.15$
as $.05(1.5/.09+1.15/.5)<1$. For $y\ge.91$ the following upper
bounds on $r$ suffice:
$$
\begin{array}{c|ccc}
 x &[.25,.313]&[.313,.35]&[.35,.5]\\
 r\le &.313&.242&.142
\end{array}
$$
Use $r\le x$ first. For the last two intervals (4) gives
$x^2\le w^2+2K(1-w)$, and $w\le K$
is impossible since in that case the sharper (4) gives
$x^2\le K+(1-K)w\le 2K-K^2=.0975<.313^2$.
Thus $w>K$, so the larger quadratic branch applies, giving
$r\le x-K-\sqrt{x^2-2K+K^2}$, nonincreasing there.
At each right endpoint $u$ the checker verifies
$.0588 u(.75-u)^2+.0055(.75-u)>.58^2 K$ times the listed bound.
The left side decreases on $[.25,.5]$.

### Lagging row increments up to a first threshold

Choose a row of the following table by the **lagging** mass $a$.
At a shared endpoint either works.
$$
 \begin{array}{c|ccc}
 a & \theta & v_0 & G\\\hline
 [.42,.43]&.13&.89&.625\\
 [.43,.45]&.20&.88&.495\\
 [.45,.50]&.25&.87&.410\\
 [.50,.58]&.30&.85&.320
 \end{array}
$$
The cost on row increments with $x\le\theta$ is at most
$a^2K\theta^3/3$ in total by (7). If any such increments occur
after the crossing, all column ranks $y\in[v_0,R]$ occurred
with $x\le\theta$. Let $l,u$ be the endpoints of the mass interval.
Those previously unused inversion rectangles give
$$
 \int_{v_0}^R J_B^\to\,dy\ge
 (.75-\theta)\int_{v_0}^R
       [3l^2/16-(1-l)^2y(1-y)]\,dy > u^2K\theta^3/3 .
$$
These are direct polynomial inequalities checked in each row.
The two uses of $J_B^\to$ are on disjoint column intervals up to
null endpoints. The central charges used $H$ alone from (3).

## 4. All remaining charges stop at each actual fill

Apply the second bound of (9) to the remaining row increments
with $x>\theta$ and column increments with $x>.5$. The table's
$G$ satisfies $\int_\theta^1 x C(x)\,dx<G$. The checker uses
left endpoints for $C$ on intervals of width $.001$, integrating
$x$ exactly and rounding the subtracted radical down. The interval
containing the jump uses its larger left value. Thus the full
charge accumulated by any hole up to a fill at or after the
crossing is at most
$$
 .01312768+a^2(G+.065)+1.32 b^2(1-R^2)/2
 < .181452<.197316\le .90zR .
$$
Take the larger endpoint of this convex expression in $a$ in
each table row. The lagging row integral uses $C(y)<.13$.
The leading column integral uses $C(x)+C(y)<1.32$ and only
$(1-R^2)/2$ of the normalized column clock can remain.

For every rate charged against $M$, interchange the internal
increments and the still-unfilled cross pairs. A pair incurs that
rate only before its own fill, and all its charges together are
bounded by $zW$ at the fill by (5) and the preceding estimates.
Equivalently integrate over the measure of future fills. This
argument applies also to simultaneously advancing limiting clocks
since the total event measure is atomless. No fill debit remains
for another use. This proves that the bracket in (2) is nonpositive.

## 5. Mixed supports and early contact rates

We can relax the hypotheses in the limiting model. Write $G$ for
the weighted prefix and $T_0=\mathbf1_{G>0}$ for its support.
Require the two $K=.05$ caps only on $T_0$. The support is still
triangle-free by nonnegativity of the triangle integral, hence bipartite by the
caps. In crossing units let
$$
 k=\int(1-T_0),\qquad \delta=\int(T_0-G)\le.05,\qquad
 \kappa=k+\delta\le.10.
$$
Individual weighted omissions are unrestricted. For every limiting
order and the full range $.42\le a\le.5$ we will show
$$
 q\le F(a)-D^2/2-.9993\,D^3/(6a^2),
$$
keeping the full factor $1$ in place of $.9993$ under the original
hypotheses and also for the relaxed hypotheses when $k\ge.114\delta$.
The quadratic term uses $D=z\kappa$ including the mixed product.
This extends the [mixed support argument of PR 17](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/support/MIXED_SUPPORT.md).

For the relaxation, work on a common pullback of the given prefix
and the marked realization, so the conditional original probability
is $G$. Keep $\ell$ and $W$ as actual weighted live and dead originals.
Now $M$ counts only remaining holes **outside** $T_0$. Equation (2)
continues to hold as an upper bound after ignoring the nonnegative
death debit at fills within $T_0$. On almost every triple, if one
cross pair has positive live probability and the internal pair has
positive present probability, the other cross pair must have zero
present probability by conditional independence. Such a pair is
outside $T_0$ and its entire mass counts toward $M$. Consequently
(4), (6), (7) and the trims apply with the support caps even when
fills within the support occur late. The change in (5) is
$$
 W\ge(.90Z-\delta)_+,\qquad Z=\max(x,y),
$$
since the weighted original mass on active rows is at least
$(1-K)\alpha-\delta$, and similarly for columns.

When $Z\le.068$, improve (6) to
$$
 L_A\le .88t+5M/156.
$$
Indeed let $M_A$ count remaining outside-support holes on active
rows, so $M_A\le K\alpha$. At a fixed column, active rows with
positive live probability form an independent set for the present
internal row pairs. Its measure is at most $\sqrt{\alpha^2-x^2}$
by the internal mass bound. Each such row has internal degree at
most the column's hole mass among active rows. Thus the degree
part of (6) is at most $\sqrt{\alpha^2-x^2}M_A$. For $\alpha>0$,
$$
 L_A-.88t
 \le -(.88-2K)t+\sqrt{2t/\alpha}\,M_A
 \le \frac{M_A^2}{2\alpha(.88-2K)}
 \le \frac{K M}{2(.88-2K)}=5M/156 .
$$
For $\alpha=0$ the bound is immediate. On row increments use
$L_B\le K(s+y)$ as in §2. Since $.88/V+K/U\le.93/.932<1$,
the corner test gives $\ell-P\le 5M/156+Ky$, with $Ky$ normally
paid by $H_b(y)$. Transpose for column increments.

For each outside-support fill, compare accumulated charges through
its own $Z$ with $zW$.

* At $Z\ge R$ the §4 bill is at most $.181452<.2436(.90R-.05)$.
* For $.8\le Z<R$ use $.01312768<.2436(.90\cdot.8-.05)$.
* For $.068\le Z<.8$ use $S\min(Z,.15)^2/2\le .075 S Z
  <.2436(.90-.05/.068)Z$.
* For $1.114\delta\le Z\le.068$ the improved bill is at most
  $5S Z^2/312\le .2436(.90-1/1.114)Z$.

The only possible unpaid fills have $Z<1.114\delta\le.0557$.
These individual comparisons remain valid if some early increments
use no charge.

## 6. A cubic loss for either first side

Use the following proof for both statements. Under the original
caps take $\delta=0$, $k=\kappa$ as bookkeeping, with **all**
unfilled cross pairs in $M$, and use §§1–4 directly. There are
then no unpaid fills. For the relaxed hypotheses use §5. If
$\kappa=0$ we are done. Otherwise stop at the first time
$$
 Z=Y,\qquad Y=\max(\kappa,1.114\delta)\le.10.
$$
For this initial segment alone name the side reaching $Y$ first
the column side, with radius $y$ and mass $d$. The other side has
radius $x$ and mass $c$. Break ties arbitrarily. Write $u\le Y$
for the terminal $x$. Thus $\{c,d\}=\{a,b\}$. The orientation
in §§3–4 can be different.

Change the charges only through this stop.

* On column increments $y\le\kappa$, use
  $\ell-P\le x+y-\kappa\le u+y-\kappa$. Their integrated
  excess is at most $d^2(u\kappa^2/2-\kappa^3/6)$.
* On row increments use $\ell-P\le x+Y-\kappa$.
  Integration against $c^2 x\,dx$ costs at most
  $c^2[u^3/3+(Y-\kappa)u^2/2]\le.385 c^2 uY^2$,
  since $u\le Y$, $\kappa\ge Y/1.114$ and
  $1/3+(1-1/1.114)/2<.385$.
* Column increments with $\kappa<y\le Y$ occur only in the
  mixed case with $Y=1.114\delta\le.0557$. Use $\ell-P\le
  5M/156+Kx$ from §5. Retain the $5/156$ rate but count the
  $Kx$ term directly at cost at most $K d^2 uY^2/2$.

All split terms through the stop are now available. They give
$$
 \int(H_d(y)\,dx+H_c(x)\,dy)
 \ge \frac{.42^2(.75-.10)^2}{3}\,uY
 \ge \left(\frac{1+K}{2}d^2+.385c^2\right)uY^2.
$$
Indeed $\int(y\,dx+x\,dy)=uY$, and
$.525 d^2+.385(1-d)^2$ is convex in $d$ with maximum at
$.58$ on $[.42,.58]$. Multiplying that endpoint value by $.10$
gives $.0244524<.42^2(.65)^2/3$.
This pays the three positive error terms. The only remaining
positive charge here is the specified rate on holes.

The saved amount is $d^2\kappa^3/6$ in bracket units of (2).
If $d<c$, column ranks up to $Y$ preceded every row rank in
$[u,.75]$ up to null endpoints. The inversion rectangle gives
$$
 Y(.75-u)3(c^2-d^2)/16\ge (c^2-d^2)\kappa^3/6.
$$
Both ranks are at most $.75$, so the rectangle is disjoint from
all tail inversions in either orientation. This pays precisely
the required change of coefficient without assuming a minimum
gap between the side masses. We have saved $b^2\kappa^3/6$
for $b=\max(c,d)$ in either case.

In the mixed case an unpaid fill has accumulated charges only on
column increments from $\kappa$ to $1.114\delta$. With at most $k$
such fills, their total cost is at most
$$
 \frac{5b^2}{156} k\big((1.114\delta)^2-\kappa^2\big)_+/2 .
$$
For $\delta>0$ put $v=k/\delta$. Relative to the saving this costs
at most
$$
 \frac5{52}\frac{v(1.114^2-1-2v-v^2)_+}{(1+v)^3}
 \le \frac5{52}\frac{(1.114^2-1)^2}{8}<.0007 .
$$
Here $v(A-2v)_+\le A^2/8$ for $A=1.114^2-1$ by completing
a square. At $k\ge.114\delta$ the extra interval has zero length.
For $\delta=0$ no unpaid fill exists. Multiplying by $z$ gives
the claimed cubic in both statements since $zb^2\kappa^3=D^3/a^2$.

[Exact scalar checks](fees.py) verify the constants and continuous
integral enclosures. The state inequalities, allocation of the
inversion rectangles and integration over histories are analytical.
