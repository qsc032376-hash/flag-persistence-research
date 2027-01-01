# H61 · Root entropy and the guarded matching interval

Use the [H54 model](../round-11/DUAL11.md) with atomless vertex law
$\mu$, unordered pair measure and designation of mass $h>0$. A trial
comparison law $P$ on four labels counts the prefix integral with
factor $1/2$ on two original pairs and the successful
$1_{p_e<r_g}$ on an original and an event. Its mass $q$ is the
guarantee. Write $C$ for the unrestricted designated supremum.
The following two principles are useful separately.

* The root distribution of **every** trial has a relative entropy
  budget, giving a stronger cost for exchanges of a global maximizer.
* A tilted matching can be tested against a new, smaller upper
  band, with one version requiring only rational arithmetic.

[Localized charges](PRESSURE12_WINDOWS.md) apply these results to
shared slots of balanced switch blocks. They do not require an
absolutely continuous chronological death law.

## 1. A root distribution inequality

Assume first only
$$
  \int \prod_{i=1}^4 w(v_i)\,dP\le C\left(\int w\,d\mu\right)^4      \tag{1}
$$
for all bounded nonnegative vertex weights. This holds for the
given trial by [H48 §3](../round-9/SWAP9.md). The triple null sets
survive the change of measure, and sorting prices with private tie
keys protects all strict successes under disjoint sampling. Here and
below (1) also holds when starting directly with the protected
marked comparison law of [R6](../round-6/VARIATION.md).

For $q>0$, let $\nu$ be the law of a uniformly chosen label of a
comparison sampled from $P/q$. This probability is absolutely
continuous, with bounded density $f=d\nu/d\mu$ since the comparison
law has bounded density on the four labels. Then
$$
      \boxed{ C\ \ge\ q\exp(4D(\nu\Vert\mu)),\qquad
                D(\nu\Vert\mu)=\int f\log f\,d\mu. }          \tag{2}
$$
Use $0\log0=0$. Indeed take $w=f$ in (1). The product is positive
$P$-a.e. since each label marginal vanishes where $f=0$. Its
logarithm is integrable under $P/q$ because $f|\log f|$ is bounded.
Jensen on the exponential gives (2). Thus the improving direction
when (2) fails at a proposed ceiling is the **single** vertex
density $f$. This also proves $\nu=\mu$ at attainment by strict
convexity of $z\log z$.

Suppose now that an old comparison law attains $C$. For a feasible
trial let $L=C-q$, and let $J$ denote its law minus the old one,
so $\int dJ=-L$. Let $R$ be the density of the sum of the four
one-root marginals of $J$. Thus $R+4L=4q(f-1)$ and $\int R=-4L$.
For $k_\psi=\sum_{i=1}^4\psi(v_i)$, $0\le\psi\le1$, and
$c=\int\psi\,d\mu$,
$$
 \left|\int(k_\psi-4c)\,dJ\right|
   \le \tfrac12\int|R+4L|\,d\mu
   \le \sqrt{2qL}.                                           \tag{3}
$$
For the second inequality, with $E=\{f>1\}$, conditional Jensen
bounds $D$ below by the divergence of the two probabilities of $E$.
As a function of $\nu(E)$ this latter divergence has minimum zero
at $\mu(E)$ and second derivative $1/[s(1-s)]\ge4$. Hence
$D\ge 2(\nu(E)-\mu(E))^2$, including endpoints by continuity
or trivial equality. Apply $4qD\le q\log(C/q)\le L$ from (2).
The first inequality uses the zero integral and the range of $\psi$.
For $q=0$ the centered expression vanishes.

For individual trials, (3) also gives the **uncentered** form
$$
  \left|\int(k_\psi-2)\,dJ\right|
  \le\sqrt{2(C-L)L}+|4c-2|L
  \le\sqrt{[2+(4c-2)^2]CL}.                                  \tag{4}
$$
The last step is Cauchy–Schwarz. For instance on the
[H55 window](../round-11/NEUTRAL11.md) let $m,n$ be top volumes
lowered on $AA,BB$, $O$ the shared requested volume, and $L$ the
joint minimal loss. Use $c=|A|$ and $K=[2+(4c-2)^2]C$. Applying
(4) to the union and to each partial change gives
$$
 \boxed{L\ge(m-n)^2/K,\qquad O+L\ge(m^2+n^2)/K.}              \tag{5}
$$
In fact each lowered internal slot has signed color $+1$ or $-1$,
and each raised crossing slot has signed color zero. The sum of the
two partial losses is $O+L$. The same bounds apply to
arbitrary measurable sources by top expansion. Indeed let $w$ be
the window width. Its originals have mass $w$ in the crossing cut,
so the total crossing request volume is at most
$w(c(1-c)-w)\le1/64$. Thus even the expanded $m+n$ is at most
$1/64$ since its union move cannot improve the score. The function
$m+n+(m-n)^2/K$ increases separately on this domain because
$K\ge2C>2/64$ by the [benchmark](../../e6-final/BENCHMARK.md).
For the bound involving $O$ use expansion invariance of requests
and monotonicity of the squares. At $c=1/2$, the elementary
$C\le h(1-h)/2\le3/32$ already yields at least a factor 16
increase in both coefficients over H55 (9). No estimates against
the same comparisons are added together.

## 2. Replacing the tilted matching threshold

