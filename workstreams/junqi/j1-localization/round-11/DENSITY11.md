# H55. A uniform density obstruction in both directions

The essential support test (11) in [the window argument](NEUTRAL11.md)
allows arbitrarily thin fibers. The next result forces a lower
bound on actual **four-label measure**, even if the transfer of slots
through a matching is singular. The quantitative function below is
deliberately small. No regularity of the death-time distribution
beyond the rank convention is needed.

## Statement

Keep the same window and assumptions of unrestricted attainment.
Let $\Gamma$ be product measure on ordered $(k,i,j,\ell)\in A^2 B^2$
of configurations with

* window originals $ij,k\ell$,
* mutable internal events $ki,j\ell$,
* a mutable crossing hole $kj$ and any crossing hole $i\ell$.

Let $x$ be the volume lowered in either directional top move and
$L$ its net price cost including required raises. For $0<\tau\le1/8$
put $n=\lceil1/\tau\rceil$. With $\delta$ defined below,
$$
 \boxed{
 \Gamma<\delta(\tau/n^2)
 \quad\Longrightarrow\quad
 L\ \ge\ (x-9\tau)_+^2/6-5\tau .
 }                                                            \tag{14}
$$
For internal source the right side improves to
$(x-3\tau)_+^2/6-4\tau$. In particular a positive neutral block,
or even one with $L\le x^2/12$, forces
$\Gamma\ge\delta(\tau/n^2)$ at $\tau=x^2/100$, since $x\le1/16$.
The same holds for arbitrary measurable sources by top expansion.
For a general feasible change with the same frozen prices,
the lattice decomposition in §3 of the window argument gives
$$
 \|p'-p\|_1\le L+36\tau+2\sqrt{12(L+10\tau)}
$$
under the density hypothesis. Indeed apply (14) to each of the two
directions and use Cauchy–Schwarz on the sum of square roots.

## A removal estimate for five pair relations

Use four separate copies of the probability space, one per role
$k,i,j,\ell$. On the five pairs other than $i\ell$ specify measurable
binary relations. For $0<\eta<1$ define
$$
 d=\eta/16,\quad z=(d/2)^3/16,\quad
 K_0=1,\quad K_{s+1}=K_s 2^{3K_s},\quad
 K=K_{\lceil 5/(dz^4)\rceil+1},\qquad
 \delta(\eta)=\tfrac12\left[\frac{d}{2K}\frac{(d/2)^3}{2}\right]^4 .
$$
If joint product measure is less than $\delta(\eta)$ we can erase
sets of **total pair measure** at most $\eta$ from these relations
so that almost no quadruple satisfies all five.

Here is a proof including the uniformity in the input space.
Start each role with the trivial partition. A positive cell pair
is regular if on every subrectangle of relative side masses at
least $z$ its density differs from its mean by at most $z$.
As long as the sum of irregular pair masses over the five
relations exceeds $d$, choose one violating subrectangle per
irregular pair and refine by all its sides simultaneously. Each
part splits into at most $2^{3K_s}$ parts at step $s$. The sum
over relations of the integrals of squared cell means increases
by more than $dz^4$. Indeed its gain is the integrated square
of the change of means, and on each selected subrectangle Jensen
gives at least $z^2$ times relative area at least $z^2$. The sum
is at most five, proving termination within the stated size.

Erase irregular cell pairs and cell pairs of density below $d$,
then all relations touching parts of mass below $d/(2K)$. Total
erased mass is at most $d+5d+6d<\eta$, using degree at most three
on the four roles. If some choice of four parts retains all five
cell pairs, choose the labels successively. For each future role
keep the common candidates in its part. Before a choice each such
set has relative mass at least $(d/2)^3$. For a future adjacent
role fewer than a $z$ fraction of the current part have degree
below $d/2$ relative to its current candidate set, by regularity.
Avoid these labels for all future neighbors. This leaves at least
$(d/2)^3-3z\ge(d/2)^3/2$ of the current part, preserving at
least a $d/2$ fraction on every required update. Integrating the
four sequential choices gives at least $2\delta(\eta)$ joint
measure before erasure, impossible. Null parts may be discarded.
This proves the estimate with measurable erasures.

