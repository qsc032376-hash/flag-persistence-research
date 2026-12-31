# H40 · Recovering a strict gap when enhanced Hall fails

The [connected examples](HOLES8_BOUNDARY.md) violate the enhanced
comparison even at every minimizing rank. There is a different
all-order argument on a broader family. It charges thin late
survivor sets to the inversion loss of a **different** completed
split. No global stationarity or local rigidity radius is used.

**Theorem.** A binary triangle-free designated prefix has a complete
bipartite induced core $A,B$ of masses $u\in[.432,.433]$,
$b\in[.567,.568]$. Put $E$ for the rest of mass $0<e=1-u-b\le10^{-9}$.
Assume the total unordered mass of originals touching $E$ is at most
$.004 e^2$. Then for every suffix, in the limiting model,
$$
                  V_W\le F(u)-.01 e^2\le B_*-.01 e^2.          \tag{1}
$$
In particular $u=\alpha_*-e$, $b=1-\alpha_*$, exterior mass of
originals $e^3$ from the connected family satisfy these tests
throughout its range $e\le10^{-32}$.

## Reduction to one price problem

Deleting originals of mass $m$ costs at most $m/2$ in optimized
designated score. Put them immediately after the new prefix and
leave the entire old suffix in place. Retained originals survive
the entire old prefix and all later comparisons they earned before.
Each discarded original earned at most $1/2$. This argument works
on marked samples with vanishing finite diagonal errors or directly
in an attaining binary representation. We may therefore first take
$E$ isolated, reserving $.002e^2$.

Use the notation $h_0=ub$, $v,T^0,K_0,K,U_i,\eta_i,L_0,X,Y$ of
[the boundary note](HOLES8_BOUNDARY.md), with $v$ the rank at an
optimum for these isolates. Then
$$
 V_{\rm iso}=h_0^2/2+h_0(1/2-h_0)-K_0(v)-eK(v).                \tag{2}
$$
Indeed the complete core forces its internal prices, and at each
exterior vertex the contacts $P_i$ must obey
$\max(P_i,P_j)\ge v_{ij}$ on $A\times B$. The same feasible $P$
can be used at every exterior vertex, with prices zero inside $E$.
Take the infimum. This uses [Round VI (2)](../round-6/DEATH_RANK_DUAL.md)
on arbitrary common extensions.

Order the core by $T^0$, with continuous ties. Recall that $U_i$
is first-endpoint cumulative mass $h_0(X+Y-XY)$ at vertex $i$ and
$\eta_i=T_i^0-U_i\ge0$. By comparison with a core optimum with
$K\le h_0$, $K_0(v)-\inf K_0\le eh_0$. Thus both
$$
 L_0=\int_A uX\eta +\int_B bY\eta
$$
and the core activation shortfall are at most $eh_0$, by the
first-endpoint argument in the boundary note. Through $Y=.74$
we have $X\le.0001$ since the inversion cost for violating this
is at least $h_0\cdot.025\cdot.01\cdot.0001>e h_0$.
Truncating the first $.0001$ whole mass on each side gives
$\int\eta\le(.0002+e/.0001)h_0<.001h_0$. Consequently
$$
 K(v)\le\int_B T^0\le
   [b(.74^2/2+.74\cdot.0001+.26)+.001]h_0<.305 h_0.           \tag{3}
$$
Take arbitrary approximating feasible $P$ of total cost below
$.305h_0$ and clip at $T^0$, which preserves all constraints.

## Price savings on a single clock

For $0<t<h_0$ let $a_t,b_t$ count the row and column masses
with $T^0>t$, and $\alpha,\beta$ the corresponding masses with
$U>t$. Use whole-space masses throughout. Write
$A'=a_t-\alpha$, $B'=b_t-\beta$ for the nonnegative delays.
The uniform first-endpoint rank yields $\alpha\beta=h_0-t$.
Define
$$
 g=|\{i\in A:P_i>t\}|,\qquad f=|\{j\in B:P_j\le t<T_j^0\}|.
$$
At each level, among the $a_t b_t$ pairs still eligible by caps,
precisely $\alpha\beta$ have actual rank above $t$. In particular,
$$
       (a_t-g)f\le d:=a_t b_t-\alpha\beta
                       =a_t B'+\beta A'.                      \tag{4}
