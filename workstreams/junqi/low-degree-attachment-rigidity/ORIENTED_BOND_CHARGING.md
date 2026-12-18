# Vanishing column degree over an arbitrary pattern of core omissions

**PROVED — ANALYTICAL, RESTRICTED CLASS.** Fix a cut $A,B$ with masses $a\in[.432,.433], b=1-a$. The designated original graph may be nonbipartite and must be triangle-free. Let $D$ be its unordered cross omission mass, $\epsilon$ an upper bound on every original missing row degree in $A$, and $d>0$ a lower bound on every original column degree into $A$. All masses use whole-graph units. If
$$
  D\le 10^{-24},\qquad \epsilon\le \min(10^{-12},10^{-7}d),
$$
then, over every suffix and all binary patterns of original edges,
$$
 q\le F(a)-\tfrac{1-\rho}{2}D^2+2048a\epsilon^3
                    +32\rho D^3/d^2,\qquad \rho=\epsilon/a .       \tag{B}
$$
Finite graphs have the same bound plus $2/n$. Thus the half-squared asymptotic upper loss holds whenever $\epsilon^3=o(D^2)$, $\epsilon\to0$ and $\epsilon D/d^2\to0$ under the displayed hypotheses. The much smaller bound $\epsilon\le10^{-14}d^6$ from the [positive-column theorem](../second-order-rigidity/POSITIVE_COLUMN_DEGREE.md) is unnecessary here. Result (B) uses no small endpoint-support hypothesis.

In fact for the same hypotheses the refinement in §5 gives, **without any relation between $D$ and $\epsilon^3$**,
$$
 q\le F(a)-\frac{1-\rho}{2}D^2+32\rho D^3/d^2+
                 \min\{512D\epsilon^2,\ 128D^3/d^2\}.             \tag{B+}
$$
The minimum is at most $256(\epsilon/d)D^2$ by its geometric mean, and $\rho D/d^2\le(\epsilon/d)^2$ because $D\le a\epsilon$. Thus **the loss is at least $.4999D^2$ throughout the stated domain**. Its coefficient is at least $1/2-o(1)$ whenever $\epsilon/d\to0$. The planted edit, including all internal originals, lies between $D$ and $(1+\rho)D$. The bound allows $d$ to be a fixed multiple of the small maximum row deficiency.

For example take an arbitrary collection of low-degree columns of total mass $r$, each with original degree between $c\sqrt r$ and $C\sqrt r$, and allow arbitrary internal originals consistent with triangle-freeness. Suppose the ordinary columns have original degrees bounded below, there are no further designated vertices, and every row misses $O(r)$ mass of ordinary columns. Then $\epsilon=O(r)$, $D=\Theta(r)$, and (B) gives $q\le F(a)-D^2/2+O(r^3)$. This allows **order $r$** missing mass on the ordinary core and arbitrary overlaps of these holes with the exceptional neighborhoods. It also applies to other vanishing degrees when its three error tests hold. The estimate concerns the total cross omission; it need not detect a separate loss for the placement of ordinary holes.

## Accounting and a directed incidence inequality

Use radii $x=\sqrt{2i_A}$, $y=\sqrt{2i_B}$, $u=a-x$, $v=b-y$, and $P=uv$. The numbers $g,l$ denote internally active masses in excess of $x,y$. The internal clock is $dt=x\,dx+y\,dy$. Write $M$ for still missing cross mass, $h=ab-D$ for original cross mass, and $\ell$ for the crossing-original live mass in the actual state. All internal original edges lie in $B$. Every column has an original $A$ neighbor, whose missing mass bounds the column's full original internal degree by $\epsilon$. Sum $m_z+m_{z'}\ge a$ over each surviving original internal edge $zz'$; here $m_z$ is its current missing cross degree. Each column occurs with multiplicity at most $\epsilon$. Hence original internal live mass is at most $\rho M$. Sort the cross originals first, then the internal originals, and designate just the crosses in the same physical chronology. Its prefix and fills at maximal reward $h$ have value $(ab)^2/2-D^2/2$. If $I$ is the regret of the radial complete-cut path and $T_f$ the actual post-fill crossing-original live mass, the full normalized objective is at most
$$
 F(a)-\tfrac{1-\rho}{2}D^2-I+
 \int(\ell-P+\rho M)\,dt-\int_{\rm fills}(h-T_f)\,df.             \tag{1}
$$
This accounts separately for internal-original credits at fills via $\rho\int M\,df=\rho D^2/2$. No original edge is removed as a triangle witness.

