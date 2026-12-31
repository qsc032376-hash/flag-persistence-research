# H53 · Two-sided degree levels on one shared clock

Use the asymptotic **designated** score and unordered pair mass. The
following bounds concern every admissible chronological suffix. There
is no claim about a Betti continuation of a fixed prefix.

## Three continuous domains

Let a triangle-free prefix of density $h\in[.24007,.24013]$ have a
measurable test cut with masses $a,b=1-a$ in $[.4996,.5004]$. On
each part divide crossing omission degrees by the opposite mass.
Bound the two maxima by $k,l$. Outside sets of respective **part
probabilities** at most $e_A,e_B$, require the lower caps $k_0,l_0$.
All caps and endpoints are inclusive. The rows in the table refer
to three alternative sets of hypotheses. No placement or independence
of the exceptional sets is required. Internal originals are allowed.

| Profile | $k,l$ | $k_0,l_0$ | $e_A,e_B$ | Upper without odd-edge routing | Upper with routing |
|---|---|---|---|---|---|
| A | .525, .10 | .18, .04 | .065, .13 | .043662000269542 | .043591272772100 |
| B | .625, .30 | .025, .020 | .035, .090 | .043706966261236 | .043689613490472 |
| C | .750, .286 | .025, .019 | .032, .086 | .043647868159130 | .043634553458249 |

**C additionally requires** at most .0025 of row probability
with relative omission above .61. In particular this is a
nested subset of the .032, with no extra allowance on its size.

All three are **CLOSED-ALL** by either computation. The [examples](FOCUS10.md)
include profile B and C prefixes for which deletion of up to .050 cannot
obtain the retained .20 caps on any cut.

### Reduction and two ways to pay for internal originals

Let $z=ab$, $G$ the crossed originals of mass $H$, $M$ the internal
originals of mass $I=h-H$, and $\kappa=1-H/z$. No column originals
exist since $l<1/2$ forces a positive common row neighborhood.
Both endpoints of every internal row original must be exceptional
up to null sets, since their omissions sum to at least one and
$k_0+k<1$. Mantel on that single population gives
$$
 I\le I_0=(.5004e_A)^2/4,\qquad
 H\ge H_0=.24007-I_0,\qquad
 d=.0394\le\kappa\le D=.0415 .
$$
For the last bounds use $z_0=.4996\cdot.5004\le z\le1/4$ and
$.24013\ge H\ge H_0$. In particular $I_0<1/2-2H_0$.

Demote $M$ to the start of the suffix. In this proper problem keep
the actual installed history and legal protected lifetimes of $G$,
including full survival through the demoted block. Denote this
score by $q_G$. Write $D_G$ for protected dead mass in whole units.
We certify
$$
 q_G+\rho\int_{\text{crossing holes }f} D_G(b_f)\,df\le U_\rho ,
 \tag{1}
$$
where $b_f$ is insertion time. The clock argument below allows
arbitrary legal protected marks. Two consequences follow.

* With $\rho=0$, each original in $M$ could earn at most $1/2$.
  Retained originals can be moved first within the triangle-free
  prefix, hence $V_W\le U_0+I_0/2$. This proof needs no matching
  dual or condition at an optimum.
* Take $\rho=.066$ on A, $.036$ on B or $.033$ on C. The total internal original
  degree at each row is at most $ae_A<\rho b$. Apply the
  [H51 routing argument](MATCH10.md) and
  [its marked version](MATCH10_BOXES.md). For each internal
  original choose a uniform column and charge the later leg,
  necessarily a crossing hole. Let $t$ denote this leg's original suffix
  time before demotion. In the proper history it is at $b_f=I+t$,
  with protected live crossed mass at most $S-t$, $S=1/2-h$,
  by [the geometric inequality](../round-9/ODD9_GRID.md).
  Thus $t\le S-H+D_G(I+t)$. This upper bounds the original's
  suffix lifetime since the later leg completes a witness.
  Integrating gives $I(S-H)+\rho\int D_G(b_f)\,df$ since each
  hole receives load at most $ae_A/b$ across **all** routes.
  The same incidence bound holds conditionally on pair marks.
  Adding the prefix difference $h^2/2-H^2/2-HI=I^2/2$
  and using monotonicity on $[0,I_0]$ gives
  $$
    V_W\le U_\rho+I(1/2-2H-I/2)
         \le U_\rho+I_0(1/2-2H_0-I_0/2).
  $$
  On binary inputs (1) also bounds the actual H51 residual matching
  for **every** uniform crossed rank by
  $\mathcal M(w)\ge H(1-H)/2-U_\rho-A_w$ via
  [H51 (8)](MATCH10_BOXES.md), with $w=1-\rho$ on holes and one
  on internal events. In particular the matching plus floors pay
  the required price even before using any exchange obstruction.
  At attainment one may take the maximum with the directed sum
  of [H52 §4](EXCHANGE10.md), never their sum on the same slots.
  A weak computed lower bound on a different cut would furnish
  no contradiction to H52.

