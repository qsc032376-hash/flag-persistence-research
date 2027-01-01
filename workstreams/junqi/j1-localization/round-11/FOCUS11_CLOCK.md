# H58 · A first passage test for root stationarity

**Domain.** Use the asymptotic designated problem with unordered pair
mass, triangle-free originals of mass $h\in[.24007,.24013]$ and a
measurable test cut with both masses in $[.4996,.5004]$. This cut can
differ from both the pivot and the terminal coloring. Use relative
crossing omission degrees on rows and columns, dividing by the mass of
the opposite part. Their maxima are bounded by $k,l$, with caps
$k_0,l_0$ off sets of respective **part probabilities** at most
$e_A,e_B$. The extra row condition $(c,\eta)$ means that at most
$\eta$ of row probability exceeds $c$ in relative omission. All
bounds are inclusive. Each line is sufficient on its own.

| Test | $k,l$ | $k_0,l_0$ | $e_A,e_B$ | $(c,\eta)$ | Conclusion |
|---|---|---|---|---|---|
| D | .800, .286 | .025, .019 | .032, .086 | .61, .005 | $V_W\le .043682911168199$ |
| E | .800, .285 | .025, .018 | .028, .085 | .49, .011 | $V_W\le .043691290210101$ |
| F | .800, .285 | .025, .018 | .028, .085 | .49, .0125 | $V_W\le .043715949367314$ |
| G | .7825, .285 | .025, .0175 | .0275, .085 | .48, .015 | $V_W\le .043662369228060$ |
| P | .425, .425 | .015, .026 | .065, .038 | none | $V_W\le .043515525194751$ |
| T | .970, .300 | .025, .020 | .035, .090 | .61, .015 | $C-V_W>6\cdot10^{-7}$ |

The profile name G is distinct from the crossed original set $G$ below.
Here $V_W$ is the supremum over all legal chronological suffixes
of the given prefix and $C$ the unrestricted supremum. D, E, F, G and P
are **CLOSED-ALL**, using the
[benchmark](../../e6-final/BENCHMARK.md) $B_*>.04372729$.
T is **CLOSED-GLOBAL**. In T every order scoring at least
$.04372629$ admits an explicit improving reweighting. Only the
choice between two complementary sets depends on the history.
There is no conclusion about a free Betti extension of this prefix.

## 1. One chronology and one signed test

Let $G$ consist of the crossed originals of mass $H$ and $M$ of the
internal ones of mass $I=h-H$. No two typical columns can be adjacent
by $l<1/2$. In D, E, F, G and T both endpoints of every internal original
lie in the exceptional rows up to null sets, by $k+k_0<1$ and
triangle-freeness. With $z$ the product of the side masses, write
$$
 I_0=(.5004e_A)^2/4,\qquad H_0=.24007-I_0,\qquad
 d=.0394\le\kappa=1-H/z\le D_0=.0415.
$$
Mantel gives $I\le I_0$ and the mean bounds use
$z_0=.4996\cdot.5004\le z\le1/4$. In P set $I_0=0$
because both caps are below a half.

Through the end of the original block all originals can be protected
by triangle-freeness. Increase any shorter tags to this endpoint.
Take the original order after this normalization, of score $q$.
For the clock alone demote $M$ to the start of the suffix. All of $G$
live through it and keep their old protections for the rest. Let
$x,y$ be the internal radii on the two parts, so the installed
internal masses in the demoted problem are $a^2x^2/2,b^2y^2/2$,
where $a,b$ are the masses of the respective parts.

In T choose as first part whichever radius first reaches $.4$, with
either choice for a tie. Thus on the entire trajectory
$$
                  x\ge .4\quad\text{or}\quad y\le .4.          \tag{1}
$$
This remains valid on plateaus. The demoted block itself is too
small to reach either threshold. In P take the row part first, and in
D, E, F and G the smaller part first. These five tests omit (1).

Count successful four-label comparisons of the original chronology
by the number $j$ of labels on the first part. Write $q_j$ for
their masses, $\sum q_j=q$, and set
$$
 \Delta=\sum_{j=0}^4(j-2)q_j,\qquad
 \mathcal D=\Delta-(4a-2)q .
$$
In the unrestricted problem multiply the first-part vertex measure
by $1+\tau$ and divide all measure by $1+a\tau$. Keeping the same
order and the old comparisons gives score at least
$$
                 \frac{\sum q_j(1+\tau)^j}{(1+a\tau)^4}.        \tag{2}
