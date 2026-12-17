# 2. Projection on a short interval

Continue [§1](README.md). Write $10^{-62}\le r\le10^{-31}$.
We use either of the following hypotheses.

1. $R+D\le r^6$.
2. $R\le r^8$ and $D\le r^2$.

Both give $I\le2r^6$. By the disagreeing-area argument of
[EFFECTIVE_ROOT_CLOCK §1](https://github.com/qsc032376-hash/flag-persistence-research/blob/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/effective-local-radius/EFFECTIVE_ROOT_CLOCK.md)
the optimal and actual radii differ by at most $4r$ at equal clock.
Indeed the row bound gives disagreeing area at most $7r^3$ and a
displacement $z$ forces a rectangle of area at least $z^3/2$.

Rank vertices by entry into internal degree above $\eta=r^4$ using
the measurable tie rule there. In this section $g_A,g_B$ are **heavy**
mass excesses over $x,y$, truncated below at zero. Let $P_A,P_B$
be a typical root's contacted masses outside the heavy sets.
The pointwise heavy inequality gives

$$
P_A P_B+(vg_A+ug_B)/2\le L-\ell+4r^2+2M/r^4.
$$

Indeed each heavy endpoint of a live edge forces more than $\eta$
**currently** missing mass at the other endpoint. The light rectangle
loses the contacted product and each heavy mass is at least its radius
minus $\sqrt{2\eta}$. These are cutwise statements and need no
synchronization of projected profiles.

For every internal interval $J$ the integral of the left side is at most

$$
6r^2 |J|+1327r^4. \tag{1}
$$

In fact $\int_J(L-\ell)\le R+826R$ by pooling and §1 outside $J$.
In case 1 use $M\le D$ pointwise. In case 2 use
$2\int M/r^4\le500R/r^4$. This distinction permits the second pass.
For $J$ the whole clock (1) gives $\int vg_A,\int ug_B\le12r^2$
since $T<.26$.

### Simultaneous advances

Measure advances $U_A,U_B$ beyond the **actual** radii in heavy rank
order. Since $U_A\le u$, $U_A\le P_A+g_A$ and symmetrically,
$U_A U_B\le P_A P_B+vg_A+ug_B$. If both advances reach $z=40r$
at a cut, both stay at least $z/2$ for the next $z^2/8$ clock units
by persistence and the square-root radial speed bound. The residual
widths ensure this much time remains. Hence

$$
z^4/32\le 2(6r^2 z^2/8+1327r^4),
$$

which fails. This argument includes contact bursts by starting just
after the burst. The minimum advance beyond ideal radii is at most
$44r$. Apply the forbidden-interval repair of the cited §2 with
$\xi=44r$. On each cell of mesh at most $\xi^2/2$ forbid the side
with small right-end advance. Delaying to the last forbidden time
before activation changes at most $2\xi$ mass per side at any cut,
by charging to the current or first subsequent forbidden interval.
Demote the smaller original side (mass at most $\sqrt D$), demote
delayed originals, and postpone opposite contacts until actual mass
$r$ as in that repair. The resulting ideal star preserves the ordinary
core, only demotes originals, and has CDF and degree errors at most
$90r$ per side. The same left/right conventions as in LXXIII-D apply.

### Heavy survivors without a fourth-root loss

Consider chosen-side A. For live mass $l$ among heavy original contacts,
$l^2\le2g_A+2r^4$ by the absent internal square. The remaining internal
time at a cut with $v\le d$ is at most $au+bv$, where
$u\le10v+44r$ by the ideal width comparison and the radial error.
Split at $v=8r$. For
$d\ge8r$, $au+bv\le(.433(10+44/8)+.568)d<11d$.
Thus $v<8r$ costs at most $88r$. On each shell
$2^j8r\le v<2^{j+1}8r$ the integral of $1/v$ is at most 22.
There are at most 210 shells. By Cauchy,

$$
\int_{v\ge8r}\sqrt{2g_A}\,d\sigma
\le\sqrt{2\cdot12r^2\cdot22\cdot210}<340r.
$$

For chosen-side B interchange widths and use $v_*\le2u_*$, giving
the same shell estimate. This treats the terminal interval separately.

The actual contact error against $L$ is at most
$3.3D+\epsilon x_0\le6r$ by §1, even at bursts. The two CDF changes
cost at most $180r\,ab$ against the continuous decreasing ideal live
mass, and the radius discrepancy at most $8r$. Add at most $D$ for fills,
$89r$ for demotions, $D/r$ when opposite contact is present,
$4r+\sqrt{2\eta}$ for ideal active mass outside the heavy set,
and $(88+340+2)r$ for heavy survivors. Outside these losses each
retained original at an ideal inactive endpoint survives with no opposite
contact. We obtain $J_{\rm ideal}\ge J_z-1000r$ under either hypothesis.
