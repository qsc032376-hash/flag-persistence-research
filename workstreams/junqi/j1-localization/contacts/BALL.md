# The weighted pentagon and a cut neighborhood

Let $T$ be the complete five-cycle blow-up with cyclic masses
$w=(6,5,3,3,3)/20$. Put $h_0=\sum w_i w_{i+1}=.2025$.
The [row 61 example](../continuation/COVER.md) escapes the list
tested in that note. Its exact center already fits the
[XL box](https://github.com/qsc032376-hash/flag-persistence-research/blob/580f9a9429c3ed44f23b479fe6b67875f88120cf/lean/FlagPersistenceLean-XL/README-XL.md)
with $h\le.205,\gamma=.15,W_\gamma\le.010$, upper $.043603003066$.
At the center every off-template pair has common-neighbor mass
at least $.15$. For limiting approximants one can decrease the
threshold slightly, then use continuity of that bound with its
strict slack. The new results below use [rank splitting](RANK.md).

**Theorem.** In ordered cut distance
$\delta_\square$ (supremum over measurable rectangles, followed
by the infimum over common pullbacks), for triangle-free $G$,
$$
 V_T\le.042873605448,\qquad
 \delta_\square(G,T)\le.0018\quad\Longrightarrow\quad
 V_G\le.043722649209.
$$
The neighborhood can include arbitrary deviations from the step
partition and arbitrary suffixes. It need not stay within row 61.

**Center.** Keep $x=\lfloor .17n^2\rfloor/n^2$ of longest-lived
originals. With $u=1.35$, the static comparison uses the constant
$x$ from the retained prefix end to time $T(u)$, followed by
the decreasing static envelope in
[the integral formula](../../e6-final/envelope/README.md).
Here $T(u)$ denotes that time parametrization. The
[finite static inequality](../../e6-next/STATIC.md) justifies it,
and the limiting bound for the retained credit is
$.041826775817387145$ rounded up, as recomputed by the density
routine. For approximants to the center take $\gamma<.15$.
The weak mass tends to zero by the codegree measure argument of
[CORE §5](CORE.md). Let $\gamma\uparrow.15$ in the integral.
Add $(.0325)^2/2+\int_0^{.0325}G_{.15}(y)\,dy$ by RANK (2).
The total is bounded by $231517469413890583/5400000000000000000$.

**Perturbation.** Use finite approximants to $G$ on common
atomless pullbacks with cut error at most $\epsilon=.0018+o(1)$.
Let $h$ be their original density. The whole square gives
$|h-h_0|\le\epsilon/2$. For each class $i$ the **ordered**
missing mass $m_i$ into its two neighboring classes is at most
$\epsilon$ by one rectangle, since $T=1$ there. Set
$f_i=w_{i-1}+w_{i+1}$. For $0<\gamma<.15$,
$$
 W_\gamma\le h_0-h+\epsilon C_\gamma,\qquad
 C_\gamma=\sum_i\left[
 \frac{w_i}{f_i-\gamma}+
 \max_{s=\pm1}\frac{w_{i+2s}}{w_{i+s}-\gamma}
 \right].                                                      \tag{1}
$$
Indeed $h+W_\gamma$ counts all originals and weak nonedges.
Every counted pair has common mass less than $\gamma$ by
triangle-freeness. The template rectangles can account for at
most $h_0$. Within class $i$, a counted pair must miss at least
$f_i-\gamma$ summed over its two endpoints into the neighboring
classes. The unordered integral of this sum over that class square
is $w_i m_i$. Between classes $i,i+2s$ the common class $i+s$
forces combined missing degree at least $w_{i+s}-\gamma$.
Charge each unordered chord rectangle once to the two directional
missing degrees divided by this threshold. For fixed $i$ the two
directions use disjoint pieces of $m_i$, giving the maximum in
(1). Same-class and chord estimates both use $m_i$ and their
coefficients have been **added**. Splitting vertex blocks on a
pullback is harmless, and excluding diagonal blocks from the
finite weak count only lowers it.

In RANK (2) keep $x$ at $.194$ rounded down. In the limit set
$Y=h-.194$, now using the limiting density and error $\epsilon=.0018$.
On eight equal intervals in $y/Y$ take thresholds
$(25,45,55,70,75,80,85,90)/1000$, in order. Denote this fixed
function of $v=y/Y$ by $\gamma(v)$, with mean price $\bar C$.
The resulting upper is
$$
 .0434+Y^2/2+Y(h_0-h+\epsilon\bar C)
       +Y\int_0^1 G_{\gamma(v)}(Yv)\,dv.
$$
The derivative of the first three terms in $Y$ is
$h_0-h+\epsilon\bar C\ge0$ since $\bar C\ge1/2$.
The last term is nondecreasing and continuous by integration.
Thus take $Y=h_0+\epsilon/2-.194$. [verify.py](verify.py)
integrates each polynomial exactly on its intersection with
each rank interval. The ceiling above includes rounding to
$10^{-12}$ and the comparison is against the exact rational
[benchmark floor](../../e6-final/BENCHMARK.md).
