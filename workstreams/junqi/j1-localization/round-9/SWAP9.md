# H48 · A joint exchange seen from every root

**PARTIAL.** Two restrictions on double obstructions are proved below.
The spread term of [H39 §3](../round-8/DOUBLE8.md) has a uniform
power bound even at a fixed binary optimum. At **global** attainment
a further, directional cost must be paid, including when the individual
exchanges are neutral. For a proper split with smaller mass at least
$.47$ and $h\ge .24007$, a common orientation works on a positive
area of windows ending before the terminal $.0328$ ranks. There is no
unconditional exclusion of double witnesses or of any Focus row here.

## 1. Rank and clock hypotheses

Consider a deterministic joint optimum for a binary triangle-free
designated prefix $W$ on a standard atomless vertex space. Use common
pullbacks if necessary. Pairs have unordered measure $dx\,dy/2$.
Original and event masses are $h>0$ and $S=1/2-h$. Use
[H38 §1](../round-7/RANK7.md). Original ranks $r_g$ are uniform in
mass units on $[0,h]$, prices $p_e$ lie there, and
$r_{ij}\le\max(p_{ik},p_{jk})$ on almost every triple with $ij$
original, with original prices zero. In the attaining price order,
$b$ is suffix birth time uniform in mass units on $[0,S]$, $d(t)$
is the cumulative mass of maximal original deaths, and $p=d(b)$.
The function $d$ is continuous in the clock variable by
[H28 §1](../round-5/ZERO_DEFECT.md). Write
$B(s)=|\{e:p_e<s\}|$ at $0<s\le h$. Then $d(B(s))=s$ and there
are no positive price atoms. A fixed-prefix optimum may have a free
initial interval. At global attainment $d$ is strictly increasing
and $d(t)\ge .538t$ by H28 §2. No absolute continuity of the
death law is assumed.

### Two clock estimates

At a **fixed** optimum, for $0<s<t\le h$,
$$
            B(t)-B(s)\ \ge\ \frac{(t-s)^5}{6(h-s)^4}.       \tag{1}
$$
Indeed at clock time $x=B(s)$ every live original $ij$ has no
common installed neighbor up to null fibers. For installed and live
degrees $y,g$ this gives $y_i+y_j\le1$ on live edges, hence
$\int g(2y-1)\le0$. The inequality $1-y-g+2g(2y-1)\ge0$ holds
at $g=0,y$, thus throughout $0\le g\le y$. Integration gives
$h-s\le S-x$ as in [H36 (4)](../round-7/ODD7.md). Put $V=S-x$,
$H(y)=d(x+y)-s$ and $G(y)=\int_0^y H$. H28 (1) gives
$G(y)\le5yH(y)/6$ and $G(y)/y^{6/5}$ nondecreasing. For
$6w\le V$ use
$$
 5wH(w)\le G(6w)\le(6w/V)^{6/5}\,5V H(V)/6.
$$
Hence $H(w)^5\le(6w/V)H(V)^5$, also trivial for $6w>V$.
Take $w=B(t)-B(s)$ and $H(V)=h-s$ to obtain (1).

For a **global** optimum the reverse direction also has a modulus.
For $0\le x<y\le S$,
$$
 d(y)-d(x)\ge \frac{d(y)}6\left(\frac{y-x}{y}\right)^5
             \ge (y-x)^5.                                    \tag{2}
$$
Write $I(x)=\int_x^y(d(y)-d(z))\,dz$. H28 (1) gives
$I(x)\ge(y-x)(d(y)-d(x))/6$. It follows by differentiation that
$I(x)/(y-x)^6$ is nondecreasing in $x$. Use the bound at $x=0$,
then $I(x)\le(y-x)(d(y)-d(x))$. Finally $d(y)\ge.538y$ and
$y\le1/2$ suffice. In both directions only ordinary primitives
were differentiated.

## 2. A signed change on disjoint labels

