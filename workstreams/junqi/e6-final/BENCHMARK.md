# A rational yardstick for an extremely small margin

The score of the best complete bipartite prefix is $B_*$. Let $L$
be the exact decimal in [lower.txt](lower.txt). Then
$$
 .04372729422144104836<L<B_*<L+10^{-7460}<.04372729422144104837 .
$$
The width is chosen for a comparison with the [small-defect
strip](strip/README.md). Using a 16-place rounded value for both sides
of that comparison would not certify a positive gap.

Use the [restricted profile](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/BIPARTITE_OPTIMUM.md)
with $r=a/(1-a)$ and $F(a)=H(r)/(1+r)^4$,
$$
 H(r)=r/6+r^2/2+\frac{r^3}{16}\int_0^{3/4}
       (1+\sqrt{1-u})(1-\sqrt{1-r^2u})\,du .
$$
Set $v=\sqrt{1-u}$, $C=1-r^2$, $s(v)=\sqrt{C+r^2v^2}$.
The integral is $4/3$ minus the increment from $1/2$ to 1 of
$$
 \frac{2s(v)^3}{3r^2}
 +\frac{v s(v)(2r^2v^2+C)}{4r^2}
 -\frac{C^2}{4r^3}\log(rv+s(v)).
$$
Differentiation gives $2v(1+v)s(v)$. Evaluating this expression and
its derivative in $r$ gives the two formulas in
[value_gradient](benchmark.py), using
$F'(a)=((1+r)H'(r)-4H(r))/(1+r)^3$.

For clarity, the concavity argument from the
[split theorem](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7b14b8a871d38a402dc5da35abd0d16cc6/workstreams/junqi/effective-local-radius/SPLIT_CURVATURE.md)
uses the positive power series for $1-\sqrt{1-u}$. Beyond
$a/6-a^3/2+a^4/3$ the terms of $F$ are positive multiples of
$a^{2j+3}(1-a)^{1-2j}$, $j\ge1$. The coefficients are bounded by
$(3/4)^{j+1}/(8(j+1))$, so differentiation four times converges
uniformly by polynomial times geometric domination. Hence
$F''''\ge8$. Directly $F''(0)=0$ and at $1/2$ the left limit is
$$
 -1/2+\frac1{16}\int_{1/2}^1
 (4+4v-6v^2-6v^3+2v^{-2}+2v^{-1})\,dv
 =-181/512+\log(2)/8<-1/4
$$
by the chord bound on $1/v$. Therefore $F''(a)\le-a/2$.
Since $F'(.4)>0$ by the rational test, it suffices to maximize on
$[.4,.5]$, where $-F''\ge1/5$. At the rational proposal $a_0$
the absolute gradient bound $e$ gives
$F(a_0)\le B_*\le F(a_0)+5e^2/2$ by completing a square. No accuracy
assumption on the [proposal](aspect.txt) is needed.

All endpoints in the checker are rational. Use integer square roots at
scale $2^{25700}$, flooring lower and adding one unit after flooring
upper endpoints. For a logarithm on $[1,2]$ take 112 such square
roots then apply $2^{113}\sum_{j\ge0}z^{2j+1}/(2j+1)$ with
$z=(v-1)/(v+1)$ for the resulting argument $v$. Check $0\le z\le1/2$.
After 123 terms the remaining sum before scaling is at most $2z^{247}$.
Powers and series terms use directed integer rounding. The computed
gradient is below $10^{-3760}$ in absolute value. The lower enclosure
rounded down at $10^{-7460}$ gives $L$ (the lower square-root and
log bounds are enclosed on both sides with positive interval width,
and the replay checks a strict lower inequality).

On $10^{-3704}\le\sigma\le10^{-3412}$ the proved bound relative to
$B_*$ thus gives a **rational** upper
$$
 U_s=L+10^{-7460}-49999999999959/10^{7422}.
$$
The certified margin relative to $L$ is
$(49999999999959\cdot10^{38}-1)/10^{7460}$. The thin-rectangle
lower construction explains the precision needed. It belongs to
global row 37 since the largest degree is the entire larger side,
the ordinary cut has no internal originals, and the hole mass is
below $1/32$. This creates an upper limit on any claimed uniform
positive margin, independently of the open rows.
