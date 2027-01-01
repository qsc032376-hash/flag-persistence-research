# H60. Time separation with all six pair budgets

We strengthen [the two-diagonal result](DIAGONALS12.md).
The two original edges retain their actual ranks. All four
event legs must now fit simultaneously. This will give two
ways to match the **same four slots** in the H54 dual.

## Statement

Keep the H59 hypotheses and notation. Let $E_X$ be the unordered
mass of internal event labels actually lowered. For each rectangle
of H59 take in addition to $(f,t),(d,s)$ the internal slots
$$
 (ki,y),\quad \max(p'_{ki},t+\delta/2)<y<\alpha,\qquad
 (j\ell,z),\quad t+\delta/2<z<t+\delta .
$$
Use product measure with the two extra times. Allow either orientation.
The following are the four slots and two originals in this orientation.

| Pair | Role | Guaranteed facts |
|---|---|---|
| $kj=f$ | shared crossing request | $p_f<t<t+\delta<\alpha\le p'_f$ |
| $i\ell=d$ | opposite crossing hole | $s<\alpha\le\beta\le p'_d$ |
| $ki$ | internal advance | $p'_{ki}<y<\alpha\le p_{ki}$ |
| $j\ell$ | other internal leg | $z<\alpha\le\beta\le p_{j\ell}$ |
| $ij$ | earlier original | $r_{ij}=\alpha$ |
| $k\ell$ | later original | $r_{k\ell}=\beta$ |

Write $P_\delta$ for the supremal mass of densities subject to

1. the sum of the four event-slot marginals at most unit slot
   measure on all events times $(u,v)$,
2. the sum of the two original marginals at most $S$ times
   original measure.

This is a single packing across orientations. The factor $S$ is
the maximum price of dropping suffix credits on one original.
It does not authorize taking these credits twice. For $\theta>0$ put
$$
 H=\max\left(2A_0,\quad 1+\frac{4w A_0}{\theta\delta},\quad
                  \frac{2w A_0}{\delta}+\frac{8w}{\theta\delta}\right).
$$
Then
$$
 \boxed{L+\delta(D+A_0 E_X/2)+A_0 S\theta+6H P_\delta
                     \ \ge\ \kappa(m^2+n^2).}                 \tag{1}
$$
In particular at $x>0$ take
$$
 \delta=\frac{\kappa x^2}{8(D+A_0 E_X/2)},\qquad
 \theta=\frac{\kappa x^2}{8A_0 S}.
$$
As in H59 this has $0<\delta<w$. We obtain
$$
 L\ge\kappa x^2/4-6H P_\delta,\qquad
 L\le\kappa x^2/8\ \Longrightarrow\
                 P_\delta\ge\frac{\kappa x^2}{48H}.            \tag{2}
$$
Thus any verified upper $P_\delta<\kappa x^2/(48H)$ forces a
strict loss $L>\kappa x^2/8$. For example, a hitting set on
**any combination** of the six resources with total capacity
below this threshold suffices, since integrating its indicators
bounds every packing from above. No hypothesis of small total
induced rectangle density is needed.

## Proof of (1)

The same compactness and separation proof as [H59 (4)](DIAGONALS12.md)
applies to the disjoint union of the two resource spaces. Each
edge has six endpoints with bounded marginal densities relative
to their capacities. Replace the two-term sum by a six-term
sum and trim by the minimum over all six endpoints. The loss
is at most the integrated excess of the sum of the marginal
densities over one. Thus a fractional cover exists at cost
$P_\delta$. Mark all resources with cover value at least $1/6$.
They hit a.e. edge. Write $c_H,c_I$ for the marked volumes of
crossing and internal slots and $c_G=S|G_0|$ for the marked
originals. Then $c_H+c_I+c_G\le6P_\delta$.

Use the two separate pressure trials of H59 with these changes.

* In each trial forget suffix credits on $G_0$. Take the
  one-sided upper tails of size at most $\theta$ **after**
  removing these originals, with weak rank thresholds and
  the same orientations as H59. The two discarded-original
  allowances sum to at most $2c_G+S\theta$.
* Restore lowerings incident to a vertex whose crossing marked
  slot volume is at least $\theta\delta/4$. Their cost is at
  most $4w c_H/(\theta\delta)$ by (5) of H59. Also restore
  every lowering with at least $\delta/2$ marked internal
  length on that event, costing at most $2w c_I/\delta$.
  Raise each remaining proposed lower endpoint by $\delta/2$,
  capped by the old price. This costs at most $\delta E_X/2$.
* In bounding the common requests of the two reduced trials
  allow the top $\delta$ of each common fiber and the marked
  first slots. Also allow any first slot incident to a vertex
  carrying at least $\theta\delta/4$ of marked **internal**
  slot volume. The integrated internal incidence is $2c_I$,
  so these three allowances total at most
  $\delta D+c_H+8w c_I/(\theta\delta)$.

To justify the last step, on a surviving common request outside
these allowances choose the orientation and earlier witness $i$
as in H59. Use the later trigger only to give at least $\theta$
mass of neighbors $\ell$ of $k$ at rank at least $\alpha$ outside
$G_0$. Both the old and new constraints in the table hold on
this choice. The interval for $y$ has length greater than
$\delta/2$. Indeed $t+\delta<\alpha$, and the reduced request
still needs the lowering after its $\delta/2$ restoration. The
old price was at least $\alpha$, so capping the restoration
cannot be responsible. Less than $\delta/2$ of this interval
is marked.

For the opposite hole and the other internal leg, the available
intervals each have length $\delta/2$. Less than $\theta/2$
of the neighbor mass can have the entire first interval marked
up to null sets, by the crossing incidence at $i$. Less than
$\theta/2$ can have the entire other interval marked, by the
internal incidence at $j$. There remain positive measures of
$\ell$ and then of $s,z$ for which neither slot is marked.
Together with the unmarked $t,y$ and the two unmarked originals
this contradicts the six-resource cover by Fubini. The particular
later trigger need not be retained in the resampling.

Apply the last two inequalities of H59 §3. The losses in savings
and protection carry multiplier $A_0$, and the overlap allowances
carry multiplier one. Collecting the three coefficients of
$c_G,c_H,c_I$ and using their sum bound proves (1).

## What the lag means

For the physical clock statement use the attaining joint
representation $p=d(b)$ of [H48 §1](../round-9/SWAP9.md), with
$b$ the suffix mass clock and $d$ the cumulative death mass.
Indeed sorting an attaining price protects all originals of
rank above the current price. The live mass is at least $h-p$
at a.e. event and the two integrals coincide at attainment,
giving the same identity. On the old order each rectangle has
$p_{ki},p_{j\ell}>p_f+\delta$. Thus in actual suffix **mass time**
these two internal contacts each occur at least
$\delta^5/(6h^4)$ after $f$ by
[H48 (1)](../round-9/SWAP9.md) and its global inverse clock.
All statements are a.e. under the packed law, since the pair
projections have densities. The opposite price is high on
the new order in **rank units**. Its old price may have been
small. We never apply the inverse clock of the old order to
a new price as though the two orders had identical clocks.

Projection onto $(f,t),(ki,y)$ gives a genuine matching on the
H54 conflicts at unit capacities. Both slots are above the common
floors, since $p_f<t$ and $p'_{ki}<y$. The matching density
exists by integrating out the extra labels and times. It is
separated by $y-t>\delta/2$, even when the physical death
measure is singular. In particular an independent upper on
this restricted matching supremum also bounds $P_\delta$.
[The simultaneous comparison](BRIDGE12.md) gives the stronger
two-diagonal accounting, including what can be combined with
an existing matching.
