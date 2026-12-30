# H14 · A third clock for the unequal caps in the Focus projection

**Lemma.** On a proper bipartition of a triangle-free designated prefix
with smaller side $a\in[.4559,.4582]$, $b=1-a$, suppose the row and
column relative omissions are bounded respectively by $k=.205$,
$l=.055$, and their common relative mean
$\kappa\in[.0314,.0336]$. Every chronological suffix satisfies
$$
 q\le B_*-.000057<.04368 .
$$
Use the same finite correction and limit conventions as in
[directional accounting](asymmetric_caps.md). The caps here
are outside that lemma's table. We use its **state** inequalities,
which only require positive caps below one half, and replace the
entire path calculation. This lemma is used in [the edit projection](FOCUS_TILT.md).

## One path, three increments

Use $z=ab$, $D=z\kappa$, and the notation $x,y,U,V,P,\ell,M,W$
of [CONTACT §1](../contacts/CONTACT.md). Add the coordinate
$u=1-M/\kappa$, the fraction of missing pairs already filled.
Interpolate this coordinate on a finite fill, keeping the post-state
for live and dead masses. Its post-state $M$ is at most
$\kappa(1-u)$ during that fill. By CONTACT (2)–(3),
$$
 q\le F(a)-D^2/2+z\int
 \left[
 (a^2 x E-H_b(y)-J_A^\to)\,dx+
 (b^2 y E-H_a(x)-J_B^\to)\,dy-z\kappa W\,du
 \right],\qquad E=\ell-UV .
$$
The brackets describe a line integral over one history from
$(0,0,0)$ to $(1,1,1)$. In particular two advances on the same
side separated only by fills have the same opposite internal
graph and endpoint union between them. No optimizer of one
cell is concatenated with an optimizer of another.

Write $r,s$ for the positive parts of relative radius minus strong
fraction on the two sides. These are at most $x,y$, and also
at most $l C_l(x),k C_k(y)$ by the strong-pair counts and the
following first-branch argument. With strong fraction $w$ on
the first side and $x^2\le2l-l^2$, if $w\ge l$ then
$x-w\le x-l\le l(2/x-1)$. If $w\le l$, the count
$x^2\le l+(1-l)w$ gives $x-w\le x-x^2+l\le l(2/x-1)$
since $(1-x)(x^2-2l)\le0$. At zero take $r=0$.
Transpose on the second side. Below let $p_A,p_B,f$
use the strip prices and joint rate in
[the directional proof](asymmetric_caps.md). Here the implementation uses the weaker permitted
$(c+k)/(c-k)$ on $k<c<2k$ and its transpose, with price one
when $c\ge2k$ unless the zero-price test applies. Write $L_A,L_B$
for active live masses and $t,w$ for the excess of active
fractions above $x,y$. All masses in the next display are in cross
units. The following upper bounds on $E$ hold together.
$$
\begin{aligned}
 & fM,\qquad r\min(k,V)+p_B(U)M,\qquad s\min(l,U)+p_A(V)M,\\
 & r\min(k,V)+ls+(l-U)_+V,\qquad
   s\min(l,U)+kr+(k-V)_+U,\qquad Us+Vr+rs .
\end{aligned}
$$
For the second bound restore the strip price in directional (B).
Indeed the inactive rectangle, active rows to inactive columns,
and active columns cost at most
$(U-t)(V-w)+(t+r)\min(k,V-w)+L_B$.
Taking $L_B\le l(w+s)$ instead gives the fourth bound. Transpose
both. The last is the rectangle excluding all strong endpoints.
Use only available bounds at a vanishing coordinate.

Independently,
$$
 W\ge\max\{(1-2k)x,(1-k)x-kr,x-\kappa-kr,
           (1-2l)y,(1-l)y-ls,y-\kappa-ls\}.
