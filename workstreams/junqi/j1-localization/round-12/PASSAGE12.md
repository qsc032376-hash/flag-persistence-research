# H62. Active mass and a two-threshold stationarity test

Use unordered pair mass, asymptotic designated persistence and the
common marked presentation of [H58](../round-11/FOCUS11_CLOCK.md).
Let $V_W$ denote the fixed-prefix envelope and $C$ the unrestricted
supremum. A suitable test cut may be chosen on an atomless pullback.
Its row and column masses are in $[.4996,.5004]$, and
$h\in[.24007,.24013]$ is the triangle-free original edge mass.
Measure crossing omissions on each part relative to the opposite
part. For each part let $(k,k_0,e_0,c,e_1)$ mean maximum omission
at most $k$, probability of exceeding $k_0$ at most $e_0$, and
probability of exceeding $c$ at most $e_1$. A dash omits the last
test. Probabilities are relative to **that part**. All endpoints
in the tests are included.

| Profile | Row | Column | Conclusion |
|---|---|---|---|
| U | $(.800,.025,.0325,.49,.0075)$ | $(.400,.0175,.080,.285,.0225)$ | $V_W\le.043716857250339$ |
| V | $(.800,.030,.035,.49,.0125)$ | $(.420,.020,.090,-,-)$ | $C-V_W>1.94\cdot10^{-6}$ |

U is **CLOSED-ALL**. V is **CLOSED-GLOBAL**. In V the proof gives
a strict all-order score bound for the central trajectories defined
below and a directional derivative obstruction on the others. The
V hypotheses are weaker than U. Their penalties must not be added.
These restricted profiles do not cover the whole Focus 2 row.
There is no bound on a free Betti continuation of a smaller designation.

Two ingredients are new here. We bound the degree layers at **one
common active mass** before trading off excess activity. We also
separate two unequal threshold passages and pool the **tilted**
priorities. Both use a single actual chronology. The projected
matching interpretation in §5 retains the passage condition.
The [reader](passage12.py) has independent forward and backward
integer propagations. The [transcript](certificates/passage12.log)
also includes two controls.

## 1. Prices and orientation

Write $G$ for crossed originals, $M$ for internal originals,
$H=|G|$, $I=|M|=h-H$. All $M$ lie in rows since two columns
share original neighbors by their cap below $1/2$. Both endpoints
of each such edge must belong to the exceptional rows by
triangle-freeness and $.800+k_0<1$. Thus for row tail probability
$e_0$, Mantel and the side interval give
$$
 I\le I_0=(.5004 e_0)^2/4,\qquad H\ge H_0=.24007-I_0 .
$$
Use the actual order. Increase protected tags at least through the
end of the original block by triangle-freeness. For the clocks only,
demote $M$ to the start of the suffix. All of $G$ remain protected
through this initial segment. We call the two sides first and
second, with masses $a,b$, and write $z=ab$, $z_0=.4996\cdot.5004$,
$\kappa=1-H/z$. Then $z_0\le z\le1/4$ and
$d=.0394\le\kappa\le D=.0415$ by the bounds on $H$.

As in H58 let $x,y$ be the actual internal radii in that order of
sides. The installed pair masses are $a^2 x^2/2,b^2 y^2/2$.
Let $v=1-M_r/D$ where $M_r$ is the remaining hole mass divided
by $z$. Prepend the fill interval up to $1-\kappa/D$ at zero
radii and zero dead mass. Write $L$ for protected live crossed
mass divided by $z$ and $W_d=1-\kappa-L$. These coordinates are
evaluated on the same history, including the demoted block.
In particular an idle internal clock keeps its installed kernel
and active sets, and the residual holes decrease on the same
labels and do not change on an idle fill clock.

In U take the smaller side first and $\lambda=0$. In V use the
following rule. At the first time the larger of the two radii
reaches $.45$, compare the other radius with $.30$.

* If it is at least $.30$, the entire trajectory lies in
  $$
         \max(x,y)\le .45 \quad\text{or}\quad \min(x,y)\ge .30.
                                                                 \tag{1}
  $$
  Call this the central case. Take the row side first, $\lambda=0$.
* If it is less than $.30$, call the leading side first,
  $\lambda=1/8$. The entire trajectory lies in
  $$
                        x\ge .45 \quad\text{or}\quad y\le .30.   \tag{2}
  $$
  We certify both possibilities for the leading side.

