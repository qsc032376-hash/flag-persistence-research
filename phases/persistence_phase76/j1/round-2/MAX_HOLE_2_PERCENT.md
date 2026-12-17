# E6: All irregular bipartite omissions with two 2% caps

**Theorem.** In the designated-original lifetime model let a bipartite prefix have limiting cut masses $0<a\le1/2$, $b=1-a$, arbitrary relative mean cross omission $\kappa$, and maximum omission degree on each side at most $K=1/50$ of the opposite side, up to $o(1)$. Then every legal suffix satisfies
\[
q\le B_*-(ab\kappa)^2/2.
\]
For $a\ge.42$ one may replace $B_*$ by $F(a)$. No regularity, moment slab, ratio of mean to maximum, or small total defect hypothesis is needed. As usual one can discard $o(n)$ exceptional vertices. This does not cover the full macro problem.

Use the normalized side notation $x,y,U=1-x,V=1-y,P=UV$, live cross fraction $\ell$, and $dT=a^2x\,dx+b^2y\,dy$ of MACRO_BIREGULAR.md. Denote current unfilled cross fraction by $M$ and dead original fraction by $W=1-\kappa-\ell$. The exact comparison, ignoring vanishing collision errors, is
\[
q=F(a)-(ab\kappa)^2/2 +ab\left[\int(\ell-P)dT-I-ab\int W\,d(-M)\right].
\]
Here $I=[F(a)-(ab)^2/2]/(ab)-\int P\,dT\ge0$ is the order loss. Every active row has at most $K$ live fraction by choosing an internal neighbor; it originally had at least $1-K$. Thus $W\ge .96\max(x,y)$. We pay errors of form $c M$ by charging each hole $\int c\,dT$ only until it is filled, comparing with $abW$ at that fill. All bounds hold on finite states, with the usual $O(1/n)$ rounding of radii and normalized pair counts in the integrated results.

## Central region: a weighted missing-incidence estimate

Write $R=x+t$ for active A fraction. Let $L$ be all live cross fraction incident to active A, $M_R$ the current holes there. If $R>0$,
\[
 L\le 2Kt+\sqrt{2t/R}\,M_R,\qquad M_R\le K R.
\]
Indeed multiply each active row's live degree by $R$ and split it using its internal degree $d$ and slack $R-d$. The slack part is at most $K(R^2-x^2)$. At a column with $m$ missing active rows, its active live set has size $l\le\sqrt{R^2-x^2}$ since the set is independent inside A. Each such row has internal degree at most $m$, bounding the degree part by $\sqrt{R^2-x^2}\,M_R$. This proves the claim. Consequently for $\lambda>2K$, completing the square gives
\[
 L-\lambda t\le\min\{1,K/[2(\lambda-2K)]\}\, M .
\]
At equality $\lambda=2K$ the bound with multiplier 1 remains true using $\sqrt{R^2-x^2}\le R$. Use $s,L_B$ analogously on B. We have
$\ell-P\le L+L_B-Vt-Us+ts$.

Suppose $U,V\ge.05$. From the activity estimate in MACRO_BIREGULAR.md, $L\le2Kt$ for $x\ge.06$, improving to $1.1Kt$ for $x\ge.5$, and likewise for B. When both radii are at least $.06$, $\ell\le P$ by the bilinear corner test: $.04(1/U+1/V)\le.88$ if one slack is at least $.5$, else $.022(1/U+1/V)\le.88$. If $x<.06\le y$, use $.8Vt+.2Us\le Vt+Us-ts$, so B is paid and A needs multiplier $f(V)=\min(1,.0125/(V-.05))$, with $f(.05)=1$. Swap sides for the symmetric case. If both radii are below $.06$, use equal halves and the combined multiplier is at most $2K/(.94-4K)<.05$.

The whole central charge per hole is at most
\[
(a^2+b^2)[.06^2/2+\int_{.05}^1 f(z)\,dz]<.07(a^2+b^2).
\]
Indeed at an A event the multiplier is at most $\mathbf1_{x<.06}+f(U)$, similarly at a B event. For $a\ge.40$ this fits the fill debit when $\max(x,y)\ge.25$. For earlier fills the entire multiplier was at most 1 and the charge is at most $.52\max(x,y)^2/2$, also sufficient.

## Tail: late payments and priority inversions

