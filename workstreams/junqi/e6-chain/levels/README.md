# A common degree history on every surviving edge

Use uniform vertex mass $1/n$ and unordered pair mass $1/n^2$.
The designated prefix $H$ is triangle-free, of density $h=|H|/n^2$.
After each insertion a present original receives one credit if it
lies in no triangle. Let $q_n$ be the total divided by $n^4$.
Write $f$ for the original degree divided by $n$ and
$\sigma=h-\int f^2$. Triangle-freeness identifies this with the
number of unordered one-edge triples divided by $n^3$.

**Theorem.** For arbitrary completions the following are upper bounds
on $q_n-h/(2n^2)$. Each hypothesis can instead be imposed at the
limit of $(h,\sigma)$ for an upper bound on the limiting score.

| Hypotheses | Upper |
|---|---:|
| None beyond the setting above | .044978 |
| $h\le .1997$ | .043726 |
| $\sigma\ge .03875$ | .043727 |
| $h\in[.24007,.24013]$ and $\sigma\ge .007576368$ | .044947 |

The [transcript](replay.log) gives the sharper exact ceilings used
by the parent ledger. The two middle rows are strictly below
$B_0=.04372729422144104836$. The global and focused inequalities
leave a gap. We use no maximizing hypothesis, coefficient field or
assumption that original stars are complete.

## 1. Levels on a single history

Fix all vertex labels, the original graph, the chronological list
of inserted pairs, and the full graphs $J$ at the corresponding
times $T=|E(J)|/n^2$. For any fixed cut the state contains both
internal insertion lists, their sizes, the unions of their endpoints,
and the cross fills. Appending a pair changes only the appropriate
list and endpoint union, with neither internal list changing on
a fill. No time window without a second-side insertion can exchange
its active labels. The estimates below read functions of these
states. They never splice states or assert that a projected path
lifts to a graph.

