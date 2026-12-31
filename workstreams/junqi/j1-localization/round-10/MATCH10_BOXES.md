# H51 · A lower bound from protected histories and two nonproper regions

## 1. Pricing the dual

Use [the weighted dual](MATCH10.md) on the actual crossed rank
$R$, keeping the same test cut. Let $F_c$ be the crossing holes
and $w$ the constant reserves of (6), namely 1 on internal events
and $1-\rho$ on $F_c$. On the proper prefix $G$ alone, suppose
every chronological history with legal protected death marks
satisfies
$$
         q_G+\rho\int_{F_c} d_{\rm prot}(b_f)\,df\le U .       \tag{7}
$$
Here $d_{\rm prot}$ counts crossed originals whose protected
deadlines have passed in this history. It can exceed actual dead
mass. Use unordered pair units, so suffix time runs through
$S+I$. It suffices to test histories starting with $M$ and
giving all $G$ full credit through $M$. Then
$$
 \boxed{\mathcal M(w)\ \ge\
             H(1-H)/2-U-A_w .}                                \tag{8}
$$
This estimate holds for **every** measurable uniform $R$.
When the right side is positive, for every smaller requested
mass a matching absolutely continuous on the full true conflict
law exists. If a computable lower at a particular rank is
negative, take zero or a better independent test in its place.

**Proof.** Let $p$ be any feasible prices for (1) of the
companion note. In the synthetic suffix on $G$, give $M$ price
zero and put it first, then sort all suffix events by $p$ with
diffuse ties. One can break ties by sums of private vertex keys
on an atomless extension. For crossed original $g$, protect it
until suffix time
$$
       I+|\{e\in E:p_e<R_g\}|.
$$
Almost every $R_g$ is strictly positive. Every witness has at
least one leg whose price is at least $R_g$, by the assumed
triple constraints with zero prices on all originals in the
old problem. Thus these deadlines are legal and protect all
crossed originals through the demoted block. For a suffix event
of price $p_e$, the protected live mass is $H-p_e$ almost
everywhere. Indeed all $R_g>p_e$ give survival up to the end
of that event's price class, and $R_g\le p_e$ stop by the
start of the class. The equality of the event time and a
protected deadline has zero product measure by the atomless
event clock, independent of the disjoint original. Fubini
therefore gives
$$
 q_G+\rho\int_{F_c}d_{\rm prot}(b_f)\,df
   = H^2/2+H(S+I)-\int_E w_e p_e\,de .
$$
Using only *actual* deaths here could forfeit the exact fill
debit. Taking the infimum cost in (1) proves (8). Together with
(6) this yields
$$
             V_W\le U+I(1/2-2H)-I^2/2 .                      \tag{9}
$$
This lower bound for the matching uses no global stationarity.
Its numerical applications also have a direct all-order proof
below, which allows fractional prefixes.

## 2. Two closed domains

Take any test cut with row and column masses $a,b=1-a$ and
cross density $H=ab(1-\kappa)$. Permit internal originals in
the original triangle-free designation. Assume
$$
 .4996\le a\le .5004,\qquad .0394\le\kappa\le .0415.
$$
Use any one line, with a.e. upper bounds $k,l$ on the original
relative crossing omissions at rows and columns.

| Case | $k$ | $l$ | $V_W$ at most |
|---|---:|---:|---:|
| J | .750 | .045 | .043714 |
| K | .725 | .047 | .043721 |

Both are **CLOSED-ALL**. These bounds cover measurable
triangle-free designated prefix limits and arbitrary chronological
suffixes. They do not assert an upper for arbitrary Betti
continuations. They strengthen the row range in
[H46 cases C and P](../round-9/ODD9_GRID.md), with different
reported score ceilings. Case K also allows larger column
omissions than the R9 nine-band test.

Fix $\rho=1/20$. No internal column originals are possible since
any two columns have a positive set of common row neighbors.
Every row has positive original degree to columns. For a.e.
neighboring column every internal original partner of the row
must be missing there up to null sets, so $\deg_M(i)\le la$
and $la/b<\rho$. At an internal row original $ij$, the relative
cross omissions $w_i,w_j$ obey $w_i+w_j\ge1$ and
$w_iw_j\ge k(1-k)$. Weighted Mantel with row measure $w_i\,di$
as in [H46 (1)](../round-9/ODD9_GRID.md) gives
$$
 I\le I_0=\frac{(.5004)^2(.0415)^2}{4k(1-k)},\qquad
 H\ge H_0=.4996\cdot.5004(1-.0415),\qquad I_0<1/2-2H_0.
$$
The additional term in (9) is therefore at most
$I_0(1/2-2H_0-I_0/2)$. The argument only uses these aggregate
bounds and a single capacity constraint per hole. There is no
independent charge per monochromatic edge to its whole shared
neighborhood.

