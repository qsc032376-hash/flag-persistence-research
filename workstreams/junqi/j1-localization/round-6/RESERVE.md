# One capacity test combining installations and all subpromotions

**H29–31, M35, M40.** Work on a proper bipartition with fixed uniform
original death ranks $r$, with the notation and assumptions of
[the rank theorem](DEATH_RANK_DUAL.md). In particular $I$ consists
of internal events and $F$ of crossing holes. The two slot spaces are
$\mathcal I,\mathcal F$. For $X\subseteq\mathcal I$ use $N(X)$ from
that theorem, and let
$$
 P_X=\{f\in F:|N(X)_f|=0\}.
$$
This is a set of hole **labels**. Null sets are immaterial. Put
$$
 Q_0=h^2/2+hS-\int_I t_e\,de,\qquad
 \delta=\sup_X(|X|-|N(X)|).
$$
The best fixed-rank lower bound for the old prefix is $Q_0+\delta$.
We now allow promotions and recompute the internal advances and all
the prices of the surviving holes together.

## The augmented test

For $f=ij\in F$ put
$$
 l_f=\min(t_f,\operatorname{ess\,inf}_{k:ik\in I}a_{ik},
                 \operatorname{ess\,inf}_{k:jk\in I}a_{jk}),
$$
using $h$ on empty fibers. Every triangle witnessing a new original
$f$ uses an incident internal pair with price at least $l_f$. The
internal floors here are computed entirely with old originals.
Define nonnegative prices
$$
 u_f=|\{e\in I\cup F:t_e<l_f\}|,\qquad
 w_{fg}=1-1_{t_g<l_f}-1_{t_f<l_g}\quad(f,g\in F).
$$
The last two indicators are disjoint because $l\le t$. For a measurable
$P\subset F$ put
$$
 A(P)=\int_P u_f\,df+\tfrac12\int_{P\times P}w_{fg}\,df\,dg
     =|P|^2/2+\int_P |\{e\in(I\cup F)\setminus P:t_e<l_f\}|\,df .
$$
The equality follows by exchanging the two variables in one cross
term. It accounts for loss of the events which themselves get promoted.

Keep the internal supply $\mathcal I$ and the usual nearby requests
in $\mathcal F$, with exactly their original conflict measure. Add
two disjoint request spaces, with the following incidence laws.

* A request at $f$ has mass $u_f\,df$. Project conflict incidence
  onto the internal slot and the **label** $f$ of the hole slot,
  and weight by $u_f$.
* A request at $(f,g)$ has mass $w_{fg}\,df\,dg/2$. Use the sum of
  the two projections attaching to one of $f,g$ with the other
  integrated independently, weighted by $w_{fg}/2$.

Use a single unit of capacity per unit of supply and the stated
request capacities. Write $M$ for maximum ordinary matching mass
and $M^+$ for maximum matching mass including both additions, taking
suprema over densities as in §4 of the rank theorem. Define
$$
                       Z=A(F)-(M^+-M)\ge0 .
$$

**Theorem.** In this notation
$$
 C\ \ge\ \sup_{P\subseteq F}V_{W\cup P}
       \ \ge\ Q_0+\delta+Z.                                      \tag{1}
$$
At any minimizing death ranking for $W$ this implies $C-V_W\ge Z$.
In particular a globally maximizing bipartite designation must allow
**all** additional demand and the ordinary maximum simultaneously,
to arbitrary accuracy. All three demand types compete for the same
slots. There is no assumption that an ordinary optimal matching may
be frozen while the extra requests are routed.

**Proof.** All the request marginals of the indicated incidence laws
are absolutely continuous relative to their capacities. This follows
from the bounded marginals in the ordinary test, projection in the
slot time, and the extra weights. The same holds on supply. Hence
the cover proof of [§4](DEATH_RANK_DUAL.md) applies to the enlarged
bipartite incidence space. A cover leaving $X$ on the supply side
unpaid must cover $N(X)$, the positive-weight unary labels outside
$P_X$, and the positive-weight ordered pairs with at least one
coordinate outside $P_X$. These requests also suffice by Fubini.
Thus
$$
 M^+=|\mathcal I|+A(F)-
       \sup_X\{|X|-|N(X)|+A(P_X)\},\qquad M=|\mathcal I|-\delta .
$$
This proves nonnegativity and identifies $\delta+Z$ with the
augmented supremum.

For each trial $X$, move the ordinary cover
$(\mathcal I\setminus X)\cup N(X)$ to the bottoms of the fibers.
The resulting internal priorities are $t_e-|X_e|$ and hole priorities
are $|N(X)_f|$. They satisfy the old triple constraints. Promote
**all** $P_X$ and sort the rest in this one order. The promotion
does not change their old priority zero. The old guarantee at the
promoted events was $h|P_X|$, now replaced by a prefix increment
$h|P_X|+|P_X|^2/2$. Every new original $f$ also receives all the
remaining events whose cap is strictly below $l_f$. Their actual
priority is at most the cap and an internal witness cannot yet be
present. These additional successes are disjoint from those of old
originals. They yield precisely the second term in the alternate
expression for $A(P_X)$ as a lower bound. There is no use of a
nonstrict priority comparison. The old support and all promotions
remain bipartite. Sampling preserves the strict successes, including
when private keys break priority ties. Taking the supremum proves (1).

## A local form of the obstruction

Suppose $X$ achieves $\delta$. This holds for example by fractional
cover compactness and thresholding. Every $Y\subseteq X$ then gives
$$
 C-V_W\ \ge\ A(P_Y)+|N(X)\setminus N(Y)|-|X\setminus Y|
$$
at a minimizing rank. The first term prices new comparisons, the
second recovers the ordinary demand no longer needed. At a maximizer
one must have $|P_X|=0$ and the sum of those two terms must fit in
the **single** released internal capacity. Merely checking ordinary
matching and reserving the released capacity a second time for the
promotions would miss this test. The test with $Y=\varnothing$
alone only compares to full promotion at the fixed ranks. We have
no proof that $Z>0$ at every positive-defect maximizing candidate.

## Integer controls

On finite masks replace integrals by counts, and $|P|^2/2$ by
$|P|(|P|+1)/2$ because of inclusive lifetimes. Thus give each unary
label one additional unit and use unordered **distinct** pairs with
demand $w_{fg}$. The same proof works with integral slots and ordinary
finite matching. [dual6.py](dual6.py) compares the augmented matching
against exhaustive choice of $P$ with the internal slots adjacent
to $P$ forbidden. For each such choice the other ordinary demands
are minimized by matching. This is equivalent since for a fixed
$X$ all $P\subseteq P_X$ are available and $A$ is increasing.
For 1,236 rankings of proper noncomplete nonempty masks on the
$2+3$ split the joint guarantee is checked against the
**maximum** of the chronological DP values over all completed masks.
Each internal slot sees a conflict up to null sets. Indeed for a slot
above its floor and below its cap, some endpoint has a positive
measure of original spokes ranked above the slot. The other legs
must be holes by the floor definition. Thus full promotion has to
cover all internal slots in this test. The same proof with weak
upper endpoints applies in the integer model. On the fixed ten-label ranking at the end of
the script the old, full and joint guarantees are respectively
329, 326 and 330. The last is strictly better than either endpoint
test. These are guarantees at specified ranks, with no assertion
about the optimum after minimizing over rankings.
