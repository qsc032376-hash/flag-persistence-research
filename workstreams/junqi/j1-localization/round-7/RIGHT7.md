# H34, H36 and H38 · Forward balance on the entire death measure

This note removes the imbalance allowance in the forward test of
[Round VI](../round-6/SINGULAR_CLOCK.md). It works at any attaining
deterministic order of a fixed binary, triangle-free designation of
positive mass. It uses the window exchange theorem in [H38](RANK7.md).
The death measure may be singular continuous. No unrestricted
stationarity is needed.

## The right-hand test

Let $b_e$ denote birth in suffix mass time in $[0,S]$ and $D_g$ the
maximal death deadline of an original $g$, with $b=0$ on originals.
Let $\gamma$ be the image of unordered original mass under $D$.
For a measurable family $R$ of events define $C_\epsilon(R)$ as
in [Round VI](../round-6/VARIATION_LOCAL.md). On $g=ij$ there
must be a positive mass of third labels $k$ such that each leg
$ik,jk$ is either strictly earlier than $D_g$, or belongs to $R$
and has birth in $[D_g,D_g+\epsilon)$. At least one leg must
satisfy the latter test. Write $C_0(R)=\bigcap_n C_{1/n}(R)$ and
$c_R(t)$ for the conditional probability of $C_0(R)$ given death
at $t$. These are measurable tests by integration on triples.

**Theorem.** For $\gamma$-almost every $t$,
$$
 \boxed{\displaystyle
 \limsup_{\epsilon\downarrow0}
 \frac{|\{e\in R:t<b_e<t+\epsilon\}|}{\epsilon}
 \ \le\ c_R(t).}                                              \tag{1}
$$
The same full-measure set works for any specified countable list
of families, including all finite unions of cells of a countable
partition. A null set independent of all possible measurable $R$
is not asserted.

**Proof.** Pass to the optimum $r=d(D),\,p=d(b)$ in [the joint
rank representation](../round-6/DEATH_RANK_DUAL.md), where $d$
is cumulative death mass. The actual chronology has $D=B(r)$,
$b=B(p)$ for positive prices by the window theorem and
[H38 §1](RANK7.md). Here $B(u)=|\{e:p_e<u\}|$ is continuous and
strictly increasing for $0<u<h$. The possible initial free interval
does not affect an interior rank. Use $u\in(0,h)$ and $0<v<h-u$.
Apply H38 (9) on the descending window of ranks $(u,u+v)$ to
$X=R\cap\{u<p<u+v\}$. Write $l=B(u+v)-B(u)>0$. By H38 (4) the
new event set is precisely this price interval before intersecting
with $R$, up to null sets.

Let $k_{u,v}(s)=w(u+v-s)$ on $u<s<u+v$, where $w$ is the window
weight of H38. The crucial properties are
$$
 k_{u,v}\ge0,\quad k_{u,v}\ \text{nonincreasing in }s,\qquad
 \int_u^{u+v}k_{u,v}(s)\,ds=l .
$$
For $l<1/n$ every member of the forced original set $F(X)$
lies in $C_{1/n}(R)$ up to null sets. Indeed on a positive
measure of witnesses all legs eligible at $r_g$ lie in $X$,
so have birth between $D_g$ and $B(u+v)$, while any ineligible
leg was strictly earlier. This uses both eligible legs when
necessary. With $c^{(n)}(s)$ the conditional probability of
$C_{1/n}(R)$ given rank $s$, we get
$$
 \frac{|X|}{l}\le
 \frac{1}{l}\int_u^{u+v} k_{u,v}(s)c^{(n)}(s)\,ds
 \le\sup_{0<y\le v}\frac1y\int_u^{u+y}c^{(n)}(s)\,ds .         \tag{2}
$$
The last step integrates the superlevels of the decreasing
weight. Each is an interval starting at $u$. The bound works
even when the weight is unbounded or $l/v$ tends to zero.

Fix $n$ first. At Lebesgue-almost every original rank $u$ the
last expression tends to $c^{(n)}(u)$ by right differentiation.
Use the intersection over all $n$, then pass down to $C_0(R)$
by monotone conditional convergence. All sufficiently small
right windows at $t=B(u)$ occur this way by continuity and
strict increase. The image of rank Lebesgue measure is $\gamma$,
which has no endpoint atoms. This proves (1). In particular
we have not differentiated the death law in event time.

The decreasing weights in (2) select the left endpoint of a rank
interval. They do not justify the reflected assertion about events
just *before* death.

## Consequences for the same time and disjoint budgets

For a fixed finite partition every accumulation vector of the
forward event proportions satisfies $\pi(R)\le c_R(t)$ on every
union of cells, at $\gamma$-almost every $t$. These vectors sum
to one. In particular the sum of the upper forward proportions
of the cells, even when approached at different scales, is at
most the sum of their availabilities, which therefore is at
least one. Extending this sum to a countable partition would
require control of escape to the tail. We use finite partitions.

Suppose at a given range of death times that almost every
dying original crosses a **fixed** cut. Take internal events
and crossing events as the two families. Membership in either
$C_0$ then requires one moving leg of the specified kind, with
the other leg strictly earlier. Write $z_i(t)$ for the conditional
fraction admitting exactly $i$ of these two kinds. Let $\omega(t)$
be the limsup minus the liminf of the fraction of internal events
in the forward window. Summing (1) gives
$$
             \boxed{z_0(t)+\omega(t)\le z_2(t)}                \tag{3}
$$
since the two upper limits sum to $1+\omega$, and the two
availabilities sum to $1-z_0+z_2$. In particular the same inequality
holds after integration over **any** Borel set of those times.
Without double availability the simultaneous-only fraction
vanishes and the forward contact proportion has a limit. This
applies on a proper split and on the entire common terminal
split of [H36](ODD7.md), including its singular death times.
In the latter application the early originals need not cross
that split. For a cut with a fraction $j(t)$ of monochromatic
deaths, define $z_i$ on crossed deaths as a fraction of all deaths.
Then $z_0+\omega\le z_2+j$ by allowing each other death twice.

Within either event kind, refine into finitely many subfamilies.
On crossed deaths $C_0$ of a union of these subfamilies is
the union of their $C_0$ sets by the single moving leg, nesting
and finiteness. When all deaths cross, at a common accumulation
vector the corresponding forward demands admit a fractional
allocation to the Boolean cells of these witness sets with unit
capacity per original. Indeed (1) supplies every cut inequality
for the finite bipartite flow problem. This allocation is for
one event kind at a time. Combining two independent such flows
could spend a doubly available death twice. Formula (3) records
the obstruction from that overlap.

[The finite controls](right7.py) test the directions of (2),
the overlap debit and limits of a simultaneous allocation.
They do not establish the differentiation argument.
