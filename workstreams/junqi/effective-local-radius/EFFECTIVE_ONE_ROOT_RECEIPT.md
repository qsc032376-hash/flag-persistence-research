# A signed one-root estimate with explicit constants

**PROVED — ANALYTICAL.** Use ordinary core mass one, $.432\le a\le.433$, $b=1-a$, and a root with original degrees $d_A\le a-\tau$, $d_B\le b-\tau$. Let
$$
 \tau=10^{-54},\quad p=10^{-80},\quad w=10^{-150},\quad
 \delta=10^{-500},\quad \gamma_0=10^{-3000}.
$$
Use the hypotheses of the [trimmed receipt (2)–(3)](../low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md), including its early and late radius corridor and core missing-degree caps. Let $D$ be the ordinary missing area, $R=F(a)-D^2/2-P_0$, and assume $0\le R,D\le10^{-499999}$ and $|F'(a)|\le\gamma_0$. Define $J_0=4F(a)-aF'(a)$ and let $I_+$ be the positive-row part of the radial inversion cost. Every typical distinguished root satisfies
$$
 \boxed{J_z\le J_0+\sqrt{2 I_f(a)I_+}-(a-d_A)D
        +(5p+10\delta)D+10^6\sqrt{\delta R}+\frac{10^7}{\tau}R.}   \tag{1}
$$
The ordinary fill, contact and radius quantities below belong to the actual order. The root can have neighbors on both sides and may share witnesses with other roots. Once (2) below is known for a root, the proof for it does not require a split derivative bound.

## 1. Reduction to roots with explicit clock control

If $J_z<J_0-\gamma_0$, (1) follows immediately since $(a-d_A)D\le D<\gamma_0$ and its other corrections beyond $J_0-(a-d_A)D$ are nonnegative. For all other roots take $H=2\cdot10^{-499999}$ in the [same-clock projection](EFFECTIVE_ROOT_CLOCK.md). It satisfies $H^{1/24}<10^{-20000}$. The projected ideal root still misses at least $\tau$ on both sides, since this repair only demotes originals and preserves the side masses. Its score is at least $J_0-\gamma_0-200H^{1/24}$. In the [ideal-root bound](IDEAL_ROOT_MODULUS.md) one may thus take $e=3\gamma_0<10^{-9}\tau^3$, accounting for the split derivative. Together with the projection errors $20H^{1/24}$ in each CDF and degree and $4H^{1/6}$ in each radius this yields
$$
      d_B\le\delta,\qquad |C_B-y|\le\delta,\qquad
                 a-C_A\le\delta\quad\text{if }y\ge w.              \tag{2}
$$
For the third assertion apply the ideal bound at $w/2$: the radius displacement is less than $w/4$. The numerical allowances in these assertions are $100e+20H^{1/24}$, $(10^7 e/\tau)^{1/3}+20H^{1/24}+4H^{1/6}$, and $2\cdot10^5 e/w+20H^{1/24}$, each less than $10^{-500}$. Bounds include intermediate reference cuts by monotonicity, using the left limit at a burst for the third assertion and the continuous radius on both sides for the second.

Write $u=a-x,v=b-y,L=uv,h=ab$ and $d\sigma=x\,dx+y\,dy$. Let $M$ be currently unfilled ordinary cross area and $X_D=\int(x_f+y_f)df$ the sum of radii at ordinary fill times, integrated over the initially missing pairs. The trimmed receipt gives
$$
     I=I_++I_-\le2R,\quad X_D\le250R,\quad \int Z_z\,d\sigma\le R,
     \quad x_0\le 5\cdot10^5 I_-,                                 \tag{3}
$$
where $x_0$ is the total $A$ radial motion while $y\le.49$. The last bound uses the negative-priority rectangle and is valid even if the path traverses a horizontal segment at $.49$.

## 2. Contacts and rooted originals on the actual clock

