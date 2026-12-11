# Effective split curvature and augmented-mass Taylor bounds

Let $a\in[0,1/2]$ be the smaller-side proportion of a complete bipartite prefix. Let $F(a)$ be its optimal asymptotic persistence coefficient, $a_*$ its maximizing split, and $B_*=F(a_*)$. The following bounds concern this restricted profile. All decimal endpoints are rationals. [Definition and derivation of the profile](../BIPARTITE_OPTIMUM.md)

**Theorem 1 (sharp split loss).** On any closed nondegenerate subinterval of $[0,1/2]$, the best constant $k$ in $F(a)\le B_*-k(a-a_*)^2$ is the smaller of the two endpoint values of the gap quotient, extended at $a_*$ by $-F''(a_*)/2$. On the whole smaller-side domain it equals

$$
 k_{\rm global}=\frac{B_*-1051/24576}{(1/2-a_*)^2}
 \in[0.2116641387464,0.2116641387465].
$$

Thus $k=1/5$ works on the whole domain. For a local radius $h_0=1/1000$, one can take $k_0=0.2346454720616$ in the gap inequality or $0.4682744263499$ as a uniform lower bound on $-F''$ itself. The two constants measure distinct quantities.

| Split domain | Certified lower bound for $-F''$ | Best gap coefficient, rounded down to 12 places | Uniform upper bound for $\lvert F'''\rvert/6$ |
|---|---:|---:|---:|
| $[0.432,0.433]$ | $0.4691661694459$ | $0.234793235887$ | $0.2532579919229$ |
| $\lvert a-a_*\rvert\le1/2000$ | $0.4690383748480$ | $0.234772016591$ | $0.2536072350373$ |
| $\lvert a-a_*\rvert\le1/1000$ | $0.4682744263499$ | $0.234645472061$ | $0.2556944732198$ |
| $\lvert a-a_*\rvert\le1/100$ | $0.4533969830041$ | $0.232276170063$ | $0.2963532431745$ |
| $\lvert a-a_*\rvert\le1/32$ | $0.4079431110933$ | $0.225913194784$ | $0.4269451857937$ |

Writing $K=-F''(a_*)\in[0.4697960858862,0.4697960858863]$, the last column bounds $|B_*-F(a)-K(a-a_*)^2/2|/|a-a_*|^3$ by Taylor's theorem.

## The fourth derivative and the endpoint principle

Put $z=1-a$, $r=a/z$, $A=3/4$ and $I(r)=\int_0^A(1+\sqrt{1-u})(1-\sqrt{1-r^2u})\,du$. The integral formula for the restricted profile gives

$$
 F(a)=z^4H(r),\qquad H(r)=r/6+r^2/2+r^3 I(r)/16.
$$

Expand $1-\sqrt{1-u}=\sum_{k\ge1}b_ku^k$ and put $c_k=(b_k/16)\int_0^A u^k(1+\sqrt{1-u})\,du$. These coefficients satisfy $0<c_k\le A^{k+1}/[8(k+1)]$. In the split coordinate the resulting expansion is

$$
 F(a)=a/6-a^3/2+a^4/3+
 \sum_{k\ge1}c_k a^{2k+3}(1-a)^{1-2k}.                       \tag{1}
$$

Each correction in (1) is a product of two functions with nonnegative derivatives of every order on $[0,1/2]$. Termwise differentiation to any fixed order is valid. For example, in $r$ each derivative of the series for $H$ has a polynomial times geometric majorant uniform up to $r=1$. Composition with $a/(1-a)$ and multiplication by $(1-a)^4$ preserve convergence of the derivatives. Consequently $F''''\ge8$ throughout and $F'''\ge-3+8a$. In particular $F'''$ increases and $F''$ increases on $[3/8,1/2]$. All endpoint derivatives at $1/2$ are from the smaller-side domain.

These facts give a short proof of uniqueness. Direct substitution gives $F''(0)=0$. If $H_j$ denotes the $j$th $r$ derivative, then $F''=H_2-6zH_1+12z^2H$. At $a=1/2$, substitution of $H$ gives $F''(1/2)=-1/2+[3I'(1)+I''(1)]/16$. With $v=\sqrt{1-u}$, the last numerator is

$$
 \int_{1/2}^1 (4+4v-6v^2-6v^3+2v^{-2}+2v^{-1})\,dv
 =75/32+2\log 2.
$$

Hence $F''(1/2)=-181/512+(\log 2)/8<-1/4$, since the chord bound on $1/v$ over $[1,2]$ gives $\log 2<3/4$. Strict convexity of $F''$ puts it below its endpoint chord, so $F''(a)<0$ for $0<a\le1/2$. The opposite signs $F'(0)=1/6$ and $F'(1/2-)=-27/1024$ give a unique maximum. The latter endpoint follows from integrating the plateau of the balanced profile as in the linked derivation, or from the directed endpoint test below. [Balanced endpoint calculation](../BIPARTITE_OPTIMUM.md)

Let $h=a-a_*$. Taylor's integral formula gives a smooth extension of the quotient

$$
 R(h)=\frac{B_*-F(a_*+h)}{h^2}
     =-\int_0^1 (1-s)F''(a_*+s h)\,ds.
$$

Twice differentiating under the integral gives $R''(h)\le -8\int_0^1 (1-s)s^2\,ds=-2/3$. A concave function takes its minimum over a compact interval at an endpoint. This proves the sharpness claim, including intervals ending at $a_*$ by continuity. On $[0,1/2]$ the left endpoint quotient lies in $[0.2336746576814,0.2336746576815]$. The balanced endpoint gives the smaller interval in Theorem 1. On all tabulated local intervals $F'''>0$, so $R'(h)<0$ and the right endpoint realizes the minimum.

