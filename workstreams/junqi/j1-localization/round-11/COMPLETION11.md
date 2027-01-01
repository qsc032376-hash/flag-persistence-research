# H56 · Incomplete core with concentrated omissions

**CLOSED-ALL on the stated domains. PARTIAL in general.** The
optimization is over arbitrary chronological suffixes for a
triangle-free designated prefix. We use whole-space vertex masses
and unordered pair masses. The [Round X comparison](../round-10/COMPLETION10.md)
allowed a $10^{-5}$ core omission cap and $10^{-9}$ exterior
mass. The following extension retains both the mixed loss and
the full completion comparator. The [new price estimates](COMPLETION11_SPOKES.md)
use an integrated bound on the motion of the two clocks. A
pointwise error proportional to the omitted area per root would
lose the quadratic scale.

## Theorem

Partition the space into $A,B,E$ of masses
$$
 u\in[.432,.433],\qquad b\in[.567,.568],\qquad
 0<e=1-u-b\le10^{-6}.
$$
Use an atomless common pullback if necessary. On $A,B$ require
both relative crossing omission degrees at most $.01999$ almost
everywhere, relaxed to $.020$ for binary inputs. They are
relative to the opposite part. Hence internal originals in
these parts are impossible by positive common neighborhoods.
Write $z=ub$ and let $D$ be the unordered $AB$ omission mass.
Each exterior root has original degrees into $A,B$ at most
$.20,.05$ respectively in whole units. Let $I$ be the original
mass inside $E$, $P_B$ between $E$ and $B$, and $P$ the total
original mass incident to $E$, including $I$ once. Then
$$
 V_W\le F(u)-D^2/2-D(ue-P)-.0932e^2
            -.001P_B+.256I+eP+P^2/2 .                        \tag{1}
$$

For $P\le.025e$ the loss from $F(u)\le B_*$ is at least
$$
          D^2/2+.407De+.003e^2+.001P_B .                     \tag{2}
$$
For $I=0$ and $P\le.05e$ it is at least
$D^2/2+.382De+.041e^2+.001P_B$. These use $I\le e^2/4$ by
Mantel. No restriction on the ratio $D/e$ enters. At $e=0$
use the [ordinary contact theorem](../contacts/CONTACT.md)
for the corresponding score bounds.

## Concentrated holes on one or both sides

Consider a planted cut $A_0,B_0$ with a separate exterior $E_0$
of mass $e_0$. The planted parts need not be independent. Write
$D_0$ for their crossing omissions. Choose measurable
$X\subset A_0,Y\subset B_0$ of combined mass $T$. Assume the
theorem's hypotheses after putting
$$
 A=A_0\setminus X,\quad B=B_0\setminus Y,\qquad
 E=E_0\cup X\cup Y .
$$
A way to choose the subsets is to mark the largest omission
degrees first, then test the remaining degrees against the
retained opposite masses. All tests in (1) use the retained
parts. No initial maximum omission bound is needed, even on a
fractional designation. In particular some vertices can miss
their entire opposite side. The total exposure is
$$
 0\le D_0-D\le b|X|+u|Y|+|X||Y|\le .569 T,
 \qquad e=e_0+T.
$$
This counts the intersection only once.

* With $P\le.025e$, the loss from $B_*$ in **planted** units
  is at least $.009D_0^2+.010D_0e_0+.003e_0^2+.001P_B$.
  Expand this expression at $D_0=D+.569T$ and bound each
  coefficient by the one in (2), including $T^2$ and $Te_0$.
* If $D\le T$, $P-I$ including only spokes is still controlled
  by the root caps. More precisely assume
  $P-P_B\le .025e$ and $P_B\ge.0004 T$. Then
  $$
         B_*-V_W\ge D_0^2/2+.407D_0e_0+.003e_0^2 .           \tag{3}
  $$
  Indeed replace $P$ by $P-P_B$ in (1). This consumes at most
  $[D+e+.025e+.025e]P_B$ of the linear $P_B$ rebate, since
  $P_B\le.05e$. As $D\le T\le e$ the remaining rebate is at
  least $.000997P_B$. The shortfall in (2), omitting the rebate
  and substituting $D_0,e_0$ for $D,e$, is at most
  $$
       (.569-.407)DT+.569^2T^2/2+.407\cdot.569Te_0
       \le .394 eT \le .000997P_B .
  $$
  Thus the same mixed coefficient is possible even if both
  tails contain vertices of relative omission one.

For example let $u=.4325$, $e=10^{-6}$ and $T=e_0=e/2$.
Take $|X|=|Y|=T/2$. Use a full $AB$ crossing and join half
of $X$ to the same $.002$ mass in $B$, with all other
exterior vertices isolated. Then $P_B=.0005T$, $P-P_B=0$,
and every planted omission meets $X\cup Y$. One may also
omit a cyclic band of relative width $T/(2z)$ in $AB$ to
obtain $D=T/2$ and a positive fill clock without changing
the attachment data. Both examples meet (3).
The assignment of a very deficient vertex to the exterior
may fail if its residual degree is too large. These results
do not treat arbitrary medium-degree tails of fixed positive
mass.

## Proof on a binary presentation

Use any feasible uniform death rank $r$ and suffix prices $p$
from [R6 (1)–(2)](../round-6/DEATH_RANK_DUAL.md), with $p=0$
on originals. Put $H=z-D$. Compress *every* price and rank by
$\chi(v)=|\{g\text{ original in }AB:r_g\le v\}|$. Denote the
results by $p'$ and $v_g=\chi(r_g)$. The compressed core
ranks are uniform on $[0,H]$. At price $t$, core originals
of rank $>t$ have no witness with both legs priced at most
$t$, by monotonicity of $\chi$ and the original almost-everywhere
triple constraints. The same holds during a tie of internal
events at that price. The receipts for exterior originals use
the **uncompressed** comparison.

