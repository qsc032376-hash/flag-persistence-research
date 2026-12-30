# L05 · A shared hole budget on the weighted pentagon

Use the ordered cut norm and the same triangle-free prefix model as
[BALL](../contacts/BALL.md). The center is the complete cycle
blow-up of masses $w=(6,5,3,3,3)/20$, $h_0=.2025$.

**Theorem.** At cut distance at most $.00213$ from this center
every limiting marked order has value at most $.043725267757$.
All four requested radii are included, with separate uppers in
[pentagon_radius.csv](pentagon_radius.csv).

On a common pullback of error $\epsilon$ let $M_i$ be the missing
mass from type $i$ to type $i+1$. Symmetry equates the two
directions. Testing each type against both its neighbors gives
$M_{i-1}+M_i\le\epsilon$. In the incidence argument of BALL (1),
retain the **two** terms rather than taking the worse price
separately at each vertex. For $0<g<.15$ set
$$
 c_i=\frac{w_i}{w_{i-1}+w_{i+1}-g},\qquad
 P_i=c_i+c_{i+1}+\frac{w_{i+2}}{w_{i+1}-g}
                          +\frac{w_{i-1}}{w_i-g}.
$$
A missing pair in this rectangle contributes at both endpoints
to same-type costs and at the indicated two distinct prices to
the chords. Thus the bound on mass of original nonedges with
common original degree below $g$ is
$$
 W_g\le h_0-h+\sum_i P_i M_i
 \le h_0-h+\epsilon\max\{\tfrac12\sum_iP_i,\ \max_i(P_i+P_{i+2})\}.
$$
Indeed the normalized nonnegative masses satisfy the five adjacent
sum constraints of an odd cycle. At an extreme point any positive
fractional coordinates linked by tight constraints would allow
alternating perturbations in both directions on a path component.
The neighboring integral coordinates cannot bind to a fractional
coordinate. Only the full odd cycle can remain fractional, forcing
all entries to $1/2$. Integral maximizers can use a nonadjacent pair
since all prices are positive.

Apply [rank splitting](../contacts/RANK.md) with retained mass
$.192$ rounded down. The [level verifier](../../e6-chain/levels/verify.py)
on the enclosing band $[.191999,.192]$ with 18000 levels gives
$.043275095520603902$. On twelve equal subintervals of
$[0,h-.192]$ use thresholds
$(25,40,55,65,75,80,85,85,90,95,95,100)/1000$.
Each new coefficient exceeds $1/2$ so the same monotonicity as
in BALL gives the upper at $h=h_0+\epsilon/2$. For a limiting
kernel use approximants with cut error at most $\epsilon+o(1)$.
Continuity of the polynomial primitives justifies the closed radius.
The [checker](pentagon.py) integrates the entire rank intervals
using the independent piecewise integral. The rational margin column
uses the unrounded bound and $.04372729422144104836$. Zero window
and rounding entries refer to these exact integrals. The displayed
decimal ceiling is separately rounded up.