For each **directed** internal $B$ pair $j\to z$, at the insertion of the unordered bond $jz$ let $S_{jz}$ be the $A$ rows originally adjacent to $j$ whose cross to $z$ is still missing. Put $H$ equal to the mass of the directed bonds with $|S_{jz}|>.2$. Then
$$
                     \int_{\rm fills}(h-T_f)\,df\ge .02H.          \tag{2}
$$
In a finite graph order the later fills $xz$ with $x\in S_{jz}$. At the $k$-th of these fills at least $k$ originals $x'j$ have already died through $z$. Thus this bond contributes at least $|S_{jz}|^2/2$ in normalized squared row units, per unit of bond mass. Distinct charges are distinct ordered pairs (original $x'j$, fill $xz$). These two edges identify both $j$ and $z$ with the stated orientation. This remains true when both orientations of the same bond qualify, or when $jz$ was already in the original designated set. With the cross-first convention its bond insertion then still precedes all fills. Only one percent of the total fill debit in (2) will be reserved. [Earlier single-rectangle incidence count](../second-order-rigidity/DELAYED_FILL_CHARGING.md)

## Fixed inversion barriers

Put $R=.48$, $\mu=.01$, $\eta=10^{-5}$ and $\gamma=1/50000$. Let $x_R$ denote the $A$ radius before $y$ passes $R$. The complete biclique's ironed priorities give $I\ge\gamma x_R$: each such increment precedes the $B$ ranks $[.48,.49]$ and their priorities exceed $3a^2/16$ by $.49(.567-.49)-3(.433)^2/16>.002$. If $x_R>.005$ there is loss at least $10^{-7}$. If $x<a-\mu$ once $v<\eta$, the $B$ ranks in $[b-2\eta,b-\eta]$ have been advanced before $A$ ranks in $[a-\mu,a-\mu/2]$. This costs at least $\eta\mu[(a-\mu)\mu/2-2b\eta]/2>10^{-11}$. A weighted activity estimate on the cross-only prefix yields $\ell-P\le3\sqrt D$ at every state. Indeed in its two-sided bound switch off each side whose radius is below $\sqrt D$ and bound its removed radius contribution by its opposite mass times $\sqrt D$. All internal-original insertions count simply as internal steps in using that bound. The integrated gross excess including $\rho M$ is less than $2\sqrt D\le2\cdot10^{-12}$, since the internal clock lasts less than $.256$. Thus on the excursion paths (1) already proves (B). Otherwise
$$
             x_R\le.005,\qquad x\ge a-.01\text{ if }v<10^{-5}.
$$
On these paths we may still use $I\ge\gamma x_R$. [Priority and activity estimates](../second-order-rigidity/POSITIVE_COLUMN_DEGREE.md)

## Early internal clock, $y<R$

Let $V$ be the set of internally active $B$ vertices with a live crossing original, let $\beta=y+l$, and let $L=\beta-|V|$. Every vertex in $V$ has internal degree at most $\epsilon$ and live original degree at most $s=a-d$. The first assertion follows because the row of a live original must miss every internal neighbor of its column. For the second, pick any internal neighbor of the column. Counting internal edges incident with $V$ gives
$$
 y^2\le L^2+2\epsilon |V|,\qquad
 (y-L)_+\le \min(\sqrt{2b\epsilon},\,2b\epsilon/y)
$$
at $y>0$; at zero $V$ is empty. This capacity upper bound allows edges within $V$. It uses no independence of the active columns.

First suppose $x_R>d/128$. Charge every edge with active $A$ endpoint to that side at cost at most $\epsilon(x+g)$. The remaining edges are either inactive–inactive or from inactive rows to $V$. Expanding the product gives
$$
 \ell-P\le\epsilon x+u(y-L)+g[\epsilon-(v-l)-|V|].
$$
If the last coefficient is positive, $v-l+|V|<\epsilon$, so $|V|<\epsilon$ and $l>v-\epsilon$. The excess beyond $\epsilon x$ is then at most $u(2\epsilon-v)+a\epsilon<0$, since $u\ge.427,v\ge.087$. Thus the excess is bounded above by $\epsilon x+u(y-L)_+$. At the early $B$ events the second term costs at most $2abR\epsilon$. At early $A$ events it costs at most $a\sqrt{2b\epsilon}\,x_R^2/2$. Together with $.256\epsilon x_R$ this sum is at most $\gamma x_R$ by $\epsilon\le10^{-7}d,\ x_R>d/128,\ x_R\le.005$ and $\epsilon\le10^{-12}$.

