# Live cross degrees and the variance of omissions

**Theorem.** For triangle-free designated prefixes with an independent
set of limiting mass at least $5/8$ and limiting one-edge triple mass
$\sigma\ge 1/32$, every order satisfies
$$
 \limsup q_n \le \frac{43698621849550941}{10^{18}}.
$$
This proves strict separation on **global row 15**. Indeed its maximum
degree $p$ lies in $[5/16,3/8]$ or $[5/8,11/16]$. If $h\ge .192$,
then $p\ge2h>3/8$, so the pivot neighborhood furnishes the requisite
independent set. Below that density we use a static bound requiring no
independent set. The hypotheses use the closed intervals, including
the lower endpoint $\sigma=1/32$. See the
[chart and degree identities](../../e6-final/structural/README.md).

## An estimate for either side of any fixed cut

Use the [labelled history and units of the level proof](../cover/README.md).
Fix the cut for the entire history. Keep the original graph, current
graph $J$, both internal insertion lists and their nested endpoint
sets. No list or endpoint set changes without an insertion on its
side. Write $h$ for original edge mass, $T$ for present edge mass,
$L$ for live original mass and $M$ for the current missing cross
mass. A live edge is an original in no present triangle. All estimates
below apply to every single state after the prefix, including its end.

Fix one side of mass $m\in(0,1)$, and write $z=m(1-m)$. Let $\iota,e$
be the original and current internal edge masses on this side. For its
vertices let $f$ be the total original degree, $j$ the internal original
degree, $g$ the live original cross degree, and $r$ the current missing
cross degree. All vertex integrals in this section range over this side,
with vertex weights $1/n$. Thus $\int r=M$, $\int j=2\iota$. Put
$$
 c=\frac1m\int f,\quad V=\int(f-c)^2,\quad
 R=\sqrt{mV}/2,\qquad Q^2=m\int r^2-M^2,\quad Q\ge0 .
$$
For $c>0$ we claim
$$
 e\le \frac{(h-L+2\iota+M+R)^2/2+Q^2}{c^2},                 \tag{1}
$$
$$
 Q\le R+\sqrt{R^2+M(z-mc-M)+2z\iota}.                      \tag{2}
$$

To see (1), put $W=(c-g+r)_+$. For each current internal edge $uv$,
every live cross neighbor of $u$ must be missing at $v$. Therefore
$g_u\le r_v$ and $g_v\le r_u$. If $|r_u-r_v|\le c$, multiply
$W_u\ge c+r_u-r_v$ and $W_v\ge c+r_v-r_u$. For larger differences
nonnegativity suffices. In both cases
$$
 c^2\le W_u W_v+(r_u-r_v)^2.
$$
Sum over these unordered edges, then enlarge to all ordered pairs
including the diagonal and divide by two. This gives
$$
 c^2 e \le \tfrac12\left(\int W\right)^2
       +\tfrac12\iint(r_u-r_v)^2
 = \tfrac12\left(\int W\right)^2+Q^2.
$$
Now $W\le f-g+r+(c-f)_+$ since $f\ge g$. The integral of $f-g$
counts dead original cross edges once and all internal originals on
this side twice, so it is at most $h-L+2\iota$. The remaining
positive part integrates to $\tfrac12\int |c-f|\le R$, proving (1).

For (2), every original cross edge remains present, so
$r\le 1-m-f+j$. Multiply by $r$ and integrate. Since $r\le1-m$,
$$
 \begin{aligned}
 Q^2 &\le M(z-mc-M)+2z\iota
         +m\int(r-M/m)(c-f)\\
     &\le M(z-mc-M)+2z\iota+2RQ .
 \end{aligned}
$$
The last step is Cauchy–Schwarz. Completing the square proves (2).

## A single variance budget for the two sides

Choose a subset of the independent set with limiting mass $a=5/8$.
Call it $A$ and its complement $B$, with $b=3/8$, $z=ab=15/64$.
Write $i$ for original mass inside $B$. In the limit,
$$
 ac_A=h-i,\qquad bc_B=h+i,\qquad V_A+V_B
 \le v(h,i):=h-1/32-(h-i)^2/a-(h+i)^2/b .