Fix $0\le u<v\le h$, let $Z$ be events priced strictly between
these endpoints and select a measurable pool $P\subset Z$. For
an original $g$ of rank in the window, a leg at a third label is
eligible when its price is at least $r_g$. Let $A_P$ be the originals
in the window having positive third-label mass with all eligible legs
in $P$. Choose $A\supset A_P$ within the window, call the remaining
window originals $N$, and put $a(s)=|A\cap\{r\le s\}|$. Use the
common demotion of [H39 (1)](../round-8/DOUBLE8.md). It sends
$A,P$ through the map $s\mapsto u+a(s)$ and $N,Z\setminus P$
through $s\mapsto s+|A|-a(s)$. Outside pairs stay fixed. Almost
every witness list on $N$ has an eligible leg outside $P$.
On $A$ either map of an eligible leg suffices. This gives one
feasible triple system throughout the window.

For independent original and event pairs the **signed** change of
the guaranteed indicator $1_{p_e<r_g}$ is
$$
 J(g,e)=1_{\{g\in N,\ e\in P,\ r_g\le p_e\}}
       -1_{\{g\in A,\ e\in Z\setminus P,\ p_e<r_g\}}.         \tag{3}
$$
Indeed each restricted original rank measure pushes to Lebesgue
measure on its new block. Thus same-map weak comparisons which turn
into ties have zero product measure, even for new price atoms.
Different blocks give strict comparisons up to the same null sets.
This holds also under any bounded vertex reweighting. Write
$S_P=\int J$ for $A=A_P$ and $L=-\int J$ for any allowed $A$.
Optimality at the fixed prefix implies $L\ge0$. A feasible rank
guarantee may underestimate the new score.

For the double test take disjoint $X,Y\subset Z$ and $P=X\cup Y$,
$A=A_P$. Define
$$
 D=A_X\cap A_Y,\qquad T=A_P\setminus(A_X\cup A_Y),\qquad
 d_X=|A_X|-|Z|^{-1}\int_X(p-u)\,de
$$
and similarly $d_Y$. Here $D$ measures window obstructions. For
fixed spatial families restricted to this window, a double
[forward test](../round-7/RIGHT7.md) in its interior implies
membership in $D$ at global attainment. Indeed choose the birth
neighborhood short enough to stay in the window in price units.
This uses positive fibers at each width and requires no witness
attaining an essential infimum. The converse is unnecessary.

Set $m=|A|$ and $K_P(s)=|P\cap\{p\ge s\}|+|(Z\setminus P)\cap
\{p<s\}|$. H39 (2), or Fubini in (3), gives exactly
$$
 |Z|(|T|+d_X+d_Y-|D|)
   = L+\int_A(|Z|-K_P(r_g))\,dg
   \ \ge\ L+\frac{m^6}{72(h-u)^4}.                          \tag{4}
$$
In fact each event contributes either $a(p)$ or $m-a(p)$ to
the last integral. For $0<z<m/2$ the ranks between the $z$ and
$m-z$ mass quantiles of $A$ have width at least $m-2z$ by the
uniform full rank marginal. Their open interval has price mass
at least $(m-2z)^5/[6(h-u)^4]$ by (1). Integrate in $z$ to
bound $\int_Z\min(a(p),m-a(p))\,de$, using the non-strict
layer test to allow flat quantiles. The case $m=0$ is immediate.
Full support gives $|Z|>0$. This proves a quantitative spread
cost independently of stationarity.

## 3. Root budgets across windows

Now assume **unrestricted global** attainment at score $C$.
For a bounded nonnegative vertex density $w$ let $h_w$ be original
mass under $w(x)w(y)$. The old guaranteed score is
$$
 Q(w)=h_w^2/2+\int_{W\times E}1_{p_e<r_g}\prod_{i=1}^4 w(x_i)\,dg\,de,