Assume $h>0$. Rank originals by **decreasing last live slot**,
breaking ties once by labels. Here a slot is a post-insertion state
and its time is its right endpoint. Each original owns a rank
interval of length $1/n^2$ in $(0,h]$. Let $T(l)$ be the last time
of the edge at rank $l$ and $J(l)$ its graph. All originals are live
at the prefix end, and subsequently the live sets are nested.
Consequently every edge at rank $v\le l$ is live in $J(l)$. For
each fixed rank $v$, the smaller current degree
$$
 w_v(l)=\min\{\deg_{J(l)}(u),\deg_{J(l)}(u')\}/n
 \quad\text{for its original pair }uu'
$$
is positive and **nonincreasing** in $l\ge v$, since larger levels
are reached in reverse chronological order. This is an edge-by-edge
assertion, stronger than monotonicity of total live mass or clocks.

Sum each original's inclusive slot count, subtracting its birth
slot minus one. The births are exactly $1,\ldots,|H|$, so
$$
 q_n-\frac{h}{2n^2}
 =\int_0^h T(l)\,dl-\frac{h^2}{2}
 =\frac{h(1-h)}2-\frac12\int_0^h\mu(l)\,dl,
 \qquad \mu=1-2T.                                               \tag{1}
$$
Tied deaths cause no correction. If the filtration ends without
some pairs, completing it can only increase the score.

For an integer $N\ge2$ use $\Delta=h/N$. At levels in
$I_i=(i\Delta,(i+1)\Delta]$, $0\le i<N$, mark only ranks
$0<v\le i\Delta$. Write $L=i\Delta$. A mark split by an endpoint
uses the corresponding fraction of its unit weight. The
[edge inequality](../EDGE_PRICE.md) and the
[reciprocal moment inequality](../MOMENT.md) hold for these
fractional marks. In both proofs replace marked degrees and
incidence costs by their weighted sums. The supports still obey
all triangle prohibitions, so disjoint supports still give
$g\le z-d$ for weighted degrees. The integral in the moment
proof's (5) counts weighted incidences. Its (6) spends at most
the available budget since each sum of neighbor weights times
$q$ is at most the integral of $q$. All subsequent inequalities
use those same weighted measures. If a mark intersects several
rank intervals, their weights add to its marked weight at this
snapshot. It has just one degree and one pair of labels.
Alternatively, at a fixed snapshot use an equal independent
blow-up by a factor $m$ and mark exactly $\theta m^2$ copies
of each eligible pair of rational weight $\theta$, using a common
multiple of the denominators. Normalized degrees, $\mu,z$ and
the weighted price integrals are unchanged. This static justification
does not change the history used in the cancellation.

## 2. Cover restrictions at each level

Set $z=\min(1/2,1-\max_u\deg_J(u)/n)$. If $z<1/2$ the omissions
of a vertex attaining the minimum form a set $C$ of mass $z$
covering all marks. In particular $L\le z(1-z)$. To see this
last bound, let $D$ be the missing marked cross mass relative
to $C,C^c$, counting omitted fractions too. Every internal mark
in $C$ requires at least $1-z$ combined omissions toward $C^c$.
Summing weighted incidences counts each omission with multiplicity
at most $z$. Thus internal marked mass is at most $zD/(1-z)\le D$.

Also $L\le\int_C f\le 2hz+\sqrt{Vz(1-z)}$ by centering the
indicator of $C$, with $V=h-4h^2-\sigma$ the original degree
variance. For $z=1/2$ both conclusions follow from $L\le h\le1/4$.
On a closed density slab $h_-\le h\le h_+$ with $h_-\ge.19$
and $\sigma\ge\sigma_0$ we may use any lower bound $d_i$ rounded
down from
$$
 \max\left\{0,\ \frac{1-\sqrt{1-4i h_-/N}}{2},\
        \frac{i}{2N}-\frac{\sqrt{h_- -4h_-^2-\sigma_0}}{4h_-}
 \right\}\le z.                                                \tag{2}
$$
Here $h-4h^2$ is decreasing. The bound on the variance requires
no upper bound on the individual degrees.

## 3. Two pointwise prices on disjoint sets of level bins

Index the paid ranks at level $i$ by column $j=1,\ldots,i$ on
$((j-1)\Delta,j\Delta]$. Use a coefficient $c_{ij}\in\{5/8,1\}$,
nonincreasing in $i$ at fixed $j$. For each row choose constants
$k_i,e_i,\theta_i$ as below. With $v=\log w$ define
$$
 G_{ij}(v,z)=
 \frac{c_{ij}\exp(v)-e_i}{z}+(1-z-k_i)\exp(-v)
 -1-c_{ij}+\theta_i(2/5-z).
                                                                    \tag{3}
$$
The assertion for every actual snapshot in the bin is
$$
          \mu\ge z+\sum_{j\le i}\int_{\text{column }j}
                         G_{ij}(\log w_v(l),z)\,dv.              \tag{4}
$$
In (4) the integration variable $v$ denotes rank, and the first
argument in (3) is the log degree at that rank.

* **Ordinary rows.** Take $k_i=e_i=\theta_i=0$. The unmodified
  edge price $F_z(w)$ is (3) at $c_{ij}=1$. For $c_{ij}<1$ the
  change is $(1-c_{ij})(1-w/z)$. The smaller endpoint alone pays
  the bonus $1-w/z$ when $w\le z$, by the edge proof. Otherwise
  the change is nonpositive.
* **Late rows.** For $i>0$ with $i h_+/N\le.05$ take all $c_{ij}=1$
  and $\theta_i=1$. In the moment proof §6, use $\gamma=1$ and
  $r=L/(2/5)$, which satisfies $r\le\sqrt{L/2}$. The tangent
  formula (13) gives exactly (3) with $k=.08-L$, $e=L/2$.
  Round $k_i$ up from $.08-i h_-/N$ and $e_i$ up from $i h_+/(2N)$.
  Both roundings weaken a lower bound. The derivation of (13)
  only needs the restrictions on $L,r,\gamma$. For its support
  we prove the larger range $k_i\le.08$ separately below.

Thus no row adds two possible uses of the same vertex budget.
For $i=0$ take just $\mu\ge0$.

## 4. A global supporting inequality with explicit curvature

Choose nondecreasing references $0<Z_i\le1/2$ for $1\le i<N$
and put
$$
 a_j^2=\frac{\sum_{i=j}^{N-1}(1-Z_i-k_i)}
                   {\sum_{i=j}^{N-1} c_{ij}/Z_i}.                \tag{5}
$$
The verifier checks $a_j\ge1/3$, $\sqrt{c_{ij}}\,a_j\ge2/7$,
and on late rows $2e_i\le Z_i\le.18$, $e_i\le.025$ and
$e_i\le.51 i h_-/N$. Define
$$
 p_{ij}= c_{ij}a_j/Z_i-(1-Z_i-k_i)/a_j,\qquad
 r_{ij}=-(c_{ij}a_j-e_i)/Z_i^2-1/a_j-\theta_i .
$$
For all admissible actual values we claim
$$
 G_{ij}(v,z)\ge G_{ij}(\log a_j,Z_i)
 +p_{ij}(v-\log a_j)+r_{ij}(z-Z_i)
 +\frac{(z-Z_i)^2}{16Z_i}.                                     \tag{6}
$$

Here are the curvature details. Suppress indices. At fixed $z$
minimize $G(v,z)-pv$ over $v\in\mathbb R$. There is a unique smooth
minimizer since both exponential coefficients are positive. At $Z$
it is $\log a$. The second derivative of the minimized expression is
$G_{zz}-G_{zv}^2/G_{vv}$ there and at every other minimizing pair.
It suffices to prove a lower bound $1/(16z^2)$ on this derivative
between $z$ and $Z$. Indeed its integrated Taylor remainder is at least
$$
 \tfrac1{16}\big[z/Z-1-\log(z/Z)\big]\ge
 \frac{(z-Z)^2}{32Z\max(z,Z)}\ge\frac{(z-Z)^2}{16Z}.
$$
The first inequality follows by integrating $(u-1)/u$ between
$1$ and $z/Z$ with the correct orientation. Adding back $pv$
then gives (6).

**Ordinary rows.** Put $x=\sqrt c\,\exp(v)$. Up to a constant
and a positive factor $\sqrt c$, the function is
$g=x/z+(1-z)/x$ in coordinates $(\log x,z)$. The prescribed log
slope for $g$ at reference $x_0=\sqrt c\,a$ is
$x_0/Z+Z/x_0-1/x_0\ge 2-1/x_0\ge-3/2$. At every minimizing
point $x\ge\sqrt{z/8}$, since the log slope at this last value is
$(8z-7)/\sqrt{8z}\le-3/2$ for $z\le1/2$. In particular $x\ge z/2$.
The determinant of the Hessian of $g$ is
$x^2/z^4+2/z^3-1/x^2\ge x^2/z^4$. Divide by
$g_{\log x,\log x}$ to get at least
$$
 \frac{x^3}{z^3(x^2+z(1-z))}
 \ \ge\ \frac{1}{8^{3/2}\sqrt z(9/8-z)}\,\frac1{z^2}
 \ \ge\ \frac1{12z^2}.
$$
The first expression increases with $x$, and
$8^{3/2}\sqrt z(9/8-z)\le6\sqrt3$ by differentiation.
Multiplication by $\sqrt c\ge3/4$ suffices.

**Late rows.** Here $p\ge-1$ by $a\ge1/3$, $Z\le.18$ and $k\ge0$.
Write $\exp(v)=zx$ at the minimizer and $D=(1-z-k)/z\ge.84$.
Then $x-D/x=p$ implies $x>.54$. Throughout the interval to $Z$
we have $e/z\le.51$ since the actual $z\ge L\ge i h_-/N$ and
$Z\ge2e$. The minimized second derivative times $z^2$ equals
$$
 2(x-e/z)-\frac{(x^2-1)^2}{x(x^2+D)} .
$$
For $x\ge1.1$ the fraction is at most $x$, leaving at least $.08$.
On $[1,1.1]$ it is at most $.21^2$, which suffices too. If $x<1$,
$D=x(x-p)\le2$ gives $z\ge.92/3$, hence $e/z<.082$.
The expression is at least
$2(.54-.082)-(1-.54^2)^2/[.54(.54^2+.84)]>.09$.
This proves the required uniform curvature.

## 5. Chronological cancellation for each individual rank

Fix column $j$. The numbers $p_{ij}$ have sum zero over $i\ge j$
by (5). Their signs, ignoring zeros, can only go from positive to
negative. In fact the sign is that of
$$
              c_{ij}a_j^2-Z_i(1-Z_i-k_i).
$$
The first term is nonincreasing. On late rows $Z_i\le.18$,
$k_i\le.08$ and $k_i$ is nonincreasing, hence the product subtracted
is nondecreasing. It can only increase on switching to ordinary rows,
where $k_i=0$ and $Z_i\le.5$.

For a fixed original at rank $v$ in that column take its average
$\ell_i(v)$ of $\log w_v(l)$ over $l\in I_i$. These averages are
nonincreasing in $i$ by §1. Thus
$$
 \sum_{i=j}^{N-1} p_{ij}\big[\ell_i(v)-\log a_j\big]\ge0          \tag{7}
$$
by subtraction of the value at a sign change, or by partial summation.
This holds **before** averaging over ranks. All level bins have
the same length, including the last. Using different originals at
different levels would invalidate (7). In particular a bound on
live totals alone would not prove it.

## 6. A density interval requires just two endpoint tests

For a fixed certificate on a density slab use
$$
 A_i=\sum_{j\le i} c_{ij}a_j-i e_i,\qquad
 B_i=\sum_{j\le i}1/a_j,\qquad C_i=\sum_{j\le i}(1+c_{ij}).
$$
By (4), (6) and (7), after integration discard the nonnegative
logarithmic sum. The remaining lower bound in row $i$ at actual
omission $z$ is
$$
 \begin{split}
 P_i(h,z)={}&\frac hN
 [2A_i/Z_i+(1-k_i)B_i-C_i+2i\theta_i/5]\\
 &+z\left[1-\frac hN(A_i/Z_i^2+B_i+i\theta_i)\right]
 +\frac{ih}{N}\frac{(z-Z_i)^2}{16Z_i}.                           \tag{8}
 \end{split}
$$
Set $P_0=0$. The bound on the integral of $\mu$ is at least
$h D(h)$, where
$$
 D(h)=\frac1N\sum_{i=0}^{N-1}\min_{d_i\le z\le1/2}P_i(h,z).
$$
Here (8) holds where used, at actual $z$. Taking an infimum over
a larger range of $z$ does not require the supporting inequality
outside the domain of actual states. Importantly, the relaxation
in (8) is affine in $h$ at every fixed $z$, with all references
and the larger test intervals constant on the slab. Thus $D$ is
concave in $h$. Interpolate its two endpoint **lower** estimates
by a chord $a+b h$. Equation (1) now gives the upper
$$
            \frac12 h[1-a-(1+b)h].                              \tag{9}
$$
Check endpoints and any interior maximum of this quadratic. The
chord argument concerns the infimum in (8), not the maximum of
two rounded lower estimates. This proof does not enlarge $H$ or
add fictitious originals when its density is inside a slab.

### Limits at closed boundaries

All arguments so far are finite. Suppose the density and triple
mass converge with limits on slab boundaries. Use the fixed
certificate at the limiting inputs and rank intervals of width
$h_n/N$ at each finite size. The actual lower bounds (2) can
decrease by $o(1)$. The moment coefficients $k_i,e_i$ may have
to increase by $o(1)$ in (4). This costs only $o(1)$ uniformly
because $L/z\le1$ and $\int_M1/w\le1$ by assigning each mark to a
smaller-degree endpoint, whose assigned marked degree is at most
its current degree. The actual $L$ in late rows is at most
$.05+o(1)<.06$, still in the tangent range of the moment proof.
Use the fixed coefficients in (6). On the connecting interval
$e_i/z\le.51+o(1)$ and the strict curvature comparisons remain
valid. The exact cancellation (7) is taken on each finite graph
before any limit. The remaining bounded expressions in (8)
change by $o(1)$ under the input and endpoint perturbations.
No convergence of logarithms of vanishing degrees is needed.

For $0\le h\le.19$ use the [static curve](../../e6-next/STATIC.md).
For every positive level its last time is at most the decreasing
inverse of the static mass on $[1/4,1/2]$, also when that last time
is earlier than $1/4$. The inverse area has integral
$1/48+\pi/128+1/32$ from level 0 to $1/4$. The uncovered levels
above $h$ each cost at least $1/4$. Substitution in (1) gives
$$
 q_n-h/(2n^2)\le1/48+\pi/128-(1/4-h)^2/2<.04359 .
$$
For the last comparison $\pi<22/7$ suffices, from positivity of
$\int_0^1 x^4(1-x)^4/(1+x^2)\,dx=22/7-\pi$. The empty graph
also satisfies the result directly.

## 7. Independent integer replay

Run the following commands in this directory with Python 3.10+.

~~~sh
python3 -BS verify.py >actual.log
diff -u replay.log actual.log
~~~

The [checker](verify.py) uses arbitrary-precision integers,
$S=10^{13}$ for degrees and $U=10^6$ for density endpoints.
A numerical transcript row gives the two density numerators,
$\sigma_0$, $N$, the least lower reference degree and the last
cover reference (units $1/S$), two lower-sum numerators, and the
ceiling of (9) in units $10^{-18}$. All cells are closed.
The bounds in §1 already discard a partial rank interval in
each level bin. No additional timing or rounding term is needed.

* The GLOBAL block covers $[.19,.25]$. Take its initial portion
  through $.1997$ for low density. BAND covers $[.1997,.2021]$
  at $\sigma_0=31/800$. HIGH uses $\sigma_0=5/128$ from $.1993$
  through $.2017$. At each of these last two right endpoints,
  $h-4h^2<\sigma_0$, ruling out larger densities. Combine each
  with the low-density piece. FOCUS covers $[.24007,.24013]$
  at $\sigma_0=.007576368$. The two tables for large triple mass
  overlap intentionally.
* For $j\le b_i$ take $c_{ij}=5/8$ and otherwise 1. The fixed
  thresholds in the code are checked to be nondecreasing and zero
  on late rows. The seven fixed passes in `references` specify only
  a sequence of rational numbers $Z_i$. There is no convergence or
  optimality requirement. Each pass is given explicitly by prefix
  and suffix sums and integer square roots, with no score test. The
  proof only uses the checked final order and bounds on $Z_i$ and
  the enclosures in (5).
* More precisely, let $Z$ denote an integer $S Z_i$ in the code.
  Put $Q_j=\sum_{i\ge j} 8c_{ij}\lfloor S^2/Z\rfloor$ and
  $M_j=\sum_{i\ge j} S(1-Z_i-k_i)$. The numerator under the square
  root for $(Sa_j)^2$ is $8M_j S^2$, with denominator between
  $Q_j$ and $Q_j+8(N-j)$. The checker uses the floor with the
  larger denominator and verifies the upper comparison with the
  smaller denominator. Thus the stored integer $a[j]$ encloses
  $Sa_j$ between $a[j]$ and $a[j]+2$. The single threshold in
  each column permits computing all $Q_j$ by two suffix sums.
* In (8) the integer $A$ is a lower bound for $8 S A_i$ and
  $A+16i$ is an upper bound. The stored $B$ is a lower bound for
  $S B_i$. The same lower $B$ may be used in both terms, since its
  joint coefficient $1-k_i-z$ is nonnegative. Use the lower $A$
  for the intercept and the upper for the negative slope term.
  Round the intercept down and the magnitude being subtracted
  from the gradient up. Floors of (2) use upper square roots.
* Write $\nu=8NU$, and let $g$ be the rounded gradient in units
  $1/(S\nu)$. Minimize its linear contribution on $[d_i,1/2]$.
  Also complete the square over all real arguments, giving a
  second lower numerator
  $gZ/S-4g^2Z/(S^2\,8iH)$, where $H=Uh$ is the tested endpoint
  numerator. Round down and take the stronger lower estimate.
  Each stored sum divided by $NS\nu$ bounds $D$ from below at
  that endpoint. Equation (9) uses exact rational arithmetic.

This arithmetic does not verify the analytical lemmas in a proof
assistant. The stronger maximum-degree prices in [CAPPED.md](../CAPPED.md)
are independent of the numerical conclusions here.

## Boundary perturbations and marked graph limits

For clarity about the moment row at a limiting boundary, use
$L_n=i h_n/N$ on the finite graph. For large $n$,
$L_n<.06$ and $r=L_n/(2/5)$ is still admissible.
The actual tangent coefficients $.08-L_n$ and $L_n/2$ might
exceed the fixed $k_i,e_i$ by $o(1)$. The error in (4) is bounded
by $o(1)(R+L_n/z)=o(1)$ since $L_n\le z$ and
$R=\int_M1/w\le1$. For the last inequality assign each mark to its
smaller-degree endpoint. Its assigned mass in incidence units is
at most its degree. On the interval joining actual $z$ to $Z_i$
we can use $e_i/z\le.511$ eventually, still giving at least $.078$
in the $x\ge1.1$ branch of §4. These estimates justify using the
unchanged coefficients in (7) on the entire sequence.

These whole-density and whole-moment conclusions also hold for
admissible marked kernels as in the
[graph limit formulation](https://github.com/qsc032376-hash/flag-persistence-research/blob/6ddd0614eb0e2e26ff64c4bceafe7c2fd17040e8/workstreams/junqi/asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
Indeed sample independent vertex types and conditionally independent
pair marks and sort pairs by birth. With probability one the prefix
is triangle-free and all triple constraints hold. Each original
with birth strictly below a disjoint pair's birth and death tag
strictly above it gets that credit. The fraction of such disjoint
comparisons, the edge density and the one-edge triple mass all
concentrate at their expectations up to their normalization factors,
since summands with disjoint vertex sets are independent and the
proportion of overlapping summands tends to zero. The disjoint
credit expectation in $n^4$ units tends to the marked score by
uniform independent birth of the disjoint pair. Thus there are
deterministic samples with these moments converging to their
prescribed limits and limiting inferior score at least the marked
score. Apply the finite sequence result. No compactness assertion
about optimizers is needed here.
