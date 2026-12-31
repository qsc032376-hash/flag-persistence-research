# H21 · A cut neighborhood allowing arbitrary exceptional edges

Let $\mathcal P$ be the union of N and B in [the table](FIVE_CLASS_THEOREM.md).
For **any** triangle-free designated prefix from which deleting a set
of mass $e\le .0002$ leaves a normalized member of $\mathcal P$,
$$
 V_W\le .04372603 < B_* .                                      \tag{1}
$$
Indeed restricting to the retained labels preserves every successful
comparison entirely there. Credit on four distinct labels meeting
the outside is at most two per four-set by [the matching count](FOUR_LABEL.md).
Hence the upper for $c=1-e$ is
$$
 c^4\cdot .04369432627308862264+(1-c^4)/12.
$$
It increases with $e$ and gives (1), or $.04371018$ for $e\le .0001$.
For finite graphs add $(\binom N3+\binom N2)/N^4$ for comparisons
touching the outside on fewer labels, plus the retained self correction
$H_C/(2N^2)$. For marked laws use the retained sample and the same
four-set bound. Fractional deletions can be realized by private vertex
marks. There is no assumption about the internal edges of the deleted set.

**A uniform closed ball.** For any five-class kernel $W_0$ as above
and any triangle-free $W$ with cut distance at most $2\cdot10^{-8}$
from it, (1) holds. Here the cut norm is the supremum of absolute
integrals on measurable rectangles. Pass to a common pullback with
cut norm difference at most $\delta=2.1\cdot10^{-8}$, allowing for an
unattained infimum. Use the pulled-back classes of $W_0$ and write
$m_i^0$ for its whole-space omission degree into the opposite side
on class $i$. Discard rows whose omissions into the old opposite
side exceed $m_i^0+.00025$ and do the same for columns. Each whole
discarded side has mass at most $\delta/.00025<.0001$, since its
signed degree difference integrates over a single rectangle with
the opposite side, even when the threshold is class dependent.

Retained side masses lie in $[.4699,.47]$ and $[.5299,.53]$.
Divide the old upper omission degrees plus $.00025$ by the lower
opposite mass to bound the new relative omissions. The upper
exceptional fractions are $.022/.4699,.022/.5299$. The normalized
smaller side belongs to $[.4687,.475]$. For the relative mean,
before discarding the cross-hole mass is $.009\pm\delta$. Thus
$$
 .0357<
 \frac{.009-\delta-.0001(.53+.47)}{.47\cdot .53}
 \le \kappa_{\rm ret}\le
 \frac{.009+\delta}{.4699\cdot.5299}<.0378 .
$$
The [rational comparisons](focus2_coverage.py) place the retained
input in B. The caps force all retained originals to cross, by
positive common neighbors. Deleted labels need not respect that
coloring. This proves the all-order neighborhood assertion including
its boundary. [The larger global-only ball](GLOBAL_VARIATIONAL_RIGIDITY.md)
compares with the unknown unrestricted supremum instead.

## Extending the deletion range by a separate attachment bound

For a normalized retained profile in N or B one can allow $e\le .00036$
and conclude $V_W\le .04372616$. For T one can allow $e\le .0011$
and conclude $V_W\le .04372221$. These tests allow arbitrary triangle-free
reattachment. In the star bound $W$ of [H16 §2](../round-3/JOINT_ATTACHMENT.md),
divide the retained masses and the root degrees by $c$ first. For normalized
smaller side $a\ge.4687$ and nonnegative normalized root degrees $u,v$,
$$
 W/c^3\le 1/4+.0378/4+(.5-a)v-v^3/3
          \le 1/4+.0378/4+2(.0313)^{3/2}/3<.2632.
$$
The last step maximizes at $v=\sqrt{.5-a}$ and uses $\sqrt{.0313}<.177$.
With the indicated upper $U$ on the retained score use
$$
 c^4 U+.2632ec^3+(1-c^4)/12-ec^3/3 .
$$
It increases with $e$ since its derivative is
$c^3(.2632-4U)+ec^2(1-3\cdot.2632)>0$.
Use the same finite corrections as in (1). This is an alternative
to (1), with the multiple-label term counted once.
