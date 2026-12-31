# M27 · Converting fitted-degree error to a chronological saving

**OPEN as a whole.** Use [focused 3](../../e6-chain/ledger.csv) with the [full canonical conditions](../../e6-final/domain/README.md), including $x\in[15/32,1/2]$, $y=1-x$, $p=x$ or $y$, $D\in[1/64,1/32]$, $I=h+D-xy$ and $P_{\rm chart}=\kappa_{\rm chart}=0$. Keep the [common Focus rectangle and tests](FOCUS1_ROUND5.md) and the [two-projection tests](../round-4/FOCUS3_ROUND4.md). We use the target direction on its own below. Any existing lower bound on its residual such as $R>.0000195$ is **not** subtracted again.

Let $a=\alpha_*$, $z=a(1-a)$, $s=D_*$ and $s_0=(1-4a)h+z$. Put
$$
 R=V-(s_0-s)_+^2/(4z),\qquad e=|\{f<.43925\}|.
$$
The following sufficient condition holds across all three Focus charts:
$$
 R\le.00005,\quad e\le.00115
 \quad\Longrightarrow\quad V_W\le.043725167873 .
$$
There is no restriction on the amount of the residual attributable to pivot mismatch. The assertion covers the intersection with the known strict lower on $R$ whenever realized. The larger-tail alternative in [M26](FOCUS1_ROUND5.md) works without a residual upper if the discarded edge mass is large enough.

Indeed the target projection in [joint tails](LOW_TAILS.md) gives $f=2h+\lambda(1_A-a)+Y$ with $\|Y\|^2\le R$ and $\lambda\le\sqrt{V/z}$. Here $A$ is a prescribed-size optimal target, allowed on a fractional pullback. Positivity of $\lambda$ follows already from $V>R$ and $\lambda\ge (s_0-s)/(2z)$. The fitted value on both sides is at least $2L-a\sqrt{.0019592124/z}>.441$. Thus the original mass $P$ touching the discarded set satisfies $P\ge.441e-\sqrt{Re}-e^2/4$, counting its internal mass once by Mantel. For $0\le e\le.00115$,
$$
 H-.441e+\sqrt{.00005e}+e^2/4-H_0(1-e)^2\le0
$$
since the left side increases ($2H_0>.441$, $H_0<1/4$) and is strictly negative at the upper endpoint. The [checker](global5.py) uses an upper integer square root for this test. Apply [M26 (1)](FOCUS1_ROUND5.md). The intermediate condition on normalized density is the link to chronology. A positive residual by itself gives no score debit.

For a realized high-residual test take the [same cyclic bands](FOCUS1_ROUND5.md#nonempty-enlarged-range) with $p=.529$ and recompute $u$ by the same formula. Then $D=42897139/2721000000>1/64$, $e=.0012$, $P=.30e$, and $R>.00018$. The target crossing equals $.001p+(a-.001)u$: the degree-sum upper is attained on the independent top rows. Its rigorous lower bound for $R$ uses $a_+=.432585$ in the crossing upper, $a_-=.432584$ in the subtracted $2ha$ and the lower denominator $4a_-(1-a_-)$. The [log](certificates/global5.log) verifies this example, which uses the $P$ alternative. High residual inputs without either type of control remain. The unconditional upper is still $.044925594230780495$. A missing estimate would control the timing gain from attachments on histories where the remaining density or cap interval fails, without summing independent prices for shared losses.

The [second profile](FOCUS1_ROUND5.md#second-profile) extends the residual argument to $|\{f<.441\}|\le.0015$ with $R\le.00005$. It also treats a positive range up to $.00205$ without imposing a residual cap when the deleted original mass is in the indicated interval. Its two numerical gains are separate bounds on the same score.
