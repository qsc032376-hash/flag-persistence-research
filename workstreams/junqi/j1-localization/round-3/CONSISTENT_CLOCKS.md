# H19 · A nested omission profile along both internal clocks

**Theorem.** Take an actual bipartition of the triangle-free designated
originals, of masses $a\le b=1-a$. Put $z=ab$, $D=z-h$ and
$\kappa=D/z$. Each side carries its own probability measure. Thus the
relative omission degrees $m_A^0,m_B^0$ have common mean $\kappa$.
Write $k,l$ for respective upper caps and use
$H_\nu(\tau)=\int_{\{m_\nu^0>\tau\}}m_\nu^0$ for $\nu=A,B$.
The following are upper bounds on designated lifetime for **every**
chronological suffix. Endpoints are included.

| $a$ | $\kappa$ | $k,l$ at most | extra hypotheses | $q$ at most |
|---|---|---|---|---|
| [.4687,.4740] | [.0357,.0372] | .20 | none | $B_*-.000017$ |
| [.4740,.4820] | [.0368,.0384] | .20 | none | $B_*-.000089$ |
| [.4670,.4750] | [.0300,.0324] | .22 | both $H_\nu(.07)\le.003$ | $B_*-.000020$ |

For finite graphs on an integral cut take $q=q_n-h/(2n^2)$ with
post-insertion lifetime $q_n$. In marked limits use $q$ directly.
Caps refer to weighted omissions. In fact these caps on a test cut
already imply a proper bipartition, since any two labels on one side
have positive common-neighbor measure on the other side. This also
holds conditionally almost everywhere on a marked pullback by the
triangle-free identity.

The [potential proof](MOMENT_POTENTIAL.md) and
[standalone arithmetic](consistent_clocks.py) give the constants.
The [chart application](ROW66_EXCLUSION.md) covers part of row 66
and the **entire 20% cap subcase** of Focus 2. The result concerns
prefix credit. No conversion to actual Betti persistence is used.

## One history and its decreasing profile

Retain the actual labelled internal pairs and their endpoint unions
as in [CONTACT §1](../contacts/CONTACT.md). Let $x,y$ be relative
radii of installed internal masses $a^2x^2/2,b^2y^2/2$. On a finite
slot the masses are at least these values, interpolating the moving
radius and evaluating live status after insertion. Write
$U=1-x,V=1-y$. Use the original labels throughout. The unions are
nested and a side with idle clock has unchanged internal graph and
union. In the marked limit the cumulative internal pair kernels are
increasing, so equal integrals at two times imply equality almost
everywhere. Positive internal degree describes the union there.

Let $R_t$ be the actual still missing crossing kernel, initially
$1-W$ on the rectangle. Write $m_A,m_B$ for its row and column
degrees, $M=\int R_t$ and $u=1-M/\kappa$. At a finite fill
interpolate $u$ and use post-fill $R_t$, hence $M\le\kappa(1-u)$
during that slot. The same crossing pair cannot reappear. Thus
$R_t$ decreases pointwise, with equality almost everywhere on idle
fill windows. Both degree functions decrease pointwise. For the
moment $Q_\nu(t)=\int m_\nu^2$ and an interval with relative fill
mass $d=M(s)-M(t)$ between actual states, one has
$$
 d^2\le Q_\nu(s)-Q_\nu(t)\le 2k_\nu d,
 \qquad (k_A,k_B)=(k,l).
$$
Expand the difference of squares. The lower bound follows from the
square of the nonnegative decrement and Jensen. The upper bound
uses $m_\nu(s)+m_\nu(t)\le2k_\nu$. The whole-space absolute
second moment on this rectangle is $z(b Q_A+a Q_B)$.

A useful refinement retains the layers
$\Gamma_\nu(v,t)=\mu_\nu\{m_\nu(t)>v\}$.
They decrease in both variables and
$$
 M=\int_0^1\Gamma_\nu(v,t)\,dv,\qquad
 Q_\nu=2\int_0^1 v\Gamma_\nu(v,t)\,dv .
