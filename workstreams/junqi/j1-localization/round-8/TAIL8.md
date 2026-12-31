# H43 · A shared exterior-degree cap and nested tail test

**PARTIAL. CLOSED-GLOBAL on the subdomains below.** Throughout, scores
are asymptotic designated scores. Write $C$ for the unrestricted
supremum, $V_W$ for the envelope at the original prefix, $f$ for
its degree, $p$ for the chart degree bound, $s=D_*$ for prescribed
edit distance, and $e_t=\mu\{f<t\}$. Assume a triangle-free original
kernel with
$$
 L=.24007\le h\le H=.24013,\qquad
 .007576368\le\sigma\le .007636368,\qquad p\le .532.
$$
Use the exact closed conditions in each row of the table. **Any one**
implies $C-V_W>10^{-10}$.

| ID | Degree or edit condition | Cutoff $t$ | $e_t$ at most | Previous bound at the displayed degree cap |
|---|---|---:|---:|---:|
| A | $p\le.501$ | .416 | .030 | .024 |
| B | $p\le.501$ | .430 | .035 | .030 |
| C | $p\le.510$ or $s\ge.04435$ | .440 | .029 | .025 |
| D | $p\le.520$ or $s\ge.0357$ | .440 | .020 | .014 |
| E | $p\le.525$ or $s\ge.0314$ | .440 | .017 | .014 |

Thus L0L and L1L both require **more than .030 below .416 and
more than .035 below .430**. H0L and H1L require the same pair
through $p=.501$, then the applicable joint degree/edit thresholds.
Above .525 and below edit .0314, retain the R7 requirement
$e_{.44}>.014$. Keep every previous gate, orientation, internal
original condition and validity restriction. These are necessary
conditions on each remaining global branch. All four stay open.
These tests do not prove a strict upper below $B_*$ on each suffix.

The [R7 Correlated prefixes](../round-7/FOCUS7_WITNESSES.md) give
a check on all four signatures. Their two nested tail masses are
**both** $.0115+.0229=.0344$, so they pass the old necessary tail
bounds but fail B. This calculation uses no column independence.
It works for every joint rearrangement with these degrees.
For the stronger all-order analysis see H42. The table neither
adds the two masses nor assumes that a necessary residual domain
is realizable.

## 1. Retained bipartition without a two-fifths requirement

By [R7 §1](../round-7/FOCUS7.md) it suffices to consider
$e=e_t\in[e_0,E]$, where $E$ is the new upper endpoint and
$e_0=.024,.030,.014,.014,.014$ respectively. Overlap at the
endpoints is deliberate. In B we can suppose $e_{.416}\ge.030$
by A. Write $X=\{f<t\}$, $K=X^c$, $c=1-e$, $c_-=1-E$,
$c_+=1-e_0$, $T=\int_X f$, $\delta=te-T$. Use whole-space units
for masses. The retained unordered original mass $H_K$ and
normalized density $\lambda$ satisfy
$$
 H_K=h-T+I,\qquad 0\le I\le e^2/4,\qquad
 \lambda=H_K/c^2\ge (L-te+\delta)/c^2\ge L ,
$$
where $I$ is internal original mass of $X$. Use Mantel and
$L(2-E)>t$. The retained minimum degree in relative units is
at least $(t-E)/c_->.37$.

Here is a direct bipartition argument even below $.4$. Normalize
$K$ to mass one and write $\rho>.37$ for the degree lower bound.
Choose an original pair whose two degrees sum to more than $.96$.
Indeed the mean sum for an edge sampled with weight proportional
to the kernel is $\int f_K^2/\lambda\ge4\lambda>.96$ with
$f_K$ the normalized retained degree. The two support neighborhoods
$U,V$ are independent and disjoint up to null sets by triangle
freeness and Fubini, choosing the pair from the full-measure
set with those properties. Their leftover mass $w_0$ is below
$.04$. Almost every vertex has at least $\rho-w_0$ neighbors
by support measure in $U\cup V$. If a vertex meets both in positive
measure, a typical neighbor in $U$ needs at least $\rho-w_0$
neighbors in $V$ outside the vertex's support, and conversely.
This forces $3(\rho-w_0)\le1-w_0$, impossible. Thus almost
every vertex meets precisely one of $U,V$. Two vertices meeting
the same one have common support of positive measure since
$2(\rho-w_0)>1-\rho\ge\max(|U|,|V|)$. Almost no original pairs
can then occur within either class. The classes are measurable.

Let $S$ denote the smaller retained part, $B=K\setminus S$,
$u=|S|=c\alpha$, $\alpha\le1/2$, $z=\alpha(1-\alpha)$,
$\kappa=1-\lambda/z$. The choice at equal sides is arbitrary.

