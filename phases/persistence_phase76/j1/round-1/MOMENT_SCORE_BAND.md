# J1: stronger diameter/degree-moment necessary band for near-benchmark orders

Here \(h,\sigma\) are the same prefix's edge and one-edge-triple masses, \(s=D_*\) is target-aspect edit distance, \(a_*=\alpha_*\), \(\gamma=1/2-a_*\). The result is about designated-original score \(q\) and any insertion order. It is an explicit exclusion region, not a characterization of all remaining near-extremizers.

Put \(C=12.74\). Then
\[
\begin{aligned}
B_*-q \ge{}&
 \frac15\max\!\left\{
   (\sqrt{1/4-h-\sigma}-\gamma)^2,\ (s-3\sigma)_+^2
 \right\}\\
 &-\bigl(2C+\tfrac12-(\tfrac72C+\tfrac12)h\bigr)\sigma
  +(2+\tfrac92C)\sigma^2 .
\end{aligned}
\]
In particular for any \(0<\rho\le1/2\), on \(D_*\ge\rho\) and \(\sigma\le\rho^2/270\) one has \(q\le B_*-\rho^2/10\), without a cut or degree assumption. If \(h\ge.1945\), the stronger gate \(\sigma\le\rho^2/180\) works. The PR #9 linear-band result used \(\rho^2/1000\).

## Cut upper

In [the pinned linear comparison proof](https://github.com/qsc032376-hash/flag-persistence-research/blob/7c808e7/workstreams/junqi/e6-joint/LINEAR.md), the side-count shortening and rank inversion proof costs \((32/3+1/2)(p^2+(1-p)^2)d\) apart from the own-side error. Retain precisely that proof, but at an A insertion use the improved weight in the E6 HIGH_DENSITY.md proof, \(w=\min(1,\gamma_x g_{\rm int}/x)\) with \(\gamma_x=1+\sqrt{(p-x)/(p+x)}\). This improves the own-side error from \(2pd/x\) to \(\gamma_x pd/x\). Its sum over its own clock \(x\,dx\) is now \(\pi p^2d/2\), independent of the B clock. The comparison of the B-side contribution on an A move still uses the old factor 2, and vice versa. In particular the old rank-pair payments, which depend only on the *opposite* error, are unchanged. Monotonicity of \(\gamma_x/x\) also allows the same finite slot interpolation. Since \(32/3+1/2+\pi/2<C\), the total coefficient is \(C(p^2+(1-p)^2)\).

Removing internal original mass \(i\), and inserting those same edges first in the altered suffix, costs at most \(i(1/2-h)+i^2/2\) in the limit. The first term caps their future score; the second is the prefix square difference after accounting for their scores as suffix events. Since \(i\le h\), this is at most \((1/2-h/2)i\). Keeping the cross square debit from the pinned proof gives on an arbitrary cut
\[
q\le F(p)+(\tfrac12-\tfrac h2)i-\tfrac{d^2}{2}+C(1-2p(1-p))d.
\]

## Averaging retains the correlation with the original cut density

Choose the cut around the neighborhood of a uniform original vertex. Its independent side has size \(p=f\); its internal mass \(i\) and original cross holes \(d\) have \(\mathbb E i=\sigma\), \(\mathbb E d=2\sigma\), as in the pinned proof. Put \(t=p(1-p)=h+d-i\). With \(0\le i\le h\),
\[
 \mathbb E(td)
 =2h\sigma+\mathbb E(d-i/2)^2-\mathbb E(i^2)/4
 \ge (7h\sigma+9\sigma^2)/4 .
\]
The square is bounded below by Jensen and \(\mathbb E i^2\le h\sigma\). Jensen also gives \(\mathbb E d^2\ge4\sigma^2\).

The global split curvature is \(F(p)\le B_*-\frac15(\min(p,1-p)-a_*)^2\). The mean square deficit is at least \((\sqrt{1/4-h-\sigma}-\gamma)^2\) by the reverse triangle inequality in \(L^2\), since \(\mathbb E (f-1/2)^2=1/4-h-\sigma\). Independently the target edit can be reached by completing the cut at cost \(i+d\), then correcting the split at cost at most \(|\min(p,1-p)-a_*|\). Thus the mean absolute split deficit is at least \((s-3\sigma)_+\), and Jensen gives the second square. Combining proves the formula.

For the gates use \(3\sigma\le (1.5/k)\rho\) if \(\sigma\le\rho^2/k\) and \(\rho\le1/2\). Discard the favorable \(\sigma^2\) term. The asserted constants are checked by the two rational comparisons
\[
\tfrac15(1-1.5/k)^2-\bigl(2C+\tfrac12-(\tfrac72 C+\tfrac12)h_{\min}\bigr)/k> .1
\]
with \((k,h_{\min})=(270,0),(180,.1945)\).