Now suppose $x_R\le d/128$. Write $\zeta=d/(4a)$ and $c_0=(1-\zeta)u\ge s+d/2$; also $c_0>.31$. The difference between $P$ and the actual inactive rectangle's capacity is at least $\zeta v g+c_0 l$, covering the term $\epsilon g$. The residual $B$ contribution is bounded by
$$
              E_B=\int_V w_j\,dj-c_0 l ,
$$
where $w_j$ is the full mass of currently live original rows at $j$. Rows with active endpoints may be counted twice in this upper estimate. One has $w_j\le s\le c_0$. At all $A$ events $E_B\le c_0(y-L)_+\le a\sqrt{2b\epsilon}$, and their integrated fee together with $\int\epsilon x\,dt$ is below $\gamma x_R$.

For $B$ events use $K=8a/d$. At $y\ge K\epsilon$, $l\ge(1-2/K)|V|$ by the capacity inequality, so $E_B\le0$. At $y<16\epsilon$, $E_B\le c_0 y\le ay$, which costs at most $2048a\epsilon^3$. If the two intervals overlap, the smaller upper bound may be used. In the remaining interval $16\epsilon\le y<K\epsilon$, let $V_L$ be the part of $V$ where $w_j\le.2$. Every internal incidence at $j\in V\setminus V_L$ is in a directed bond counted by $H$, since all its currently live original rows belonged to $S_{jz}$ at that earlier insertion. Thus
$$
 y^2\le L^2+2\epsilon|V_L|+2H,\qquad
 E_B\le c_0(y-L)-(c_0-.2)|V_L|\le 2aH/y.
$$
Here $2\epsilon/y\le1/8$ and $7c_0/8>.2$. Integrating against $y\,dy$ charges at most $2aK\epsilon H=16a^2(\epsilon/d)H<.0002H$, paid by the reserved one percent of (2). Hence in both branches the early crossing-original excess has been paid by regret and a one-percent debit allocation, apart from $2048a\epsilon^3$.

## Remaining clock and payment of individual fills

For $y\ge R$ augment the inactive columns by the $l$ lowest-degree active columns, splitting ties on an atomless refinement. Their union $B'$ has mass $v$. In a row of current missing degree $m$, let $q_0$ be the active column mass with internal degree $>m$. Every live active neighbor has degree $\le m$. The live original mass outside $B'$ in that row is at most $(y-q_0)_+$, and $y^2\le q_0^2+2m(\beta-q_0)$. In particular $q_0\ge\sqrt{y^2-2b\epsilon}>.4799$, so this fee is at most $.38m$ after factoring the difference of squares.

Inside $B'$ the inactive rows supply at most $(u-g)v$. If $v\ge\eta$ and $g\ge\epsilon x/(v-\epsilon)$, all active-row credits fit in the available slack $vg$. Otherwise in this same range $x>0$ and $x+g<1.001x$. Augment the inactive rows by the $g$ lowest-degree active rows to obtain $A'$. The live mass in a column outside it is at most $(x-q)_+$, where $q$ is the active row mass of degree exceeding the column's current missing mass $m$. For $x/2\le q<x$, $x-q\le2(x+g-q)m/(x+q)<.67m$ by the pair count. For $q<x/2$, $x^2\le (x+g)q+m(x+g-q)$ from the sum of degrees gives $x-q\le (x+g)m/(x-g)<1.01m$. The common rectangle $A'\times B'$ has capacity $P$. Thus $\ell-P\le1.39M$ for $v\ge\eta$. When $v<\eta$, the crude fee $2a m/x<2.05m$ for $A'$ follows from the same pair count and $x\ge a-.01$. Hence throughout that terminal phase $\ell-P\le2.43M$. Its entire clock has mass at most $a\mu+b\eta$.

In (1) an individual fill owes the accumulated rates of $M$, by Tonelli. For $y_f\ge R$ its bill, including the extra $\rho M$ in (1) on the entire clock, is bounded by
$$
   1.39(a^2+b^2-R^2)/2+1.04(a\mu+b\eta)+.256\rho<.200 .
$$
Columns with internal degree $>\epsilon$ have lost all of their originals. The degree capacity gives mass at least $\sqrt{R^2-2b\epsilon}$ for these columns, so the fill debit is at least $a\sqrt{R^2-2b\epsilon}-D>.205$. The available ninety-nine percent pays its full bill.

