# An effective signed bound for attachments to an ordinary core

Use the asymptotic designated-prefix credit objective. Its unit is the unordered mass of pairs of distinct edges consisting of a still-live original and a later insertion, divided by the fourth power of total vertex mass. An original ceases to be live when first witnessed by a triangle. Death tags giving fewer credits are allowed. For a conservative input, first raise any original death tag earlier than the end of the designated prefix to that endpoint. Every triangle has a suffix pair, so this preserves feasibility and can only increase the value. Next sort the ordinary originals first inside that prefix, keeping the suffix and the suffix death tags in their original order. All prefix pairs now survive to its end, so sorting preserves its total credit and every suffix state. For actual lifetimes no preliminary adjustment is needed. The component estimates below refer to this sorted convention. Normalize the ordinary vertex mass to one and put the exceptional mass equal to $t$. All root means below use their conditional **probability** measure $\nu$. The ordinary prefix is bipartite with sides $a,b=1-a$, and missing cross area $D$. A residual root has original degrees $d_A(z),d_B(z)$; let $m=a-\int d_A\,d\nu$. At $t=0$ take $m=a$. The unrestricted reduction to this setting is proved in [the actual-edit comparison](EFFECTIVE_EDIT.md).

**Signed attachment theorem.** Set $\tau=10^{-54}$ and $U=10^{-500000}$. Assume both ordinary maximum missing degrees are at most $2\tau$, every residual root misses at least $\tau$ of each ordinary side, and
$$
             0\le t,D,|a-\alpha_*|\le U .
$$
No further condition on the joint root law or on the order is imposed. Write $p_0=a/(1+t)$, $G=(1+t)^4F(p_0)$, $V=(1+t)^4q$, $N=D+tm$. Then
$$
                 V\le G-(1/2-10^{-15})N^2 .                         \tag{1}
$$
All constants below are rational or specified by exact powers. The split interval $[.432,.433]$ contains both $a$ and $p_0$ on this domain. The stronger intermediate result for orders satisfying $V\ge G-8N^2$ uses separate allowances for $D^2,Dtm,t^2m^2$ in (10).

## The ordinary and first-order tests

The exact four-endpoint expansion is
$$
 V=P_0+tJ+t^2P_2+t^3P_3+t^4P_4,\qquad J=\int J_z\,d\nu .
