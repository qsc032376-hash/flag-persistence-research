# Balancing contacts on the entire death measure

**H29, H31, M33–36.** This strengthens the two-sided local test in
[the variation proof](VARIATION_LOCAL.md) on the part singular to
the event clock. It applies at any optimal deterministic order of
a fixed positive-density binary designation. No global stationarity
or absolute continuity of deaths is needed.

Let $\gamma$ be the atomless unordered original death measure on
$[0,S]$, with $S$ the suffix mass. Partition the actual events into
finitely many measurable classes $R_i$. For every union $R$ of
classes define $C_\epsilon(R)$ and $C_0(R)$ as in the proof of (5)
of [the local test](VARIATION_LOCAL.md). Thus at a death $D$, a
positive mass of witnesses must have both legs either strictly
earlier than $D$ or in $R$ with time in $[D,D+\epsilon)$, and at
least one leg of the latter kind. For $C_0$ this must hold at every
positive scale. Set
$$
 c_R=\frac{d D_\#(1_{C_0(R)}\,dg)}{d\gamma},
$$
where $dg$ is unordered original mass. This is the conditional
availability of a death to block that advance, in $[0,1]$.

**Theorem.** There are two measurable probability vectors $u,v$
on the common classes at $\gamma$-almost every time. For every
union $R$, using sums of coordinates, they satisfy simultaneously
$$
 v_R\ge u_R/25,\qquad u_R\le(1+u_R-v_R)c_R .                 \tag{1}
$$
They are right and left contact fractions averaged over logarithmic
scales. On the absolutely continuous death part they agree with
the ordinary event densities. In particular, on the **whole**
death law,
$$
 1\le\sum_i c_{R_i}+\frac{24}{25}
       \big(\max_i c_{R_i}-\min_i c_{R_i}\big),\qquad
 \sum_i c_{R_i}\ge25/49.                                    \tag{2}
$$
Indeed $v=u/25+(24/25)w$ for a probability vector $w$. Sum (1)
on the classes, then bound the difference of the two averages.
The second assertion follows by bounding the range by the sum.
One can use the individual tests $c_R\ge u_R/(1+24u_R/25)$ too.

On a proper split take internal events and crossing holes as the
two classes. A death in either $C_0$ admits a single moving leg
with the other strictly earlier. Thus at least half the conditional
death population must admit **one fixed kind** of single-leg
obstruction at almost every death time, choosing the kind with
the larger $c_i$. If there are no deaths allowing both kinds at
that time, the simultaneous-only fraction is at most $24/49$.
More generally it is at most the fraction admitting both plus
$(24/25)|c_1-c_2|$, by (2). On the absolutely continuous part
the imbalance term may be dropped by (1). Conditional statements
here are Radon–Nikodym statements and give inequalities on all
Borel time sets upon integration.

## The two time fractions

The birth law of $R$ has density $B_R$ relative to suffix time,
between zero and one. Extend it by zero outside the clock. Put
$$
 U_R(t,\epsilon)=\frac1\epsilon\int_0^\epsilon B_R(t+x)\,dx,\qquad
 V_R(t,\epsilon)=\frac1\epsilon\int_0^\epsilon B_R(t-x)\,dx .
$$
Average these functions for $\epsilon=e^{-z}$ over $0\le z\le n$
with probability $dz/n$. Take a common weak-star subsequential
limit in $L^\infty(\gamma)$ for the finitely many coordinates,
using separability of $L^1(\gamma)$. This gives $u,v$. Their sums
are one by the uniform event clock and absence of endpoint atoms.
Lebesgue differentiation gives the claim on the absolutely
continuous part. Fixed positive rescalings of $\epsilon$ give
the same limits by translation in $z$.

## Window estimate, including singular times

The [Round V window bound (1)](../round-5/ZERO_DEFECT.md) implies
that the average location of deaths on any interior time interval
of length $l$, measured from its left endpoint, is at least $l/6$
when there are any. This follows by Tonelli. Apply it on
$[y-\epsilon/5,y+\epsilon]$ to get
$$
 \int_{y-\epsilon/5}^y(y-t)\,d\gamma(t)
 \ \le\int_y^{y+\epsilon}(t-y)\,d\gamma(t).
$$
Multiply by $2B_R(y)\phi(y)/\epsilon^2$ and integrate, for any
nonnegative continuous $\phi$ compactly supported in the interior
and sufficiently small $\epsilon$. Interchange $t,y$ and replace
$\phi(y)$ by $\phi(t)$ at an error bounded by twice its modulus
at $\epsilon$ times the total death mass. For $\widehat U$ use
density $2x/\epsilon^2$ in place of $1/\epsilon$ in $U$ and similarly
for $\widehat V$. We get
$$
 \tfrac1{25}\int\phi(t)\widehat U_R(t,\epsilon/5)\,d\gamma(t)
 \le \int\phi(t)\widehat V_R(t,\epsilon)\,d\gamma(t)+o(1).
$$
The weighted and unweighted means have the same logarithmic limit.
Indeed integration by parts gives
$\widehat U(t,\epsilon)=2U(t,\epsilon)-2\int_0^1 zU(t,z\epsilon)\,dz$.
Use the fixed rescaling property and dominated convergence, also
for $V$. Thus $u_R/25\le v_R$ almost everywhere by continuous
testing and regularity. The factor $1/25$ comes from the length
ratio squared. No pointwise tangent density of $\gamma$ was used.

## Perturbing a whole neighborhood of a compact time set

Fix any compact $K\subset(0,S)$. Advance just the events of $R$
whose old times are within distance $\epsilon$ of $K$, all by
$\epsilon$. Call this family $R'$ and sort the resulting priorities
as in the proof of the local test. Before lowering deadlines, every
death in $K$ gives a gain of $\epsilon U_R(D,\epsilon)$. Others
give nonnegative gains. A deadline needs lowering by at most
$\epsilon$, and only on $C_\epsilon(R)$ with $D$ within
$2\epsilon$ of $K$. The new event mass in $[D-\epsilon,D)$
is at most $2\epsilon$. For $D\in K$ it is exactly
$$
 \epsilon[1+U_R(D,\epsilon)-V_R(D,\epsilon)]
$$
since the entire two-sided window is in the selected neighborhood
and $K$ is interior. This counts moved and unmoved events in one
history. On $K$ replacing $C_\epsilon(R)$ by $C_0(R)$ after
division by $\epsilon$ costs $o(1)$ by nesting and finiteness.
The charge outside $K$ likewise vanishes by continuity from above
of the measure of shrinking neighborhoods. Hence optimality gives
$$
 \int_K U_R\,d\gamma
 \le\int_K(1+U_R-V_R)c_R\,d\gamma+o(1).
$$
Average and use weak-star convergence, testing also against
$1_K c_R$. Regularity and arbitrary compact $K$ give the other
inequality in (1). This proof selects a different legal competitor
for each test. The same limiting contact vectors satisfy all tests
because their defining averages used only the unmodified order.

The result permits protected advances, and does not force zero
defect. In particular it does not show that the singular component
vanishes.
