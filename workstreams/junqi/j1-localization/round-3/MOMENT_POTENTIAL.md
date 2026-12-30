# H19 · Exact comparison after elimination of the tail stocks

Use [the nested-profile bounds](CONSISTENT_CLOCKS.md). The price
$\mathcal C$ there is evaluated on the whole original interval of
each side's high-degree mass. For a sufficient test using only the
initial centered moment $v_\nu=Q_\nu(0)-\kappa^2$, at $\tau>\kappa$
one has
$$
 H_\nu(\tau)\le\frac{\tau v_\nu}{v_\nu+(\tau-\kappa)^2}.
 \tag{6}
$$
If the high set has mass $w>0$, its conditional mean is
$r=H_\nu/w>\tau$ and $w<1$. Jensen on that set and its complement
gives $v_\nu\ge w(r-\kappa)^2/(1-w)
=H_\nu(r-\kappa)^2/(r-H_\nu)$. For $r\ge\tau$ the latter expression
is increasing since $H_\nu\le\kappa$. This proves (6), also trivial
at $w=0$.

## Signed rates

Write $W_d=1-\kappa-\ell$ for dead originals in cross units.
Use [CONTACT (2)–(3)](../contacts/CONTACT.md) on one marked history.
To avoid conflict with the tail notation put
$$
 \pi_a(x)=a^2 v(1-v),\quad v=\max(x,3/4),\qquad
 P_b(y)=b^2 y(3/4-y)_+^2/3 .
$$
An upper is $F(a)-D^2/2$ plus $z$ times the integral of
$$
 \left(a^2x E-P_b(y)-(3/4-y)_+[3b^2/16-\pi_a(x)]_+\right)\,dx
 \ +\ (\text{transpose})\,dy
 \ -\ z\kappa W_d\,du .
 \tag{7}
$$
The reference comparison replaces $a^2x(1-x)$ by $\pi_a(x)$
on ranks of the earlier clock. Its primitive difference up to
$x$ is $P_a(x)$, charged against the other clock. Next compare
the earlier pooled priority to the larger of the two. The displayed
inversion allowance keeps only later opposing ranks on the plateau.
The two orientations use disjoint pairs. Descending pooled order
with the plateaus intact attains the reference biclique bound.
The fill term is the single debit against provisional full fill
credit. No inversion or split loss is used in (5).

For direct control of $W_d$ we use
$$
 W_d\ge\max\{(1-2k)x,(1-k)x-kr_l,x-\kappa-kr_l\},
 \tag{8}
$$
and the transposes. On active rows the original incidence is
at least $(1-k)(x+t)$ and also at least $x+t-\kappa$.
Their lives cost at most $k(x+t)$ and at most $k(t+r_l)$.
Use $k<1/2$. Hence $E=1-\kappa-UV-W_d$ has a signed upper.
The finite appended slots of CONTACT use $\ell=0$, so the same
upper holds since each lower in (8) is at most $1-\kappa$.
Also (5) holds there, since $\Omega\le UV$ by considering any two
selections of the stated sizes. The remaining unsigned bounds in
(5) can only raise $-UV$.

## Continuous interval computation

Run **python3 -BS consistent_clocks.py** from this directory, or copy
just [the script](consistent_clocks.py) into an empty directory.
Compare its output with [the transcript](consistent_clocks.log).
It takes no inputs. The following integers give all certificate
parameters. Scale $G=10^4$ is used for $a,\kappa,H_\nu$, scale $n$
for $k,l,\tau$. The fill grid has $F_0$ intervals.

|$n$|$F_0$|$nk,nl$|$Ga$|$G\kappa$|$n\tau$|upper $G H_\nu$|floor of certified loss times $10^{12}$|
|---:|---:|---:|---:|---:|---:|---:|---:|
|120|42|24,24|4687–4740|357–372|8|372|17086030|
|120|32|24,24|4740–4820|368–384|8|384|89129546|
|100|28|22,22|4670–4750|300–324|7|30|21742175|
|100|28|22,22|4670–4750|300–324|7|324|−447565779|

The fourth line is a **control**. Keeping the identical caps, mesh
and inequalities but dropping (1)'s nontrivial tail restriction
changes the certified lower on the loss by more than $.000469$.
The negative lower does not exhibit an improving order.

Here are the enclosure details for independent audit. Let $S=10^7$,
$i,j,t$ the lower grid indices, and $a_0,A,d,D_1$ the four
integer endpoints of the aspect and mean respectively. Use closed
cells and exact integer arithmetic throughout.