## Turning erasures into legal comparisons

Use $n$ rank bins $(a,b]$ partitioning $(u,v]$ equally, each of
width at most $\tau$. For internal lowering take $\bar p$ to be
the feasible prices **after** the minimal union move. For crossing
lowering take $\bar p$ to be the old prices. For every ordered
pair of bins form these five relations.

1. $ij,k\ell$ are window originals in the first and second bins,
   respectively.
2. $ki,j\ell$ are mutable internal events of $\bar p$-price at
   most the respective **left** bin endpoint.
3. $kj$ is a mutable crossing hole.

All five together force $i\ell$ to be a hole by (10), using
feasibility of $\bar p$ at the larger of the two deadlines.
Thus their product measure is at most $\Gamma$. Apply the removal
estimate for each pair of bins with $\eta=\tau/n^2$ and take
unions. Map each role pair back to actual unordered labels,
erasing an event or original if either orientation was erased.
The unordered measure of this union is at most the sum of the
ordered erasure measures, at most $\tau$. Denote the marked sets
of originals, internal events and crossing holes by $D,F,B_0$.
For unmarked $kj$ there cannot be positive fibers on **both**
sides through unmarked labels and edges satisfying the bin tests.
Otherwise the two independent choices conditional on $kj$ would
give positive mass of surviving quadruples, by Fubini and the
finite bin partition. This assertion is a.e. in $kj$.

We use H52's pressure inequality in each partial trial exactly
as in [§4](NEUTRAL11.md). Protect the prefix and forget suffix
credits on $D$ when necessary. Compared with formal price
accounting this costs at most $|D|S\le\tau$ both in total loss
and absolute color integral, because each discarded original
crosses. The remaining comparisons are guaranteed after sorting
and under density change. No erasure removes a physical event
from the chronology.

### Internal sources

Restore all lowered events in $F$. On each other lowered event
increase its proposed price by $\tau$, capped at the old price.
This reduces savings by at most $h|F|+\tau S\le\tau$ in total.
For each color separately retain the resulting lowerings $x_i$
and raise by the minimum requests $y_i$ from window originals
outside $D$, enforcing all frozen-leg floors. All these requests
are subsets of the old union. A common request at $kj$ outside
$B_0$ would have both unmarked internal legs **before** this
rounding more than $\tau$ below the corresponding ranks, hence
in their indicated bin tests. Indeed the old crossing price was below
each requested deadline, so the old internal price reached it.
Capping at that price cannot cause a surviving request.
This contradicts removal. Thus
$\sum x_i\ge x-\tau$ and $\sum y_i\le x+L+\tau$, since common
requests over $B_0$ have volume at most $h|B_0|$.
The pressure test gives
$$
 y_i-x_i+\tau\ge (x_i-\tau)_+^2/3 .
$$
Sum and use convexity to obtain the stronger internal bound.

### Crossing sources

Restore lowerings of all crossing holes in $B_0$. For the two
trials first raise every mutable internal price by $\tau$ capped
at $v$, raising those in $F$ all the way to $v$. This costs
at most $h|F|+\tau S\le\tau$ per trial. A remaining lowered
crossing hole cannot still need unpaid raises of both colors
for originals outside $D$, since the **old** internal prices
would pass both bin tests. Partition the lowered holes according
to the single color still needed, assigning empty cases freely.
For each group take the common preliminary raises, its own
lowerings $x_i$ and the remaining required raises $y_i$.
These remaining raises use disjoint colors and are subsets
of the original compensators. Thus $\sum y_i\le x+L$ and
$\sum x_i\ge x-\tau$. The preliminary raises and lost credits
on $D$ have combined absolute color cost at most $2\tau$, so
$$
 y_i-x_i+2\tau\ge (y_i-2\tau)_+^2/3 .
$$
In particular $\sum y_i\ge x-5\tau$. Sum the two inequalities
and apply convexity to get (14). The allowances for preliminary
raises are paid in **each** comparison. This avoids inferring
that separately available pressure can be added for free.

The main limitation is quantitative and structural. A supply of
many induced pairs can coexist with the pressure tests. No
conclusion about realizability of such a neutral optimum follows
from density alone.
