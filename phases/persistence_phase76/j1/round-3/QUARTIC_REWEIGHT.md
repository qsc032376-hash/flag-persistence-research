# J1: an exact one-block test beyond first and second variation

Let \(q=\sum_{j=0}^4 q_j\) be the limiting designated-original score of a fixed law on a fixed order, graded by the number of distinct endpoints in a chosen vertex block of mass \(e\). Reweight this block by \(u\ge0\) and normalize. This is feasible with the same old comparisons, by re-ranking time, or by cloning finite vertices. The resulting score is at least
\[
 f(u)=\frac{\sum_{j=0}^4 q_j u^j}{(1-e+eu)^4}.
\]
The cases \(u=0,\infty\) follow by limits. A necessary test for a true unrestricted optimum is \(f(u)\le q\) for all \(u\ge0\); for an actual score with \(q<C_*\) a discovered improvement gives the quantitative deficit \(C_*-q\ge f(u)-q\). No claim on \(B_*\) follows from such an improvement.

## Closed form at first-order stationarity

Assume \(\sum_j j q_j=4eq\), i.e. \(f'(1)=0\). Define
\[
 A=q(1-e)^4-q_0,\qquad
 C=q e^4-q_4,\qquad
 B=4qe(1-e)^3-q_1+2A .
\]
Then the difference, as an identity of polynomials, is
\[
 q(1-e+eu)^4-\sum_{j=0}^4 q_j u^j=(u-1)^2(A+Bu+Cu^2).
\]
Indeed the left side and derivative vanish at one, and the three indicated coefficients determine its quotient. Thus there is **no improving one-block reweighting** if and only if
\[
 A\ge0,\quad C\ge0,\quad B\ge -2\sqrt{AC}.
\]
For \(B<0\), only the rational comparisons \(A,C\ge0,\ B^2\le4AC\) are needed. By symmetry \(B=4q e^3(1-e)-q_3+2C\), so the same test constrains the three-exception grade from QUARTIC_REWEIGHT's companion GRADE_THREE_WITNESS proof. This equivalence is for reweighting the fixed actual success law; passing it for every indicated partition still does not prove global optimality.

## A fractional obstruction to a derivative-only filter

Take \(e=.1\), and normalize the five grades by \(q\):
\[
 (q_0,q_1,q_2,q_3,q_4)/q=(.6521,.3016,.04055,.0057,.00005).
\]
Their sum is one and their mean exponent is .4. The quotient coefficients divided by \(q\) are \((.004,-.002,.00005)\). Thus both endpoints are admissible and the second derivative \(f''(1)\) is strictly negative, since the quotient at one is positive. Yet \(u=3\) improves the score by the factor \(1+.0062/(1.2)^4>1.0029\). For \(q\) equal to the certified rational lower approximation to \(B_*\), all grades are inside the elementary capacity \(\binom4j e^j(1-e)^{4-j}/12\). This is an exact counterexample to the **sufficiency of projecting to derivative and endpoint tests on fractional grade data**, not an assertion that this tuple is realized by a legal original graph and chronology.

## Quantitative test without assuming stationarity

For an actual law known to lie within \(\epsilon\) of \(C_*\), simply retain all five original grade coefficients and test \(f(u)\le q+\epsilon\) at any positive rational \(u\). If the first derivative is nonzero, the quotient test above is not directly applicable; using a rational trial \(u\) remains sound. This step is local in the chosen partition but global in its reweighting parameter. It does not require knowing the numerical value of \(C_*\), and can be applied separately to any admissible partition of a fixed marked law.
