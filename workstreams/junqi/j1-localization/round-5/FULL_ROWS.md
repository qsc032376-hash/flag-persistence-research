# M25 · Full rows enforce losses in two disjoint comparison classes

Use a core $A,B$ with whole masses $a,b$, original mass $H$, and a
measurable set $F\subset A$ of mass $r>0$ adjacent originally to all of
$B$ (up to null pairs). Fix an exterior row $w$ with original mass
$d_w$ into $B$ and no original to $A$. Other labels and contacts may be
arbitrary, subject to triangle-freeness and the original prefix rule.
The comparisons below concern a designated score.

Write $\beta$ for the mass of columns incident to at least one installed
internal column pair. The whole-space mass of such pairs is at most
$\beta^2/2$. Once a column is active, **all** its spokes to $F$ are
dead. Indeed any installed neighbor of the column is originally adjacent
to every full row. If $b^2y^2/2$ is the current internal column mass,
at least $rby$ full-row originals are unavailable thereafter.

Use two provisional allowances per unit mass of $w$.

* Give all its original spokes credit at all internal column events,
  for allowance $d_w b^2/2$.
* Give every core original credit at every $w$-to-$F$ installation,
  for allowance $rH$.

**Claim.** Their combined debit is at least
$$
 \min\{d_w b^2/2,r^2b\}.                                         \tag{1}
$$
At the first $w$-to-$F$ contact let the column radius be $y$. All
original $w$-column spokes die then at the latest by that single full
row. This costs $d_w b^2(1-y^2)/2$ on the remaining column events.
Meanwhile at every $w$-to-$F$ installation at least $rby$ core
originals are unavailable, costing $r^2by$. This sum is concave in
$y\in[0,1]$ so its minimum occurs at an endpoint. The two event roles
are distinct and each involves a unique exterior label. Consequently
(1) integrates against whole-space mass on any population of such
rows, including mutually overlapping neighborhoods. It does not debit
any core-original/core-event slot.

In finite counting with mass $1/n$, the column-pair total is
$b^2/2-b/(2n)$. Thus the right hand side of (1) may lose at most
$d_w b/(2n)$, uniformly. Other comparison-role coincidences can only
reduce actual disjoint credits. For graphons the finite sampled
proof applies verbatim up to vanishing errors by [H27 §1](MULTIROOT_ATTACHMENT.md).
Full incidences are present almost surely in a marked sample.
For limits of approximately full rows, taking the marked proof on
the limiting kernel suffices. A single finite near-full row need not
kill every spoke.

For $b=.53$, $d_w\ge.20$ and $.005\le r\le.025$, the minimum is
$r^2b$ by the upper endpoint. For the fixed extreme low rows of
[H24](EXTREME_LOW_ROW.md), $r=.01$, $e=.0127$, this forces a total
debit of $.0000006731$ against those two allowances. See
[the arithmetic](certificates/attachment5.log).

## Using the actual first contact rather than adding a second loss

In [H27, Theorem B](MULTIROOT_ATTACHMENT.md) use the earlier of the
cap threshold and first full contact as the spoke stop. Every
pre-stop contact has $P\le ka$, and all original spokes are dead at
the stop. These are exactly the two requirements in that calculation.
In addition, if the first full contact is at column radius $v$, one
can subtract $(r b v-H+T'(s))_+$ at each later full contact of rank
$s$ against the contact cap $T'(s)$ **only to the extent not already
paid**. More precisely, replace the existing pointwise upper $U(s)$
on live core mass there by $\min\{U(s),H-r b v\}$. The aggregate
raw debit (1) is an alternative comparison, and is not subtracted from
H27's certified upper. This matters because activated-column deaths
can already be represented by its selected-strip bound.

For example, if a set of roots encounters no full row before radius
$v_0$ and installs at least $u$ full contacts by rank $b$, each of
those roots loses at least $u r b v_0$ against the flat part of the
H27 baseline. Equations (4) and (5) there concern higher ranks and
remain additive. Its optional pre-$b$ debit $D_3$ can overlap this
one and must be combined by pointwise minimum of live rates, or by a
maximum of the two aggregate savings. No positive value of $u$ is
assumed for an unrestricted history.