Once one radius, say $y$, exceeds $.95$ and $x\ge.5$, trim each side to its lowest-internal-degree fraction $U,V$, respectively. At a column with current omission $m$, the fraction $p$ of A with internal degree greater than $m$ supports no live originals there. The live mass outside the A trim at this column is at most $(x-p)_+$. Since $x^2\le p^2+2m(1-p)$, this is at most
\[
 g(x)m,\qquad g(x)=2(1-\sqrt{x^2-.04})/(x+\sqrt{x^2-.04}).
\]
Use the symmetric trim for B; the intersection rectangle has area $P$. Thus $\ell-P\le[g(.5)+g(.95)]M\le1.22M$. The paid tail is monotone once entered. Its remaining time is at most $.375b^2+.05a^2$ regardless of orientation, so combined charges are at most
$.07(.52)+1.22(.375\cdot.36+.05\cdot.16)<.24(.96)(.95)$,
covered by each tail fill for $a\ge.40$.

There remains only a premature tail with $y>.95,x<.5$ or its reverse, not both. By the single-tail estimate of MACRO_BIREGULAR.md, $\ell-P\le KR(x)$, where here $R(x)$ denotes that note's root envelope, $\max R\le\sqrt{2K}$ and $\int xR(x)\,dx=K/2+2K^3/3$ on $[0,1]$. Its entire unpaid contribution for $a\ge.40$ is at most
\[
(a^2+b^2)\max\{K^2/2+2K^4/3,\ .05 K\sqrt{2K}\}<.000105.
\]

For $a\ge.42$ this is covered by $I$. Indeed $\int P\,dT$ is the double integral choosing the priority of whichever increment comes first, $a^2x(1-x)$ or $b^2y(1-y)$. Pool $z(1-z)$ to $3/16$ through $.75$, unchanged thereafter. This can only increase any order's integral by prefix dominance (for each fixed opposite increment, the earlier increments form a prefix). Merging by descending pooled priority realizes the pooled maximum exactly, since it never splits either initial pool. Premature entry reverses the priorities throughout $x\in[.5,.75]$, $y\in[.9,.95]$ or the reflected rectangle. The integrated inversion cost is at least
\[
\tfrac14\int_{.9}^{.95}[(.42)^2(3/16)-(.58)^2y(1-y)]\,dy>.000122.
\]
This proves the stronger $F(a)$ bound.

For $.40\le a<.42$ use $F(a)\le F(.42)<.043694$ by restricted monotonicity and the pooled majorant; adding $.000105/4$ stays below $B_*$. For $a<.40$ retain the square loss and use the earlier integrated excess $1.203 K^2(a^2+b^2)$ from MACRO_BIREGULAR.md. Since $F(.40)<.043476$, even adding $1.203K^2/4$ suffices. The rational replay computes both pooled majorants using left rectangles over the decreasing pooled priorities.

## Nonbipartite corollary from the same cut moments

Take any cut of a triangle-free prefix with \(a\in[.4,.5]\), cross original mass \(c=ab(1-\kappa)\), \(0<\kappa\le.01\), and \(Q-c^2/(ab)\le 6\cdot10^{-7}\kappa^2\). The second moment \(Q_{\rm cross}\) of the actual cross degrees is at most \(Q\). Its within-side variance is \(Q_{\rm cross}-c^2/(ab)\). Delete vertices whose relative cross omission exceeds \(.019\). Their cross degrees differ by at least \(.4(.019-.01)\) from their block means, so their mass \(e\) satisfies
\[
e\le 6\cdot10^{-7}\kappa^2/[.4(.009)]^2\le .05\kappa^2.
\]
The same conclusion below holds if \(e\le.05\kappa^2\) is supplied directly as an omission-tail hypothesis. Within each retained side no original pair is possible: its endpoints would share an original neighbour in the retained opposite side, since each misses at most .019 of that original side and at most \(e\) was deleted. Each retained relative omission is at most \(.019/(1-e/.4)<.02\). The remaining whole-unit missing mass is at least \(ab\kappa-be\ge .239\kappa\).

The new theorem controls the retained core. The original/event pairs involving a deleted vertex contribute at most \([1-(1-e)^4]/8\), so in whole units
\[
q\le B_*-\tfrac12(.239\kappa)^2+[1-(1-e)^4](1/8-B_*)
\le B_*-.012\kappa^2.
\]
This is a moment certificate for genuinely nonbipartite inputs, not a hypothesis that the original graph already has a bipartition.
