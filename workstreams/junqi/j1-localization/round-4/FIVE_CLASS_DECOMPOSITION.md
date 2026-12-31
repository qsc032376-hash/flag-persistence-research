# H21 · Six routes and their distinct conclusions

## 1. Retain $A_0,U,V$

For a finite order let $K_t$ be the original core pairs alive after
step $t$ in the induced core order, $P_z(t)$ the actual contacts with
$z$ outside. A successful comparison with both pairs in the core is
lost precisely for
$$
 g\in K_t\cap\bigcup_{z\in X\cup Y}[P_z(t)]^2.
$$
Let $L$ sum these union sizes over core steps divided by $N^4$, $J$
count all successful comparisons touching the exterior in the same
units. Then $q_N=c^4Q_C+J-L$ exactly with post-state normalization.
Partition $J$ by external support of the four labels, then by which
pair is tested and whether the installation is an original. A contact
of a root on a spoke of that root is included just once. Repeated
labels vanish in the limit. This is [the earlier partition](../round-3/ATTACHMENT_DECOMPOSITION.md)
on one fixed graph. Use [M11](FIVE_CLASS_CORE_BUDGET.md) to cap the
first term.

## 2. Couple roots on one history

[M12](TWO_ROOT_RECURSION.md) is exact for one actual $X,Y$ pair on top
of the core. Here $XY$ is an original so it is installed by the end
of the prefix. The state accounts for killing a spoke through the
other root. For many labels [M13](SHARED_WITNESS_DUAL.md) allocates
loss prices with total at most one per core comparison, including
both same-side and opposite-side pairs of roots. This gives a finite
optimization upper for any realization. The finite strict improvements
of M13 do not imply a limiting price gap on these bands.

## 3. Low-degree pricing

The low degrees $.36,.30$ include the entire opposite exceptional
class. The core degrees into the two sides in whole units are
$(0,.338)$ and $(.278,0)$. Substituting these in the independent
[H16 minimum of the two star bounds](../round-3/JOINT_ATTACHMENT.md)
and including the multiple-root remainder gives $J-L\le
.0101463068373334$ by [the profile arithmetic](light_checks/profile.log).
This is too large for M11. The successful proof uses the low-degree
**population sizes** to bound live incidence at each internal degree,
rather than capping a whole history by the sum of star maxima.

## 4. The successful joint comparison

[Seven regions](SEVEN_REGION_CLOCKS.md) retain the three decreasing
fill stocks and the actual installed kernel on each side. The
[layered price](BILATERAL_CONCENTRATION.md) applies to each surviving
row and column of this same state. The full inversion integral then
prices changes on the two sides. This yields the upper for $q$ in
[H21](FIVE_CLASS_THEOREM.md). It does not assume the independent
core estimate is attained. Equivalently, the proof bounds the sum
of $J-L$ and the realized retained credit by a quantity computed
from class sizes, cap data and the split profile alone.

## 5. Four-label order restrictions

[The exact calculation](FOUR_LABEL.md) discounts the marginal
four-label upper by $106172407/93750000000$ using simultaneous
orders on shared ordinary pairs. Its remaining upper on $J$ exceeds
$.00867$, still larger than the sufficient external allowance. This
discount is independent of route 4 and is never added to that route.

## 6. A second, global obstruction

Discarding $Y$ alone puts the remaining prefix in the range of
[the variational theorem](GLOBAL_VARIATIONAL_RIGIDITY.md). Even a
larger neighborhood is separated from the unrestricted optimum by a
fixed amount. The conclusion relative to $B_*$ comes from route 4.