## 2. A mean-degree cap from actual prescribed edit

Use a **pointwise** degree cap $P=.501$ for A and B, $.532$
otherwise. Use a cap $b$ on the **mean** of the full degree on $S$,
equal to the degree threshold in the table. This holds directly if
$p\le b$. For C–E let $s\ge s_0$ be the alternative edit condition.
Every cut of smaller prescribed size $a_*$ has crossing original
mass at most
$$
 M=(H+.432585(1-.432585)-s_0)/2 < b\cdot.432584
$$
using $.432584<a_*<.432585$ and the minimum-edit definition.
For $u\ge a_*$ a subset of $S$ of mass $a_*$ with at least
the mean degree on $S$ proves the desired bound since $S$ is
independent. If $u<a_*$, enlarge $S$ to $a_*$ by taking vertices
with smallest degree into $S$. At least the fraction
$(1-a_*)/(1-u)$ of the original crossing mass survives.
But $u\ge(L-tE)/P$ and the verifier checks
$$
 L-tE > M\frac{1-(L-tE)/P}{1-.432585}.
$$
This contradicts $\int_S f\ge H_K\ge L-tE$. Fractional ties may
be split on an atomless pullback. The argument uses the best
prescribed cut only in its valid upper bound on every test cut.

## 3. Shared exterior mass and a nested tail

Use $r=t,w=0$ in all cases. In B also use $r=.416,w=.030$.
Thus $r\le t$ and at least $w$ of $X$ has degree below $r$.
Fix almost any $x\in S$ and put $m=\int_X W(x,y)\,dy$.
The total exterior-to-$S$ original mass is at most $bu-H_K$.
For almost every neighbor $y\in X$ of $x$, at most $1-u-f(x)$
of its neighbors are outside $S$ by triangle freeness. Consequently
$$
 bu-h+T-I\ \ge\ \int_X W(x,y)f(y)\,dy-(1-u-t)m
 \ \ge\ T-t(e-m)+(t-r)(w-m)_+-(1-u-t)m.
$$
The second inequality counts the lower tail only on the
unclaimed weight $1-W(x,y)$. Cancelling the *same* $T$ gives
$$
 (2t+u-1)m+(t-r)(w-m)_+ \le bu-h+te-I.                  \tag{1}
$$
This is a pointwise cap, never a sum of losses over roots.
The same exterior vertex can meet many roots. In particular
if $m\ge w$, no extra lower-tail term can be charged in (1).

Next let $V_-=H-4H^2-.007636368$, $V_+=L-4L^2-.007576368$.
On an aspect cell $[a,A]$ put $j=[P-c_-A-E]_+$. On $B$,
$f\le u+e\le c_-A+E$, so $P-f\ge j$ and
$$
 \int_B(f-t)\ge 2L-t-(b-t)c_+A+\delta.
$$
On $X$, $\int_X f(t-f)\ge(t-r)(tw-\delta)$ by restricting
to $\{f<r\}$ and using at most the total deficit $\delta$ there.
Integrate $(t-f)(P-f)$ on the whole graph. Its integral is
$V-(P-2h)(2h-t)$, with $V=h-4h^2-\sigma$. The contribution
on $S$ is nonpositive. Hence
$$
 \delta \ \ge\
 \frac{V_--(P-2L)(2H-t)+(t-r)tw
           +j(2L-t-(b-t)c_+ A)}
      {P+t-r-j}.                                         \tag{2}
$$
Take $\delta_0$ the maximum of zero, $(t-r)w$ and (2) over the
permitted pairs. These are simultaneous lower bounds on one
deficit. No additive use of $V$ or of a nested degree mass occurs.

## 4. Closed cells for all histories

The following formulas specify the entire rational replay.
Set $z_-=a(1-a)$ and $z_+=A(1-A)$. Necessarily
$$
 b c_- A\ge L-tE+\delta_0,\qquad
 \Lambda=\frac{L-te_0+\delta_0}{c_+^2}\le\lambda,\qquad
 \max(0,1-b/[c_-(1-A)])\le\kappa\le1-\Lambda/z_+ .
$$
Use $H_K\le bu$ and $\lambda=z(1-\kappa)$. The function
$(L-te+\delta_0)/(1-e)$ decreases because $L+\delta_0<t$,
and dividing instead by $(1-e)^2$ gives an increasing function
because $2L>t(1+E)$. On an omission cell $[d,D]$ require
$$
 \lambda_-=\max(\Lambda,z_-(1-D))\le
 \lambda_+=\min(z_+(1-d),bA/c_-).