$$
The left rectangle is forbidden by the price constraint. The
saving against charging $U$ on all columns is exactly
$$
           \int_B U-\int_{A\cup B}P
              =\int_0^{h_0}(f-g-B')\,dt.                      \tag{5}
$$

**Early levels.** We claim $f\le a_t$ on $t\le.35h_0$ up to null
sets. Otherwise $P\le .35 h_0$ on more than $.431$ columns in
whole mass since $\alpha\ge u(1-.0001)>.431$. To test this same
column set later, take levels in $[.726,.732]h_0$. On them the
position at first-endpoint mass $t$ still has $X\le.0001$ and
$.726-.0001\le Y\le.732$. Hence $A'\le .433\cdot.0001$.
The $B'$ delayed columns form a consecutive interval in column
ranks, with mean whole rank at least $(b-\beta)/2>.2$. Integrating
their ranks over all levels is precisely $\int_B bY\eta\le eh_0$.
Choose a level in this window with $B'\le e/(.2\cdot.006)$.
There $f\ge.431-.568\cdot.732>.015$ since at most $.568\cdot.732$
of the columns have $T^0\le t$. By (4),
$$
 \frac{\int P}{h_0}\ \ge\ .726g
 \ \ge\ .726\left[.431-
 \frac{.568\cdot.433\cdot.0001+.433e/(.2\cdot.006)}
      {.431-.568\cdot.732}\right]>.31,
$$
contrary to (3)'s choice of $P$. For the resulting $f\le a_t$,
(4) gives $a_t(f-g)\le d$. Since $\beta/a_t\le.568/.431<2$,
$$
                    f-g-B'\le 2A'.                            \tag{6}
$$

**Late levels.** For $t>.35 h_0$, still use $a_t(f-g)\le d$
if $f\le a_t$. This gives $f-g-B'\le(\beta/a_t)A'\le
A'+(\beta-\alpha)_+$. If $f>a_t$, (4) gives
$$
 f-g\le f-a_t+d/f\le b_t-a_t+d/b_t=b_t-\alpha\beta/b_t .
$$
The middle inequality follows by convexity on $[a_t,b_t]$ since
the endpoint $b_t$ dominates $a_t$ by $d\le a_t b_t$.
In this case, subtracting $B'$ gives
$\beta-\alpha\beta/b_t=\beta-\alpha+\alpha B'/b_t\le
(\beta-\alpha)_++B'$ since $\alpha\le a_t<b_t$. Both cases give
$$
              f-g-B'\le A'+B'+(\beta-\alpha)_+.                \tag{7}
$$

## A completion that pays the remaining terms

Consider the **full split** $A$ versus $B\cup E$, ordering $E$
first and then the core by $T^0$. Let $J$ be its shortfall from
$F(u)$ in the complete activation problem. The initial $E$
vertices need no original role in (2). Each internal pair whose
later endpoint is a core vertex $i$ has full activation credit
$h_0-U_i$. Each pair inside $E$ has credit at least $h_0$.
Expanding the complete prefix term $(h_0+ue)^2/2$ therefore gives
$$
 V_{\rm iso}\le F(u)-J-u^2e^2/2-L_0
                       +e\big(\int_B U-K(v)\big).             \tag{8}
$$
Indeed internal core cap cost at $U$ is $K_0(v)-L_0$ and the
$EB$ internal pairs cost $e\int_B U$. The linear prefix gain
$h_0ue$ cancels the lost suffix mass times $h_0$.

Use the [pooled inversion identity](../contacts/CONTACT.md) in
whole ranks. An inverted pair costs its difference of priorities
per product of whole vertex masses. With residual mass $r$ on a
side of size $p$, the priority is $r(p-r)$ for $r\le p/4$, and
$3p^2/16$ for $r\ge p/4$.

* **Early $A'$ costs.** Each row with $U_i\le .35h_0$ precedes
  columns of relative core rank $Y\in[.4,.7]$. The latter still
  lie in the enlarged side's initial pool, and the row is in its
  initial pool. The cost per such row is at least
  $.30b\cdot .025>.004$. Hence
  $2e\int_{\rm early} A'\,dt\le J/2$.
* **Late imbalance.** Suppose $t>.35h_0$ and $\beta>\alpha$.
  Then $\alpha^2<.65 h_0$, so $\alpha<.404$. Consider the last
  $.01\beta$ of earlier rows and the first $.01\beta$ of later
  columns at this first-endpoint position. They exist since
  $u-.404>.01b$. For $\beta\le.1$ the row residual is at most
  $1.01\beta\le.101<u/4$ and the column residual at least
  $.99\beta$, so the priority gap in favor of columns is at least
  $\beta[.99(.567-.1)-1.01\cdot.433]>.01\beta$.
  For $\beta\ge.1$ the gap is at least
  $.099(.567-.099)-3(.433)^2/16>.01\beta$, using monotonicity
  in residual mass up to the pool. This single rectangle proves
  $J\ge10^{-6}\beta^3$. Consequently every such level lies in
  the last $(10^6J)^{2/3}$ of rank time because
  $h_0-t=\alpha\beta\le\beta^2$. Thus
  $e\int_{\rm late}(\beta-\alpha)_+\,dt\le10^6 eJ\le J/2$.
  This is a supremum bound followed by a window length bound.
  No rectangle is charged repeatedly across times.
* **Late $B'$ costs.** At late levels $Y\ge.35-.0001$, using
  $X\le.0001$ before $Y=.74$. The mean whole rank of the delayed
  columns is at least $(b-\beta)/2>.05>e$. Thus
  $e\int_{\rm late}B'\,dt\le\int_B bY\eta$.
* **Late $A'$ costs.** Only rows of whole rank below $e$ need
  additional payment. Integrate over rank time at each row to get
  $$
   e\int_{\rm late} A'\,dt-\int_A uX\eta
     \le .65h_0\int_0^u(e-s)_+\,ds=.65h_0 e^2/2 .
  $$

Combining (5)–(8) and letting the price cost decrease to $K(v)$
proves (1), since $u^2/2-.65h_0/2-.002>.01$. The price constraints
use a common $P$ on all levels. The two half-budgets for $J$ permit
overlapping rectangles. The scalar comparisons are reproduced by
[holes8_repair.py](holes8_repair.py). The result uses the continuum
binary rank theorem including its marked sampling transfer. It does
not assert an exact finite bound or cover arbitrary Betti continuations.
The step still missing for ordinary-degree attachments is a version
of (4)–(5) retaining their original ranks without discarding their
entire original credit.