### The chronological bound

Sort the sides by smaller mass $\alpha$ and larger mass $\beta$,
transposing all six caps when required. Until the end of this
section use $k,l$ etc. in that order. Use the actual normalized
internal radii $x,y$ given by installed internal masses
$\alpha^2x^2/2,\beta^2y^2/2$. Put $U=1-x,V=1-y$.
Use $L$ for relative protected live mass, $W_d=1-\kappa-L$
and $E=L-UV$. Let $M_r$ be residual unfilled crossing mass
divided by $z$. Use the absolute fill clock $v=1-M_r/D$,
prepending the initial interval from 0 to $1-\kappa/D$ at zero
radii, full lives and zero dead rate. The comparison is
[R4 (5)](../round-4/SEVEN_REGION_CLOCKS.md) with
[R9 rescaling](../round-9/TAIL9.md). In units inside the outer
factor $z$ the two internal rates are unchanged. In (1) the
fill debit becomes
$$
                 -z(1-\rho)D W_d\,dv .
$$
Indeed $D\,dv$ is relative hole mass filled and protection is
the same on both terms in (1). This multiplier applies only to
the debit. The live bound still uses $M_r\le D(1-v)$ and the
baseline still uses $F(\alpha)-(z\kappa)^2/2$.

Here we spell out the additional caps beyond the
[R9 shared-strip proof](../round-9/TAIL9.md). Use side probability
units. If a row has positive installed internal degree $s$, the
live degree into columns of mass $w$ is at most $\min(w,k)$.
All internal neighbors must miss all these lives. If $s>l_0$
the lives must lie on exceptional columns. If $s>e_A$ some
internal neighbor is ordinary. If $s>l$ there are no lives.
These implications use the same installed pairs against the
same columns and hold for a.e. mark by the witness condition
and conditional independence. They apply even when $k$ or $l$
reaches or exceeds $1/2$, since propriety has already been
obtained by demotion. The selection and excess-activity proof
of [R4 (1)–(4)](../round-4/BILATERAL_CONCENTRATION.md) uses
only caps below one after this point.

Specifically list the distinct thresholds
$r_i\in\{\min(l,l_0),\min(l,e_A),l\}$ in increasing order.
Let $h_i$ be the minimum applicable cap on the internal degree
interval $(r_{i-1},r_i]$, using $r_0=0$, $w=1$ and a final
height zero. For profile C in its displayed orientation insert
the extra threshold .0025 for rows. Above this installed degree
an internal neighbor outside the most deficient subpopulation
forces the stronger live cap .61. In the transpose insert threshold
.61, above which lives must be on the .0025 subpopulation. Clip
thresholds at the final threshold, and take the minimum of all
applicable heights on each subinterval. These changes follow by
exactly the two Fubini arguments above. Put $\Delta_i(w)=\min(w,h_i)-\min(w,h_{i+1})$.
For the $x$ highest-degree rows, lives into any width $w$ are
bounded by
$$
 A(w)=\sum_i\Delta_i(w)R_{r_i}(x),
$$
where $R$ is [R4 (3)](../round-4/BILATERAL_CONCENTRATION.md).
Write $B(u)$ for the transpose. For the full active strip, use
$T_A(s)$ from that proof, starting with intercept $A(1)$ and
slope $k$. In threshold order remove a term whenever
$x>r_i$ and the additional slope
$2r_i\Delta_i(1)/(x-r_i)$ fits in budget $s$.
Omit the option if $s<k$. Use the same rule for $T_B$.
For selected-strip caps $P,Q$ from [R7](../round-7/FOCUS7_CLOCK.md)
now take their minima with $A(V),B(U)$. In addition to the
prior bounds take
$$
\begin{aligned}
 W_d&\ge\max(x-\kappa-A(1),\ y-\kappa-B(1)),\\
 E&\le\min\{P+B(1),Q+A(1),P+T_B(U),Q+T_A(V),
                         T_A(V/2)+T_B(U/2)\}.