$$
The new law for $\tau>-1$ is equivalent to the old one, so all
triple witness inequalities persist. Rerank old pair times by the new
marginal. Equivalently, sample the new vertex law with the same
conditional pair marks and keep the old comparison order. Fubini
and the [marked sampling theorem](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
give all the disjoint successful comparisons in the limit.
Repeated labels cost vanishing mass. This also allows a cut on an
atomless pullback. The derivative in (2) is $\mathcal D$ at zero,
so root stationarity forces $\mathcal D=0$ for a global maximizer.

Let $\lambda=1/12$ in T, zero otherwise. We will bound
$q-\lambda\Delta$ for every history. In the demoted problem let
$zL$ be current protected live mass of $G$, $W_d=1-\kappa-L$,
and $D_G=zW_d$ the protected dead mass. Comparisons of $G$ against
$G$ or a crossing fill have $j=2$. Against an internal event of the
first or second part they have $j=3$ or $1$. This includes all $G$
against $M$ in the prefix, since the four labels of such a comparison
are unchanged if the opposite original was later. The only comparisons
left are $M$ against $M$ or credits on $M$ earned in the original
suffix. Their weights $1-\lambda(j-2)$ are at most $1+2\lambda$.

Take the routing fractions $\rho=.033,.029,.029,.028,0,.036$ respectively for
D, E, F, G, P, T. For each $M$ original route its suffix lifetime to
the later of the two legs through a uniform column. It must be a
crossing hole since the original kernel is triangle-free. If its
old time is $t$, the original lifetime is at most $t$ and
$t\le S-H+D_G(I+t)$, where $S=1/2-h$, by the
[geometric live inequality](../round-9/ODD9_GRID.md).
This bounds even protected lives. At one receiving hole the total
load is at most the internal original degree of its row divided by
column mass, bounded by $.5004e_A/.4996<\rho$ in the five
nontrivial cases. Indeed all candidate partners lie in that one
population, also conditionally on the receiving pair mark.
See [H51 §1](../round-10/MATCH10_BOXES.md) for this marked
routing. Thus the two residual roles cost at most
$$
 (1+2\lambda)\left[I^2/2+I(S-H)+
 \rho\int_{\rm holes}D_G(b_f)\,df\right],
$$
where $b_f$ is the demoted event time. Put
$\nu=1-(1+2\lambda)\rho>0$.
The fixed part is bounded by
$J=(1+2\lambda)I_0(1/2-2H_0-I_0/2)$ by monotonicity in
$I\le I_0<1/2-2H_0$ at fixed $H_0$.

Use $v=1-M_r/D_0$ with $zM_r$ the remaining unfilled crossing
mass. Prepend $v\in[0,1-\kappa/D_0]$ at $x=y=0$ and $W_d=0$.
Fills give $Hz\kappa-\nu\int_{\rm holes}D_G(b_f)\,df$ after
the one routing payment. Adding $H^2/2$ gives the following upper.
$$
\begin{aligned}
 q-\lambda\Delta &\le J+\mathcal U,\\
 \mathcal U
 &= \frac{z^2-(z\kappa)^2}{2}
  +z\int\left[
 (1-\lambda)\frac{a^2}2L\,d(x^2)
 +(1+\lambda)\frac{b^2}2L\,d(y^2)
 -\nu zD_0W_d\,dv\right].                                   \tag{3}
\end{aligned}
$$
The multiplier $\nu$ applies only to the paid death term. All
other caps and remaining omissions retain their original values.

## 2. Price interpretation on the exact H51 slots

This section gives an equivalent use of (3) for binary attaining
orders. It is optional for the marked direct proof. The extra
information compared with unconstrained matching is the side of
first passage. The conditioning below forces this information to
survive the minimum over prices.

Fix any uniform crossed rank $R$ on $[0,H]$.
Retain the actual event set outside the old prefix. In T choose a
measurable initial event set $U$ which, together with demoted $M$,
has internal masses $a^2(.4)^2/2$ and at most $b^2(.4)^2/2$ on
the two respective parts. Fix $s\in[0,H]$. Require prices on $U$
in $[0,s]$ and on its complement in $[s,H]$. For the other five
tests use unrestricted prices. In a binary optimum take $R$ to be
the crossed death rank and prices the crossed cumulative deaths at
event times, as in [H51 §4](../round-10/MATCH10.md). At the actual
stopping time take the preceding events and cumulative deaths for
$U,s$. This is one compatible choice, including ties in price.

Give event $e$ lower and upper price limits $l_e,d_e$ as just
specified. Impose the usual $R_g\le\max(p_e,p_f)$ for both
witness legs, with original prices zero. Increase $l_e$ to the
maximum $l'_e$ of itself, its one-event floor and the essential
supremum of all $R_g>d_f$ in two-event tests involving $e$.
If any new lower exceeds its upper on positive mass the choice is
impossible. Otherwise use slots $l'_e<u<d_e$ and restrict the H51
conflict law to these slots. Take weights $w_e=1-\lambda,1+\lambda$
on first and second internal events and $\nu$ on crossing holes.
Then
$$
 \inf_p\int w_e p_e\,de
      =\int w_e l'_e\,de+\mathcal M_{\rm slice}(w).             \tag{4}
$$
Indeed the proof of [H51 (1)](../round-10/MATCH10.md) applies
on the restricted spaces after dividing weights by $1+\lambda$.
To see why bottom intervals still work, suppose $p_e,p_f<R_g$.
This
cannot hold when either upper is below $R_g$ by the new compulsory
floors. When both uppers reach $R_g$, both fibers then leave positive
length uncovered below $R_g$, impossible on a positive mass of triples.
The converse follows by taking bottom intervals above the floors.
This also handles zero-width fibers.

Sort the synthetic suffix beginning with $M$, then in increasing
price, putting $U$ first within a tied class at $s$. Break remaining
ties diffusely. Protect $g$ through $M$ and all events priced
strictly below $R_g$. As in [H51 (8)](../round-10/MATCH10_BOXES.md)
the live mass at $e$ equals $H-p_e$ almost everywhere. The end
of $U$ satisfies (1) in the sense that all preceding $y\le .4$
and all subsequent $x\ge .4$. Thus any upper $\mathcal U\le U_0$
from the corresponding clock yields
$$
 \int w_e l'_e\,de+\mathcal M_{\rm slice}(w)\ \ge\
 \frac{z^2-(z\kappa)^2}{2}
 +H\left((1-\lambda)a^2/2+(1+\lambda)b^2/2\right)-U_0 .        \tag{5}
$$
Take the clock corresponding to that same orientation. These are
**conditional** floors and matching. Dropping a conditioning
restriction can lower the left side. The estimate prices the same
history as (3). It cannot be added to unrestricted H51 or the
[H52 exchange bounds](../round-10/EXCHANGE10.md). In particular
H52 §4's raw shortfall test remains inconclusive. The proof here
supplies its own reweighting direction.

## 3. Exact clock certificate

The [reader](focus11.py) uses the cap and live-mass inequalities
from [H53](../round-10/FOCUS10_CLOCK.md), with the following
details for replay. In side probability units write
$U=1-x,V=1-y,E'=L-UV$. The R7, R9 and R10 bounds give on
each closed cell an upper $\overline E$ for $E'$ and lower
$\underline W$ for $W_d$, including the zero lower.

* Use [R7's cell rules](../round-7/FOCUS7_CLOCK.md) with
  [the large-cap sign check](../round-8/CORRELATED8.md).
  In particular when $k>1/2$ the bound $(1-2k)x$ is dominated
  by zero. The joint version uses the cheaper of the two endpoints
  when minimizing $UV+(1-2k)x$. The proper graph here is always
  the demoted problem. Both rounded caps remain strictly below one.
* Apply [R9 (2)](../round-9/TAIL9.md) with remaining relative
  omission at most $D_0(1-v)$, using the lower cell endpoint of
  $v$. Fill padding gives zero dead lower on the initial axis.
* For H53's selected and active strips use the indicated
  $(c,\eta)$ instead of $(.61,.0025)$. Indeed, for an installed
  row degree greater than $\eta$ there is an internal partner
  outside the higher layer, so the live columns at this row
  must have mass at most $c$. In the transpose, for an installed
  degree greater than $c$, every live row must belong to the
  $\eta$ layer. The original cut and both layers stay fixed.
  Take the minimum of applicable heights on each internal-degree
  interval, including at a shared endpoint the bound valid from
  below. Apply the same nonnegative height drops and upper
  retreats as H53. Rounding **both** $c$ and $\eta$ up weakens
  the two hypotheses, which preserves validity. P uses no
  higher layer.

For D, E, F and G take the H53 signed comparison directly. Indeed at
$\lambda=0$ the expression $\mathcal U$ is exactly (1) there with
the extra $\rho$ term. Its upper is
$$
 U_0=F_{\rm up}(.4996)-(z_0d)^2/2+\max(z_0\Psi,\Psi/4)
$$
where $\Psi$ is the terminal rational, using the R7 upper profile
and the signed correction, including both priorities and all signs.
The two transpositions cover either aspect orientation.

For T and P use the absolute integral (3) without the priority
subtraction. In radius cell $[i/n,(i+1)/n]\times[j/n,(j+1)/n]$
put $m=(1-i/n)(1-j/n)$ and
$$
 \overline L=\max(0,\min(\overline E+m,1-d-\underline W)).
$$
This follows by $L=E'+UV=1-\kappa-W_d$. The three directed
increments for the grid, before multiplying by $z$, are
$$
 \frac{(1-\lambda)(.5004)^2}2\overline L\frac{2i+1}{n^2},
 \quad \frac{(1+\lambda)(.5004)^2}2\overline L\frac{2j+1}{n^2},
 \quad -z_0\,\frac{\lfloor415\nu\rfloor}{10^4}
    \max(\underline W,1-D_0-m-\overline E)\Delta v .           \tag{6}
$$
The dead factor in the last term is rounded down, as in R7.
The interpolation coordinates are **$x^2,y^2,v$**. This is why
the first two increments involve $2i+1,2j+1$. Use
$$
             U_0=1/32-(z_0d)^2/2+\max(z_0\Psi,\Psi/4)
$$
since $z^2/2\le1/32$. Both internal masses use the same upper
endpoint, so in T the two transpositions correspond only to the
two possible first parts. A single orientation suffices in P.

At each edge maximize the directed increment over all incident
cells. For T discard nodes with $i<.4n$ and $j>.4n$.
Keep equality on either face and allow all incident cells, even
on the discarded side, to raise an edge upper. Every retained
node is reachable from the origin by advancing $i$ first. It
can reach the terminal corner by completing $i$ first. Every
path satisfying (1) lies in the union of the retained closed
cells because $.4n$ is integral. Propagate maximal directed sums
from the origin, without clipping the negative fill increment.
Within each retained cell the trilinear interpolant has each
partial derivative at least the required rate by convex combination
of its four parallel slopes. Integrate along the actual path of
absolutely continuous installed masses. The coordinate derivatives
vanish a.e. on each level set, so tangential derivatives suffice
on the faces and both coordinates can move together. This proves
the continuous comparison also for paths hitting a corner of (1).
In particular, the method never requires changing the installed
kernel during an idle clock. It takes no derivative of the death
measure.

The [receipt](certificates/focus11.log) gives the orientation,
$n,F_0=n/4$, rounded caps, aspect and omission endpoints on scale
$10^4$, four more rounded caps, $\lfloor415\nu\rfloor$, rounded
$(\eta,c)$, the flag for (6), $48\lambda$ and the stopping index
(zero omits the restriction). Each cap uses upper units $1/n$.
The fill nodes are $1-(1-j/F_0)^2$. The $E',L,W_d$ scales are
$n^2\cdot10^7$. Both integer recurrences use denominator
$48n^4(10^4)^3\,10^7 F_0^2$. The R7 and H53 integer bounds hold
with $n\le400$, $F_0\le100$. In particular the additional strip
numerator is at most $400\cdot10^7\cdot415\cdot400^2\cdot100^2$
in 128 bits. For (6) the live upper is at most one, the integer
division by two is exact since $5004$ is even, and partial sums
in absolute value are bounded by 20 times the denominator, below
$2^{121}$. A forbidden node at $-2^{124}$ cannot compete with a
valid path. Both forward and reverse propagations check signed
overflow and agree, including the independent threshold scans
of H53. The last upper is $U_0+J$, rounded upward at $10^{-15}$.
There is no extra time-window error. The computation checks
rational inequalities and does not mechanize the continuous proof.

## 4. A quantitative obstruction to an attaining history

In T the two first-passage bounds for $q-\Delta/12$ are
$.043628207705991$ and $.043641153655750$. The unweighted
control in the row-first grid returns $.044049878898055$.
That control alone gives no exclusion and no feasible history.
For $q\ge.04372629$, (3) and $4a-2\le .0016$ give
$$
        \mathcal D \ge
        \frac{(1-.0016\lambda)q-.043644}{\lambda}>.0008 .
$$
This contradicts stationarity already on one set. For the
quantitative claim take $\tau=.001$, $\beta=.5004$.
Subtract $q$ from (2), keep all linear terms and discard the
nonnegative higher numerator terms. Since
$q\le h^2/2+h(1/2-h)\le1/8$, we get
$$
 C-q\ \ge\
 \frac{.0008\tau-
  [6(\beta\tau)^2+4(\beta\tau)^3+(\beta\tau)^4]/8}
 {(1+\beta\tau)^4}>6\cdot10^{-7}.
$$
Orders below the threshold have gap at least $10^{-6}$ by the
benchmark. The two uniform constants survive the supremum over
orders, also for limiting tagged histories. This establishes T
without requiring any optimizing order to exist for the fixed
prefix. The independent improving direction is the first part
of the actual chronology, chosen using the demoted clocks. We do
not infer an improvement from a failure to find a matching.
