# E6: a stronger high-density separator, uniform in the chronology

For a triangle-free original prefix let \(h\) be its unordered edge mass, and \(\delta=1/4-h\). Then
\[
0\le \delta\le 499/5\,000\,000 = .0000998
\quad\Longrightarrow\quad
q < .04372661533824505 < B_* .
\]
This applies to arbitrary hosts and suffix orders, not just near-regular or bipartite prefixes. The earlier explicit high-density cutoff in the [global exclusion bridge](https://github.com/qsc032376-hash/flag-persistence-research/blob/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md) was \(\delta\le10^{-7}\). The wider strip does not close E6 away from both density tails.

## The comparison retains the two side factors

On any cut of masses \(p,q_0=1-p\), let \(d\) be missing original cross mass, and \(i\) the internal original edge mass. Remove those internal originals; their insertion block can be put first in the new suffix, without creating a triangle. The change in the prefix square after crediting that block is \(i^2/2\). The later loss from not designating the internal originals is at most \(i(1/2-h)\). This is the same exact embedding used in [Youyang's second-order note](https://github.com/qsc032376-hash/flag-persistence-research/blob/38dde4b6be99af38d918e719f898d78ca89be80b/workstreams/youyang/adaptive-defect-structure/SECOND_ORDER_NONBIPARTITE.md). It suffices to analyze the crossing prefix.

Use the [weight bound, equation (3)](https://github.com/qsc032376-hash/flag-persistence-research/blob/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md) at each internal event, with radii \(x,y\) in whole units:
\[
\ell\le(p-x)(q_0-y)+2pd/x+2q_0d/y .
\]
Either radius term can be switched off, replacing that radius by zero and dropping its error. For a parameter \(k>0\) omit the first \(k\) units of events on **each** side (all if fewer). On the remaining slots compare with clique-growth radii \(x'=\sqrt{(x^2-2k)_+}\), \(y'=\sqrt{(y^2-2k)_+}\) in a complete-cross schedule following the retained side sequence. The usual finite versions use ceilings and cost \(o(1)\). The lost slots cost at most \(2k(pq_0-d)\le k/2\).

For the A slot's **own** error use the refined endpoint weight \(\min(1,\gamma g/x)\) for internal degree \(g\), where
\[
\gamma=1+\sqrt{(p-x)/(p+x)}=\frac{2x}{x+k_0},\qquad k_0=p-\sqrt{p^2-x^2}.
\]
If the saturated mass is \(k_s<x\), the nonsaturated degree sum is at least both \((x^2-k_s^2)/2\) (by counting edges touching it) and \(x^2-pk_s\) (by the saturated degree cap). For \(k_s\ge k_0\) the first bound gives total weight at least \(x\), as \(2x/(x+k_s)\le\gamma\). For \(k_s\le k_0\) use the second bound: \(x(x-k_s)/(x^2-pk_s)\) is increasing where defined and is at most its value \(\gamma\) at \(k_0\), where both degree-sum bounds coincide. Endpoint \(x=p\) follows directly or by a limit. The same triangle witness count now gives own error \(\gamma p d/x\). Its integral is \(pd\int_0^p\gamma\,dx=(\pi/2)p^2d\) (substitute \(x=p\cos\theta\)). The other side's weight in this slot still uses the original factor 2.  Put \(u=p-x\), \(A_0=2q_0d\). If \(y\le\sqrt{2k}\) there is no other error by turning off the B weights. Otherwise, compare both the full and switched-off bounds, and use \((p-x')(q_0-y')\ge u(q_0-y')\). The excess not covered by the comparator, before taking the positive part, is bounded by
\[
\min(uy,A_0/y)-u\bigl(y-\sqrt{y^2-2k}\bigr).
\]
For \(v=uk/A_0\) and \(z=\sqrt{1-2k/y^2}\), in units \(A_0/\sqrt{2k}\) this is
\[
\min\left( \frac{2vz}{\sqrt{1-z^2}},\
 \sqrt{1-z^2}\left[1-\frac{2v}{1+z}\right]\right).
\]
The first branch is increasing in \(z\). The second has derivative of sign \(2v-z(1+z)\); for \(0\le v\le1/2\) the crossing is \(z_c=\sqrt{1-2v}\), with the first branch used before the crossing. The unconstrained second-branch maximizer lies after the crossing exactly when \(v\ge3/8\). For \(v\ge1\) the positive part is zero. Thus the supremum of the positive part equals
\[
\phi(v)=
\begin{cases}
 \sqrt{2v(1-2v)},& 0\le v\le3/8,\\
 (1-z_0)\sqrt{1-z_0^2},&3/8<v<1,\quad z_0=(\sqrt{1+8v}-1)/2,\\
 0,&v\ge1 .
\end{cases}
\]
The first integral to \(3/8\) is \(\pi/24+\sqrt3/64\), by \(t=4v-1\). The second, with \(v=z(z+1)/2\), is \(\frac12\int_{1/2}^1(1+z-2z^2)\sqrt{1-z^2}\,dz=\pi/24-\sqrt3/64\). Therefore \(\int_0^1\phi=\pi/12\).

Using \(x\,dx\le p|du|\) and extending the integral in \(v\) to \([0,1]\), the uncovered A total is at most \(\pi p A_0^2/(12\sqrt2 k^{3/2})\). Add its B analogue, replacing \(A_0\) there by \(2pd\). Since \(4pq_0\le1\), the total is at most \(\pi d^2/(12\sqrt2 k^{3/2})\). The complete-cross prefix square covers the actual crossing prefix plus every cross-fill reward. The same-chronology comparison gives
\[
q\le F(p)+i(1/2-h)+i^2/2+k/2+(\pi/2)(p^2+q_0^2)d+
 \frac{\pi}{12\sqrt2}\frac{d^2}{k^{3/2}}.
\]
Choose \(k=(4/5)d^{4/5}\), with the limiting case \(d=0\) handled separately. Using \(\pi<355/113\), the two nonlinear terms total at most \(.659d^{4/5}\).

## Near-balanced split without an assumption of differentiability

In a finite graph choose the cut around the neighborhood of a maximum-degree vertex. The neighborhood is independent, and the degree upper \(\deg(v)\le pn\) on the other side gives \(c+2i\le pq_0\), where \(c\) is original cross mass; hence \(2i\le d\). This cut comparison also applies to each limiting law by sampling. Set \(s=|p-1/2|\), \(z=\delta-s^2\). Now \(d=z+i\) and therefore \(0\le i\le z,\ 0\le d\le2z\).

For the restricted benchmark, use one common internal side path in fractional radii. Its contributions have coefficients \(p^3q_0,pq_0^3\), multiplying numbers in \([0,1/6]\). Orient the smaller side as \(p=1/2-s\). Its coefficient is at most \(1/16\), while the larger side's coefficient is \(1/16+s/4-s^3-s^4\). The prefix square is also at most its balanced value. Maximizing over paths gives \(F(p)\le F(1/2)+s/24\), regardless of the one-sided derivative at \(1/2\).

For \(\delta\le .0000998\) the combined linear hole and internal terms are at most \([\pi/2+1/4+(2\pi+1.5)\delta]z\le1.822z\), hence
\[
q\le \frac{1051}{24576}+\frac{s}{24}+.659(2z)^{4/5}+1.822z.
\]
Concavity gives \(v^{4/5}\le4v/(5r)+r^4/5\) for \(r=9/50\). Substituting \(v=2z\) and maximizing the resulting quadratic over all real \(s\) yields the rational upper
\[
\frac{1051}{24576}+\frac{.659r^4}{5}
 + A\frac{499}{5\,000\,000} + \frac{1}{4\cdot24^2 A},
\qquad A=\frac{8\cdot.659}{5r}+1.822 .
\]
The exact arithmetic test is in the accompanying script. The strict score comparison refers to the limiting normalized designated-original objective; finite-size terms have not been used to assert exclusion at small finite \(n\).