This is exhaustive by continuity and monotonicity. The demoted
segment alone cannot reach even $.30$ by $I_0<.4996^2(.30)^2/2$.
At equality the closed regions can overlap, and either applicable
proof works. In particular (2) alone suffices to use its bound.

For successful comparisons of four independent labels in the old
order let $q_j$ be their mass with $j$ labels on the first side.
Include prefix comparisons, so $q=\sum q_j$ is the score and
$\Delta=\sum(j-2)q_j$. The linear test uses $q-\lambda\Delta$.
A reweighting of the first part by $1+\tau$, $\tau>0$, permits
score at least
$$
         \frac{\sum q_j(1+\tau)^j}{(1+a\tau)^4}.                 \tag{3}
$$
Indeed all protected comparisons and triangle inequalities persist
under the equivalent product measure. Sampling with unchanged pair
marks gives this lower bound by disjoint comparisons as in
[the sampling reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Only the **choice of side** in (3) depends on the trajectory.

Use $\rho=.033$ in U and $.036$ in V. Write
$\nu=1-(1+2\lambda)\rho$ and
$J=(1+2\lambda)I_0(1/2-2H_0-I_0/2)$. By H58 §1,
$$
\begin{aligned}
 q-\lambda\Delta &\le J+\mathcal U,\\
 \mathcal U &=\frac{z^2-(z\kappa)^2}2+
 z\int\left[(1-\lambda)a^2 x L\,dx+
            (1+\lambda)b^2 y L\,dy-\nu zD W_d\,dv\right].
\end{aligned}                                                  \tag{4}
$$
In detail, $G$ against $G$ or fills has weight one and $G$
against internal events has the indicated side weight. This
includes $G$ against $M$ in the prefix. The provisional full
fill credit and $G$ prefix give $H^2/2+Hz\kappa$. For $M$
against $M$ and all suffix receipts on $M$, bound the weight
above by $1+2\lambda$. Each internal original's suffix lifetime
is at most the insertion time $t$ of the later witness through
a uniform column. This is a hole. By the
[geometric bound](../round-9/ODD9_GRID.md)
$t\le 1/2-h-H+zW_d$ at that hole. All shared demands there
have combined density at most $.5004e_0/.4996<\rho$, using
the exceptional row population **once**. Thus the routed variable
cost is accounted for by the reduction to $\nu$ in (4). The rest
costs at most $J$ since $I_0<1/2-2H_0$. This uses the original
pair labels and marks even on overlapping witnesses. No second
charge for the same hole is available.

## 2. Conditional active-strip bound

Use side probability units. Fix the first side and its internal
degree function $s$, of integral $x^2$. Its active mass is
$\alpha=\mu\{s>0\}\ge x$. A label with positive installed degree
$s$ and live crossing degree $j$ satisfies the following joint
implications.

* $j$ is bounded by its side's maximum omission cap. If $s$
  exceeds an exceptional probability at any omission level on
  the same side, $j$ is bounded by that level.
* If $s$ exceeds an omission level on the opposite side, $j$ is
  bounded by the corresponding exceptional probability there.
  Above the opposite maximum it vanishes.

The first implication uses an installed partner missing all
these live columns and, at a threshold, a partner outside the
exceptional set. The second uses that all live columns miss
every installed partner. H58 gives the marked justification via
the zero witness integral. This applies to both extra layers of U
simultaneously, even when their missing rectangles overlap.

Thus there are piecewise constant upper heights $b_1\ge\cdots
\ge b_m\ge b_{m+1}=0$ on the degree intervals $(r_{i-1},r_i]$
up to the opposite maximum, starting at $r_0=0$. Take the
minimum of all applicable caps and put $\delta_i=b_i-b_{i+1}$.
For $r>0$ the active fraction of degree at most $r$ is bounded by
$$
 R(x,\alpha,r)=
 \begin{cases}
 \alpha & x\le r,\\
 \alpha-r-\sqrt{x^2-2\alpha r+r^2} & x>r,\ x^2>2\alpha r-r^2,\\
 \alpha-(x^2-\alpha r)_+/(\alpha-r)&\text{otherwise}.
 \end{cases}                                                  \tag{5}
$$
Indeed for mass $w$ of degree above $r$ count the high square,
all low-to-active incidences and the high-to-low ones, giving
$x^2\le w^2+(r+\min(r,w))(\alpha-w)$. The latter is at most
$r\alpha+(\alpha-r)w$. When $w\le r$ it equals this expression,
which cannot exceed $2\alpha r-r^2$ if $\alpha>r$. Thus in
the radical branch $w>r$ and the quadratic gives the asserted
root. The proof also works when $x$ is replaced by a lower
bound and $\alpha$ by an upper bound with $x\le\alpha$, using
the actual $w$ in the same inequalities.

Set $U'=1-x,V'=1-y,E=L-U'V'$. Let $Q$ bound lives on the top
$y$ internal-degree fraction of the second part into any first-side
width $U'$, and $P$ be the transpose. Use the selected-strip
bounds of H53 with these same layers. Since all active labels
together support at most $\sum_i\delta_i R(x,\alpha,r_i)$ lives,
$$
 E\le Q+\sup_{x\le\alpha\le1}
       \left[\sum_i\delta_i R(x,\alpha,r_i)-V'(\alpha-x)\right].
                                                                 \tag{6}
$$
For the complement of the active rows the selected column strip
costs at most $Q$. The unselected columns leave at most
$V'(1-\alpha)$ there. Subtracting $U'V'$ gives (6). Transpose
for the other side. These suprema are separate upper bounds on
the actual state. They use a **single active width for all layers**
on each side, in contrast to dropping individual thresholds
with a slope allowance. Take their minimum and the previous
H58 bounds on the same $E$. No extra color assignment or reset
of activity across windows is allowed.

## 3. Pooling under the tilt

In U take $A=a^2,B=b^2$. In V replace $(1-\lambda)a^2$ and
$(1+\lambda)b^2$ in (4) by
$$
              A=(1-\lambda).5004^2,\qquad
              B=(1+\lambda).5004^2 .
$$
This increases the comparison since $L\ge0$. The actual radii
and the remaining hole clock are unchanged. This replacement
is made **before** using the signed difference $E$.

For $p>0$ put $H_p(s)=p s(.75-s)_+^2/3$ and
$\pi_p(s)=p\,w(1-w)$, $w=\max(s,.75)$. Define
$$
 \begin{aligned}
 D_x &= H_B(y)+\int_y^1(\pi_B(t)-\pi_A(x))_+\,dt,\\
 D_y &= H_A(x)+\int_x^1(\pi_A(t)-\pi_B(y))_+\,dt,\\
 \Pi &=\int_0^1\int_0^1\max(\pi_A(x),\pi_B(y))\,dy\,dx .
 \end{aligned}
$$
With the upper replacement in V, the integral in (4) is bounded by
$$
        \Pi +\int[(A x E-D_x)\,dx+(B y E-D_y)\,dy
                       -\nu zD W_d\,dv].                         \tag{7}
$$
In fact $A x U'V'\,dx$ integrates $A x(1-x)$ over later opposite
ranks, and likewise on the other side. Replacing the earlier
raw priority by the pooled one has total increment
$\int H_A(x)\,dy+\int H_B(y)\,dx$ by Fubini, since
$\int_0^s(\pi_A(t)-At(1-t))\,dt=H_A(s)$. Moving to the larger
pooled priority pays exactly the remaining inversions in $D_x,D_y$.
The two product-rank orderings exhaust the square up to null sets,
even on simultaneous trajectories, since a monotone path trace
has zero area. This proves (7) for the two unequal tilted coefficients.
Omitting the increase in $\Pi$ when charging extra tilted inversions
would be invalid.

In U the sum of $z^2/2$ and $z\Pi$ is $F(a)$ by
[the biclique comparison](../round-4/SEVEN_REGION_CLOCKS.md).
In V bound $\Pi$ by the upper sum $\widehat\Pi$ on $65536^2$
equal cells. Both priority functions decrease weakly so the
lower-left value is an upper. The reader sums in integers by
splitting each row where the larger priority changes, then checks
by the complementary two counts with only one side taking ties.

## 4. Exact propagation and closed faces

Use $n=400$ radius intervals and $F_0=100$ fill intervals with
nodes $1-(1-j/F_0)^2$. Use all the closed-cell bounds for $E$
and $W_d$ of [H58 §3](../round-11/FOCUS11_CLOCK.md) in addition
to (6). For U insert on the column side a threshold $9/400$
with cap $114/400$ above it. On the transpose insert $114/400$
with height $9/400$ above it. All heights are taken at the
minimum of the applicable caps. These thresholds and the row
thresholds $3/400$ in U and $5/400$ in V are exact. The other
cutoffs are rounded up in units $1/n$. Extra layers leave all
R7 prices valid. The two R10 strip trades are recomputed on
the same enhanced layers as (5). The sorted steps have
nonnegative jumps. A degree equal to a threshold uses the
height from below.

For (6) on $(x,y)$ indices $i,j$, maximize over $i\le h'\le n$
representing the upper endpoint $h'/n$ of the actual active
width bin. Use $x_{\rm low}=i/n$ in (5), valid by its proof.
Use $V'\ge(n-j-1)/n$ and
$\alpha-x\ge(h'-i-2)_+/n$ in the subtracted term. There is
no continuity assumption on active width. With $S=10^7$ the
reader uses scale $nS$ for $R$. For an integer threshold
$r'=nr_i$ and active endpoint $h'$, the three upper values are
$$
 h'S,\qquad
 (h'-r')S-\left\lfloor S\sqrt{i^2-2h'r'+(r')^2}\right\rfloor,\qquad
 h'S-\left\lfloor\frac{S(i^2-h'r')_+}{h'-r'}\right\rfloor
$$
on their respective branches. Multiplying by the height jumps in
units of $1/n$ gives scale $n^2S$ for (6), exactly the scale of
the older $E$ bounds. Transpose with the same conventions.

Use the signed rate enclosures of
[R7](../round-7/FOCUS7_CLOCK.md), retaining the absolute fill
clock and fee of H58. In U bound the smaller mass in $[.4996,.5]$
and the larger in $[.5,.5004]$. In V both mass multipliers are
fixed at $.5004$ with their separate weights as in §3. Multiply
the upper on $E$ by the upper on $A x$ if nonnegative and by
the lower otherwise. For the debit $D_x$ multiply by the lower
$B$ and take $y\ge j/n$, $(.75-y)_+\ge(3n/4-j-1)_+/n$ in
$H_B$. Keep the full later plateau after $(j+1)/n$ up to $.75$,
then each complete later descending interval starting after the
cell, using the right endpoint. Use $\pi_A(i/n)$ with upper $A$
in all subtractions. Transpose for $D_y$. All are lower bounds
on the debit so signed rates round upward. The negative fill rate
uses $z_0\lfloor415\nu\rfloor/10^4$ and the H58 nonnegative
lower on $W_d$.

The trilinear potential uses actual $x,y,v$ for (7). At each
grid edge use the largest signed increment among all incident
cells, including outside the allowed region. Propagate largest
sums forward from zero, for V discarding nodes outside (1) or
outside (2) as applicable. Those faces are grid faces at indices
120 and 180. Every allowed node in (1) can be reached either
inside the lower square or via $(120,120)$ and the upper square,
and can reach the end either directly in the latter or via
$(180,180)$. In (2) advance the first side before the second.
Thus no forbidden node is needed. Every continuous admissible
trajectory lies in the union of retained closed cells. On each
such cell the trilinear partial derivative in any direction is
a convex combination of its four parallel slopes and dominates
the corresponding rate. On a face, tangential derivatives suffice
since each coordinate derivative is zero a.e. on a fixed level.
The internal radii are absolutely continuous by monotonicity and
integration away from zero as in R7. So the potential integrates
(7) even with ties, corners, idle clocks and negative increments.

If $\Psi$ is the terminal rational from this propagation then
an upper for $J+\mathcal U$ rounded upward in $10^{-15}$ is
$$
 J-\frac{(z_0d)^2}2+
 \begin{cases}
 F_{\rm up}(.4996)+\max(z_0\Psi,\Psi/4),&\mathrm U,\\
 1/32+\max(z_0(\Psi+\widehat\Pi),(\Psi+\widehat\Pi)/4),&\mathrm V .
 \end{cases}
$$
The profile series and monotonicity in U use the same proof
and reader as H53. Upper rounding includes the entire error
of the pooled priority sum. No separate time-window allowance
is needed.

### Reader details

Each input row in the [log](certificates/passage12.log) starts
with test name and transpose flag, followed by the H58 input
order. The last three integers are now mode, $48\lambda$ and
an unused zero. Mode 0 is U and mode 2 is V. Each process reads
one instance, so tables of costs at fixed radii and widths always
use that one input. For U the two columns of extra thresholds
are included by the mode flag. Both programs use signed overflow
traps. The backward reader scans the degree thresholds separately
and builds the active cost from a decreasing list of widths, with
square roots checked between exact integer squares. It uses the
outgoing-edge maximum at each node, checking the same terminal
rational independently of the incoming-edge implementation.

Integer bounds are as in H58. In particular height sums have
scale $n^2S$, weighted coefficient numerators at most
$54\cdot5004^2$, and the debit sum uses signed 128 bits.
The positive-part terms in each cell use differences of 64-bit
products bounded in absolute value by
$16\cdot54\cdot5004^2 n^2<2^{63}$. The weighted debit in
the numerator of an edge is rounded down after division by 48.
The common denominator is $48n^4(10^4)^3 S F_0^2$. Absolute
path sums are less than 20 denominators, below $2^{121}$
(the dimensionless rates have $-1\le\overline E\le 2$,
$0\le\underline W_d\le1$, priorities and debit below one).
Forbidden nodes at $-2^{124}$ cannot improve a valid path.

## 5. The pressure test on the same chronology

The two U bounds are $.043716630992551$ and $.043716857250339$.
For V the certified ceilings are

| Trajectory | Quantity | Upper |
|---|---|---:|
| Central (1) | $q$ | .043720200392424 |
| Rows first in (2) | $q-\Delta/8$ | .043598486147339 |
| Columns first in (2) | $q-\Delta/8$ | .043664518335495 |

The index is determined by the actual trajectory. For any V order
with $q\ge.04372629$, (1) fails, and (2) forces
$$
 \Delta-(4a-2)q
 \ge 8[(1-.0016/8)q-.043664518335495]>.0004 .
$$
The left side is the derivative of (3), hence violates stationarity.
Take $\tau=.0008$, $b_+=.5004$ and use $q\le1/8$. The positive
higher coefficients of the numerator in (3) give
$$
 C-q\ge
 \frac{.0004\tau-[6(b_+\tau)^2+4(b_+\tau)^3+(b_+\tau)^4]/8}
      {(1+b_+\tau)^4}
 >1.9\cdot10^{-7}.
$$
Below the threshold the [benchmark](../../e6-final/BENCHMARK.md)
already gives $C-q>10^{-6}$. Both bounds have a uniform positive
margin beyond the asserted gap, so the supremum at a fixed prefix
preserves the strict comparison.

**Stronger gap by H61.** There is a direct way to reuse the
same tilted ceiling. For $q\ge q_0=.04372535$ the central case
is already impossible. Apply [the root entropy argument](PRESSURE12.md)
to this trial with $\psi$ the leading side indicator.
Even without assuming that the old history attains $C$, the sum
of the four centered root masses is $4q(\nu(\psi)-a)$, so the
proof of H61 (3) bounds its square by $2q(C-q)$. The table
bounds that same sum from below by $7.9984q-8(.043664518335495)>0$.
Consequently
$$
 C-q\ \ge\
 \frac{[7.9984q-8(.043664518335495)]^2}{2q}.
$$
The right side is increasing for $q\ge q_0$ by differentiation.
Taking the minimum of its value at $q_0$ and $B_--q_0$ gives
$48605536026209/25000000000000000000>1.94\cdot10^{-6}$.
This strengthens the explicit derivative witness above. It also
applies to the envelope, without assuming attainment at fixed $W$.

For an optional H54 price reading, fix the crossed rank on a
binary presentation. In (1) there is a time when both radii
are in $[.30,.45]$ since the same passage exhibiting (1) has this
property. Conversely such a time forces (1) by monotonicity.
In (2) one can mark a time with first radius $.45$ and second
at most $.30$, which likewise enforces that region. Thus either
constraint can be imposed by **one** initial event set after
demotion and one crossed-price slice, exactly as in
[H58 §2](../round-11/FOCUS11_CLOCK.md). Take the set's masses
together with demoted $M$, force the two price ranges on either
side, and retain the order of the two ranges on the slice in a
tie. Include the new unary floors from partner upper limits.
The synthetic histories stay in the corresponding region, so
H58 (5) holds with $\mathcal U$ bounded above by the indicated
ceiling minus $J$. This furnishes conditional matching lower
bounds on the same histories. They cannot be added to independent
bounds using the same slots. Neither an unsuccessful matching
search nor a shortage solely against the unweighted rational
target enters the derivative argument.

### Controls and limitations

Mode 1 disables only (6) on row-first U, preserving the two
nested layers. Its terminal bound is $.043752365207912$.
Mode 3 uses the H58 single threshold $.4$ and direct absolute
comparison $q-\Delta/12$ on row-first V, still with (6).
Its bound is $.043773573843855$. Neither closes its test
by itself. The two controls are upper enclosures, not feasible
witnesses. The geometric and pressure arguments are analytical.
The computation checks their signed scalar consequences and
closed-cell recurrences. Coverage outside the displayed
hypotheses, in particular a full Focus 2 theorem, remains open.
