# Directional contact caps and a common potential for both insertion clocks

**Theorem.** Use the designated lifetime conventions and the actual weighted
omission hypotheses of [CONTACT](../contacts/CONTACT.md), allowing cap $k$
on rows in the smaller side $A$ and $l$ on columns in $B$. For all suffix
orders one has
$$
 q\le F(a)-D^2/2-D^3/(6a^2).
$$
Here $a=|A|$, $b=1-a$, $z=ab$, $D=z\kappa$ with $\kappa$ the mean
cross omission. Use the same finite self-credit correction $q=q_n-h/(2n^2)$
on an integral finite cut. The following ranges are closed. Each listed
cap may be decreased independently.

| $k$ | $l$ | $a$ |
|---:|---:|---:|
| .03 | .07 | [.42,.50] |
| .04 | .06 | [.42,.50] |
| .02 | .08 | [.42,.50] |
| .01 | .10 | [.42,.50] |
| .07 | .07 | [.42,.50] |
| .08 | .08 | [.42,.50] |
| .09 | .09 | [.42,.50] |
| .10 | .10 | [.42,.50] |

The last row contains all five requested symmetric trials, including
.055 and .06. Some narrower inputs are also checked separately. No converse is
claimed. The dedicated receipts use the listed orientations. The .10 theorem covers both orientations. We establish
the original payment conclusion with a new allocation.

## Credits and instantaneous bounds

Since both caps are below half, every pair in a side shares opposite
neighbors and triangle-freeness forces all originals across. Use
[CONTACT §1](../contacts/CONTACT.md) equations (2)–(3) unchanged.
It suffices to show
$$
 \int(\ell-P)\,dT\le I+z\int W\,d(-M)-b^2\kappa^3/6.       \tag{A}
$$
Here $x,y$ are the actual internal radii,
$dT=a^2x\,dx+b^2y\,dy$, $U=1-x,V=1-y,P=UV$. In normalized
cross units $M$ counts unfilled pairs, $\ell$ live and $W=1-\kappa-\ell$
dead originals. Write $I$ as the sum of split and inversion integrals
$H_a(x)+J_B^\to(x,y)$ against $dy$ and its transpose against $dx$.
All estimates hold on one labelled history, including the unchanged
opposite endpoint union on a one-clock interval. We use the marked
conditional independence, absolutely continuous clocks, and finite
interpolation with appended zero-credit slots of CONTACT §1. Appended
slots have nonpositive excess and require no active-set estimates.

Let $\alpha=x+t$, $\beta=y+s$ be active fractions. Active rows have
live degree at most $k$, and strong rows (internal degree $>l$)
have none. Denote the strong fraction by $w$, put $r=(x-w)_+$,
and let $L_A$ count lives on active rows. Write
$$
 C_m(x)=
 \begin{cases}
 2/x-1 & 0<x^2\le 2m-m^2,\\
 (x-m-\sqrt{x^2-2m+m^2})/m & x^2>2m-m^2.
 \end{cases}
$$
This nonincreasing upper bound on the [trim price](../../e6-chain/tail/README.md)
uses $2/x-1\ge\max(1/x,(1+\sqrt{1-x^2})/x-1)$ and a
downward jump at the switch. Leave it unavailable at zero.
By CONTACT (4) with threshold $l$,
$x^2\le w^2+(l+\min(w,l))(\alpha-w)$. Thus $r\le x$, and on
$x^2>2l-l^2$ also $r\le lC_l(x)$, since $w\le l$ would give
$x^2\le l+(1-l)w\le2l-l^2$ and the upper quadratic branch
applies otherwise.

Define a strip price $p_A(c)$ by any applicable line below, meaning
$L_A\le ct+p_A(c) M$. Use the least available price.
$$
\begin{array}{c|l}
0 & x>l,\ c\ge k(x+l)/(x-l)\\
1 & c\ge 2k\\
(\theta+1/\theta)/2 & k<c<2k,\quad\theta=c/k-1
\end{array}
$$
For the first line $(l+\min(w,l))/(x+w)\le2l/(x+l)$ when $x>l$.
The count above gives $\alpha-w\le t(x+l)/(x-l)$.
The second line is CONTACT (6), using the active live cap $k$ and
current column omissions in the degree integral.

For the last line take $j=x/\alpha$ for $\alpha>0$.
Before rounding $(\alpha+x)/\alpha$ up to two in CONTACT (6),
we have
$$
 L_A\le k(1+j)t+M.
