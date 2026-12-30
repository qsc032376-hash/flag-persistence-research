# M03 · A fractional first-death allocation

Use the [comparison convention](ATTACHMENT_DECOMPOSITION.md). Number only
the core steps, from 1 to $m$. For each retained original $g$ let $b_g$
be its birth index, $d_g$ its first core-only triangle index, or $m+1$
if none. For $z\in E$ put $k_{zg}=1+$ the number of core steps preceding
the later of its two contacts to the endpoints of $g$. At exactly
the following core steps it witnesses a loss of that original relative
to restriction
$$
 I_{zg}=[\max(b_g,k_{zg}),d_g)\cap\mathbb Z.
$$
The actual lost slots for $g$ form the union. In particular their count
is $\max_z |I_{zg}|$, with empty maximum zero. Shared witnesses can
activate together in core time. Taking the sum of their lifetimes
can overcount by $|E|$, even if the contacts occurred at distinct
full times.

**Prices.** Choose arbitrary nonnegative numbers $\lambda_{zgt}$
before optimizing the separate root paths, with
$\sum_z\lambda_{zgt}\le1$ for every original $g$ and core index $t$.
Then
$$
 n^4L\ \ge\ \sum_z\sum_g\sum_{t\in I_{zg}}\lambda_{zgt}.
$$
The uniform choice is $1/|E|$ for a nonempty exceptional set.
For fixed realized paths one can charge exactly by giving each
occupied slot equally to its current witnesses. Those adaptive prices
must not be treated as independent inputs for maximization over paths.
For a finite optimization, minimizing the sum of the separate path
maxima over the displayed price simplices is an ordinary linear
program. Use one epigraph inequality per path. Any rational feasible
prices suffice for an upper bound, without a strong-duality assumption.

More explicitly, a slot $(g,t)$ of unit capacity can be assigned to
any witnessing root. For a proposed vector of nonnegative integer
demands $a_z$ from gains one wishes to pay for, a unit assignment
exists exactly when for each root subset $S$
$$
 \sum_{z\in S}a_z\le\sum_g\max_{z\in S}|I_{zg}|.
$$
Indeed duplicate each root $a_z$ times with the same incident slots
and apply Hall's theorem. For rational demands multiply both side
capacities by a common denominator and divide the assignment back.
This characterizes the feasible fractional payments on a history.
For a cost per slot the same construction uses those rational slot
capacities on the right in place of cardinality. An assigned slot is
one lost **comparison**, not another copy of a first-death event.

**Why one cannot pay every gain.** Take a retained path on three
vertices with its two edges original and an isolated external label.
Insert one contact to a retained endpoint, then the closing core
edge, then all other contacts. Retained originals earn at that
contact, but there is no core loss. The isolated-type construction in
[M01](SINGLE_ATTACHMENT.md) exhibits the same obstruction at positive
mass. Thus even unrestricted fractional demands for all such credits
cannot always be met.

**Collision.** Take a retained $K_{3,2}$ with parts $012$ and $34$,
and two isolates $5,6$. After the prefix insert
$05,35,06,36,12$ in order. Immediately after $12$, the retained
original $03$ is alive under restriction, yet both isolates witness
its death. Insert $01$ next, then finish arbitrarily. The two intervals
for $03$ both have length one and their union has length one. With
more isolates and their analogous contacts the overcount factor
can be arbitrarily large. The two-root test in
[the verifier](attachment_verify.py) checks the actual slots.
