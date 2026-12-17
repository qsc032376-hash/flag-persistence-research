# 3. Reserve the ordinary deficit, then release it

Use [§1](README.md), [§2](projection.md), and the notation of
[LXXIII-D §§3–4](../../persistence_phase73/lxxiii-d/local-proof.md).
The analytic inputs below are the ideal-root modulus, signed one-root
proof and two-root inequality in [PR #9](https://github.com/qsc032376-hash/flag-persistence-research/tree/a8a9e86855b1ac9dbb28fabc0ff59a4345a64297/workstreams/junqi/effective-local-radius).
Assume $t>0$.

## Uniform signed estimate at either scale

Call $J_z\ge J_0-r$ good, $J_0=4F(a)-aF'(a)$, and denote the
bad conditional probability by $\beta$. Reset these classes on each
pass. Only demotions occur, so the ideal degree margin is $\rho=\tau$.
Since $|F'(a)|\le2H$, tolerance $e=1100r$ suffices and
$e\le10^{-9}\tau^3$. Use the explicit intermediate ideal bounds in
LXXIII-D. Ideal B degree is at most $100e$, positive B lead at most
$2020e$, A deficiency at ideal radius $y_*\ge z$ at most $1640e/z$
for $0<z\le.47$. On the pure B stage lag is at most
$\sqrt{7020e/\tau}$ since lag $k$ costs $ak^2/2$ over preceding
ranks and its weighted integral is at most $1515e/\tau$.

Set $\delta=10^8r$, $p=10^4\delta$. Including $90r$ contact and
$4r$ radial errors gives $d_B\le\delta$, $C_B-y\le\delta$,
$a-C_A\le\delta$ for $y\ge.1$ (use $z=.05$).
At actual $y=.1$ the ideal stage is pure B and $C_B\ge.05$,
hence also later by monotonicity. These estimates hold at intermediate
cuts by the one-sided limits. Thus the signed one-root calculation
applies with the following substitutions.

* The contact fee $\epsilon x_0\le I_-$ by §1. The early A saving
  uses $y\le.48$, so the stated deficiency suffices.
* Where $C_A<a/2$ we have $y<.1$ and $u,v>.4$, so
  $.1pa(dx+dy)$ covers $d_B d\sigma$. Where $C_B<\tau y/2$,
  again $y<.1$, and $x\le10^6R<\tau/2$ gives
  $(1-\tau/2)u\ge a-\tau$. The negative B term pays the A originals.
  Else use the missing rectangle as in the signed proof.
* The favorable region uses $2\delta/p<.0005$ and the terminal
  priority test uses $4r<.0001$. The same common rectangle gives
  $uW\le2500 Z_z$ pointwise there with the integrand of the charge.
  Averaging the radical by Cauchy uses only the good subpopulation
  charge $Z$. Bad roots forgo at least $r/2$ even after allowing
  $(a-d_A)D\le D\le r/2$.

Consequently with $L_0=10^7/\tau$, $d=5p+10\delta$,

$$
J-J_0\le \sqrt{2I_f I_+}+10^6\sqrt{\delta Z}
-mD+dD+L_0R-\beta r/2.
$$

Here $I_f\le1$ is the positive-row coefficient of the fast marginal.
By §1 the two radicals together cost at most
$\sqrt{(2I_f+10^{12}\delta)R}$. This single use of $R$ matters on
the second pass.

## First pass

Take $r=10^{-31}$, so $D+R\le H\le r^6$.
Subtract the expansion
$G=F(a)+tJ_0+t^2(a+I_f)/2+T_3$, $T_3\ge0$.
Use $L_0t\le1/4$ and
$t\sqrt{3R}\le R/4+3t^2$. With $P_2\le3/4$, higher terms at most
$t^3/3+3t^4/32$, and $d<1$, we obtain

$$
-8N^2\le V-G\le -R/2+tD+3t^2+t^2+t^2 .
$$

Thus $R\le100H^2$ with room to spare. This step needs no fine-scale
hypothesis and no early two-root cut.

## Second pass

Now take $r,w$ from the chosen table row. We have $100H^2\le r^8$
and $D\le r^2$. Reapply §2 and the signed estimate above. At the
single internal clock $w^2/2$ the ideal radii are $0,w$. For every
good root the lag is below $w/4$, the lead plus contact error below
$w/4$, and $1640e/w+90r<w$. Thus $w/2\le C_B\le3w/2$ and
$a-C_A\le w$ simultaneously on the actual clock. By EFFECTIVE_TWO_ROOT
(3),

$$
P_2\le a/2-m^2/2+3w+2\beta+2D/w+w^2/4
\le a/2-m^2/2+4w+2\beta.
$$

Use the full ordinary deficit this time. Maximizing
$-(1-L_0t)R+t\sqrt{(2I_f+10^{12}\delta)R}$ gives at most
$t^2(I_f/2+L_0t+5\cdot10^{11}\delta)$ since $L_0t\le1/2$.
The mixed term $-tmD$ completes the square with $-D^2/2-t^2m^2/2$.
As $t\le N/\tau$, $D\le N$, this gives

$$
V-G\le -B N^2+2\beta t^2-\beta tr/2,\qquad
B=\tfrac12-\frac d\tau-
\frac{4w+5\cdot10^{11}\delta+L_0H+H/3+3H^2/32}{\tau^2}.
$$

Since $4H<r/2$, $N,t\le H$ and $0<B\le1/2$, the last two terms
pay $B[(N+b\beta t)^2-N^2]$. Write $W=(N+b\beta t)/(1+t)^2$.
The all-fast edit cut costs at most
$h+[N+t(\delta+b\beta)+t^2/2]/(1+t)^2\le h+CW$ where
$C=1+(\delta+H/2)/\tau$. These conclusions also hold directly
at $t=0$ with $W=D$.

## Conclusion and entry test

By split curvature $F(p_0)\le B_*-Ah^2$ with
$A=.4697960858862/2-H$. The score loss is at least
$Ah^2+BW^2\ge c(h+CW)^2$, $c=AB/(B+AC^2)$.
Conversely any contender $q\ge B_*-cs^2$ passes the initial test
because maximizing $c(h+5N'/2)^2-Ah^2$ gives
$25B(N')^2/(4C^2)<8(N')^2$ for $N'>0$ and zero otherwise.
This justifies the test without using the improved edit cut in advance.
For $s=0$ take arbitrarily small positive upper bounds on edit.
If $q>B_*$, the same contender argument applies to each bound and
gives a contradiction. The table rounds the verified coefficients down.