Allow any family of trial price choices at the old ranking, containing
the old price. In particular this can be an H54 guard or a family
with just some permitted changes. Use $d=1+(4c-2)\lambda$ and
$$
       U_\lambda=\sup_{P}\int[1+\lambda(k_\psi-2)]\,dP .
$$
The lower bound $dC\le U_\lambda$ follows by using the old price.
For the upper bound, $d>0$ gives the choice
$$
 U_\lambda\le C d
 \left(\int \exp\left(\tfrac{\lambda}{d}(\psi-c)\right)
                 \,d\mu\right)^4.                            \tag{6}
$$
Indeed dominate the linear weight by the corresponding exponential
using $1+x\le e^x$, then apply (1). This only compares signed
**protected** credits with a genuine reweighting. A negative
coefficient need not bound a realized extra success from below.

There is a purely algebraic version. For $0\le\lambda<1/2$ put
$t=\lambda/(1-2\lambda)$. Since
$\prod_i(1+t\psi(v_i))\ge1+t k_\psi$, (1) gives
$$
 \begin{aligned}
 U_\lambda&\le (1-2\lambda)C(1+tc)^4
            =dC+C E(\lambda,c),\\
 E(\lambda,c)&=(1-2\lambda)(6t^2c^2+4t^3c^3+t^4c^4).
 \end{aligned}                                                \tag{7}
$$
For negative $\lambda$ replace $(\psi,\lambda)$ by
$(1-\psi,-\lambda)$. A violation of this upper bound produces a
specific improving reweighting $1+t\psi$ of a trial above the
threshold. The baseline $C$ may be replaced in this test by the
old trial score when comparing against a proposed attainable
score and testing for a strict improvement.

In [H54 (4)–(6)](../round-11/DUAL11.md) write
$U_\lambda=K_\lambda-\mathcal M(w)$ with its exact signed
capacities after taking the future minimum. For any $C\le C_0$,
$0\le\lambda<1/2$, and $B_-<C$, the new necessary band is
$$
 K_\lambda-(d+E(\lambda,c))C_0
 \le\mathcal M(w)<K_\lambda-d B_- .                            \tag{8}
$$
Intersect it with the H54 band, or use (6) if tighter. The
algebraic test charges only $O(c^2\lambda^2)$ for small $\lambda$
in the positive direction, with all constants explicit in (7).
A matching **upper** certificate below the left endpoint gives a
profitable alternative by §2 and H54. A failed attempt to construct
a large matching gives no such certificate. The obstruction in
[H52 §4](../round-10/EXCHANGE10.md) remains valid.

## 3. A stationary trial distinguishing the upper bands

Use the [two-component H52 example](../round-10/EXCHANGE10_TERMINAL.md)
and its notation $P,Q,R,S$. For clarity the vertex classes
$P,Q$ each have mass $a=(2-\sqrt 2)/4$ and $R,S$ each have
mass $b=\sqrt2/4$. The originals are $P Q$ and $R S$, with
uniform additive circular ranks in successive intervals
$[b^2,h]$ and $[0,b^2]$, $h=a^2+b^2$. Use $A=P\cup R$ and
$B=Q\cup S$. The old prices are $b^2$ on $RR,SS,PS,QR$ and $h$
on $PP,QQ,PR,QS$. This trial has constant summed marginal
$4q_0$ and score $q_0=1/64$ as in H52, also checked in
[the reader](pressure12.py).

Here keep just the terminal price family on $P_0R$ and $QR$, with
both sets of prices in $[b^2,h]$. Give $P$ an auxiliary uniform
coordinate independent of the rank coordinate. Take $P_0$ of
relative measure $1-\epsilon=.993$ in this auxiliary coordinate.
Freeze all other prices. For a lowering of volume $m$ on $P_0R$
and raise of volume $y$ on $QR$,
$$
  m\le(1-\epsilon)y,\qquad y\le x=a^3b.
$$
Indeed for a typical third label in $R$ and level $s\in(b^2,h)$,
the $P_0Q$ originals above $s$ are biregular with degree
$(h-s)/a$ on $P_0$ and $(1-\epsilon)(h-s)/a$ on $Q$. If the
$P_0$ contact is below $s$, the $Q$ contact must be above it.
Integrating these incidences and then all levels proves the
inequality. The full lowering and full raise are feasible, since
each $PQ$ original through $R$ is protected by $QR$ after the
move, and all other constraints persist. Both bounds are then
equalities.

For **all** $0\le\psi\le1$ and all real $\lambda$ this entire
restricted price family passes the coarse upper test of H54 (5)
against $q_0$. Indeed $L=y-m\ge\epsilon y$, and
$$
 \left|\int(k_\psi-2)\,dJ\right|^2
 \le4(m+y)^2\le16xy\le3\epsilon y\le3L.
$$
Maximizing the resulting quadratic bound in the integral yields
$U_\lambda\le d q_0+3\lambda^2/4$. The old stationary price gives
the lower endpoint too.

But at $\psi=1_A$, $\lambda=1/50$, the full move gives
$$
 U_\lambda-q_0\ge [\lambda(1-\epsilon)-\epsilon]x
    > q_0 E(\lambda,1/2).
$$
Equation (7) detects an explicit improving density $1+1_A/48$.
The [exact checks](certificates/pressure12.log) include the
normalized improvement. This is a separation of the **upper
tests on the indicated family**. The old trial is far below
the biclique benchmark and also admits other improvements.
The example does not compare against all earlier nonlinear
reweightings, imply global attainment, or remove the restrictions
on time-compatible capacity.