$$
Use the same threshold $\tau>0$ on each side, at most both caps.
The mass $K_\nu(t)=\tau\Gamma_\nu(\tau,t)+
\int_\tau^1\Gamma_\nu(v,t)\,dv$ is the current volume on degrees
strictly above $\tau$. It decreases and satisfies
$$
 K_\nu(t)\le\min\{M,H_\nu(\tau)\}.
 \tag{1}
$$
This is a cross-time constraint even when only the start and a
later state are compared. A high row later must already have been
high at the start. Timing can make the two high tails strongly
correlated. For rates $0\le p_0\le p_1$ define
$$
 \mathcal C_\nu(p_0,p_1)=p_0 M+
              (p_1-p_0)\min(M,H_\nu(\tau)).
 \tag{2}
$$
This upper bounds the integral of $m_\nu$ times the low or high
price according to its current value. It analytically eliminates
the additional layer coordinate. Both estimates in (1) concern surviving omitted **pairs**. Each
side may use its own upper in the sum of live-strip bounds. The
terms bound two separate integrals and no savings are subtracted
for common pairs. The negative fill debit in (7) appears once.
The upper may be loose, since
different maximizing profiles at successive times may be incompatible.
It holds on the given history and will only be integrated as an
upper. It grants no permission to change the actual profile.

## A strip paid by the layers that still exist

Write $\ell$ for current live original mass in cross units.
Take the active row fraction $\alpha=x+t$, $0\le t\le U$, by
internal capacity. Any active row has live degree at most $k$.
Indeed each internal neighbor misses all its live columns.
For a column let $p$ be the fraction of active rows live there and
$m$ its **active-row** current missing fraction, in whole row units.
Then $p\le\alpha-m$. Any row live there has internal degree at
most $m$, since every internal neighbor is active and must miss
that column. These statements use absence of triangle witnesses
for surviving originals, also valid for conditional kernels by
[CONTACT §1](../contacts/CONTACT.md). Write $L_A=\int p$.
If $d$ is row internal degree and $j$ row live degree, then
$$
 \int p(\alpha-m)\le\int_{\rm active}j(\alpha-d)
              \le k(\alpha^2-x^2).
$$
For $c\ge 2k$ put $\theta=x(1-2k/c)$. Since
$p(m-\theta)\le(\alpha-\theta)(m-\theta)_+$, this gives
$$
 L_A\le ct+\int(m_B-\theta)_+ .
 \tag{3}
$$
Indeed $k(\alpha+x)\le c(\alpha-\theta)$ by $\alpha\ge x$.
The empty active case is immediate. For $m_B\le d_0$,
$(m_B-\theta)_+\le (1-\theta/d_0)_+ m_B$. Thus (3) costs
$\mathcal C_B((1-\theta/\tau)_+,(1-\theta/l)_+)$ above $ct$.
This charges only the still-present layer above a moving threshold.

Write $S_A(c)$ for the allowed price above $ct$. Use zero first
if $x>l,\ c(x-l)\ge k(x+l)$. Otherwise use (3) for $c\ge2k$,
and $\mathcal C_B(p,p)$ for $k<c<2k$ with
$p=(\lambda+1/\lambda)/2,\ \lambda=c/k-1$. Else the option is
unavailable. Here and below the transposed bounds swap $A,B$,
$x,y$, $U,V$ and $k,l$.

We recall the proof of the two other prices from the
[directional estimate](../refinement/asymmetric_caps.md).
With $w$ the fraction of rows of internal degree strictly above
$l$, counting their square, all other active incidences and the
other-to-high incidences once more gives
$x^2\le w^2+(l+\min(l,w))(\alpha-w)$. High rows have no lives.
For $x>l$ the quotient $(l+\min(l,w))/(x+w)$ is at most
$2l/(x+l)$. Thus $\alpha-w\le t(x+l)/(x-l)$, giving the
zero-price test. For $k<c<2k$ put $j=x/\alpha$ if $\alpha>0$.
Taking $\theta=0$ in the nonincidence argument gives
$L_A\le k(1+j)t+M$. This suffices if $j\le\lambda$.
Otherwise restrict to active rows, normalized to mass one. The
lowest internal degrees on $1-j$ of these rows cost at most $kt$
in original row units. The trim estimate below on the remainder
costs at most $(2/j-1)M$ after rescaling, since active holes are a
subset of all holes. Give the first bound weight $\lambda/j$ and
this last bound the remaining weight. The price is at most
$1+2(1/j-1)(1-\lambda/j)\le p$ by completing the square.