$$
Indeed the internal nonincidence term in $\alpha L_A$ costs
at most $k(\alpha^2-x^2)$ and the degree term at most $\alpha M$.
This suffices when $j\le\theta$, including zero. For $j>\theta$
normalize the active rows to mass one. Their internal radius
is at least $j$. Select the $1-j$ fraction of lowest internal
degree among those rows, splitting ties if needed. Their total
live mass in the original row units is at most $kt$ by the active
cap. On the remaining rows apply the trim estimate to this
normalized space, at each column. For clarity, with normalized
missing degree $m$, every row supporting a live original has
normalized internal degree at most $m$. The estimate from
[the trim proof](../../e6-chain/tail/README.md) is at most
$(2/j-1)m$, even for unrestricted $0\le m\le1$. Indeed for
$j<1$ one can take a cap below one but at least
$1-\sqrt{1-j^2}$ and $m$ whenever $m<1$. For $m=1$ the
bound is trivial and for $j=1$ all degrees equal one.
Rescaling and integrating gives
$L_A\le kt+(2/j-1)M$. Give the first estimate weight
$\theta/j$ and the latter the remaining weight. The $t$ coefficient
is $k(1+\theta)=c$. The price of $M$ is at most
$$
 1+2(1/j-1)(1-\theta/j)
 \le 1+(1-\theta)^2/(2\theta)=(\theta+1/\theta)/2
$$
by maximizing the concave quadratic in $1/j$. The empty
active set costs zero. One may always use the weaker price
$(c+k)/(c-k)$ for $c>k$, as in the separate three-clock test.
The same reasoning works on finite
blocks using post-state counts and the interpolated lower radius.

Write $X=C_l(x),Y=C_k(y)$. The rate $f$ below satisfies $\ell-P\le fM$,
with unavailable options discarded.
$$
 f=\min\{X+Y,\ Y+p_A(V),\ X+p_B(U),\ p_A(V/2)+p_B(U/2)\}.
$$
The first three options follow from the two selections and one
selection of CONTACT (9). For the fourth add $L_A+L_B$ to the
inactive rectangle and use $ts\le(Vt+Us)/2$. No independence of
omissions is used.

At an actual fill the following are lower bounds on $W$.
$$
 (1-2k)x,\quad (1-k)x-kr,\quad
 1-e-UV-e(X+Y),\qquad e=\min(k,l),
$$
and include the transposes. The first two follow by subtracting
$L_A\le\min(k\alpha,k(t+r))$ from $(1-k)\alpha$.
The third uses $M\le\kappa\le e$ and the two trims.

## Allocating order losses

On a $y$ increment, whenever the zero strip price for $L_B\le Us$
is available, assigning doubly active pairs to $B$ gives
$$
 \ell\le (U-t)(V-s)+(t+r)\min(k,V-s)+Us\le P+r\min(k,V).
 \tag{B}
$$
Use the transpose on $x$ increments. For each lagging side $A$
the certificate supplies $R_A,T_A,v_A$. Reserve the inversion loss
from $y\in[v_A,R_A]$ against $x$ ranks in $[T_A,3/4]$ if any
$x$ increments with $x<T_A,y\ge R_A$ occur. In that event these
$y$ ranks occurred before all the indicated $x$ ranks, modulo null
boundaries. On those lagging $x$ increments the checker verifies $L_B\le Us$
by the zero-price test, so (B), applied as a state bound, gives
$\ell-P\le kx$.
Their total cost is at most $a^2kT_A^3/3$. The checker verifies
$$
 (3/4-T_A)\int_{v_A}^{R_A}
 [3a^2/16-b^2y(1-y)]\,dy>a^2kT_A^3/3,
$$
with nonnegative integrand, by dividing by $a^2$ and taking the
smallest possible $a$. Set the charge to zero there. Apply the
transposed rule for lagging $B$. These two reserves use opposite
inversion directions.

On other $y$ increments satisfying (B), take a cell upper
$D_0$ on $b^2y\min(k,V)r$ and a lower $H_0$ on
$$
 H_a(x)+\mathbf1_{y\ge R_A}(3/4-x)_+
       [3a^2/16-b^2y(1-y)]_+.
