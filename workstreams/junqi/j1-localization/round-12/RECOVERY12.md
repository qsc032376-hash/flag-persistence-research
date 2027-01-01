# H60. When the loss survives sorting the prices

In [the bridge](BRIDGE12.md) $L$ is a guaranteed-comparison loss.
Here is a sufficient condition for an **actual time loss** that
does not require the new ranking to stay optimal, or even to
stay unchanged. The test uses old blockers and the incidence of
the raised crossing events at a finite collection of cuts. It
is independent of the tie order in the new sort.

Use the same H59 move on a single window. In this note
$\beta'$ denotes the mass distribution of new event prices, with
possible atoms. Let $q'$ be the designated score with maximal
death tags after sorting by the new prices, breaking ties by any
admissible refinement. Then
$$
                  q'=C-L+G,\qquad 0\le G\le L .
$$
The [rank theorem](../round-6/DEATH_RANK_DUAL.md) gives the lower
bound, and unrestricted optimality gives the upper bound. For a.e.
old original $g=ij$ we have
$\operatorname{ess\,inf}_k\max(p_{ik},p_{jk})=r_g$ by
[H38 (2)](../round-7/RANK7.md). Thus at any price $t>r_g$ there
is a positive-measure set of old strict blockers, meaning both
legs have price below $t$. A positive-measure set of strict blockers
at **new** prices rules out survival at that event. This follows
also by conditioning in disjoint sampling, since the probability
that a sample avoids a fixed positive fiber tends to zero.
Strict inequalities in both legs avoid every issue of ties.

Any extra comparison counted by $G$ has $r_g<t$ up to null sets
by the uniform rank and independent event sampling. If $r_g<u$,
choose an old blocker threshold strictly between $r_g$ and
$\min(t,u)$, where no leg can have been raised. If $t>v$ take
old blockers at $t$, since every raised price is at most $v$.
Thus extras require $u<r_g<t\le v$, and in particular $g$
crosses the cut. This localization uses neither absolute continuity
of deaths in physical time nor absence of atoms of $\beta'$.

## A finite test with a shared budget

Take any finite partition of $(u,v]$ into bins $(a,b]$. Within
each bin choose $u\le c\le a$. For a window original $g=ij$ of
rank below $c$ let
$$
 B_g(c)=\{k:\max(p_{ik},p_{jk})<c\},\quad
 H(c,a)=\{f:\ f\text{ crossing event},\ p_f<c,\ p'_f>a\}.
$$
The first set has positive measure a.e. For such a blocker let
$f(g,k)$ be the unique crossing leg, possibly an original.
At a recovered comparison at $t\in(a,b]$ one must have
$f(g,k)\in H(c,a)$ for **almost every** $k\in B_g(c)$. Indeed
only crossing events can be raised, and all other old legs
below $c$ remain strictly below $t$. The strict sign at $a$
is valid even for $c=a$.

Choose any measurable density $\lambda_g$ on $B_g(c)$ with
total mass at most one per original. Write $m_g$ for that mass
and let $w(f)$ denote the marginal density on crossing events of
$dg\,\lambda_g(k)\,dk$ under $f(g,k)$, using only $u<r_g<c$.
This density exists by Fubini, counting both orientations into
the same physical event. The following number bounds the extra
original mass at **each** time of this bin, up to null sets.
$$
 Z_{ab}= b-c+\int_{u<r_g<c}(1-m_g)\,dg+\int_{H(c,a)}w(f)\,df .
$$
Indeed the first term covers ranks between $c$ and $t$,
and the other terms bound the indicator of possible recovery
on the remaining ranks by the previous blocker condition.
The same original cannot contribute more than one unit inside
those last two terms. One can use a certified upper on the total
marginal of each crossing event, even if no assignment is optimal.
For example use constant density $1/\gamma$ on each of the old
fibers of size at most $\gamma>0$ and reciprocal fiber size on
larger ones. Then $m_g=\min(1,|B_g(c)|/\gamma)$ and
$w(kj)\le (d_k+d_j)/\gamma$, where $d$ is incidence degree
in originals of ranks in $(u,c)$. The sum of the two degrees
counts both possible original legs once and is at most one.

Take the best available upper within each bin, including the
trivial $b-u$. With $Z=\sum_{(a,b]}\beta'((a,b])Z_{ab}$ we have
$$
          \boxed{\quad G\le Z,\qquad C-q'\ge L-Z.\quad}        \tag{7}
$$
The price mass weights count events in disjoint bins even when
their blockers use the same leg. This works without choosing the
best possible $c$ or $\lambda_g$. As a useful variant one may
take any old threshold $c\le a$ and discard from $B_g(c)$ all
legs whose crossing contact changes upwards, **before** choosing
the density. The last term then vanishes. In particular suppose
that a.e. window original has old essential infimum $r_g$ even
on witnesses with a crossing leg outside the raised set.
Taking $c=a$ and normalizing on these surviving fibers gives
$Z\le S\max(b-a)$. Hence $G=0$ by refinement. This condition
allows arbitrary downward moves on the other leg.

## Two strict comparisons

For a positive source $x$ take the parameter choices of
[H60 (2)](SIX12.md). If a certified capacity upper is less
than $\kappa x^2/(48H)$ and the blocker estimate gives
$Z\le\kappa x^2/16$, then **every** such sorted chronology
satisfies
$$
                      C-q'>\kappa x^2/16 .
$$
This statement allows $m=n$. Equally, any strict lower from
[H60 (4)](BRIDGE12.md) exceeding the blocker budget gives a
strict true-time loss. It applies to the specified price trial.

Even without a blocker calculation the extra comparisons all use
crossed originals. Thus $|k_A-2|\le1$ on them. The old-to-trial
change before recovery has signed color integral $m-n$, so
[H61 (4)](PRESSURE12.md) applied to the actual comparison law gives
$$
                 C-q'\ge \kappa (|m-n|-\min(L,Z))_+^2 .       \tag{8}
$$
Use $L$ alone in the minimum if no $Z$ is available. This is
an alternative to (7). It uses nonnegative four-label comparisons
at fixed protected marks which survive reweighting. There is no
claim of a general bound $Z<L$ for balanced sources. In particular
failure to find a good density cannot certify that recoveries
really occur.