## Sharp global bound in the prescribed-size edit

For a biclique prefix, let $D_*$ be its least unordered edit to a biclique whose smaller side has mass $a_*$. Then

$$
 B_*-F(a)\ge \frac K2 D_*^2\qquad(0\le a\le1/2).                     \tag{E}
$$

The constant $K/2$ is sharp. At every $a\ne a_*$ the inequality is strict.

To see the exact edit, if two chosen sides differ on a set of mass $x$, their cuts disagree precisely on the unordered pairs from that set to its complement. The edit is $x(1-x)$. Set $h=a-a_*$. Both $x$ and $1-x$ are at least $|h|$, the latter because comparing to the complementary side yields the mass difference $1-a-a_*\ge |h|$. Nesting the smaller of the two chosen sets inside the other realizes $x=|h|$. Therefore $D_*=|h|(1-|h|)$.

On each of the half-intervals separated by $h=0$, subtract the convex quadratic $K(1-|h|)^2/2$ from the strictly concave $R(h)$. The difference vanishes at zero, and its values at $a=0$ and $a=1/2$ exceed $0.1580466796820$ and $0.0073702580004$, respectively, by the rational endpoint computation. Concavity proves (E). Sharpness follows by taking either one-sided limit at zero. The normalized finite-to-continuum edit uses unordered pairs with no factor of two. The proof applies to exact biclique prefixes of every limiting aspect.

## Adding mass to the larger side

**Theorem 2 (uniform cubic remainder).** Fix $0\le a\le1/2$ in core units, and add mass $t\ge0$ to the larger side. Define $G(a,t)=(1+t)^4F(a/(1+t))$ and its degree-two Taylor polynomial in $t$ by

$$
 P_2(a,t)=F(a)+(4F-aF')t+\tfrac12(12F-6aF'+a^2F'')t^2,
$$

with all derivatives on the right evaluated at $a$. Then

$$
 \frac{a}{6}\left(\frac38\log 2-\frac1{16}\right)t^3
 \ \le\ G(a,t)-P_2(a,t)\ \le\ \frac a6 t^3 .             \tag{2}
$$

In particular $a t^3/48$ is a rational lower bound. The upper multiplier $1/6$ is sharp uniformly in $t$ for each $a>0$. The lower multiplier of $at^3$ is sharp when both $a$ and $t$ vary. On $0.432\le a\le0.433$ and $0\le t\le1/100$ the tighter two-sided bound is

$$
 0.0664851151477\,t^3\le G(a,t)-P_2(a,t)\le0.0673482331595\,t^3.
$$

*Proof.* With $w=1-a+t$ and $s=a/w$, homogeneity gives $G=w^4H(s)$. Three derivatives leave the cubic term $a$ and a positive series subtracted from it,