$$
Let $I_+,I_-$ be the positive and negative row inversion costs against the optimal smoothed priority path, $I=I_++I_-$. Set $R=F(a)-D^2/2-P_0$ and let $X=\int(x_f+y_f)\,df$ over ordinary missing-pair fills, with $x_f,y_f$ their radii in the internal clock $d\sigma=x\,dx+y\,dy$. On this symmetric-cap domain there is also a [direct degree and trim proof](../PR9_AUDIT.md#2-the-ordinary-receipt-5) of the ordinary comparison for conditional pair kernels, including $t=0$. The ordinary maximum-missing-degree theorem applies since $2\tau<10^{-52}$ on the smaller side and $2\tau<1/8$ on the larger side. Ignoring exceptional witnesses only increases ordinary credit, so $R\ge0$. This proves (1) directly at $t=0$. For $t>0$ it suffices to study the test
$$
                         V\ge G-8N^2.                               \tag{2}
$$
Every other order already satisfies (1). [Ordinary structural loss](../second-order-rigidity/MAXIMUM_MISSING_DEGREE.md)

Put $J_0=4F(a)-aF'(a)$, and $I_f=\int_0^a(b-Y_*)^2/(2Y_*-b)\,dx$, where $Y_*(x)$ is the optimal row boundary. Here $0\le I_f\le1$: $Y_*\ge.49$, $2Y_*-b>.41$ and $b-Y_*<.08$. The exact tangent identity and the augmented-mass Taylor bound give
$$
 G=F(a)+tJ_0+t^2(a/2+I_f/2)+T_3,\qquad at^3/48\le T_3\le at^3/6. \tag{3}
$$
In particular $G\ge F(a)$ since $J_0$ is an attainable nonnegative star reward. By counting the three matchings of a four-sample we have $J\le1/2$, $P_2\le3/4$. Triangle-freeness gives $P_3\le1/3$ and $P_4\le3/32$. All coefficients are nonnegative. Thus (2) implies
$$
        R\le t/2+3t^2/4+t^3/3+3t^4/32+8N^2<2U .                  \tag{4}
$$
[Core tangent identity](../second-order-rigidity/CORE_ORDER_STABILITY.md) · [Exact normalization and Taylor bounds](SPLIT_CURVATURE.md) · [Higher-endpoint counting](HIGHER_ORDER.md)

For clarity, the radial corridor used next costs no unknown smallness threshold. At ordinary internal slots the live mass is at most $(a-x)(b-y)+3\sqrt D$. Ordinary prefix and fill credits total at most $(ab)^2/2-D^2/2$. Pooling has nonnegative regret. The canonical internal reward on the realized radial path is at most the optimal canonical reward minus $I$. Since $3(a^2+b^2)/2<1$, this gives $I\le R+\sqrt D<10^{-8}$. The two explicit priority rectangles therefore force $x\le.005$ while $y\le.49$ and $x\ge.31$ from $y\ge.52$. In the sharpened ordinary receipt the only additional smallness test at a late fill is $a\sqrt{.49^2-2b\cdot10^{-52}}-D>.20$, which holds throughout this box. Alternatively every active column originally had degree at least $a-2\tau$ and now has live degree at most $2\tau$ by choosing an internal neighbor. There are at least $y$ active columns, giving a direct debit $(a-4\tau)y>.20$ for $y\ge.49$. If $x_0$ is the last smaller-side radius through $y\le.49$, the receipt gives
$$
 I_++I_-/2+.004X+\int\mathbb E_\nu Z_z\,d\sigma\le R,\qquad
 I\le2R,\quad X\le250R,\quad x_0\le10^6 R.                        \tag{5}
$$
Here $Z_z$ accounts for the root's witnessed rectangle in the same ordinary trim and its common activation slack. At each ordinary pair the normalized requested witness mass is its witness probability $n\le1$. The debit on an originally present pair is at most its one union indicator; the normalized average leaves at least $n(1-n)$ of additional union mass there. A common activation slack enters its expectation with coefficient one. For ordinary fills the multiplicity is the normalized contact mass before that fill. All root-original credits on a fill occur in a different original/event role. These identities also hold when all roots share the same neighborhood. Full formulas include the missing-pair reserve and the degree-weighted incidence bound for internally adjacent roots. [Live-mass bound](../second-order-rigidity/POSITIVE_COLUMN_DEGREE.md) · [Ordinary receipt](../low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md) · [Witness multiplicities and overlaps](SHARED_WITNESSES.md)

## A uniform numerical root test

Fix
$$
 H=10^{-480000},\quad e_P=H^{1/24}=10^{-20000},\quad
 g=10^{-3000},\quad \delta=10^{-500},\quad
 w=10^{-150},\quad p=10^{-80},\quad M=10^{15}.
$$
Call an actual star good if $J_z\ge J_0-g$. By (4), $D+R\le H$. Project each typical star onto the exactly optimal full-core order at the **same** split, at loss of reward at most $200e_P$, contact-CDF error $20e_P$, radius error $4H^{1/6}$. This is an individual comparison using common core ranks. It does not require a common family of projected star orders. All actual rooted scores obey $J_z\le J_0+|F'(a)|+200e_P$. For a good root the ideal comparison has total score/slope tolerance $e\le g+200e_P+|F'(a)|\le3g$. Here $|F'(a)|\le2U$ by split curvature and stationarity, and the ideal residual margin is at least $\rho=\tau/2$. In particular $3g<10^{-9}\rho^3$. The projected star estimates imply, on the actual clock,
$$
 d_B(z)\le\delta,\qquad \sup|C_B(z)-y|\le\delta,\qquad
          a-C_A(z)\le\delta\quad(y\ge w).                          \tag{6}
$$
Indeed the three respective upper bounds are $300g+20e_P$, $(3\cdot10^7g/\rho)^{1/3}+20e_P+4H^{1/6}$, and $6\cdot10^5g/w+20e_P$. For the last, at an actual cut with $y\ge w$ the ideal radius is strictly greater than $w/2$; use the smaller cutoff also for left limits of a contact burst. These three bounds are below $\delta$. [Constructive projection](EFFECTIVE_ROOT_CLOCK.md) · [Ideal-star modulus](IDEAL_ROOT_MODULUS.md)

At $D\le Mt$, the expansion, (2) and $G\ge F(a)+tJ_0$ imply $J\ge J_0-[8(M+1)^2+2]t\ge J_0-10^{32}t$. Integrate the nonnegative random variable $J_0+|F'(a)|+200e_P-J_z$; the bad fraction $\beta$ is at most
$$
               (2U+200e_P+10^{32}t)/g < w .                       \tag{7}
$$
At a common cut with $y=w$, (5) gives $x\le w$, $\sigma=(x^2+w^2)/2\le w^2$. At least $1-\beta$ of the stars have $w/2\le C_B\le3w/2$ and $a-C_A\le w$. By the two-root receipt, $P_2-(a-m^2)/2\le3w+2\beta+2D/w+\sigma/2\le8w$. This controls exceptional originals surviving positive-time ordinary events as well as contacts with two unrelated root profiles. When $D>Mt$, use $P_2-(a-m^2)/2\le3/4$ and $t^2<D^2/M^2$. [Joint chronological cut and its exact counterexample without the score test](EFFECTIVE_TWO_ROOT.md)

More generally, here is a parameter-only two-root tolerance on orders passing (2). This version permits tuning the cut before imposing these particular powers. For $t>0$, use $H\ge D+R$, $E=H^{1/24}$ and $j'=2|a-\alpha_*|$ in the preceding projection domain. Given $0<v\le1/10$, put $\theta=\min(10^{-10}\rho^3,10^{-10}\rho v^3,10^{-6}v^2)$. Take $j'\le\theta$, $20E\le\min(\rho,v/4)$. Equation (2), (3) and the polynomial caps give the measurable first-order shortfall $[J_0+|F'|-J]_+\le j'+2t+8(D+at)^2/t$ for $t\le1$. The common ideal cut of internal coordinate $v^2/2$ then gives the explicit choice
$$
 \varepsilon_2=\min\!\left(\tfrac34,\ 3v+2\min\!\left(1,
 \frac{j'+2t+8(D+at)^2/t+200E}{\theta}\right)+2D/v+v^2/4\right).
$$
This is the cut lemma (5) of the linked proof. One may take the infimum of the available bounds; $3/4$ always works, including outside (2). A vanishing tolerance on arbitrary orders as a function only of $D,t,R,|a-\alpha_*|$ is impossible, already at $D=R=|a-\alpha_*|=0$.

## Retaining the mixed term and paying for reoptimization

For good stars use (6) in the signed one-root receipt. For a bad star the same upper follows from $J_z<J_0-g$ since $(a-d_A(z))D\le D<g$. In particular a bad star never needs a fresh ordinary debit. Integrating the estimate under $\nu$ gives
$$
 J\le J_0+\sqrt{2I_f I_+}-mD+
 (5p+10\delta)D+10^6\sqrt{\delta R}+10^7R/\tau .                  \tag{8}
$$
The positive-row term is the common maximum reoptimization gain at the realized ordinary path, integrated with coefficient at most one. Each radial square-root bound for the witnessed part can use the averaged receipt in (5) by Cauchy–Schwarz under $\nu$. The coefficient $-m$ is the average loss of early missing originals offset only by root originals actually available on ordinary fills. Thus the mixed term in the total score is $-tmD$. [Quantified one-root receipt and radial estimates](EFFECTIVE_ONE_ROOT_RECEIPT.md) · [Allocation by physical events](SHARED_WITNESSES.md)

More explicitly, restrict the contact-surplus integral to good roots in the favorable radial region of the one-root proof. Its upper before averaging is $10^6\sqrt{\delta\int Z_z\,d\sigma}$. By Cauchy–Schwarz in $\nu$, the average is at most $10^6\sqrt{\delta\,\nu(\mathrm{good})\int\!\int_{\mathrm{good}}Z_z\,d\nu\,d\sigma}$. The latter double integral is bounded by the shared budget in (5), after paying its inversion and fill terms. The remaining linear estimates have the following maximum multipliers in the averaged one-root coefficient.

| Source | Multiplicity or integrated multiplier in $J$ |
|---|---|
| Ordinary hole at early root contacts | At most the mean early $A$ contact mass $a$, weighted by $1-p$ on the constant upper. The other fraction is $p$. |
| Ordinary fill still outstanding at a $B$ contact | At most $3.3(y_f+\delta)$ per fill on the good roots, by integrating their prior contact mass. |
| Root originals at an ordinary fill | At most $\mathbb E_\nu[(d_A+d_B)\mathbf1_{\rm good}]$ per fill, in this distinct event role. |
| Internal events with live root originals | At most $(5+7/\tau)X+R$ after the signed delay payments, per unit of good-root probability. Each clock integral of $M$ is the sum of the corresponding prior clock lengths of each individual fill. |
| Terminal wrong-priority rectangles | Both tests can charge the same negative-row pair. Each test counts it at most once. The sum of the two inverse-gap factors gives at most $3300 I$ per unit of good-root probability. |
| Canonical path gain | The same positive-row functional for every good root, with total multiplicity $\nu(\mathrm{good})\le1$. |

The contact and fill estimates use the same fill variable where indicated; their numerical coefficients **add**, giving the $(8.3+7/\tau)X$ allowance in the one-root proof. They are not independent uses of a subtracted $X$ budget. The total averaged allowance in (8) is multiplied by $t$. In (9) every linear use of the common $R$ has been added into $C_RtR$, the square-root gains have been added before squaring, and the unnormalized ordinary score subtracts $R$ once. This is why the bound is uniform in the number of root types and their overlaps.

Put $k=10^6\sqrt\delta$ and $C_R=10^7/\tau$. The ordinary score contains just one copy of $-R$. Optimizing once, with $I_+\le R$, gives
$$
 -R+t\big(\sqrt{2I_fR}+k\sqrt R+C_RR\big)
 \le t^2\frac{(\sqrt{2I_f}+k)^2}{4(1-C_Rt)}
 \le t^2\big(I_f/2+4(k+C_Rt)\big).                               \tag{9}
$$
The last bound uses $I_f\le1$, $k\le1$, $C_Rt\le1/2$. Together, (3), (7)–(9) and the exact polynomial leave the three signed structural terms $-D^2/2-tmD-t^2m^2/2=-N^2/2$. The remaining upper error satisfies
$$
 \mathcal E\le 10^{-30}D^2+10^{-25}Dtm+10^{-40}t^2m^2.            \tag{10}
$$
Indeed $[4(k+C_Rt)+t/3+3t^2/32]/\tau^2<10^{-120}$ covers reoptimization surplus and both higher terms. The term $(5p+10\delta)Dt$ is at most $10^{-25}Dtm$. For the direct two-root remainder, at $D\le Mt$ one has $8w/\tau^2+10^{-120}<10^{-40}$, while at $D>Mt$ one uses $3/(4M^2)<10^{-30}$ in the $D^2$ budget. The nonnegative $T_3$ in the normalization has favorable sign. Equation (10) implies (1), including $D=0$ and $m=\tau$. The displayed budgets in fact give a smaller loss of coefficient than $10^{-15}$; we retain the latter in the final theorem. The transition choice simultaneously gives the $D^2$ budget here and the $10^{-15}$ edit allowance in the next theorem: increasing $M$ decreases those two costs but increases the bad-mass bound in (7). No limiting argument in $D/t$ is used. [Effective edit and whole-graph theorem](EFFECTIVE_LOCAL_RIGIDITY.md)

## Joint choice of transition scale

Here is a sharper choice when using the same $U,\tau,p,\delta,w,g,H$. Set $M_1=10^{96}$. In (7) use the explicit numerator $2U+200e_P+[8(M_1+1)^2+2]U$; division by $g$ still gives less than $w$. All moderate-regime estimates are therefore unchanged. To choose the transition, compare the moderate edit allowance $(\delta+.568w+U/2)/\tau$ with the large-ratio allowance $(.568+U/2)/M$. The smallest power of ten making the latter at most the former is $M=10^{96}$. At $10^{95}$ the latter is strictly larger. For the squared penalty the large-ratio allowance $3/(4M_1^2)$ is already smaller than the moderate direct allowance $8w/\tau^2$. Thus larger powers cannot reduce the maximum of either pair of allowances with these moderate estimates held fixed. The chosen power also passes the bad-mass test, which worsens with $M$.

At $M_1$ both edit excesses are at most $10^{-96}N$. The error in (10) is at most $10^{-30}D^2+10^{-25}Dtm+10^{-40}t^2m^2$. For example it is at most $3\cdot10^{-26}N^2$ by $Dtm\le N^2/4$. The signed theorem and whole-graph comparison consequently also hold with
$$
 B_1=\tfrac12-3\cdot10^{-26},\qquad C_1=1+10^{-96},\qquad
 c_1=AB_1/(B_1+AC_1^2).
$$
Indeed $25Ac_1/[4(A-c_1)]<8$ still puts every contender for this stronger coefficient inside (2). This balances the scale choice for the specified receipts. Improving the curvature enclosure, the one-root modulus or the scalar receipts changes the optimization problem.
