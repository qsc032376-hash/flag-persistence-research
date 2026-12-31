# H36 · Common neighborhood cuts at every density

Use the definitions, global assumptions and root identity (1) of
[H36](ODD7.md). No proper partition is assumed here.

## 1. The common cut distribution

For each row below let $h\le H$ and $\ell(\tau)=\lambda$.
For almost every live original $xy$ of $H_\tau$ we have
$$
                    m_x+m_y>m=1-1/k,                        \tag{1}
$$
where $m_x$ is the installed degree at $\tau$.

| $k$ | $H$ | $\lambda$ |
|---:|---:|---:|
| 5 | .25 | .018 |
| 7 | .25 | .0075 |
| 9 | .25 | .001 |
| 11 | .21 | .0001 |

Indeed once (1) is proved we obtain the following conclusions.

* Take a single independent vertex label $w$ and cut by membership
  in its installed neighborhood. The endpoints of a live original
  have disjoint installed neighborhoods, so its crossing probability
  is $m_x+m_y$. For **any** nonzero nonnegative integrable edge
  weight on the live graph some such cut crosses more than an
  $m$ fraction of that weight. The distribution works simultaneously
  edge by edge. The chosen deterministic cut need not work for every
  weight.
* Every odd cycle of length $j\le k$ has zero density in $H_\tau$.
  Otherwise nearly every sampled such cycle satisfies (1) on every
  edge. For that cycle a random cut as above would cross in
  expectation strictly over $jm\ge j-1$ edges, impossible. Cycles
  at later times are also excluded.
* In any finite iid sample, almost surely the price-slot conflicts
  [of Round VI](../round-6/DEATH_RANK_DUAL.md) on sampled triples
  opposed by these live originals cannot have an odd closed walk of
  length at most $k$. Track two tokens occupying the two labels of
  the current suffix pair. Each step preserves one label and moves
  the other along a live original. If the tokens return separately
  then one token walked a closed walk of odd length. If they are
  interchanged concatenate the two walks. Either outcome requires
  an odd cycle of at most the stated length in the live sample.
  This control on short walks makes no assertion of exact duality
  beyond the bipartite case in [§5](ODD7.md).

## 2. Two roots with a cap on their installed degree sum

Suppose (1) fails on a positive mass of live originals. Fix a
typical such original $xy$, with independent neighborhoods
$A=N_x,B=N_y$ of masses $a\le b$. They are disjoint up to null
sets. The extra contacts $E_x=U_x\setminus A$ and
$E_y=U_y\setminus B$ before the common cut are disjoint and
outside $A\cup B$, modulo null sets. The fixed cut has no
positive conditional contact atom for almost every root by
Fubini. Put $p=|E_x|,\ q=|E_y|,\ E=m-a-b$. Thus $p+q\le E$.

We will prove, with $t=.538$, $c=t(1+t/2)$, and
$$
 \Psi(a,E)=
 \begin{cases}
 \displaystyle\frac{t[12a^2-12taE+t^2(4+t)E^2]}{24(1+t)}
                          &cE\le a,\\
 0                        &cE>a ,
 \end{cases}
$$
that every such pair must satisfy
$$
 8C\le (a+b)/2+HE+(2-m)\lambda
            -(a^3+b^3)/3-a^2 b/2-E\Psi(a,E).              \tag{2}
$$
This adapts the [two-clock debits in §§4 and 6](../round-6/ZERO_DEFECT.md)
to arbitrary degrees and arbitrary residual mass. In particular
we need the cap on *installed* degree, so the divisor for the
shared slack will be $E$, potentially much smaller than $1-a-b$.

For the original spokes of $x$ start with rate $a$ over suffix
mass $S$. Let $z_A(s),z_B(s)$ be installed unordered masses within
$A,B$ at time $s$. They are absolutely continuous and increase
from zero to $a^2/2,b^2/2$. Installed internal pairs of $A$ have
both ends among dead spokes at $x$, by the triangle constraints.
Hence $P_x(s)\le a-\sqrt{2z_A(s)}$. On this internal clock debit
$$
 \int(a-P_x)\,dz_A=a^3/3+G_x,\qquad
 G_x=\int(a-P_x-\sqrt{2z_A})\,dz_A\ge0.
$$
Apply the same rule with $B,y$. On each root's **other** internal
clock the combined additional debit is at least
$$
 \int\sqrt{2z_A}\,dz_B+\int\sqrt{2z_B}\,dz_A
   \ \ge\ \frac2b\int d(z_A z_B)=a^2 b/2,
$$
using $\sqrt{2z_i}\ge 2z_i/b$ for both and $b>0$.
The two equations price distinct root roles.

There is a third source. On the $A\times E_x$ suffix events
in the $x$ equation the debit is at least
$\int_{E_x} P_x(b_{xw})^2/2\,dw$. In detail let $J(s)$ be the
cumulative **suffix** mass on this rectangle, $n=J(S)$, and
$\mu$ the pushforward of $A$ by $D_{xv}$. It may have atoms.
For each $s>0$, if $D_{xv}\ge s$ and $b_{xw}<s$ then $b_{vw}\ge s$
for almost every such pair. These pairs must be suffix events.
The continuous clock $J$ gives
$$
 n-J(s)\ge\mu([s,S])|\{w\in E_x:b_{xw}<s\}|.
$$
Consequently the debit $\int(a-P_x)\,dJ=\int(n-J)\,d\mu$ has the
claimed lower bound by Tonelli. For a fixed $w$ count two spoke
deaths strictly after $b_{xw}$ in one weak order, including ties.
This rectangle is disjoint from both internal clocks. Apply the
same argument separately at $y$.

## 3. Exact minimization of the per-contact charge