$$
Indeed, summing $1-f(u)-f(v)$ over original edges counts exactly
the one-edge triples because the graph is triangle-free. This gives
$\int_{A\cup B} f^2=h-\sigma$. Equations (1)–(2) hold on the finite
cuts with their actual masses. Taking a subsequence at any last state
of a fixed live level strictly below limiting $h$ gives the limiting
inequalities by continuity wherever $c_A,c_B>0$.

The static upper $1/48+\pi/128-(1/4-h)^2/2$ suffices at $h\le .192$.
For $h\ge .192$ and $i\ge0$, $v$ is decreasing in both variables since
$$
 v_h=1-2h/z-2i(1/b-1/a)<0,\qquad
 v_i=-2h(1/b-1/a)-2i/z<0 .
$$
The checker verifies $v(.1975,0)<0$ and $v(.192,.010)<0$.
Hence both side means are positive and we need only
$$
 .192\le h\le .1975,\quad 0\le i\le .010,\quad
 0\le M\le z-h+i,\qquad T=z-M+e_A+e_B.
$$
The current $M$ is common to both sides. The bounds use the same
dead-cross count on each side only as a separate necessary condition
on each internal mass. They do not deduct two losses from the score.

## Exact replay

Run with Python 3.10 or later and its standard library.

~~~sh
python3 -BS verify.py | diff - replay.log
~~~

The [checker](verify.py) uses $S=10^6$. The first two columns of
the [transcript](replay.log) are integers in units $S^{-1}$.
Use closed bins $[h_0,H],[i_0,I],[M_0,N]$ of widths at most
$.0005,.00025,.0005$, respectively. Clip the last omission bin at
$z-h_0+I$. Round $v(h_0,i_0)$ up by rounding both subtracted terms
down at scale $S^2$, and discard a negative result. Call the remaining
upper $\bar v$. Cover the variance simplex by the four rectangles
$$
 V_A\le (j+1)\bar v/4,\qquad V_B\le (4-j)\bar v/4,
 \qquad 0\le j\le3
$$
with integer $j$. For $\bar v>0$, take the bin containing
$V_A/\bar v$ on $[0,1]$. For $\bar v=0$ all rectangles suffice.

On each side round its variance upper up at scale $S^2$.
Use $C=h_0-I$ on $A$, $C=h_0+i_0$ on $B$ as lower bounds on
$mc$. Round $C/m$ down at scale $S$. Round $R$ up by taking
the integer square root of its squared upper in units $S^{-2}$
(rounded up), then adding one. In (2) use this enlarged $R$,
$N\max(0,z-C-M_0)$ and $\iota=0,I$ respectively on $A,B$.
Round the square root up by the same rule. For a live level lower
bound $\lambda$, use $H-\lambda$, $N$ and these rounded quantities
in (1). Round each resulting internal mass upper up in units $S^{-1}$.
Add $z-M_0$ and take the largest upper over all boxes at this density
interval. Every actual last time at level at least $\lambda$ satisfies
this bound. No history is constructed by joining optimizing states.

Use the [static inverse and level integral](../cover/README.md),
with $u_j=1+j/500$ for $0\le j\le300$. On a strip
$[\lambda_-,\lambda_+]=[E(u_{j+1}),E(u_j)]$ the static inverse time
is at least $T(u_j)$. Start from $1/48+\pi/128-(1/4-H)^2/2$.
For $\lambda_+\le h_0$ and $\lambda_-\ge .14$, use
$\lambda=\lfloor S\lambda_-\rfloor/S$ and debit the width times
the positive part of $T(u_j)$ minus the computed time upper.
For $\lambda_-\ge H$, debit the width times $T(u_j)-1/4$.
The strips are disjoint up to endpoints. All other levels keep their
static comparison. Round each total debit down and the starting
bound up at scale $10^{18}$, using the same Machin upper for $\pi$
as the level proof. These roundings are included in the reported
bound. There is no window sampling error. The largest upper occurs
on $[.194,.1945]$. No conclusion is drawn here for lower $\sigma$.