$$
where $E$ denotes events. This and the analogous new score are
at most $C(\int w)^4$. Indeed normalize, sample and sort by price
with private tie breakers. All events strictly cheaper than a
guaranteed rank precede any possible killing witness for that
original. The null forbidden triples remain null. Prefix credits
give $h_w^2/2$ by symmetry. This is the disjoint-label argument of
[Round VI §1](../round-6/VARIATION.md), requiring no uniformity of
ranks in the changed measure. The old equality at $w=1$ implies
$Q'(1)[f]=4C\int f$ for every bounded signed $f$ by perturbing
in both directions.

Define $R(x)$ to be the sum of the four one-root marginals of (3),
with the product pair factor $1/4$. Equivalently the linear term of
the signed change at $w=1+t f$ is $t\int Rf$. For any bounded
probability density $f$ and $t\ge0$ the new score has nonnegative
terms of order two and higher. Hence
$$
        t\int R f-L\le C(6t^2+4t^3+t^4).
$$
In particular a neutral exchange has $R=0$ a.e., since then
$R\le0$ and $\int R=0$. More generally for any countable
collection of disjoint windows with specified exchanges,
$$
       \sum_j(tR_j(x)-L_j)_+\le C(6t^2+4t^3+t^4)             \tag{5}
$$
almost everywhere simultaneously for $t\ge0$. For every finite
subcollection do its exchanges together. Prices and ranks stay
in their closed windows, hence comparisons across windows do
not change up to null sets and eligible legs remain sufficient.
The increments add. Test all $f$ to obtain an a.e. bound on this
sum without positive parts, take all finite subcollections and
rational $t$, then use continuity for finite sums and exhaustion.
For finitely many alternative exchanges per window one may take
the maximum of their summands and zero, using one choice per window.
Overlapping windows are excluded from this addition rule.

### One inequality independent of color or witness type

In fact for **any** single feasible change of ranks and prices,
including [H39 (4)](../round-8/DOUBLE8.md) for overlapping clips,
take $J$ to be the new minus old guaranteed comparison indicator.
Then with $A_*=\int |R|/2$,
$$
 L\ge A_*^2/3,\qquad
 A_*=\sup_U\left|\int (k_U-2)J\right|.
$$
Here $k_U$ counts labels in the measurable vertex set $U$.
Indeed $\int(k_U-2)J=\int_U R+2L$ and $\int R=-4L$, so the supremum follows by taking
$U=\{R>0\}$, where $\int_U R=A_*-2L$. Also $A_*\le2hS\le1/8$.
Apply the same nonnegative polynomial proof as in (5) to the
indicator of this $U$. Its mass is at most one, giving
$$
 (1+2t)L\ge tA_*-C(6t^2+4t^3+t^4).
$$
Take $t=2A_*/3\le1/12$ and $C\le3/32$. The coefficient after
division is at least
$(2/3-(3/32)(4/9)(6+4/12+1/144))/(1+2/12)>1/3$.
Thus a joint move violating this inequality gives a strict
improvement, possibly after reweighting, provided the old
root marginal equals four times its score. In this last trial
criterion replace $C$ throughout by the old attained rank score
and argue by contradiction assuming no improvement. Only the
upper bound $3/32$ is needed here.


### An explicit directional cost for a joint move

Suppose all originals in the window cross a fixed cut $U\mid U^c$.
They may have either orientation, and earlier originals elsewhere
may be monochromatic. Let $X$ consist of **all** events internal
to $U$ in $Z$, let $Y$ be any crossing subset of $Z$, and let $R_0$
consist of all events internal to $U^c$ in $Z$. For $P=X\cup Y$
put
$$
 H=\int_N |X\cap\{p\ge r_g\}|\,dg+\int_A |R_0\cap\{p<r_g\}|\,dg,
 \qquad
 M=\int_u^v \min(|X\cap\{p\ge s\}|,|R_0\cap\{p<s\}|)\,ds .
$$
Then
$$
                L\ge H^2/(32C)\ge H^2/3\ge M^2/3.            \tag{6}
$$
In particular the right side of (4) can be increased from just
the spread bound to the spread bound **plus** $M^2/3$.
This also subtracts $M^2/3$ from the right side of H39 (6)
under its stated median conditions, by the exact joint identity
there and $S_{X\cup Y}=-L$.