For $E>0$, allocate $G_x/E$ per unit of $E_x$ and $G_y/E$ per
unit of $E_y$. Neither allocation exceeds the respective slack.
For $w\in E_x$ write $s=b_{xw}$, $z=\sqrt{2s}$ and $u=P_x(s)$.
Since $z_A(s)\le s$ and $P_x$ cannot increase,
$$
 G_x\ge\int_s^{\max(s,(a-u)^2/2)}(a-u-\sqrt{2v})\,dv
       =r^2(r+3z)/6,\qquad r=(a-u-z)_+.
$$
This uses the future part of the internal clock after it has
reached mass $s$ if the interval has positive length.
The contact itself gets rate $\ell(s)\le h-ts$ by the
every-cut reconstruction. Adding this saving to the rectangle
and allocated internal debit gives a per-contact debit from
baseline $h$ of at least
$$
          tz^2/2+u^2/2+\frac{r^3+3zr^2}{6E}.               \tag{3}
$$
No term involving the other internal clock is used here.

One may restrict to $u+z\le a$ when minimizing, by decreasing
coordinates to remove excess. For fixed $r\in[0,a]$ put
$u=a-r-z$. The minimizing $z$ is
$$
 z_*=\frac{(a-r-r^2/(2E))_+}{1+t}.
$$
On the positive branch the reduced derivative in $r$ is
$z_*(r/E-t)$. When $z_*=0$ it is $r^2/(2E)-(a-r)\ge0$.
Thus when $a\ge cE$ the minimum occurs at $r=tE$ and is
$\Psi(a,E)$ by substitution. Otherwise we retain zero.
The resulting lower bound increases weakly with $a$ at fixed $E$,
so $y$ can be charged the same lower bound. At $E=0$ there are
no such contacts. On both branches $\Psi\le ta^2/(2(1+t))<.175$,
using $r=0$ as a trial and $a\le1$.

Combining both root equalities now gives
$$
 8C\le(a+b)/2-(a^3+b^3)/3-a^2 b/2
       +(p+q)(h-\Psi)+(2-a-b-p-q)\lambda .
$$
In each table row $H-\lambda>.175$. Replacing $h$ by $H$ and
$p+q$ by $E$ therefore proves (2), including the case $E=0$.

## 4. Continuous certificate

For each row [the rational checker](odd7.py) proves that $8B_-$
minus the right side of (2) is strictly positive over the closed
triangle $0\le a\le b,\ E=m-a-b\ge0$. Its vertices in $(a,b,E)$
are $(0,0,m),(0,m,0),(m/2,m/2,0)$. The line $a=cE$ joins the
second vertex to $(c,c,1)m/(1+2c)$. On the two resulting closed
triangles we check the appropriate cubic polynomial, checking
both limits on the common boundary. The function `polar` is
symmetric, affine in each of its three arguments separately
and equals the polynomial on the diagonal. On each subtriangle
its values on triples of vertices therefore bound the polynomial
from below by their minimum, by expanding in barycentric
coordinates. A failed test splits at the three edge midpoints,
retaining all boundary points. The [receipt](certificates/odd7.log)
records the number of certified leaves and minimum coefficient
rounded down at scale $10^{15}$. Thus (2) contradicts $C>B_-$.
This proof uses one actual clock throughout and integrates against
the full spoke death measure. No step replaces singular continuous
mass by the integral of a derivative.

## 5. One moving leg on the full terminal death measure

There is also a time-local consequence. Call a dying original a
**single-leg** death if for every $\epsilon>0$ a positive mass of
third labels have one leg strictly before its deadline and the
other in $[D,D+\epsilon)$. Allow either endpoint to provide the
later leg. The tests are measurable, using $\epsilon=1/n$.
Let $\gamma$ be the pushforward of unordered original mass by $D$.
For $\gamma$-almost every time in the chosen tail, the conditional
fraction of single-leg deaths is at least

| temporal hypothesis | lower fraction |
|---|---:|
| A in [H36](ODD7.md), any tabulated tail | $1/2$ |
| B, $k=5$ | $3/8$ |
| B, $k=7$ | $5/12$ |
| B, $k=9$ | $7/16$ |
| B, $k=11$ with its density cap | $9/20$ |

This includes the singular component of $\gamma$. To see it,
fix a cut on the vertex space. Divide *all* suffix events into
two classes, internal and crossing for this cut. Use the
[Round VI full-measure window theorem](../round-6/SINGULAR_CLOCK.md)
for this fixed partition. For each event class $i$, let $c_i$ be
the fraction at a death time admitting witnesses at arbitrarily
small scales using only that class for the legs not strictly
earlier. In precise terms use $C_0(R_i)$ of that theorem.
The result there gives
$$
 1\le c_1+c_2+(24/25)|c_1-c_2|\le 2\max(c_1,c_2)
$$
on the full death measure. On a **crossed original**, the two
incident witness legs have opposite cut types. Thus $C_0(R_i)$
on crossed originals implies a single-leg death. At almost every
death time the fraction both crossed and failing the single-leg
test is therefore at most $1/2$. The fixed proper cut of A
proves the first row.

In B integrate this assertion over the cuts given by $w$ in §1.
Equivalently restrict deaths to any Borel set of terminal times.
For each cut, at most half the death mass there is both crossed
and failing. For each failing original outside a null set the
cut crosses with probability greater than $m$. Tonelli bounds
the failing mass on that Borel set by $1/(2m)$ times its total
death mass. This gives the other four rows by conditional
expectation, without choosing clock-dependent representatives of
the contact vectors. The table bounds the presence of arbitrarily
near witness legs. It need not produce an actual witness at the
essential infimum or imply absolute continuity of $\gamma$.
