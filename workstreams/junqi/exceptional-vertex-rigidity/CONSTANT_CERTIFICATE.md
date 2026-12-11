# Rational certificates for the exceptional profile

**Proved and computationally replayed.** Write \(a=\alpha_*\), \(b=1-a\), \(c=47/100\), \(k=49/100\), and \(g(d)=a^2d-ad^2/2-d^3/6\). Bounds in decimal notation below are exact rationals with the displayed decimal denominator. Run `python3 verify_constants.py` from this directory. All sign tests and endpoints use rational arithmetic. [Verifier](verify_constants.py) · [Output](verify_constants.log)

## Optimizer and curvature

Let \(r=x/(1-x)\). The restricted-optimum theorem gives \(F(x)=H(r)/(1+r)^4\), with
\[
H(r)=r/6+r^2/2+\sum_{j\ge1}c_j r^{2j+3},\qquad
c_j={\binom{2j}{j}\over 16(2j-1)4^j}
\int_0^{3/4}z^j(1+\sqrt{1-z})\,dz .
\]
For independent rational evaluation set \(s=\sqrt{1-z}\) in the radical moment and integrate the binomial expansion to obtain
\[
 \int_0^{3/4}z^j\sqrt{1-z}\,dz
 =2\sum_{i=0}^j(-1)^i\binom ji\frac{1-2^{-(2i+3)}}{2i+3}.
\]
The alternating finite sum is exact. The infinite series for \(H,H',H''\) have positive coefficients. Let \(A=3/4\); then \(c_j\le A^{j+1}/[8(j+1)]\). Since \(r<4/5\) on every evaluation interval, \(Ar^2<1/2\). Term \(j\) of each derivative of order zero, one or two is at most \(25(j+1)2^{-j}\), by \((2j+3)^2\le25(j+1)^2\). The omitted tails for all three after \(N=90\) are bounded by \(25(N+3)2^{-N}\).

Put \(D=(1+r)H'-4H\). The unique sign change of \(D\), proved by convexity of \(D/r^2\) in the restricted-optimum theorem, makes opposite rational signs at two endpoints sufficient to enclose \(a\). Direct differentiation in \(x\) gives
\[
 F''(x)=H''(r)-\frac{6H'(r)}{1+r}+\frac{12H(r)}{(1+r)^2}.
\]
Monotonicity of each positive series bounds every term throughout an interval. The enclosed results are

\[
\begin{aligned}
0.4325840424700965&< a <0.4325840424700966,\\
0.0437272942214410&< F(a)<0.0437272942214411,\\
-0.469796085887&< F''(a)<-0.469796085886,\\
-0.4887&< F''(x)<-0.4511\qquad(0.432\le x\le0.433).
\end{aligned}
\]

Because \(F'(a)=0\), Taylor's theorem gives the quantitative local split deficit
\[
 0.22555(x-a)^2\le F(a)-F(x)\le0.24435(x-a)^2
 \quad(0.432\le x\le0.433).
\]
The replay also uses this Taylor estimate to turn a value at the left split endpoint into an enclosure for \(F(a)\). [Restricted uniqueness theorem and integral](../BIPARTITE_OPTIMUM.md)

The second-order comparison requires a strict margin above \(1/500\). On the tight split interval \([l,u]\) above, let \([B_l,B_u]\) and \([q_l,q_u]\) be the replay's value and curvature enclosures. Since \(q_u<0\), substituting \(6B_l+u^2q_l/2-u/2\) below and \(6B_u+l^2q_u/2-l/2\) above yields
\[
  \frac{1}{500}<0.002115519068041
  \le 6B_*+\frac{a^2F''(a)}{2}-\frac a2
  \le 0.002115519068043 .
\]

## Uniform comparisons and the switching degree

All eleven positive margins in the replay hold on the entire interval \(0.432\le a\le0.433\). In each product of nonnegative factors, take lower endpoints for a lower bound, upper endpoints for a subtracted term, and use \(0.567\le b\le0.568\). In particular \(3b/4<k<b\), and \(k(b-k)-3a^2/16>0.00257\). On the decreasing branch of \(y(b-y)\), the threshold root \(y_0\) therefore exceeds \(k\). Its upper bound \(y_0<1/2\) follows on the same branch from \(3a^2/16-(b-1/2)/2>0.00099\). In particular a hole integral lost after \(c\) and up to \(y_0\) with integrand bounded by \(y(b-c)\) costs at most \((b-c)(1/4-c^2)/2\). The guaranteed surplus \(a(b-c)(c-a)\) exceeds this quantity throughout the same split interval: the verifier factors the positive \(b-c\) out before taking lower endpoints. The bounds involving \(b-k\) are uniform even as the true switch time varies.

With \(m=b-d\), if \(m>k\), then \(d<b-k\) and \(g(d)\le a^2d<a^2(b-k)<k^3/6<m^3/6\). The replay also proves \(kc^2/2-c^3/3>a^2(b-k)\) for the early missing-original comparison. If \(m\le k\), then \(g(c)>k^3/6\ge m^3/6\); when \(m>k\), use \(g(c)>a^2(b-k)>g(d)\). For \(d>c\) the needed comparison with \(m^3/6\) follows from the quadratic identity
\[
 P(d)=6g(d)-(b-d)^3=-3d^2+(6a^2+3b^2)d-b^3.
\]
Its second derivative is \(-6\), and the certified endpoint values \(P(c)>0.1345\), \(P(b)>0.0325\) ensure strict positivity throughout \([c,b]\). More generally \(P(0)<0<P(b)\) and \(P(d)\to-\infty\) as \(d\to+\infty\). Thus the quadratic has exactly one root on \([0,b]\); its other root exceeds \(b\). Writing \(w=6a^2+3b^2\), the switching degree is
\[
 d_0=\frac{w-\sqrt{w^2-12b^3}}6,\qquad
 0.102579550375<d_0<0.102579550376 .
\]
The enclosure comes from bisection of \(P\) with outward bounds on \(a,b\). On \([0,d_0]\) the smaller loss is \(g(d)\); on \([d_0,b]\) it is \((b-d)^3/6\). Strict concavity of \(g\), \(g(0)=0\), and \(g(b)>0\) give \(g(d)>0\) for \(0<d\le b\). Hence this smaller loss is positive throughout \((0,b)\). [Exceptional profile proof](EXCEPTIONAL_PROFILE_OPTIMIZATION.md)