Use [R10 (2)](../round-10/COMPLETION10.md) with the following
notation. Sort internal events by $p'$ with diffuse ties,
using accumulated internal mass $S$ and relative radii $x,y$
given by installed masses $u^2x^2/2,b^2y^2/2$. The path is
monotone and absolutely continuous in $S$, by integration
away from zero and monotonicity at zero. Put
$$
 w=z(x+y-xy),\qquad
 Z_\pm=\int (\pm[D+p'(S)-w])_+\,dS,\qquad
 \mathcal F=\int_{AB\text{ holes}}p'.
$$
Complete $A$ against $B\cup E$, activating $E$ first and
then following this path. Its loss relative to $F(u)$ is
$J\ge0$. Write $K_B=\int w b\,dy$, $K_l=\int_{A\cup B}p'_{li}\,di$,
$C_{EE}=\int_{EE}p'$ and $R_g=|\{f\text{ suffix}:p_f<r_g\}|$.
For the guarantee $q$ of $r,p$ the exact identity is
$$
\begin{aligned}
 q={}&F(u)-J-u^2e^2/2-ue^3/6
       -D^2/2-D[e(u+b)+e^2/2] \\
     &-\mathcal F-Z_++Z_- - C_{EE}
       +\int_E(K_B-K_l)+P^2/2+\int_{\rm ext.orig.}R_g .
\end{aligned}                                                  \tag{4}
$$
This identity uses no smallness assumptions. In particular
the provisional payment $HD$ for fills leaves $z^2/2-D^2/2$
with the core prefix credit. The $-D e(u+b)$ term comes
from lost whole core mass during exterior events.

Set $\epsilon=.02$. On active vertices the live crossing
degree fraction is at most $\epsilon$ because an installed
internal neighbor must miss every live opposite neighbor.
Hence $t\ge(1-2\epsilon)z\max(x,y)$ by counting the dead
core originals on each side separately. Through $t$ the
installed internal mass is at most
$(u^2+b^2)t^2/[2z^2(1-2\epsilon)^2]<.278(t/z)^2$ for $t>0$
and zero at $t=0$. Its total is below $.256$. As in R10,
the exterior and fill events have combined mass at most
$e+D$. Thus
$$
 \int_{\rm ext.orig.}R_g
 \le(e+D)P+.256I+\int_E R_l^*,\qquad
 R_l^*=.278\int_{N_l}(v_{li}/z)^2\,di,                        \tag{5}
$$
with $N_l$ the original core neighbors of root $l$. The
factor $.278$ applies to spoke receipts only, since
$p_f<r_g$ implies $p'_f\le v_g$.

[The internal clock certificate](COMPLETION11_CLOCK.md)
gives $Z_-\le J/8+.685\mathcal F$. Write
$L=\int_E(K_B-K_l+R_l^*)+.001P_B$. If $J+Z_+\le ez$,
[the integrated contact lemma](COMPLETION11_SPOKES.md)
gives
$$
 L\le ebD+.20J+.5 Z_+ +.051\mathcal F+(.00005+9e)e^2 .
$$
Otherwise $K_B\le bz$ and roots have total core degree at
most $.20$. In fact any root meeting both parts has degrees
at most $u\epsilon,b\epsilon$ by triangle-freeness. Therefore
$L\le e(bz+.20\cdot.278+.001\cdot.05)<.80(J+Z_+)$.
Inserting these estimates in (4) and (5) proves (1), since
$u^2/2-.00005-9e>.0932$. Even at a trial price one may
retain the additional deductions
$-.05(J+Z_+)-.20\mathcal F-C_{EE}$.
The padding $ebD$ and the single $DP$ allowance in (5) leave
$-D(ue-P)-De^2/2$. In particular assigning the credit from
a shared fill never requires adding a separate copy of its
full price for each exterior root.

For a binary proper cut with all exterior originals into $B$,
let $a=u+e$ and $D_{\rm all}=D+eb-P$. Exactly as in
[H50](../round-10/COMPLETION10.md#full-hall-loss-retained),
at each rank the infimum over prices and R6 give
$$
 F(a)-Q_r^++H_r+L_r+D_{\rm all}^2/2-\delta(r)
 \ge F(a)-F(u)+D^2/2+.382De+.041e^2+.001P .
$$
The full loss includes the original activation comparator.
Dropping it fails on the [R8 connected family](../round-8/HOLES8_BOUNDARY.md).

For weighted inputs use [the R10 sampling step](../round-10/COMPLETION10.md#limit-convention-and-boundaries)
with $.01999<.020$. On the marked sample the conditional
degree errors into each part are uniformly $o(1)$ with high
probability. Rescale the part weights to their true masses.
The core caps now fit the binary theorem. Demote excess
spokes at each exterior root to fit the two exact exterior
caps, losing $o(1)$ mass with vanishing overshoot per root.
[Block lifting](../round-9/LIFT9.md) preserves the asymptotic
lower approximation by disjoint comparisons, since demotion
loses at most half the discarded mass. Pass to the limit in
(1) before imposing any further non-strict incidence tests,
including those for (3). The same lifting note gives the
finite step correction $h_n/(2n^2)$ at finite edge mass
$h_n=|E(H)|/n^2$. No inference about an arbitrary Betti
continuation of a smaller designation is made.

[Exact scalar and potential reader](completion11.py) ·
[Receipt](certificates/completion11.log).