At an earlier fill only the $\rho$ rate remains. Set $k=4D/d$. Except for column mass at most $k$, original missing degree is at most $d/4$. Each such active column originally had degree at least $a-d/4$, and has at most $a-d$ live mass. Each active row loses at least $b-2\epsilon$. Thus $h-T_f\ge\max\{(b-2\epsilon)x_f, (3d/4)(y_f-k)_+\}$. The $A$ share $\rho x_f^2/2$ is at most one quarter of the first lower bound. If $y_f\ge2k$, $\rho y_f^2/2$ is at most one quarter of the second lower bound, since $\rho R<3d/16$. Otherwise its unpaid portion is bounded by $2\rho k^2$, which over all fills gives $32\rho D^3/d^2$. This proves (B). Discretization can be handled by equal independent blow-ups preserving all degree bounds and the chosen cut. At most $2n^3$ successful quartets have repeated endpoints. All radius integrations then follow on vanishing step meshes, with $1/y$ used only in upper sums on the $B$-clock. [Finite transfer](../second-order-rigidity/POSITIVE_COLUMN_DEGREE.md)

## 5. A simultaneous trim after removing charged incidences

Here we replace just the estimate $E_B\le ay$ for the early $B$ events at $y<16\epsilon$ in the small-$x_R$ branch. In one such state **for the comparison count only**, remove all internal $B$ edges already inserted whose bond in either orientation qualified for $H$. Keep all original cross pairs, all cross insertions and all of the old live marks. The marked crossing-original mass therefore remains exactly $\ell$. A reduced-state active column has at most $.2$ mass of marked originals. Indeed, if it had more, every one of its formerly present internal edges in the direction out of that column qualified at its insertion, since all these marked rows still lack their crosses to the opposite endpoint. It could not remain active. We keep the old marked originals even if the auxiliary state permits other originals to survive. This is a statewise counting device and need not be a possible history for the declared marks.

Let $Y$ be the reduced $B$ radius, $L'$ its active mass minus $Y$, and $v'=b-Y$. The total deleted pair mass is at most $H$ (both directions of a single pair may have qualified). Hence $y-Y\le 2H/y$ for $y>0$. For $Y=0$ every column is now inactive and the old active-row credits are at most $\epsilon(x+g)$, with $\epsilon g\le v'g$. If $.2(Y+L')\le .98u L'$, pay all marked active-column incidences from $.98u L'$. The true inactive rectangle in the auxiliary state uses at most $(u-g)(v'-L')$, so the remaining $.02v'g$ pays $\epsilon g$. Here $u\ge.427$ and $v'\ge.087$.

In the other case $(Y+L')/Y\le1+.2/(.98u-.2)<2$. Enlarge the reduced inactive columns by the lowest-degree $L'$ active columns. For a row of still missing mass $m$, all its marked active neighbors have reduced internal degree at most $m$. If $q_0$ is the reduced active mass of degree $>m$, the marked mass outside this common set is at most $(Y-q_0)_+\le 2m(Y+L')/Y<4m$ by the same edge count as in the late trim. Inside the set, capacity of the inactive rows is $(u-g)v'$ and the marked active rows cost at most $\epsilon(x+g)$ using the **actual** graph's still present $A$ edges. Combining both cases gives
$$
             \ell-P\le \epsilon x+4M+2aH/y .
$$
For $y=0$ the last term can be omitted. The last rate is used only at $B$ events. Combined with the moderate window, its total charge is at most $2a\max(16,K)\epsilon H<.0002H$, still within the same one-percent bond debit. One need not pay the $\epsilon x$ term again on these steps; the common integrated allowance in the small-$x_R$ branch already includes it.

The only new bill is $4M$ on $B$ steps with $y<16\epsilon$. Paying it directly would cost at most $512D\epsilon^2$. Alternatively, each fill owes at most $2\min(y_f,16\epsilon)^2$. At early fills with $y_f\ge2k$ this and the prior $\rho y_f^2/2$ together cost at most $(32\epsilon+\rho R/2)y_f\le(3d/16)(y_f-k)$ using $\epsilon/d\le10^{-7}$. The early $A$ bill and this $B$ bill still spend at most half of a fill's debit. For an early fill with $y_f<2k$ the new part costs at most $8k^2$, totalling at most $128D^3/d^2$. At a late fill the new part costs at most $512\epsilon^2$, within the unused slack below $.99(.205)$ after all previous bills. Thus the additional *unpaid* cost is at most the minimum in (B+). The term $32\rho D^3/d^2$ is retained in both methods for the original internal-edge allowance. This proves (B+), with the same finite transfer.

**Replay.** Run `python -B -S workstreams/junqi/low-degree-attachment-rigidity/verify_oriented_bonds.py` from the repository root. The program checks the uniform rational bounds and tests the directed charges at 487,188 fill receipts in finite cross patterns, including states in which the same bond has both directions charged. The general inequality follows from the directed incidence count and clock estimates above. [Verifier](verify_oriented_bonds.py) · [Recorded output](oriented_bond_replay.log)
