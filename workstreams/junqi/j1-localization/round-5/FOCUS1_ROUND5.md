# M26 · An all-order tilted tail comparison on the Focus charts

**Focus 1 remains OPEN in both scopes.** Use [focused 1](../../e6-chain/ledger.csv), retaining the entire [canonical domain](../../e6-final/domain/README.md). Thus $x\in[7/16,15/32]$, $p=y=1-x\in[17/32,9/16]$ since $p\ge2h>15/32$, $D\in[0,1/64]$, $P_{\rm chart}=\kappa_{\rm chart}=0$. The common rectangle is
$$
 L=.24007\le h\le H=.24013,\qquad
 .007576368\le\sigma\le.007636368.
$$
Keep $I=h+D-xy$ and the fixed pivot throughout. In particular apply the [previous tests](../round-4/FOCUS1_ROUND4.md) on their original hypotheses, the [joint degree tails](LOW_TAILS.md), and [deletion tests](UNIFORM_DELETION.md) whenever their actual retained inputs are certified. These are alternative certificates. The unconditional [degree-history price](../round-4/FOCUSED_HISTORY.md) remains $.044925594230780495>B_*$.

## The additional test

On **any** of the three Focus charts, let $E=\{f<.43925\}$, $e=|E|$, $c=1-e$ and $P$ be unordered original mass touching $E$. The cutoff is strict. If
$$
 e\le.0013,\qquad (h-P)/c^2\le H_0=.24013/(1-.00060)^2,         \tag{1}
$$
then for every admissible suffix
$$
 q\le .043725167873<B_--.000002 .
$$
In particular the simple condition $P\ge.27e$ suffices for the density requirement since $(H-.27e)/(1-e)^2$ increases through $.0013$. The [residual test](FOCUS3_ROUND5.md) is another sufficient condition.

**Proof.** Discard $E$ and write $x'$ for the normalized smaller part of the result. It is bipartite since its minimum relative degree is at least $(.43925-e)/c>.4$. This is the shortest-odd-cycle argument from [M29](GLOBAL_RECERTIFICATION.md). If $x'\le A=.4535$, the smaller side has full degree sum at least $h-.43925e$, and thus deviation above its constant-degree mean at least
$$
 L(1-2A)-.0013(.43925-2LA)>\sqrt{.0019592124\,A(1-A)}.
$$
This violates centered Cauchy since $V\le.0019592124$ and its whole mass is at most $A<1/2$. The normalized retained density lies in $[L,H_0]$, using $.43925<L(2-.0013)$ for the lower. For each of the four $x'$ intervals in [Round IV M16](../round-4/FOCUS1_ROUND4.md) take the first cap and mean table there. Indeed with aspect endpoints $l,u$ the relative cap inputs $k/n,j/n$ hold because $(.43925-.0013)/.9987>\max\{(1-l)(1-k/n),u(1-j/n)\}$. The mean range follows from $[1-H_0/(l(1-l)),1-L/(u(1-u))]$. These scalar comparisons are in [global5.py](global5.py). The four signed chronological potentials in [the R4 replay](../round-4/global_round4.log) therefore give the normalized retained upper $U=B_+-.00005824$ (smallest loss floor $.000058241075$). This keeps the actual retained chronology and uses the split correction for aspects at least $.4535$.

Use [M29 (2)](GLOBAL_RECERTIFICATION.md) with $t=50$, dropping the nonnegative prefix correction before taking an upper. Then
$$
 q\le[.044978(1+50e)^4+50(1-e)^4 U]/51 .