$$
The new third term follows from $x+t-\kappa$ original active
incidence and at most $k(t+r)$ live. For the first two terms
use at least $(1-k)(x+t)$ original incidence. Thus
$E\le1-\kappa-UV-W$, possibly negative. For a fill use also
the converse lower bound on $W$ from any upper bound on $E$.
After all fills the appended zero-credit slots have $E=-UV$.
The first display of upper bounds is nonnegative, and each
dead lower bound is at most $1-\kappa$ there, so these slots
require no artificial endpoint sets.

## Integer enclosure of each closed cell

[three_clock.py](three_clock.py) uses $n=200$ intervals on each
radius, $F_0=88$ on $u$, $S=10^7$, $G=10^4$. Here $n$ refers
only to the grid. The input integers $a_0,A,d,D_1$ bound
$Ga\in[a_0,A]$, $G\kappa\in[d,D_1]$. The two mean intervals
meet at $.0325$. The code uses cap numerators $nk,nl$.

* At cell $(i,j,t)$ take both lower radii for decreasing trim
  prices, with roots rounded down at scale $S$ and the final
  coefficients rounded up. Use lower $U,V$ and lower radii for
  strip feasibility and upper strip prices. The sentinel discards
  unavailable rates. For $r,s$ use the smaller upper bound above
  at scale $nS$. Since $nS$ is below the sentinel, zero-radius
  retreat uses the upper radius. Bound $M$ by
  $(F_0-t)D_1/(F_0G)$. Round all upper products for $E$ upward
  at scale $n^2 S$. In the code P and Q0 are the two products
  with $r,s$, distinct from the mathematical reference $P=UV$.
* For each dead bound $\beta x-c$, freeze an upper bound on
  $c$ and set $y$ at its upper endpoint. The minimum of
  $UV+\beta x$ is
  $[U_0 V_0+n\beta i+\min(V_0,n\beta)]/n^2$, with
  $U_0=n-i-1,V_0=n-j-1$. Use $d/G$ for the global lower
  mean and $D_1/G$ for a mean included in $c$. Transpose for $y$.
  This gives the signed upper called high. At fills take the
  maximum of the first two direct bounds in each direction
  and $1-D_1/G-(1-i/n)(1-j/n)-E_{\rm up}$, rounding down.
* On an $x$ increment bound $a^2xE$ using upper $a,x$ for a
  nonnegative upper on $E$ and lower $a,x$ otherwise. Subtract
  a lower bound on the split and only the opposing plateau in
  the inversion integral. With $p=(3n/4-j-1)_+$,
  $v=\max(3n/4,i)$ and $b_0=G-A$, the subtracted lower in
  units $1/(48 n^3 G^2)$ is
  $$
    16b_0^2jp^2+
    3p[3b_0^2 n^2-16 A^2v(n-v)]_+ .
  $$
  The earlier rank's priority needs an **upper** here, hence its
  left endpoint after pooling. Transpose on $y$. Use
  $z\kappa\ge a_0(G-a_0)d/G^3$ at fills.

## Continuous comparison

Multiply the directional rate upper by the corresponding grid step.
All three products have a common integer scale $48n^4G^3 S F_0$.
For each increasing grid edge use the maximum of these products
over all incident cells in the two transverse directions.
At each node take the largest predecessor value plus its edge
product, starting at zero. Values can decrease. Extend the node
values **trilinearly** in $(x,y,u)$. Each coordinate derivative
inside each cell is a convex combination of four parallel edge
slopes and therefore dominates that cell's rate. On a face the
tangential derivatives suffice since a nondecreasing absolutely
continuous coordinate has derivative zero almost everywhere on
each level set. Thus the potential difference bounds the integral
also for simultaneous increments. This argument requires no time
mesh and has no residual discretization term.

The [exact transcript](three_clock.log) gives the terminal potentials
on both mean bands. Multiply each by upper $z$ when positive,
lower $z$ otherwise, then subtract this product from the lower bound
$.2116(a_0/G-.432585)^2+[a_0(G-a_0)d/G^3]^2/2$ using
[split curvature](../../effective-local-radius/SPLIT_CURVATURE.md).
Each loss exceeds $.000057$. No smoothness or exchangeability
within a vertex block is needed.
