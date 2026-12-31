# H44 · Full Hall comparison and leading loss at thin attachments

## Two different order losses

Take a binary proper split with parts $A\cup E$ and $B$, $a=u+e$,
$u=|A|$, $b=|B|$. Assume the domain of [H45](COMPLETION9.md)
with complete core $A\times B$, exterior degrees into $B$ at most
$.05$ and no other originals. Then $P=P_B$, $D=eb-P$.
Exterior neighborhoods may overlap arbitrarily. This includes the
[Round VIII counterexample](../round-8/HOLES8_BOUNDARY.md).
Fix **any** uniform death rank $r$.

1. Order the whole graph by its original endpoint caps at $r$
   with diffuse ties. On this order put
   $\mathcal J^+_r=F(a)-Q^+_r$, the full activation loss of
   completing the proper split. Use [Round VI §3](../round-6/DEATH_RANK_DUAL.md)
   for Hall deficiency $\delta$, omission loss $H_r$ and premature
   death loss $L_r$.
2. Compress to the core as in H45 and put $E$ first on the
   column side. Denote its activation shortfall by $J$ and
   core cap delay by $L_0$. Both depend just on the rank and ties.

Then
$$
 \boxed{\mathcal J^+_r+H_r+L_r+D^2/2-\delta(r)
 \ \ge\ F(a)-F(u)+u^2 e^2/2-2e^3+.001P+.1(J+L_0).}        \tag{1}
$$
Thus the full comparison against $B_*$ holds at every rank with
margin at least $B_*-F(u)+.0933e^2+.001P$. In particular
$V_W\le B_*-.0933e^2-.001P$ (CLOSED-ALL). We make no fill-first
assumption.

For the given rank denote by $I_{\rm int}$ the internal pairs of the
proper split and by $t_f$ the larger endpoint cap at $f$.
Let $z(v)$ count internal pairs passed at vertex rank $v$, and
$n_g$ be the earlier endpoint rank of cross pair $g$. Then
$H_r=\int_{\rm holes}z(n_g)$ and
$$
 L_r=\int_W z(n_g)\,dg-\int_{I_{\rm int}}(h-t_f)\,df .
$$
The Hall cover charges a hole through the **union** of requested
slots. Its cost infimum is $\int_{I_{\rm int}} t_f\,df-\delta(r)$
by Round VI (5). Expanding the completed prefix term $(h+D)^2/2$
therefore gives
$$
 F(a)-\sup_{p\ {\rm feasible}} q(r,p)
       =\mathcal J^+_r+H_r+L_r+D^2/2-\delta(r).               \tag{2}
$$
In H45 (6) discard the extra compressed prices $\Xi,C_{EE}$
and use $eP+P^2/2\le1.025eP$. This proves (1) without requiring
the cost infimum at a trial rank to be attained.

## A matching construction to second order

Suppose all exterior spokes land in a column set $Z$ of mass $w$.
For $w\le .05$,
$$
 V_W\ge F(u)-u^2 e^2/2-ue^3/6
                   -uw\left(ue+(e+w)^2/2\right).             \tag{3}
$$

First isolate $E$. Start with the optimal complete activation order
on $A$ versus $B\cup E$. The [pooled priorities](../contacts/CONTACT.md)
allow $E$, then $Z$, first among the larger side before any
activation on $A$, since $e+w<.75(b+e)$ and the larger initial
pool has strictly higher priority. Realize this comparison in
the isolate problem by filling $A\times E$ first, then using
the same internal activation order. All core originals survive
these fills. The prefix change costs $u^2e^2/2$ after the fill
credit $h_0ue$. The new fills earn no further credit, losing just
$\int_0^e l u(e-l)\,dl=ue^3/6$ since the $E$ vertices activate
first.

Now move the spokes from their positions among internal events to
the original prefix. For core originals outside $A\times Z$ neither
endpoint meets a moved pair. Hence no triangle witness accelerates
there, and any previously credited comparison against a moved pair
still counts in the triangle-free prefix. Ignore all additional
spoke credit. On $A\times Z$ the original prefix survives and the
old suffix credit per edge was at most $ue+(e+w)^2/2$, since by
then all $Z$ columns were active. This proves (3).
Equivalently, on sampled labels use the indicated groups, order
the internal pairs by later activation rank and keep the relative
order of every unmoved event. At most the first vertex of each side
waits for a partner in a clique expansion. Endpoint coincidences
and this first-vertex exception have vanishing normalized effect.
Disjoint sampling gives the displayed integrals, including for
measurable subsets of $E\times Z$.

Thus whenever $w\le e^2$,
$$
 F(u)-u^2 e^2/2-.27e^3\le V_W\le F(u)-u^2 e^2/2+2e^3 .       \tag{4}
$$
In particular (1) and (3) force $J+L_0\le22.7e^3$ for every
minimizing rank. Both orders in this comparison are essential.
The cubic bound on the **second** comparator's losses does not
make the first comparator's losses small.

## Cancellation on the connected example

Take $a=\alpha_*$, $w=e^2$, and $0<e\le10^{-9}$. Put
$K=-F''(\alpha_*)$. By the [split Taylor bound](../../effective-local-radius/SPLIT_CURVATURE.md)
and (4),
$$
 \left|B_*-V_W-\tfrac12(K+\alpha_*^2)e^2\right|\le 2.70e^3 .  \tag{5}
$$
Indeed the profile remainder is at most $.254 e^3$ and
$|u^2-a^2|/2\le .433 e$. This also holds with any subpattern
of the spokes.

At every minimizing rank, the left side of (2) equals $B_*-V_W$.
For full $E\times Z$ and $e\le10^{-32}$ Round VIII gives
$\delta-H_r-L_r-D^2/2>.002e$. Consequently $\mathcal J^+_r$
is itself larger than $.002e$, and exceeds that net Hall term
by precisely the quadratic expression in (5) up to its cubic error.
Thus even a small fixed fractional discard of $\mathcal J^+_r$
can break the inequality as $e\downarrow0$. Equation (1) supplies
the missing comparison without bounding either linear term
separately to quadratic accuracy.

The unresolved problem is the absence of an exact complete core
at a useful alternative split in general. Equation (2) alone cannot
supply its own lower bound. Neither the sparse multiple-component
examples nor the old Hall counterexamples are assumed to satisfy
any shorter comparison. See the [scalar replay](completion9.py).