$$
The latter expression is covered by the split loss and unreserved
$J_B^\to$. In particular $R_A>3/4$. If $H_0\ge D_0$ no rate is
needed. Otherwise use rate $f(1-H_0/D_0)$ against $M\,dT$.
Indeed take the convex combination of the two bounds on
$b^2y(\ell-P)$, using weight $H_0/D_0$ on $D_0$. Where (B)
is unavailable use the full $f$. Transpose for $dx$. No part of
a reserved rectangle is used a second time.

## Uniform verification over continuous paths

Run [asymmetric.py](asymmetric.py) with Python 3 and assertions enabled.
Its list `CASES` gives every input, aspect endpoints in percent,
caps and $(R,T,v)$ in units $1/N$ with $N=200$. The following
details specify all rounding.

* The closed cell indexed $i,j$ begins at $i/N,j/N$ with both
  widths $1/N$. Use lower radii for trim prices and upper radii
  for the lower bounds on $U,V$. Square roots subtracted in the
  trim are rounded down and rates rounded up in millionths
  ($S=10^6$). The strong retreat $r$ uses the smaller of the
  upper radius and the decreasing second-branch bound where
  available. The sentinel for an unavailable rate cannot be used
  at positive weight. On a common face either adjacent bound
  applies, with rules restricted to open ranges interpreted
  along increasing ranks up to null endpoints.
* In `price_y`, for aspect percent bounds $A\le100a$, $B\ge100b$,
  put $p=(3N/4-i-1)_+$. In units $1/(48\cdot100^2 N^3)$
  use $D_0=48 B^2(j+1)\min(kN,N-j)\,N r_{\rm up}$
  and $H_0=16 A^2 p^2 i+
  3p[3A^2N^2-16B^2j(N-j)]_+$, omitting the last term unless
  $j/N\ge R_A$. This is valid since $y(1-y)$ decreases there.
  The shortcut comparing the cost coefficient to $16A^2p^2$
  uses $r\le x$ to cancel the common $x$ before rounding.
* Let $\Phi$ vanish at the origin. For each increasing grid edge
  demand an increment at least the larger adjacent directional
  rate times its clock length. For the $i$th horizontal step
  the latter uses the upper mass bound squared times
  $(2i-1)/(2N^2)$, and similarly vertically. Use the largest
  predecessor requirement at every node, scaled by
  $2N^2S\cdot100^2$. Interpolate bilinearly in $(x^2,y^2)$.
  The coordinate slopes within each cell are convex combinations
  of the corresponding edge slopes, so the potential dominates
  the accumulated rates along every monotone path. Tangential
  slopes suffice on faces. Both coordinates may advance together.
  No grid approximation of an order is involved.
* In each cell except the initial one the upper corner potential
  is compared to the largest lower bound on $zW$ above, evaluated
  with lower radii, upper prices and lower $z$. The checker prints
  the worst ratio rounded up in millionths. The largest is
  $984093/10^6$. For the initial cell use the actual accumulated
  rates, each at most two. With $Z=\max(x,y)$ their integral is
  at most $(a^2+b^2)Z^2\le z(1-2\max(k,l))Z$ for $Z\le1/N$,
  also checked directly.

Thus every unfilled pair accrues at most $zW$ through its own
fill. Integrating over fills by Tonelli bounds all rate charges
at once. Simultaneous limiting clocks cause no diagonal term
because the event measure is atomless.

## Keeping the cubic

Until the first $Z=\kappa\le.10$ replace all charges by the direct
initial bound $\ell-P\le x+y-\kappa$. Suppose the first side
there has mass $d$, the other mass $c$ and terminal radius $u$.
Integrating on the first side gives at most
$d^2(u\kappa^2/2-\kappa^3/6)$ and on the other at most $c^2u^3/3$.
The positive terms are paid by the split losses on this initial
segment, at least $.42^2(.75-.10)^2u\kappa/3$ since
$\int(y\,dx+x\,dy)=u\kappa$. The checker compares the convex
$(d^2/2+(1-d)^2/3)\cdot.10$ at both endpoints. When $d<c$
the inversion rectangle of the first ranks through $\kappa$
against opposite ranks in $[u,.75]$ pays at least
$3\kappa(.75-u)(c^2-d^2)/16\ge(c^2-d^2)\kappa^3/6$.
This uses only initial pooled ranks, disjoint from every later
inversion charge. At $\kappa=0$ no saving is required.
All later rate charges only decrease under this replacement.
This proves (A) and the theorem.