\end{aligned}
$$
For example the third live cap first charges all active columns
at unit excess slope $U$, paid by their reduction of the
unselected rectangle. Only inactive columns can remain in the
selected strip. The [R9 shared strip (2)](../round-9/TAIL9.md)
uses the improved $P$ as well, giving $E\le P+l M_r/(U-l)$
for $U>2l$ and its transpose. Each bound holds separately on
one path, hence minima are legal. No exchanges of labels or
independent fills across windows are used.

### Reproducible inequalities

The [reader](focus10.py) uses 200 radius intervals and 50 fill
intervals on A, 300 and 75 on B, 360 and 90 on C. Both orientations are computed.
Use the closed-cell signs and incident faces of
[R7](../round-7/FOCUS7_CLOCK.md), including negative slopes
as in [R8](../round-8/CORRELATED8.md), with the padding of R9.
In particular near zero the extra dead lower is nonpositive
on the padded axis, and the associated live caps allow $E=-\kappa$.
Use the [R4 outward rules](../round-4/SEVEN_REGION_CLOCKS.md)
for each $R$ and trade. At index $i$ with integer threshold $r$
and $n$ subdivisions, the first branch of $R$ is bounded in
units $1/n$ by $i+1-(i^2-nr)_+/(n-r)$, valid also across a branch
switch. The second is decreasing, so use its left endpoint and a
lower rounded radical. All jumps $\Delta_i$ are nonnegative.
Charge extra slopes at the lower radius endpoint, rounded up.
Minimize $UV+x$ at lower $x$, upper $y$ in the new joint signed
dead bound and transpose for $UV+y$.

Each [log](certificates/focus10.log) input gives $n,F_0$,
both maximum caps rounded up in $1/n$, aspect and mean endpoints
in $10^{-4}$, four further caps rounded up in $1/n$, then
$\lfloor415(1-\rho)\rfloor$ for the negative fill multiplier.
For C the extra cap and mass are
also rounded up in $1/n$ before either computation, giving
$220/360$ and $1/360$ on the full grid. The C++ readers
identify this case by the unique cap $3/4$ on either side,
checked on every grid size by the driver. Use $v_j=1-(1-j/F_0)^2$. The largest incoming signed sums
propagate the maxima over every incident transverse cell. Their
trilinear interpolant therefore dominates each coordinate rate by
the corresponding derivative, including on tangential faces.
Integrate along the increasing absolutely continuous clocks, with
derivatives zero a.e. on constant levels. This covers simultaneous
increments and requires no smooth death law. The marked passage of
[R4 (5)](../round-4/SEVEN_REGION_CLOCKS.md) keeps the cut and
exceptional colors on one pullback. Intersection errors vanish for
finite sequences in the limit. No uncharged path or rounding error
remains. For the terminal rational $\Psi$ use
$$
 U_\rho=F_{\rm up}(.4996)-(z_0 d)^2/2+\max(z_0\Psi,\Psi/4),
$$
rounded up at $10^{-15}$, using the same directed profile series
as R7. Round up again after the fee.

For verification the forward computation extends the R9 reader.
The reverse computation extends [backward9.cpp](../round-9/backward9.cpp)
and discovers layer drops by scanning every integer threshold.
It propagates outgoing edges from the terminal corner. For square
roots its floating initial guess is corrected and certified by
squaring consecutive integers. The [R7 integer bounds](../round-7/FOCUS7_CLOCK.md#integer-bounds)
apply. Each additional layer sum is at most $n^2S$, $S=10^7$,
and a sum of two price sentinels is $2\cdot10^{17}$.
Extended strip numerators are at most
$360 S\cdot415\cdot360^2\cdot90^2<10^{22}$ in signed 128 bits.
Both compilations check signed arithmetic and agree exactly on
all twelve full grids. A separate unbounded Python implementation
checks twenty-four smaller grids. Passing `--full` adds the large
Python calculations. These checks evaluate the inequalities,
without formalizing the continuous proofs.
