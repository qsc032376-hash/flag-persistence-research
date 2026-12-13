# Keeping the mixed quadratic term: small support holes, arbitrary weighted degrees

In unordered units let $W$ have bipartite support $S$ at $.42\le a\le.47$, $b=1-a$. Let $k$ be the missing cross fraction of $S$, $\delta$ the additional cross fraction missing from $W$ within $S$, and $\kappa=k+\delta$, $D=ab\kappa$. Assume **only the support** has two relative missing-degree caps $.02$, and $\delta\le.02$. Then
$$
 V_W\le F(a)-D^2/2-\frac{D^3}{6a^2}
       +.00134\,ab\,k\delta^2\,1_{k<.05\delta}
 \ \le F(a)-D^2/2-.998\frac{D^3}{6a^2}.                  \tag{1}
$$
In particular this keeps the mixed quadratic term $(ab)^2k\delta$ absent from separately adding square penalties. It does not require any cap on weighted missing degrees. All approximating sequences satisfy the limiting upper bound. We use the same inputs and bracket units as SHARP_CUBIC_PROFILE.md.

**Proof.** Use the support theorem: first complete $S$, then take its complement order. The $k$-mass of cross fills **outside** $S$ may still interleave arbitrarily. The live mass $\ell$ is weighted by $W$; $W_d=1-\kappa-\ell$ counts weighted original deaths. Exactly as before, by crediting all cross fills initially with the full prefix mass and debiting their actual dead fraction,
$$
 V_W=F(a)-D^2/2+ab\left[\int(\ell-P)dT-I-ab\int W_d\,d(-M)\right]
$$
at the optimizing order, where $M$ is now the remaining cross-hole fraction outside $S$. All internal upper charge rates for $S$ from MAX_HOLE_2_PERCENT.md still apply since $\ell\le\ell_S$. The available debit is now $W_d\ge(.96m-\delta)_+$, $m=\max(x,y)$, since at most $\delta$ dead mass was removed from $S$. The support comparison can equally be applied to large samples: assign $W$-weights within the sampled support, and use actual indicator support for witnesses. The bounded disjoint-pair comparison of the support theorem lower-approximates the integral by these sampled scores; uniform degree concentration gives the support caps up to $o(1)$. Equivalently independently sample the W-original indicators inside S, then fill S and apply the same inequalities on the resulting binary pairs.

Assume $\kappa>0$. Set $R'=\max(\kappa,1.05\delta)\le.04$, and let $x_0$ be the A radius at the **end** of $y\le R'$, clipped at $.5$. On B increments $y\le\kappa$, retain $\kappa-y-x_0$ as an additional loss beside the old nonnegative upper charge. In fact for $x\le.5$ we need **no charge** on these increments: $\ell\le1-\kappa$, hence $\ell-P\le y-\kappa+x$. For larger $x$ the retained loss is nonpositive anyway, so keep the old upper estimate. On A increments with $m\le R'$ likewise use no charge, taking $\ell-P\le x+y\le2R'$. The total cost of the error terms is at most
$$
 (b^2\kappa^2/2+a^2(R')^2)x_0.
$$
For A this uses $\int_0^{\min(x_0,R')}2R'x\,dx\le(R')^2x_0$. The inversion rectangle $[0,x_0]\times[R',.75]$, worth at least $.71(3/16)(.06)x_0$ and disjoint from both old premature-tail rectangles, strictly covers the cost. The B loss integrated without the error is $b^2\kappa^3/6$.

We check the other charges on each individual fill at radius maximum $m$:

* $m\ge.95$: even including the paid tail, the old cost is at most $.07(.52)+1.22(.375\cdot.36+.05\cdot.16)<.24(.96\cdot.95-.02)$.
* $.25\le m<.95$: central cost $.07(.52)<.24(.96\cdot.25-.02)$.
* $.06\le m<.25$: instantaneous rate at most 1 gives at most $.52m^2/2\le .24(.96-.02/.06)m$.
* $m<.06$ and $m\ge1.05\delta$: both radii below $.06$ give the old rate at most $.05$, and $.05(.52)m^2/2\le.24(.96-1/1.05)m$.
* Otherwise no charge remains unless $\kappa<m<1.05\delta$, hence $k<.05\delta$. The only possible cost is for B increments from $\kappa$ to $1.05\delta$, since A incurs no charge for $m\le R'$:
$$
 .05\cdot.36\big((1.05)^2-1\big)\delta^2/2<.00134\delta^2.
$$
Multiplying by at most $k$ fills gives the first assertion. Finally $.00134(.05)\cdot6<.002(.5)^2$ and $b\ge .5$ give the second. The indicator $k<.05\delta$ at its boundary is harmless: the actual extra error is bounded by $.05(.36)k((1.05\delta)^2-\kappa^2)_+/2$, continuous there. This is a sufficient upper, not a claim of sharpness for mixed supports.