1. Evaluate the trim at lower radii, rounding the subtracted radical
   down at scale $S$ by integer square root and the price up at
   scale $S$. Retreat bounds use the smaller of the upper radius
   and the cap times the rounded price, at scale $nS$. Evaluate
   strip tests at lower radius and lower $c$, since a valid bound
   at those values is valid for larger ones. In (3) take
   $\theta$ from those lower values. At a zero-price test both
   rates vanish. The interpolated price for $k<c<2k$ decreases
   on that interval. Unavailable options have sentinel $10^{17}$
   and are omitted at positive weight. All direct finite mass
   bounds have absolute value below this sentinel.
2. In (2) use $M_+=(F_0-t)D_1/(GF_0)$, with
   $K_+=\min(M_+,H/G)$ for the listed tail numerator $H$.
   The two rates have been rounded upward and keep their order.
   Thus $p_0(M_+-K_+)+p_1K_+$ is an upper even though the
   low volume individually need not be bounded by $M_+-K_+$.
   Ceiling the result at scale $n^2 S$ gives the price used in
   (4) and (5). Upper-bound widths by their upper endpoints.
   In $\Omega$ floor $n^2d/G$ and ceil $n^2H/G$ before taking
   the nonnegative part. These operations weaken only the debit.
3. For (8) in the signed upper use upper retreats, $D_1/G$ in
   a negative term in (8) and $d/G$ for the leading $\kappa$
   in $1-\kappa-UV-W_d$. For a term $\beta x$ of the lower
   bound minimize $UV+\beta x$ jointly. With $U_0=n-i-1$,
   $V_0=n-j-1$ the lower in units $1/n^2$ is
   $U_0 V_0+n\beta i+\min(V_0,n\beta)$, by maximizing $y$
   then minimizing the affine function of $x$. Transpose for
   $\beta y$. At fills use the first two terms of (8) directly
   in both directions and also
   $1-D_1/G-(1-i/n)(1-j/n)-E_+$ for cell upper $E_+$.
   Floor the lower bounds.
4. For nonnegative $E_+$ use upper $a,x$ for $a^2x E_+$.
   For negative $E_+$ use lower endpoints. Put
   $p=(3n/4-j-1)_+$ and $v=\max(3n/4,i)$. A lower on the two
   subtracted costs on the $x$ clock in units $1/(48n^3G^2)$
   is
   $$
      16(G-A)^2 j p^2+
      3p[3(G-A)^2 n^2-16 A^2v(n-v)]_+ .
   $$
   Here the earlier plateau priority needs an upper. Transpose
   using $G-a_0$ as the upper side numerator on the other clock.
   Use $a_0(G-a_0)d/G^3$ as lower on $z\kappa$.
5. Multiply each rate by its own step length. The common
   denominator is $48 n^4G^3 S F_0$. The maximum over incident
   closed cells is required on each directed grid edge. From
   zero at the origin take the maximum of the incoming values
   **including** these signed increments. There is no zero floor.
   This constructs a node function. Interpolate trilinearly.
   Within a cell each directional derivative is a convex combination
   of four parallel edge slopes, all at least the corresponding
   cell rate. This piecewise polynomial is continuous on the
   shared faces and globally Lipschitz on the finite grid. On a
   face use the tangential derivatives. An
   absolutely continuous coordinate has derivative zero almost
   everywhere on each grid level set. The finite interpolation
   and the marked limit clocks are absolutely continuous as in
   [CONTACT §1](../contacts/CONTACT.md), including square roots
   of increasing internal masses. Thus integrating the chain rule
   proves the comparison for nonsmooth and simultaneous increases.
   Negative rates pose no issue. The calculation bounds all
   continuous paths, with no added time-mesh error.

Finally multiply the terminal node value by upper $z$ when
nonnegative and lower $z$ otherwise. Subtract this product from
$$
 .2116(a_0/G-.432585)^2+
 \frac12\left(\frac{a_0(G-a_0)d}{G^3}\right)^2 .
$$
This uses the [global split estimate](../../effective-local-radius/SPLIT_CURVATURE.md)
and $a_0/G>.432585>\alpha_*$. The resulting lower bounds are
reported in the table. These are arithmetic certificates conditional
on the analytical inequalities above, without a formal proof checker.

## L19 · Negative controls

The independent tests in the script replay the two offending
switches in [the archival chain examples](../../e6-final/labelled/README.md).
One preserves total time but reverses the second radius. The other
changes the four active column labels while its clock is idle.
A valid unchanged-support comparison is retained. Two further
examples create missing pairs, one while both degree moments
strictly fall and the other at constant row and column degrees.
Each fails a necessary labelled transition test, which is separate
from the numerical path upper. The script checks the one-unit
failure of rounding a trim down, the failure of lowering the
largest of four negative slopes and a signed cell from the
certificate itself. These tests illustrate why the upper alone
cannot certify feasibility.