For fractional kernels or death atoms use [H46 §3](../round-9/ODD9_GRID.md)
directly at a marked history. Demote the original same-side
pairs to the first $I$ of the suffix. Its exact crossed score
has the $HI$ credit through that block. For each original in
$M$ route the lifetime to its later column leg. The live bound
$h-d_G(t)-d_M(t)\le S-t$ there applies to protected marks as
well. Any such route uses a crossing event, of load at most
$la/b$ even after conditioning on its two endpoint types and pair
mark. Indeed, given that event the potential other internal partner
is drawn with its original pair probability to the row endpoint,
by conditional independence. Its total incident measure is
$\deg_M(i)$. This proves (9) from (7) by the same Fubini identity,
without invoking a binary rank dual for fractional inputs.
At a common threshold a demoted original pair can be given
a fresh uniform marking within its block. The construction
and limiting scope use [marked sampling](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).

### Certifying (7) by the shared clock

Use [the R9 strip and absolute fill clock](../round-9/TAIL9.md)
and [the R7 cell proof](../round-7/FOCUS7_CLOCK.md). After
demotion the compared graph is proper. In the rates of [R4
(5)](../round-4/SEVEN_REGION_CLOCKS.md) take live mass from
the protected deadlines. Every protected live original lacks a
witness at the given cut, as required by the rate inequalities.
The extra positive term in (7) changes only the fill debit. In
units inside the outer $z=ab$, let $W_d$ be protected dead
crossed mass divided by $z$. On the absolute clock
$v=1-M_{\rm left}/.0415$ from H47 the new rate is
$$
                -z(.0415)(1-\rho)W_d\,dv .
$$
Here $M_{\rm left}$ is the relative mass still missing. The
artificial initial segment runs at zero internal radii with zero
debit, as in H47. All original signs and all other bounds
are unchanged. Use a single chronological path with nested
installed sets and fixed kernels on idle clocks. Nothing
requires single-cut maximizing states to fit together.