$$
With $x_0=[c_-^2(\lambda_- -H)-E^2(1/4-L)]_+$ and
$y_0=[(1-A)\max(c_-^2\lambda_-,L-tE+\delta_0)-AH]_+$ require
$$
             x_0^2/(Ec_-)+y_0^2/(c_+z_+)\le V_+.
$$
This is [R7 §1 (2)](../round-7/FOCUS7.md) with the orthogonal
directions $1_K-c$ and $1_S-\alpha1_K$, using $cz\le c_+z_+$.
It is a separate feasibility test.

For the remaining cells define
$$
 m_+=\min\left(E,\ \min_{r,w}
   \frac{bc_-A-L+tE-(t-r)w}{t+r+c_-A-1}\right).
$$
The two relative retained omission caps used on $S,B$ are
$$
 k=\max\left(D,1-\frac{t-m_+}{c_-(1-a)}\right),\qquad
 l=\max\left(D,1-\frac{t-E}{c_- A}\right).
$$
To see the nontrivial first cap, (1) bounds $m$ by the same
quotient $m'(e,\alpha)$ with $E,A$ replaced by $e,\alpha$,
using $(w-m)_+\ge w-m$. Its denominator is positive on all
cells. It increases in $\alpha$ because
$b(t+r-1)+L-tE>0$. Along increasing $e$ from a feasible point
its numerator stays nonnegative and
$$
 \partial_e m'(e,\alpha)\ge (t-b/2)/(2t-1/2)>t/c_- .
$$
Thus $(t-m')/(1-e)$ decreases up to $E$. The bound $m\le e$
has the same monotonicity. Taking the best lower bound on
$(t-m)/c$ and using $1-\alpha\le1-a$ proves the first cap.
The second follows directly from $t-e$. In particular simply
replacing $c$ by $c_-$ in a lower bound without this joint
monotonicity would be unsafe.

Apply the [R7 signed chronology comparison](../round-7/FOCUS7_CLOCK.md)
to the retained graph with these ordinary caps, including every
common chronological history. The upper $U$ obtained there
covers the normalized retained score, not the full prefix.
Apply [R7 §1 (3)](../round-7/FOCUS7.md) with $v=1.001$ to the
whole prefix. The lower on $C-V_W$ is
$$
 \frac{[v-(1+(v-1)E)^4]B_--(v-1)c_-^4 U}{v}
       +(v-1)[L-c_-^2\lambda_+]_+^2/2 .
$$
Here $B_-=.04372729422144104836$. The endpoint derivative test
uses $U<B_-$, $L\le\lambda_+\le1/4$, $12B_->vL$ and the positive
coefficient on $C$ before replacing it by $B_-$. No stationarity
or assumption that $C=B_*$ is needed. The retained chronology
and marked reweighting results are analytical dependencies, not
conclusions of the arithmetic checker. All extra inequalities
hold on the original graphon or its common marked pullback.
For a convergent sequence of marked finite orders they apply
to the represented limit. Thresholds refer to the limit law,
not to a presumed continuity of degree tails at atoms.

## 5. Replay and obstruction

Run **python3 -BS tail8.py** and compare with
[the log](certificates/tail8.log). The script uses
[fixed receipts](certificates/tail8_cells.csv), Python fractions
and the unchanged R7 GNU C++17 integer kernel. It replays every
rate calculation. Start with aspect between
$(L-tE)/(b c_-)$ and $1/2$, omission between zero and $1-4L$.
Round endpoints outward in units of $10^{-4}$. An initial left
strip can be omitted only after the right-endpoint test with
$\delta_0$ above rejects the entire strip. At each node intersect
the omission interval with the outward-rounded necessary range,
then check all feasibility tests. On feasible nodes either match
a signed receipt in preorder, or bisect the wider remaining
coordinate at the lower integer midpoint, breaking ties toward
aspect. Both children contain the midpoint. Check exhaustion,
not just the count. Round $k,l$ up on the leaf grid, retain the
exact signed potential, round $U$ up and the final gap down in
units of $10^{-15}$. A failed arithmetic test never excludes a
graph.

The bottleneck after these tests is concentration above the new
tail masses. At high $p$ and small prescribed edit the mean-degree
gate gives little extra leverage. For larger $e$, reweighting
penalizes the entire retained bound while the pointwise cap (1)
can be attained at different roots with overlapping exterior
neighborhoods. A next step is to condition (1) simultaneously on
several row sets and the *same* residual crossing kernel, bounding
the time for which their exterior weighted neighborhoods can all
remain usable.