$$
 \partial_t^3G=a[1-L(s)],\qquad
 L(s)=\sum_{k\ge1} c_k(2k-1)(2k)(2k+1)s^{2k+2}.
$$

The series increases from $L(0)=0$ to $L(1)$. For an exact endpoint, the integral excess in $G$ is $a^3w I(a/w)/16$, so $16L(s)=3s^4 I''(s)+s^5 I'''(s)$. The denominator in each differentiated integrand is bounded away from zero because $u\le3/4$. At $s=1$, put $v=\sqrt{1-u}$. This yields

$$
 \begin{aligned}
 16L(1)&=3\int_0^{3/4} (1+v)
 \left(\frac{u}{v}+\frac{2u^2}{v^3}+\frac{u^3}{v^5}\right)\,du\\
 &=6\int_{1/2}^{1}(1+v)(v^{-4}-v^{-2})\,dv=17-6\log 2 .
 \end{aligned}
$$

The second equality uses $v^2+u=1$. Integrate the bounds $a[1-L(1)]\le\partial_t^3G\le a$ with kernel $(t-s)^2/2$ over $0\le s\le t$ to obtain (2). The rational lower bound follows from $\log 2>1/2$. For fixed $a>0$, $G(a,t)/t^3\to a/6$ as $t\to\infty$, and $P_2/t^3\to0$. At $a=1/2$ and $t\downarrow0$ the lower multiplier is attained in the limit. For the local rectangle, bound $L$ between its values at $s_{\min}=0.432/(1-0.432+0.01)$ and $s_{\max}=0.433/(1-0.433)$. Interval multiplication by $a$ gives the stated enclosure after division by six. This argument covers every split and time in the rectangle.

## Replaying the rational bounds

Run `python3 verify_curvature.py` in this directory. The script recomputes the JSON certificate and tests equality with the archived output. Use `--write` to regenerate it. It uses standard-library rational and integer arithmetic. [Verifier](verify_curvature.py) · [Certificate](curvature_certificate.json)

For completeness, the verifier uses $V_0=7/12$ and $V_k=(kV_{k-1}-A^k/8)/(k+3/2)$ for $V_k=\int_0^A u^k\sqrt{1-u}\,du$, obtained by integrating the derivative of $u^k(1-u)^{3/2}$. Together with $b_1=1/2$ and $b_{k+1}=b_k(2k-1)/(2k+2)$ this gives $c_k=b_k[A^{k+1}/(k+1)+V_k]/16$. The code evaluates derivatives of $H$ through order four and the loss $L$. Each term of each series at $0\le r\le1$ is at most $(81/8)(k+1)^3A^{k+1}$, since every derivative multiplier is at most $[3(k+1)]^4$. The ratio of successive majorants for $k\ge N+1$ is at most $v=A[(N+3)/(N+2)]^3$. At $N=512$ their entire tail is at most $(81/8)(N+2)^3 A^{N+2}/(1-v)<10^{-53}$. Retained coefficients are enclosed on the integer grid $10^{-65}$ with outward floor and ceiling, and every Horner step rounds outward. No floating-point comparisons enter.

The derivative test bisects $r\in[0,1]$ for 140 steps on the sign of $(1+r)H'-4H$ and requires strict, sign-definite interval bounds at each decision. The resulting optimizer and value enclosures are

$$
\begin{aligned}
0.43258404247009658878987310731024&\le a_*\le0.43258404247009658878987310731025,\\
0.04372729422144104836678689347323&\le B_*\le0.04372729422144104836678689347324.
\end{aligned}
$$

The verifier bounds each $H$ derivative on an interval by monotonicity of its positive series. It uses $F'=z^2H_1-4z^3H$ and successive differentiations, including $F'''=H_3/z^2-6H_2/z+18H_1-24zH$. The proved monotonicities of $F'''$, and locally $F''$, convert these endpoint enclosures to whole-interval bounds. Evaluation of both endpoint quotients uses interval arithmetic also when the endpoints themselves depend on $a_*$. The mass calculation additionally checks its third derivative against the independent chain-rule expression $24F-18aF'+6a^2F''-a^3F'''$ at four splits.