$$
It increases through the interval since $.044978>U>0$. Substitution and directed rounding give the result. The argument allows internal discarded originals. It uses no optimizer premise. At graphon inputs mark $E$ first, including its strict threshold convention, and sample with those colors as in [independent pricing](INDEPENDENT_PRICING.md#4-limits-and-dependencies). Every retained degree has the required lower bound up to a vanishing sampling error. The strict caps allow that error. The mean and score apply by closed-limit comparison.

## Nonempty enlarged range

Take row and column masses $.4558,.5442$. Use three row populations $.0012,.001,.4536$, with original degrees $.30,p,u$, where $p=.535$ and $u=(.2401-.0012\cdot.30-.001p)/.4536$. Give each population a cyclic band to the columns, of relative width its degree divided by $.5442$. This realizes exactly those degrees, with every column degree $v=.2401/.5442$. Equally spaced rational subdivisions give finite realizations. The maximum degree is $p$, $D=p(1-p-v)$ and $I=.2401+D-p(1-p)$. The [exact checks](certificates/global5.log) verify both moment intervals and pivot restrictions. The two earlier tail thresholds $.00060,.000175$ and the new $.00090$ allowance at $.44$ all fail. Here $P=.30e$, so (1) succeeds. This witnesses an enlarged all-order tail test without asserting that this specific prefix escapes every other projection.

A point surviving these tests must fail (1), for instance because of more low-degree mass or a large rise in normalized retained density. Neither the moment rectangle nor the pivot orientation supplies the missing upper for every such history. In particular $p\le9/16$ does not meet the independent-set contradiction at $5/8$.

## Second profile

The [new tail calculation](LOW_TAILS.md) also permits a different test. Redefine the deleted set in **this section only** as $E=\{f<.441\}$, again with $e=|E|$, $c=1-e$ and incident original mass $P$. In all three Focus charts the following are **all-order** certificates:

| Sufficient data | Upper |
|---|---:|
| $e\le.00205$ and $.27e\le P\le.38e$ | $.043723000159$ |
| $e\le.0015$ and either $P\ge.19e$ or $R\le.00005$ | $.043700551866$ |

Use $A=.4534$, $H_1=H+.00044$. In the first line take $(E_0,m)=(.00205,.38)$, in the second $(.0015,.441)$. In both, $P\le me$, automatically in the second line by the degree threshold. The same side-deviation proof works since
$$
 L(1-2A)-E_0(m-2LA)>\sqrt{.0019592124\, A(1-A)}+.000001.
$$
Moreover $L\le(h-P)/c^2\le H_1$. The lower uses $.441<L(2-E_0)$. For the two lower bounds $P\ge je$ with $j=.27,.19$, respectively, use $(H-je)/(1-e)^2$, increasing to the upper endpoint since $2H>j(1+E_0)$. For the residual alternative, repeat the [M27 integral](FOCUS3_ROUND5.md) with cutoff $.441$ and $H_1$ in place of $H_0$. Its worst case is $e=.0015$, still strictly inside the bound.

In retained units the minimum degree is at least
$$
 (.441-E_0)/(1-E_0)>(.44-.0009)/.9991 .
$$
Therefore the four **normalized core** bands 5, 6, 3, 4 in [the M24 proof](LOW_TAILS.md#extracting-the-retained-score) apply, with exactly their earlier mean and cap enclosures. Their proof requires only these inputs after extraction. We do not carry over their full-graph mass allowance. Their common retained score bound is $B_+-.000093902678$ by [the seven receipts](certificates/tails5.log). Use (2) of [M29](GLOBAL_RECERTIFICATION.md) before its tangent correction, dropping the nonnegative prefix payment, with $t=35$. The ceiling comes from
$$
 [C_+(1+35E_0)^4+35(1-E_0)^4(B_+-.000093902678)]/36.
$$
The same derivative, closed-cap and limiting arguments apply. In particular labels of degree exactly $.441$ are retained, with sampling errors vanishing before the strict cap slack. This price never combines the loss from two different deleted sets.

For actual inputs take the previous three-population bands with column mass $.544$, low rows of mass $.002$ and degree $.30$, pivot-group mass $.001$, $h=.2401$, and pivot-group degrees $.535,.531,.529$ respectively for rows 1, 2, 3. Set the ordinary row degree by the edge count. The [exact checks](global5.py) in `focus()` verify the moments, degrees, pivot membership, both numerical ceilings and the residual alternative. In each case $P=.30 e$ and $e=.002$ is above the earlier full-tail allowances.
