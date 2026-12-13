# J1 · A finite-width mixed-moment obstruction on the high-density side

All assertions are about limiting designated-original scores with arbitrary legal suffixes. The unrestricted supremum is $C_*$, not assumed equal to the complete-biclique optimum $B_*$. Let $a=\alpha_*$, $b=1-a$, $h_*=ab$, $h=$ unordered triangle-free original mass, $\sigma=h-\int f^2$, $s=D_*$ the actual prescribed edit at $a$, and
$$
Y_+=\frac{1-\sigma/h+\sqrt{(1-\sigma/h)^2-4h}}2,\qquad
E=h+h_*-2aY_+,\qquad \delta=E-s.
$$
Suppose $s>0$, $h\ge h_*$ and $h-h_*+\sigma\le.0015$. Then:
* If $\delta\le.005s$, every score satisfies $q<C_*-.001s^2$.
* If $\delta\le.0037s$, every score satisfies $q<C_*-.005s^2$.

In particular any $q\ge C_*-.001s^2$ in this entire density wedge requires $s<E/1.005$. Compared to the earlier $h=h_*$ test at slack $10^{-6}s$, this enlarges the relative slack by 5000 and strengthens the guaranteed gap by 100. This is not an absolute exclusion below $B_*$.

Inputs from the prior J1 package: EXACT_MOMENT_ENVELOPE.md and MOMENT_FACE_STABILITY.md for the cut/slack inequalities, LINEAR_CORE.md for the lifted competitor, retained 2% estimate and split-realignment bound (hence its stated external split-curvature input). The improvement is direct asymmetric trimming of the moment slacks, rather than editing twice to match a rigid comparator.

## 1. Small slacks and asymmetric trimming

The moment proof gives a maximum cut of masses $p\le r$, $a\le p<.473$, internal mass $i$. In the $p$ part take the top $a$ mass of rows $T$ by crossing degree $g$, remaining rows $U$ of mass $l<.041$, average top degree $Y$, and top/tail column degrees $d_T,d_U$. We have $Y_+\le Y\le Y_++\delta/(2a)$, $Y\le r\le b$, top range width at most $b-a+.078\le.214$, and $g\le Y$ on $U$. Let $Q_T$ sum row and column degree squares on the top block. Define $A=aY(a+Y)-Q_T$, $C=2\int(a-d_T)d_U$, and use the tail slack $B$ of MOMENT_FACE_STABILITY. Then
$$
 A+B+C+.075i\le h[Y+h/Y-Y_+-h/Y_+]\le .069\delta,\qquad
 B\ge(1-l/Y)\int_U g(Y-g).
$$
The small coefficient uses $h\le .247$ and derivative $1-h/Y^2\le 1-a/b$. Also $Y_+>.534$ because $(1-\sigma/h)^2-4h\ge .134^2-2(.0015)/.245$. Thus $s\le E<.031$. Finally
$$
 e_0=\sigma/h\le (b-Y_+)(1-a/Y_+)\le .28 E:
$$
indeed $e_0=1-Y_+-h/Y_+$ and $(1-a/b)/(2a)<.28$.

Take columns $J=\{d_T\ge.81a\}$ and rows $X=T\cup\{u\in U:g(u)\ge.8Y\}$. Put $N=\int_J(a-d_T)$, $N'=\int_{J^c}d_T$. Cauchy is not needed: writing $D=\int d_T(a-d_T)$, we have $A=D-\int_T(g-Y)^2$, whereas $D\ge\tfrac12\iint_{T^2}|g-g'|$ by the minimum-overlap upper bound. Thus $A\ge(1-.214/a)D$. Consequently
$$
 N\le A/[.81(a-.214)],\qquad N'\le A/[.19(a-.214)],\quad
 |J|=Y+(N-N')/a.
$$
The missing area $M$ within $X\times J$ is bounded by
$$
 M\le (1+l/a)N+\frac{B}{.8(Y-l)}+\frac{C}{.38a}
 \le6.3(A+B+C)\le.435\delta .
$$
Here the tail pays $Y-g$ on active rows, plus the positive increment $|J|-Y$ times at most $l$, and its actual edges outside $J$, where $a-d_T>.19a$. On the omitted tail, the original mass $L_0$ is at most $B/[.2(Y-l)]$. Hence $|X|\ge(h-i-L_0)/Y$. The total mass initially excluded is
$$
 1-|X|-|J|\le e_0+\delta/(2a)+i/Y+L_0/Y+N'/a\le e_0+5.2\delta,
$$
by $|(Y+h/Y)-(Y_++h/Y_+)|\le\delta/(2a)$ and the joint slack estimate. In particular $|X|\ge a$, $|J|>.53$, $|X|\le p<.473$.

Now successively delete any remaining vertex missing more than 2% of its current opposite side. As long as both masses are at least .42, each unit of deleted mass consumes more than .0084 units of original holes. No pair is charged twice. Thus the additional deletion costs at most $52\delta$, less than $.009$ even at the larger slack. The bound bootstraps because $a>.432$. One can perform this in finite blow-ups with a last-cell error tending to zero; equivalently remove sufficiently small one-side batches. The pieces left are independent by the common-neighbor test. Their normalized smaller side is at least .42. The total removed mass satisfies
$$
 e\le .28s+57.48\delta\le ks<.02
$$
where $k=.57$ or $.50$ respectively.

## 2. Competitor contradiction

For clarity, take $\lambda=.15$ or $.25$ respectively, $c=1-e$, $x=$ absolute deviation of the normalized retained small side from $a$, $m=$ retained missing mass in whole units, $R=$ original mass touching removed vertices. The lifted comparison of LINEAR_CORE with $T_\lambda(e)\le 6(1+\lambda)e^2<c^4$ gives
$$
 c^4x^2/5+m^2/2+(1+\lambda)R^2/2
 \le 6(1+\lambda)B_*e^2+(1+1/\lambda)(C_*-q).
$$
If removed vertices can be assigned to extend the split to $a,b$, then $s\le m+R+.568e$. Otherwise realignment gives $s\le m+R+(1-e^2)x$. Assuming $C_*-q\le \eta s^2$ with $\eta=.001$ or $.005$, set $U=6(1+\lambda).043728 k^2+(1+1/\lambda)\eta$. Cauchy implies respectively
$$
 (1-.568k)^2\le(2+2/(1+\lambda))U,\qquad
 1\le[5(1.02/.98)^2+2+2/(1+\lambda)]U .
$$
Both alternatives contradict the exact rational margins for each triple. No optimization over $C_*$ or numerical guess about the witnesses enters the argument.

Run verify_moment_wedge.py for the new rational margins. The analytic inputs are not machine-verified by this checker.