To prove (6), take density $z=1+t$ on $U$ of mass $\alpha$ and
one elsewhere, $t\ge0$. The old polynomial is at least
$C+4C\alpha t$. The change (3) is $G z^3+J_2z^2-K z$, since
internal $X$ can only give gains $G$, internal $R_0$ can only
give losses $K$, and crossing events have signed total $J_2$.
Here $G+K=H$ and $G+J_2-K=-L$. Divide the new global inequality
by $z^2$. This gives
$$
 L\ge tG+(t/z)K
      -C\,\frac{6\alpha^2t^2+4\alpha^3t^3+\alpha^4t^4}{(1+t)^2}
   \ge (t/z)H-6Ct^2.
$$
Use $H\le hS\le1/16$, $.0437<C\le h/2-h^2/2\le3/32$
by the biclique lower certificate, triangle-freeness and the
trivial credit cap. Then $t=H/(14C)\le1/8$ and
$8/(9\cdot14)-6/14^2>1/32$. Finally $H\ge M$ by the uniform
rank marginal. The same proof applies to a sum of these moves
on disjoint windows with a common oriented cut, with the square
of the **sum** of their $H$'s. It uses a single density.
On a common terminal coloring one may use (6) within the
terminal interval under [H36](../round-7/ODD7.md). No extension
of that coloring to earlier originals is inferred.

### When joint-only service is possible

For the crossing-original window in (6), orient each original as
$ij$ with $i\in U$. Let $C_i=\{k\in U:p_{ik}<v\}$, including
any zero prices, and write $N_j$ for the original neighbors of
$j$ in $U$. Then almost every $ij\in T$ satisfies
$$
 |C_i\cap N_j|=0,\qquad
 |\{k\in C_i: p_{ik}\ge r_{ij},\ jk\in Y,\ p_{jk}\ge r_{ij}\}|>0.
$$
Indeed on $N_j$ the other leg has price zero, so an intersection
of positive mass would give membership in $A_X$. On the other
hand, a positive fiber forcing the union without either individual
obstruction must use **both** pools on that fiber up to null sets.
The internal leg is necessarily incident to $i$.

Consequently in an upper bound on $|D|$ from (4) one can replace
$|T|$ by the mass passing these two explicit neighborhood tests,
or more simply by
$$
 |\{ij\text{ window original}:0<|C_i|\le |U|-|N_j|\}|.
$$
In particular if positive internal contact masses at this cutoff
strictly exceed the opposite-side omission cap, no joint-only
service is possible. This uses a statement about the actual history.
A cap on omissions alone does not supply the contact hypothesis.

### A uniform family of early windows

Assume further a globally optimal **proper** split with smaller
mass $a\in[.47,.5]$, larger mass $b=1-a$ and $h\ge .24007$.
There is one choice of $U$ among the two sides such that for
**every** window
$$
  0\le u\le .00004,\qquad h-.033\le v\le h-.0328             \tag{7}
$$
and every crossing selection $Y$ one has
$$
 L>10^{-48},\qquad
 |Z|(|T|+d_X+d_Y-|D|)>10^{-46}.                              \tag{8}
$$
Thus the change of guaranteed credit is uniformly negative. This need not force a decrease of the actual realized score of a new order. A trial passing
the other hypotheses but violating this restriction cannot attain
globally. The rectangle (7) has area $8\cdot10^{-9}$, a fraction
at least $2.56\cdot10^{-7}$ of the full rank triangle.

Indeed let $Q_a,Q_b$ be the two internal returns $\int(h-p)$.
The remaining subtotal $Q_2$ has two labels per side and is at most
$h^2/2+h(ab-h)\le(ab)^2/2$. Stationarity in the smaller side
gives $Q_a-Q_b=(4a-2)C$, while $Q_a+Q_b=C-Q_2$. Take
$B_-=.04372729422144<C$. The mass of smaller-side events with
$p<h-.033$ is at least
$$
 \frac{(4a-1)B_--(ab)^2/2-.033a^2}{2h}>.000329.