At each root contact the ordinary reward is at most $L+3.3M+\epsilon_c x\mathbf1_{y\le.49}$, with ordinary cap $\epsilon_c=10^{-52}$; it is also at most $h-D$. The last positive term integrated over all unit contact mass costs at most $I_-$ by (3). For the $B$ contacts, Tonelli charges each fill for previously present $B$ contacts of mass at most $y_f+\delta$ by (2), retaining reference-time ordering within a projected burst. Thus the $B$ fee costs at most $3.3X_D+3.3\delta D$.

On the early $A$ contacts ($y\le.48$) use $h-D$ with weight $1-p$ and the radial upper with weight $p$. The early missing-original saving is at least $(1-p)(a-\delta)D$ by (2). Their positive $M$ fee is at most $3.3paD$, and late $A$ contacts cost at most $3.3\delta D$ in this fee. In the comparison with the canonical fast contacts $J_f(Y)=ah+\int L\,dy$, define $m=a-C_A$, $k=p$ at $y\le.48$ and $k=1$ thereafter. Integration by parts against continuous $L$ shows that the contact terms exceed $J_f(Y)$ by at most
$$
      -aD+4.3paD+7.6\delta D+3.3X_D+I_-
                       +\int(C_B-y-km)(-dL).                         \tag{4}
$$
Here $-dL=v\,dx+u\,dy$. In detail, the replacement of $L$ by $h$ on the early fraction discards at most $(1-p)\int_{y\le.48}m(-dL)$, since at every earlier cut the mass of future early $A$ contacts is at most the total future mass $m$. The coefficient $7.6$ includes the $\delta D$ loss in the early saving. The Stieltjes convention includes initial, interior and terminal contact bursts.

The root earns at most $(d_A+d_B)D$ on ordinary fills, and zero on ordinary originals, which were sorted first. For its live-original masses $l_A,l_B$ the exact triangle constraints are $l_A C_B\le M$ and $l_B C_A\le M$. When $C_A\ge a/2$, the second gives $\int l_B\,d\sigma\le5X_D$ on those cuts, using $\int M\,d\sigma=\int\sigma_f df\le X_D$. On the other cuts $y<w$ by (2). There $x\le.005$, $u,v>.4$, $k=p$ and $m>a/2$. Thus $(km/2)(-dL)\ge .1pa(dx+dy)\ge d_B d\sigma$. In the remaining contact integrand replace $k$ by $k'=p/2$ only on these cuts; otherwise $k'=k$.

