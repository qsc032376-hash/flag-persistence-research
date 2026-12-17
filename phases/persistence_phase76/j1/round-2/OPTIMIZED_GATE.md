# J1 — Optimized constants for the superlinear gate

In the notation of SUPERLINEAR_GATE.md one has, on the same unrestricted designated-prefix domain,
$$
 q\le B_*-.1s^2+7500\sigma^{8/7}.                                  \tag{A}
$$
Consequently $\sigma\le 2\cdot10^{-5}s^{7/4}$ gives $q\le B_*-.068s^2$. It suffices that $s\ge\rho$ and $\sigma\le2\cdot10^{-5}\rho^{7/4}$ to obtain the gap $.068\rho^2$. The cutoff is larger than $\rho^2/1000$ precisely when $0<\rho<1.6\cdot10^{-7}$. For $q\ge B_*-\epsilon$ we have $s^2\le10\epsilon+75000\sigma^{8/7}$. This note supersedes the constants only; the companion's definitions, analytic inputs and caveats apply.

**Weighted heavy-rank projection.** We improve (3) by replacing 70 with 15. Write $r=R^{1/8}$. If $r\ge1/40$, use $J\le1/2$ (the contact component is at most $ab$ and original-to-ordinary suffix credit is at most $.568(.26+D)$, with $D\le.02ab$), and $4F(a)-aF'(a)+|F'(a)|\ge4F(a)\ge 2(ab)^2$. For $ab\ge.432\cdot.567$ this last lower bound alone is a little short of $.125$, but just the pure growth of the larger side adds $ab^3/6$ to $(ab)^2/2$, so $4F(a)>.125$.

For $r<1/40$, take $\eta=5\sqrt R$. The corner rectangle gives $\sup K\le (2\cdot.568\cdot15)^{1/3}R^{1/6}\le .76r$. The polar comparison yields
$$
 \int(|x-x_*|+|y-y_*|)ds'\le\sqrt{2(a^2+b^2)}T\le1.02 T.
$$
If $x_*>0$, $d_A\le |x-x_*|+2a\eta/x_*$: the function $z\mapsto\min(z,2a\eta/z)$, extended by zero, is 1-Lipschitz and dominates $d_A$ at $z=x$. When $x_*=0$ the first term suffices. The reciprocal-radius integrals in the companion now give $\int(d_A+d_B)ds'\le1.02 T+3\eta\le30.3\sqrt R$. In the light product each unit of deficit costs at most $.568$, not one, since both side masses are at most $.568$. Hence the right side of (4) is at most $(1+.568\cdot30.3+80/5)\sqrt R<35\sqrt R$. Similarly the product of actual advances changes by at most $.568(|x-x_*|+|y-y_*|)$ upon passing to ideal ranks. Thus the ideal product integrates to at most $79\sqrt R$, allowing $\xi=7.2r$. Also $\int g_A^2 ds'\le (20\cdot35+11\cdot15)\sqrt R=865\sqrt R$ and likewise on the other side.

The clock has length at most $.26$, so the heavy-live integral is at most
$$
 [\sqrt2\,(.26)^{3/4}865^{1/4}+.26\sqrt{10}/40]r<2.83r.
$$
The ideal-active nonheavy mass costs at most $.26(.76+\sqrt{10}/40)r<.22r$. Contact-slot passage from $L$ to $L_*$ costs at most $\sup K$ since $a+b=1$. The original demotion term in $r$ costs at most $.26\cdot2\xi$. Together the $r$-coefficient is bounded by $7.2+.76+.26\cdot14.4+2.83+.22<15$; the unchanged $8\sqrt D$ suffices for the rest.

**Economical cut.** For $\sigma\ge10^{-11}$, the original $40\sigma$ error suffices. Otherwise take a neighborhood cut of cross omissions $d$ and internal mass $i$ with $d+.01i\le2.01\sigma$, by the two expectations $2\sigma,\sigma$ in e6-joint/LINEAR. Then $s\le x_0+204\sigma$, and the score is at most $B_*-.2x_0^2+127\sigma$ by that same cut comparison. Thus $x_0\ge.00035$ is covered directly. Else both side masses are at least .432. Delete vertices missing more than .01999 of their opposite side. The crude sum gives $e\le500\sigma$. An omission is counted twice only when both endpoints are deleted, so
$$
 .01999\cdot .432 e\le d+e^2/4\le2.01\sigma+(500\sigma)^2/4,
 \qquad e\le233\sigma .
$$
As in the companion the remaining core is bipartite with both caps at most .02, $a\in[.432,.433]$, $t\le234\sigma$, $D\le4\sigma$, $s\le z+450\sigma$. The last comparison there now gives
$$
 q\le B_*-.1s^2+.3(450\sigma)^2+6(234\sigma)^2+
       7(15\cdot234\sigma/8)^{8/7}+16\cdot234\sigma^{3/2}.
$$
This implies (A) by the rational replay.
