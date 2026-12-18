# H2 · Production and interface audit

This is Junqi's audit under dispatch J1-20261214-2137-Q-relief.
The previous work retains the authorship of the cited branches.
The new high-tail result and its separate certificate are in
[README.md](README.md).

## Pins and scope

* [PR 18, Sicheng](https://github.com/qsc032376-hash/flag-persistence-research/tree/994566d1b464eaa609271013f488902e7e8933c7/workstreams/sicheng/lxxvi-j1)
  at 994566d1b464eaa609271013f488902e7e8933c7 supplies HIGH.md,
  high.cpp, check_pairs.cpp, and replay_high.py.
* [PR 19, Junrui](https://github.com/qsc032376-hash/flag-persistence-research/tree/7127342f9c3b235a076ce00216e5168080e939b3/workstreams/junrui/v2)
  at 7127342f9c3b235a076ce00216e5168080e939b3 supplies the previous
  rounding and finite interface reviews in f3259de3fbd3ba5fd009
  and the production, boundary and static audits in c65d0014fec2134c8070.
  The latter ledger says PARTIAL. It records the prior closed high tail
  $.040899$ and still lists $5s^2/44<\sigma<.040899$ as unresolved under
  the assigned restrictions. Its degree-histogram and chronological
  support refinements provide additional tests. We use no assumption
  of a complete cover by those tests. We have not re-audited that
  branch's separate lower annular coefficient here.
* The [PR 9 benchmark](https://github.com/qsc032376-hash/flag-persistence-research/blob/e02bfead6f00f03b0db98f5f36fe38df9dcf72a4/workstreams/junqi/BIPARTITE_RESULTS.md)
  gives $B_*\ge .0437272942214410$. H2 has no dependence on an
  equality between the unrestricted and restricted optima. It concerns
  designated lifetimes only. The 7c808e7b14b8a871d38a402dc5da35abd0d16cc6
  comparison baseline is unchanged.

## Static integral shared by both runs

The external input is Gruslys and Letzter,
[*Minimising the number of triangular edges*, Theorem 3](https://arxiv.org/abs/1605.00528).
Use the same-order comparison for sufficiently large graphs, giving a
graph with at least as many edges and at least as many nontriangular
edges. The comparison graph has a clique $A$, independent sets $B,C$
and complete $AB,BC$ pairs. We rely on this theorem, without re-proving it.

At time $T>1/4$ its clique has at least two vertices since otherwise
it is bipartite. All $AB$ edges are then triangular and so are all
clique edges (a two-vertex clique with empty $B$ would have too few
edges). Only $BC$ can contribute. In the notation of the new proof,
the live original mass is bounded by the nontriangular mass. With
lowercase part masses and the clique diagonal dropped,
$$
 E(T)=\max\{bc:a+b+c=1,\ a,b,c\ge0,\ a^2/2+b(1-b)\ge T\}
$$
is therefore an upper bound. At fixed $b$, take the smallest allowed
$a=\sqrt{2(T-b+b^2)}$, with $0\le b\le\sqrt{1-2T}$. For $1/4<T<1/2$
the objective is zero at the endpoints and positive inside. The interior
stationarity equation $a=(1-2b)(1+b/a)$ gives, for $u=1+a/b$,
$(a,b,c)=(u(u-1),u,1)/(1+u^2)$. Thus
$$
 T(u)=\frac{u^4-u^2+2u}{2(1+u^2)^2},\qquad
 E(T(u))=\frac{u}{(1+u^2)^2}.
$$
Here $T'(u)=(u-1)(3u^2-1)/(1+u^2)^3>0$ for $u>1$, with
$T(1)=1/4,T(\infty)=1/2$. This determines the unique maximizer.
The derivative of $E(T(u))$ is $(1-3u^2)/(1+u^2)^3<0$.
Use $E(T)=T$ up to $1/4$. Direct differentiation gives the primitive
of $E(T(u))T'(u)$
$$
 \frac{3u^7+11u^5-43u^3+48u^2-3u}{96(1+u^2)^4}
 +\frac{\arctan u}{32}.
$$
At $u=1$ the rational part is $1/96$ and at infinity zero. The total
integral of $E$ is $1/32-1/96+\pi/128=1/48+\pi/128$.

For each finite order assign the post-insertion live mass to its slot
of width $1/n^2$, with zero after the order ends. Its integral equals
the designated score. Along a score-limsup subsequence choose further
convergent $h,\sigma$. At each interior time the slot time converges
to that time. The live mass is bounded by both $h$ and $E(T)$ in
the pointwise limsup. Any other live cap valid in this limsup may be
used, taking further subsequences separately at each time. Reverse
Fatou applies since the step functions are bounded. Thus if $h\le r$
and disjoint time intervals $I_j$ above $1/4$ have live upper caps $U_j$
and static lower bounds $E^-_j$, then
$$
 \limsup q\le \frac1{48}+\frac{\pi}{128}
 -\frac{(1/4-r)^2}{2}
 -\sum_j |I_j|(E^-_j-U_j)_+
$$
for $r\le1/4$. The prefix triangle and suffix losses are disjoint.
Cell faces are null sets. For $h\le.1945$, take $r=.1945$ and 500
equal $u$-intervals on $[1,2]$, with $U_j=r$ and right-endpoint static
lower bounds. Both scripts verify a loss strictly above $.0016541$
by rational arithmetic. Both bound $\pi$ by $355/113$ via Machin's
identity and one-sided alternating arctangent sums.

## PR 18 production

**PASS, analytic review.** For the suffix use the notation $L,h,V,f,m,g,\mu$
of [the new proof](README.md). Thinning every live edge by a common
factor keeps all required inequalities, including incidence sums and
the coverage by the omitted vertices of every current neighborhood.
Given a trial mass $L\le r$, where $r$ bounds $h$ from above, take a
variance upper $v$. Every omission is at least the smaller root of
$$
 (4r^2+v)z^2-(4rL+v)z+L^2=0
$$
by (2) of the new proof. Indeed the relaxed cover function increases
up to $1/2$ and the smaller root lies there. Rounding the discriminant
root up and the resulting expression down, clipped at zero, is safe
even for $v=0$. Let $z$ denote this lower bound, $l$ the lower density,
and $M\le1/2$ an upper bound on $\mu$. Summing $m_u+m_v\ge1$ on live
edges gives $\int mg\ge L$. Consequently
$$
 \int mf\ge R=L+2z(l-L)_+,\qquad
 \operatorname{Var}m\le B=M(1-M)-R-z(1-M-2r)_+ .
$$
The second inequality expands $m^2=m-mf-m(1-m-f)$ and uses the
nonnegative inserted degree $1-m-f$. Necessarily $B\ge0$ and
$(R-2rM)_+^2\le vB$ by Cauchy–Schwarz. Production rounds $R$ and
the inserted-degree debit down, $M(1-M)$ and $2rM$ up.

For the paired test take a minimum omission $\rho$ and its omission
set $C$, which covers all live edges. In a bin $z'\le\rho\le z'+\Delta$
the nonnegative vertex cost is
$m-z'+p1_C+\lambda(f-c)^2$. Its integral is at most
$M-z'+p(z'+\Delta)+\lambda[v+\max((2l-c)^2,(2r-c)^2)]$.
The **upper** endpoint is essential in this positive price.
For an endpoint with omission at least $x$ and cover charge $b$,
the cost per live incidence is at least
$$
 A(x,b)=\inf_{0<d\le1-x}
           \frac{x-z'+b+\lambda(d-c)^2}{d}.
$$
This follows from $g\le f\le1-m$. The minimizer is the smaller
of $1-x$ and $\sqrt{(x-z'+b+\lambda c^2)/\lambda}$ by differentiation.
Both value branches round down, with ceiling-minus-one for the
square root and zero clipping. Production pairs $x$ at the left
endpoint and $1-x-\Delta$ at the other by monotonicity of $A$,
taking both cover orientations. The paired price then multiplies
unordered live mass once. The second executable verifies a
cleared quadratic at the proposed endpoint and residual prices
over the full allowed degree intervals.

When the lower root reaches $.3$, production covers all $\rho$
from its rounded grid floor through $M$, including the endpoint
$.5$ in the last bin. Larger minimum omissions are impossible.
A failed positive-price test eliminates only its bin. Failure
with price zero also excludes larger omissions using the same
lower bound $z'$. Below $.3$ this test is skipped. A rejected
trial excludes all greater actual masses by common thinning.
Bisection needs a rejecting upper endpoint only. A passing initial
trial at $\min(r,E^-)$ gives just the cap loss $(E^--r)_+$.
A passing lower endpoint does not certify any feasible history.

For the threshold $.040899$ the production density bins start at
$.1945$ with width $.000002$, stopping at the first negative
upper variance. Variance uses upward rounding at the left endpoint
of the decreasing density parabola. The 7,000 time bins on $1\le u\le2$
use upper mean omissions on the left and lower static bounds on the
right, with downward time widths and nonnegative loss. In the
production run $r<.2$, $v<.003$, and dual parameters have
$\lambda\le11$, $c\le.375$, $p\le.25$. Table entries are capped
at 10 in degree units. The products of degree masses in the final
tests then fit signed 64 bits in scale $10^9$ (even $10r<2$ before
scaling by $10^{18}$). The squared radical and higher-order products
use signed 128 bits. The extra pair checker uses these widened
quadratic tests. The main run additionally used UBSan.

PR 18 takes liminf $\sigma\ge.040900$, ensuring the finite threshold
eventually. PR 19 uses the sharper **closed** hypothesis $.040899$.
To see the endpoint, fix a limiting time and pass to a subsequence
attaining its limsup. If the limiting live mass exceeds a rejecting
trial, thin finite live graphs to that trial. Take limits of the
scalar $h,\sigma,\rho,\mu,\int mf,\int m^2$ after passage to a further
subsequence. All the covariance and cover conditions persist by
continuity. Select the bin of the limiting $\rho$. A shortfall of
finite omissions below $z'$ is at most $o(1)$. Clipping the lower
orientation parameter to $[z',1/2]$ incurs at most $o(1)$ per vertex
in its cost inequality, since all prices are bounded, the quadratic
cost has bounded derivative and $f\le1-m$. In detail, if the first
omission is below $z'$, its $f$ can exceed $1-z'$ by at most this
same shortfall. Truncate $f,g$ there before using its price. The
opposite endpoint still dominates the required lower omission. The
finite cost at a zero-live vertex is also at least $-o(1)$. Thus
the summed test holds in the limit, contradicting rejection.
No compactness of a single optimizing chronology is assumed.

**PASS, actual computation.** From this folder in a Git clone
containing both pinned commits run **python3 -BS production.py**.
[Actual command lines, hashes, status and stdout](production.log)
include the 360-second cap on the exact upstream sanitized replay
and the 120-second execution cap on the extra quadratic checker.
All commands exited zero. The two C++ sources matched PR 19's
copies byte for byte. The integral returned a loss lower bound
$1649793714680991/10^{18}$, the comparison without paired tests
returned $1629282253322874/10^{18}$, and the pair checker reported
120,060,000 oriented interval checks. Subtracting the former from
$1/48+355/(113\cdot128)$ gives
$14823532430723144051/339000000000000000000$,
a strict gap greater than $59/10^9$ below $.0437272942214410$.
No density or time cell required in that certificate was lost to a
timeout. The unused tail $u>2$ receives zero extra loss, with the
static envelope still applied. No new execution of all unrelated
Junrui regression scripts or formal verification is claimed.

**Separate new result.** The [new proof and production code](README.md)
keep the common static integral and paired vertex prices, change
the two live-degree caps, and use direct line bounds with price
interpolation. They need neither the old bisection nor its covariance
rejection for validity. No H1 penalty is added to these losses.