$$
For the numerator use derivative at least
$4B_--.25\cdot.06-.033>0$ and evaluate at $.47$.
For the larger side replace the numerator by the lower bound
$B_--1/32-.033(.53)^2$. This yields the same threshold.
Here events outside the indicated set earn at most $.033$ each.
Removing prices up to $.00004$ costs at most $.00004/.538$ by
H28 §2. Each side therefore supplies more than $q=1/4000$
internal events in the common open interval of (7).

Order the two populations there by their median **birth** times,
breaking a median tie arbitrarily. Choose $U$ with the later
median. The first $q/4$ of the earlier population and the last
$q/4$ of the later one are separated in birth time by at least
$q/2$. Each intervening half-population contributes a separation
of at least $q/4$ by the uniform event marginal. By (2) their
prices are separated by at least $(q/2)^5$. Thus
$M\ge(q/4)(q/2)^5$, proving the first bound in (8).
Also $m|Z|\ge\int_X(p-u)$ by optimality and H39 (2).
On any $q$ events of the common interval in $X$, the integral
is at least $.538q^2/2-.00004q$ by uniform birth times.
Use $|Z|\le .25993$ to get $m>2.6\cdot10^{-8}$. Now (4)
gives the second bound. These constants only certify strictness.
The result does not exclude the possibility of even larger
individual slacks or a substantial joint-only mass.

## 4. Monochromatic errors, counterexamples and the remaining question

For an arbitrary cut use $X,Y,R_0$ as in (6). Drop the assumption
on window originals and write $I$ for monochromatic original mass
**in this window**. In $\int(k_U-2)J$, the event contribution
$\int(\#(e\cap U)-1)J$ still equals $H$. The original
contribution has absolute value at most $I|Z|$. Consequently
$$
             L\ \ge\ (M-I|Z|)_+^2/3 .
$$
Use this or the stronger test with measured root marginals once.
It cannot be added to (6) since both price the same change.
An unknown early coloring cost can erase the entire estimate.

Here is a neutral **trial** for which the root condition matters.
Take the two-component history of
[H39 §4](../round-8/DOUBLE8.md) with $t=.1$ and replace both
column masses by $5t/2$. Keep row masses $2t$, isolates $t$,
the retirements, prices and window $(0,t(q_0+q_1))$ as there.
This preserves feasibility. In each component the internal
prices dominate the lesser retirement rank of any incident
original. Isolate contacts to rows do too, and between-component
prices dominate both endpoint retirements. Internal witnesses via
earlier same-side vertices for the retiring endpoint give exact
deaths on positive fibers. Color $P_1,Q_0$ in $U$ and the rest in
$U^c$. In this window the only events are the initial row blocks
$R_i$ of mass $t$ paired internally or to isolates. Thus
$X=R_1^2$ in unordered units and $Y=R_1$ to isolates. Both force
exactly $R_1\times Q_1$ by earlier row witnesses and isolate
witnesses respectively. Each original of that block has both
obstructions and $T$ is empty. The joint change gains all
comparisons of the first block with the second event pool, and
loses all comparisons of the second block with the first pool.
Each subtotal is $tq_0(3t^2/2)=tq_1(3t^2/2)$. Therefore $L=0$
with $H>0$. Every column root in $Q_0$ has positive marginal
change $3t^3/2$. The trial has no global stationarity hypothesis.
There is no fixed-prefix optimality claim for it. Independently,
the [sparse isolate example](../round-8/DOUBLE8_EXAMPLE.md) still
forces double mass above $h/64$ at **every fixed-prefix optimum**.
Its small score prevents global application of the new tests.

To exclude a global candidate via this route one still needs pools
on which the joint loss is smaller than its necessary root cost,
or equivalent control of the single-pool slacks and joint-only
service in (4). The early-window result does not produce such pools.
All conclusions concern asymptotic designated credits. The
[reader](swap9.py) checks scalar arithmetic, signed switches and
counterexample controls. Continuous inequalities above are analytical.