## Selected endpoints and the original holes outside them

For $0<\eta\le1$ define
$$
 C_\eta(x)=
 \begin{cases}
 2/x-1&0<x^2\le2\eta-\eta^2,\\
 (x-\eta-\sqrt{x^2-2\eta+\eta^2})/\eta &x^2>2\eta-\eta^2 .
 \end{cases}
$$
Use no trim at zero. Select the $x$ fraction of highest internal
degrees, splitting ties. For any column with current omission
$m_B\le\eta$ the live mass on selected rows is at most
$C_\eta(x)m_B$. In addition at most
$r_\eta=\min(x,\eta C_\eta(x))$ selected rows can have degree
at most $\eta$. At zero use $r_\eta=0$.

Indeed for threshold $d\in[0,1]$ the fraction $w$ above threshold
satisfies $x^2\le w^2+(d+\min(w,d))(1-w)$ by the same count.
The selected low fraction is $(x-w)_+$. For $x^2\le2d-d^2$
and $w\ge d$ use $x-d\le d(2/x-1)$ whenever $x>d$.
For $w\le d$ use $w\ge x^2-d$ and
$x-x^2+d\le d(2/x-1)$. On the other branch $w>d$ and
$w\ge d+\sqrt{x^2-2d+d^2}$. The numerator in $C_d$ on this
branch is convex in $d$, vanishing at zero, so its ratio to $d$
increases. At the switch the limiting ratio is
$(1+\sqrt{1-x^2})/x-1\le2/x-1$. Thus $C_d$ increases weakly
with $d$ and decreases with $x$ (differentiate each branch).
Apply the count first with $d=m_B$, then with $d=\eta$. At $d=0$
the low selected mass is zero by capacity.

For selected rows against **any** column set of mass at most $v$
we may therefore charge
$$
 A(v)=\min\left\{r_l\min(k,v),\
 \mathcal C_B(C_\tau(x),C_l(x)),\
 r_\tau\min(k,v)+C_l(x)\min(M,H_B(\tau))\right\}.
 \tag{4}
$$
Use only the first term at zero. Selected rows are active by
capacity. The final option counts the low columns by row capacity
and high columns by the trim on each of them. Write $B(u')$ for
the transposed price and use $s$ for the column retreat at cap $k$.

Set $E=\ell-UV$ and
$$
 \Omega=[\kappa-\min(kx,\tau x+H_A(\tau))
                  -\min(ly,\tau y+H_B(\tau))]_+ .
$$
The following joint upper holds on the same state.
$$
 E\le \min\left\{
 \begin{array}{l}
 A(V)+S_B(U),\quad B(U)+S_A(V),\quad S_A(V/2)+S_B(U/2),\\
 \min(A(V)+B(1),B(U)+A(1))-\Omega,\quad
 Us+Vr_l+r_l s
 \end{array}\right\}.
 \tag{5}
$$
For the first bound, if the active column fraction is $y+w$,
allow $Uw+S_B(U)$ on all active columns. Inactive columns against
unselected rows cost at most $U(V-w)$ and against selected rows at
most $A(V)$. Transpose for the second. For the third bound add the
two full active strips to $(U-t)(V-w)$ and use $2tw\le Vt+Uw$.
For the fourth, the unselected rectangle contains at least $\Omega$
**original** holes by the union bound on the two selected incidences.
Filled holes are still unavailable as live originals. Assign the
intersection of selected strips to either side, once. Finally rows
or columns stronger than their respective opposite cap have no
lives, giving the last bound. These are alternative counts of a
single live mass. None treats a high-omission column as paying two
different fill debits.

This profile calculation improves the state bounds used in
[the previous three-clock test](../refinement/THREE_CLOCK.md).
It uses a continuous comparison, distinct from the fixed-labelled
[window check](../../e6-final/labelled/README.md) and the oriented
maximum-degree estimates in [PR 17](https://github.com/qsc032376-hash/flag-persistence-research/blob/f00e226a9fe01e01b4256a42c233b18c58a2a73a/phases/persistence_phase76/j1/round-3/focus/THREE.md).
It does not characterize realizability of aggregate trajectories.