Set $\eta=\tau/2$. Where $C_B<\eta y$, (2) implies $y\le\delta/(1-\eta)<2\delta$. Here $x\le x_0\le10^6R<\tau/2$, so $(1-\eta)u\ge a-\tau\ge d_A$. Use the signed term $(C_B-y)u\,dy$ there to pay $l_A y\,dy$. On $C_B\ge\eta y$ and $y>0$, one instead has $l_Ay\,dy\le M\,dy/\eta$, whose integral costs at most $X_D/\eta$ by Tonelli. For the $A$ increments at $y\ge.49$ the small-contact branch is absent and $l_A\le M/(.49\eta)$; their cost is at most $X_D/(.49\eta)$. All $A$ increments at $y<.49$, in either branch, cost at most $d_Ax_0^2/2\le R$ by (3) and the stipulated range of $R$. This includes a segment of pure $A$ growth at $y=0$. In total the remaining own-original costs on internal events are at most $(5+7/\tau)X_D+R$. The unpaid contact surplus is bounded above by $\int W(-dL)$ where $W=(C_B-y-k'm)_+$. On the cuts where a negative $B$ term was spent, the other signed terms are nonpositive. In particular no spent negative term has been reused. By (2), $W\le\min(\delta,v)$.

## 3. Paying the remaining surplus

Let $c=1.1$, $u_0=.001$ and $G=\{u\ge u_0\}\cup\{u\ge cv\}$. On $G$ one has $v/u\le568$ apart from the terminal null increment. On $G\cap\{W>0\}$ one also has $u-m\ge.09u$. Indeed $m\le2\delta/p<u_0/2$ on the first component. On the part of the other component with $u<u_0$, the early corridor excludes $y\le.49$, hence $k'=1$ and $m<v\le u/1.1$.

At each internal event a common rectangle in the trimmed receipt charges the product of the two contact masses there to $Z_z$. A side is either trimmed to exactly the nominal inactive mass, or uses its truly inactive set: in the latter case it can omit an additional contact mass of at most $g_A$ or $g_B$. Write $g_A',g_B'$ for the corresponding excesses, zero on trimmed sides. In every branch
$$
 Z_z\ge E_z+.01(vg_A'+ug_B'),
$$
where $E_z$ is the contact product on the chosen rectangle. On $G\cap\{W>0\}$ the two contact masses there are respectively at least $(.09u-g_A')_+$ and $(W-g_B')_+$. If $g_A'\ge .09u/2$ then $uW\le uv\le(2/.09)vg_A'$. Otherwise $uW\le (2/.09)E_z+u g_B'$. Thus $uW\le2500Z_z$ on $G$. For $f=uW\mathbf1_G$ the elementary radius inequality $\int f\,dx\le2\sqrt{\|f\|_\infty\int xf\,dx}$ follows by splitting at an arbitrary radius and minimizing. The same bound holds on $y$, and (3) yields
$$
       \int_G W(-dL)\le 2(568+1)\sqrt{2500\delta R}
                              <10^6\sqrt{\delta R}                   \tag{5}
$$
when $\delta R>0$, with the non-strict inequality also at zero.

For the complementary $u<u_0$, $u<cv$, put $\beta=.52$. There $v<.01$: on the ideal path $v_*\le2u_*$, and both radii are within $4H^{1/6}<.0001$ of their ideal radii. Thus $y>b-.01>\beta$, and throughout the remaining $B$ ranks the smoothed priority is $G_b(y')=y'(b-y')\ge\beta(b-y')$. Let $\theta=(\beta-ca)/(2\beta)>.04$ and $\lambda=(\beta-ca)/(2a)>.05$. At each such $A$ increment the later $B$ ranks $[y,y+\theta v]$ exceed its priority $G_a(x)\le a u$ by at least $(\beta-ca)v/2>.021v$. Thus the inverted area pays $.04\cdot.021v^2 dx$. At a $B$ increment the earlier $A$ ranks in $[a-(c+\lambda)v,a-cv]$ have priority at most $a(c+\lambda)v$ and hence lose by at least $.021v$. This interval lies in the side because $v<.01$ and $c+\lambda<2$. It pays $.05\cdot.021v^2dy$. Both rectangles test the same inversion direction ($A$ before a higher-priority $B$) and may overlap. Each weighted test separately costs at most $I$, so adding the factors $(1/.04+1/.05)/.021<3000$ gives $\int_{G^c}v^2(dx+dy)<3000I$ if $I>0$, and zero if $I=0$. Consequently this part of $\int W(-dL)$ costs at most $3300I$.

Combine (4)–(5), the ordinary fills and the rooted-original bounds. The $D$ coefficient is at most $-(a-d_A)+5p+10\delta$. The remaining linear deficit terms cost at most
$$
     (8.3+7/\tau)X_D+I_-+R+3300I
       \le[(8.3+7/\tau)250+6603]R\le(10^7/\tau)R.
$$
Finally the [positive-row radial inequality](../second-order-rigidity/CORE_ORDER_STABILITY.md) gives $J_f(Y)\le J_0+\sqrt{2I_f(a)I_+}$, proving (1). The positive rows retain their full coefficient in the separate ordinary receipt. The tests against $Z_z$ apply individually to every typical root and may then be averaged under the normalized root law.