The [reader](match10.py) changes exactly the negative
multiplier $415$ to $\lfloor19\cdot415/20\rfloor=394$,
leaving $415$ in the omission bounds and residual capacity.
Use 488 intervals in each internal radius and 122 in the fill
coordinate with $v_j=1-(1-j/122)^2$. Caps are rounded up in
multiples of $1/488$, and transposed when the smaller side is
the column side. At equal sides either orientation suffices.
The R9 extra strip numerator remains below
$488\cdot10^7\cdot415\cdot488^2\cdot122^2<10^{23}$
in signed 128-bit arithmetic. Other [integer bounds](../round-7/FOCUS7_CLOCK.md#integer-bounds)
carry over as in H47. All closed-cell signs use the appropriate
multiplier endpoint including for negative rates, and the
trilinear interpolation of slopes maximizing over incident cells
bounds simultaneous motion and motion along faces.

Use $z_0=.4996\cdot.5004$ and terminal grid potential $\Psi$.
A certified upper in (7) is
$$
 F_{\rm up}(.4996)-(z_0\cdot.0394)^2/2
                       +\max(z_0\Psi,\Psi/4).
$$
The existing outward split bound uses the decrease of $F$
over $[.4996,.5]$. The exact [receipt](certificates/match10.log)
gives this upper rounded up on scale $10^{15}$ as $U$, and
the full bound after adding the fee and rounding again as
“top”. Compare with the [benchmark](../../e6-final/BENCHMARK.md)
$B_->.04372729$. This argument prices any chronological
suffix, including those in which all monochromatic lives are
short. The same fee preserves the two rank orientations.

## 3. A positive matching needed even with the compulsory floors

Here is a concrete rank where the floor-only version of (6)
misses the benchmark and an explicit product matching strictly
passes it. This illustrates the rank calculation independently
of the numerical coverage of the entire class in §2. We do
not assume the rank optimal.

Use equal sides of mass $.5$. Split rows as $X,Y,U$ and
columns as $Z,V$ with masses
$$
 x=.0225,\quad y=.005,\quad u=.4725,\quad z=.125,\quad v=.375 .
$$
Use all $X$–$Z$ and $Y$–$V$ originals, all $X$–$Y$ originals
and all $U$–column originals except a biregular omission of
mass $g=.0009375$ on $U\times Z$. Use independent circle
coordinates with difference modulo one less than $g/(uz)$
for that omission. This graph has no triangle, since $X,Y$
meet disjoint columns, and has positive pentagon density
along $X,Y,V,U,Z$. It meets case J with $H=.24$, $I=xy$,
$\kappa=.04$.

Give each class an independent continuous ordering key,
independent also of the circle coordinates. Ranks are
whole-class masses, beginning at zero for each class. Put
$q=.39$ and $t=.41$. Use the cumulative crossed-original rank
in the following schedule, ordering by the indicated endpoint
within each block.

1. $Y$–$V$ by $Y$.
2. All remaining crossed originals to $Z$ by $Z$.
3. $U$ to the first $q-z$ of $V$ by $V$.
4. The first $t$ of $U$ to the remaining $b-q=.11$ of $V$
   by $U$.
5. The remaining $U$ to remaining $V$ by $V$.

This gives a uniform rank by the constant fiber masses in
each step. The partial totals after the first four steps are
$$
 r=yv,\quad c=r+(u+x-g/z)z,\quad
 f=c+u(q-z),\quad m=f+(b-q)t.
$$
Write $T_U(s)=f+(b-q)s$ up to $t$ and $H$ thereafter. Write
$T_B(s)$ in the concatenated $Z,V$ column order as the
piecewise affine function from $r$ to $c$ through $z$,
then from $c$ to $f$ through $q$, and from $m$ to $H$ on
$(q,b]$. It has a jump at $q$. These are the corresponding
crossed endpoint suprema.

The floor costs on rows, columns and holes before weights are
$$
 \begin{aligned}
 P_A&=\int_0^u(y+s)T_U(s)\,ds+(ux+x^2/2)c+vy^3/3,\\
 P_B&=\int_0^b s T_B(s)\,ds,\\
 P_F&=xvr+yz(r+c)/2.
 \end{aligned}
$$
For $U$–$U$ the common late $V$ columns give the larger cap.
For $U$–$Y$ they give $T_U$ and for $Y$–$Y$ the later
row rank times $v$. Pairs $U$–$X$ and $X$–$X$ have floor
$c$ from $Z$. The independence of the ordering keys gives
full essential rank support in every positive neighbor fiber
in $Z$ and in $U$ on the other side. For columns the larger
cap is always reached in essential supremum from common $U$
neighbors. On $X$–$V$ holes the internal $Y$ witnesses give
floor $r$, on $Y$–$Z$ holes the $X$ witnesses give $T_B$
and other holes have zero floor.

For (6) take $\rho=.05$, hence
$A_w=P_A+P_B+.95P_F$. Before matching the right hand side is
$.04381857265625>B_*$. Select $i$ in ranks $(.21,.46)$
of $U$, $j$ in the last $.11$ of $V$ and $k\in X$.
For these triples
$$
 a_{ik}=c,\qquad a_{jk}=r,\qquad R_{ij}\ge f+.11\cdot.21=.211125.
$$
In both slots use the full interval $(.115,.210)$.
Take constant conflict density $.95/(.25\cdot.095)$ on this
product and zero elsewhere. The $jk$ marginal density is
$.95$ and the $ik$ density is $.95\cdot.11/.25<1$.
Total mass $.00022336875$ reduces the ceiling to
$.04359520390625<B_*$. The price interval straddles
$H-.0328$. This shows the cross-window geometry at a trial
rank, without assuming that this particular cut is a terminal
coloring of a global optimizer. The full-domain argument in §2
does not require this schedule.

## 4. Nonbipartite Focus 2 inputs beyond the R9 cap tests

Take $b=.4999$ or $.5001$, $a=1-b$, $h=.2401$.
Use the same five classes with masses
$$
 x=.015,\quad y=.02345,\quad z=.139,\quad
 u=a-x-y,\quad v=b-z .
$$
Keep all $X$–$Y$, $X$–$Z$ and $Y$–$V$ originals. Keep all
$U$ to column originals except a biregular omission on
$U'\times V$, with $|U'|=u-.01$ and
$$
                  g=ab-xv-yz+xy-h .
$$
Use the same circle construction on these two sets.
Again this yields genuine nonbipartite triangle-free prefixes.
The degrees on $X,Y,U\setminus U',U',Z,V$ are
$$
 z+y,\quad v+x,\quad b,\quad b-g/(u-.01),\quad
 a-y,\quad a-x-g/v .
$$
The reader verifies all masses, the [Focus 2 chart bounds](../round-5/FOCUS2_CLOSURE.md),
and case K. The maximum degree $p=b$ is realized by the full
rows, the pivot neighborhood is the column set, the internal
bit is one and both strict tails at $.416,.430$ have mass
$.03845$. Thus we obtain L1L and H1L examples with
$\sigma\in(.007576368,.007636368)$.

**Other cuts.** On any candidate cut in the four
[H46 boxes](../round-9/ODD9_GRID.md), the low-cap column set
is independent by common neighbors. It has mass at least
$.497$, and each of its vertices has degree at least
$.95\cdot.497$. Thus $X,Y$ cannot occur there. Positive
mass from $U$ is impossible too, since a typical such row
could coexist with at most $g/(u-.01)$ of the original columns
in an independent set, and $u+g/(u-.01)<.497$. Therefore this
new column set lies inside the old one. Each $X$ row has at
most $z<.30\cdot.497$ neighbors there, violating even the
weakest old row bound.

Now allow arbitrary deletion up to $.0004$ and test the
[R9 nine-band cut](../round-9/JOINT9.md) on the remaining
normalized space. The same argument with minimum whole side
mass $.4996(1-.0004)$ forces the new columns inside the old
columns. They still contain positive mass of $Z$. Each such
column is missing all remaining $Y$ rows, of mass at least
$y-.0004>.045\cdot.5004$, a contradiction. Independence
and these mass bounds also apply on common pullbacks with
fractional memberships. In particular the undeleted nine-band
test fails, and the R9 proper-cut tests on the full graph are
ruled out by the pentagons.

These examples satisfy the indicated chart and tail constraints
and escape the R9 cap tests. We do not assert survival of every
older deletion, order or variational test, or attainment of
any global optimum. Both newly pass an all-order upper here.
Outside these boxes the remaining matching may still be too
small and the Focus signatures remain open in general.
