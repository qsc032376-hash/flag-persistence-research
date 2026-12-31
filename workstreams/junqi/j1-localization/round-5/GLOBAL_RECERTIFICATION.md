# M29 · Independent-set and joint peeling tests on the v3 cover

**Scope before the separate [row 5 calculation](ROW5_ALL.md).** This is an outer ledger for the designated problem. All 431 inputs are from [v3](../round-4/remaining_boxes_v3.csv), including 288 SPLIT and 143 OPEN. Thirteen were already excluded from the global-maximizer question by [the Round IV supplement](../round-4/GLOBAL_CANDIDATES.md), leaving 418 in that scope. The new file [remaining_boxes_v4.csv](remaining_boxes_v4.csv) retains all original IDs and gives two separate sets of endpoints.

| Question | CLOSED-ALL | Further CLOSED-GLOBAL only | SPLIT | OPEN | Remaining |
|---|---:|---:|---:|---:|---:|
| Could an arbitrary order reach the benchmark? | 15 | — | 52 | 364 | 416 |
| Could a global maximizer be here? | 15 | 13 | 89 | 314 | 403 |

All thirteen earlier global-only exclusions now have all-order bounds. Hence the second line removes **15 additional** candidates relative to 418. These numbers do not reach the targets 350 and 300. E6 uses a different chart. [Row 66 and the E6 count](ROW66_ROUND5.md) gives its own accounting.

## A joint variance–deletion certificate

Use unordered original mass $h\in[L,H]$, full degrees $f$, and $V=h-4h^2-\sigma\le v$. Delete successively at current degree at most $m$ times current order. The following scalar proof is evaluated for each fixed row in `STRIPS` of [global5.py](global5.py).

Write $e$ for removed mass, $c=1-e$, $P$ for original mass touching removed labels, $I$ internal to them. Rounding terms vanish on finite sequences. On **any** initial deleted segment,
$$
 P\le me(1-e/2),\qquad I\le e^2/4,\qquad
 w=2he-\int_{\rm deleted} f\ge e(2L-m-(1/4-m/2)e).
$$
With $E$ the proposed deletion cap, $\delta=2L-m-(1/4-m/2)E>0$, the strict test $E\delta^2>(1-E)v$ rules out reaching $E$ by centered Cauchy $w^2\le Vec$. Thus $e\le E$ and $w\ge e\delta$.

The final graph is bipartite. For $m\ge.4$ this is the elementary shortest odd cycle argument. Indeed if a shortest odd cycle has length at least five, every vertex has at most two cycle neighbors. Three or more give an odd intervening arc, shorter than the cycle by at least four since there are no triangles. The two edges to the vertex would complete a shorter odd cycle. Vertices on the cycle have no chord. Thus its length is at most $2/m$.

For the single $m=.398$ row we include the extra argument. In retained units the density is at least $L=.205$, since $h-P\ge L(1-e)^2$. In the nonbipartite case the shortest odd cycle has length five. At most $t\le2-5m=.01$ mass have fewer than two neighbors there, where $t$ denotes the actual bad mass. Sort the rest by the two cycle neighbors $i-1,i+1$. Only adjacent classes of this five-cycle can have edges by the common-neighbor prohibition. Each completed good-class neighbor mass $d_i$ is at least $m-t\ge .388$ by the corresponding cycle vertex. In good units these five numbers sum to two and each is at least $u=.388$. With $x_i$ the good-unit class masses one has $x_i=d_{i-1}+d_i+d_{i+1}-1$ in good units. Hence $x_i\le 3u-1+2-5u$, and
$$
 \tfrac12\sum x_i d_i\le [u+(3u-1+2-5u)(2-5u)]/2
 =.2+5(.4-u)^2 .
$$
A bad label has total retained degree at most $.602$ by disjoint neighborhoods along incident edges. Even allowing a charge $.602t$ for all incident originals, the density is at most
$.2(1-t)^2+5(.012)^2+.602t<.205$ on the entire interval, a contradiction. This strip needs no external homomorphism result.

### Split control without a second variance budget

Let $x\le1/2$ be the smaller normalized retained side. Let $z$ denote the integral of $f-2h$ on that side, so the other retained side has integral $w-z$. Project on the three disjoint colors to get
$$
 V\ge\frac{w^2}{ec}+\frac{(z-xw)^2}{cx(1-x)}.                  \tag{1}
$$
At $e=0$ take the first term as zero. The side degree sum is at least $h-P\ge h-2he+w$. If $x\le A$ this implies
$$
 z-xw\ge h[(1-2x)c-e]+(1-x)w.
$$
In using $h\ge L$ here, the bracket can in principle be negative. In fact it is positive for the listed rows whenever $(1-2A)(1-E)\ge E$. For other rows the following replacement gives the same certified bound without this sign assumption. Use $w\ge e(2h-m-(1/4-m/2)E)$ **before** substituting $h=L$. The coefficient of $h$ then becomes $1-2x\ge0$. Thus in all cases
$$
 z-xw\ge y(e)=L[(1-2A)(1-e)-e]+(1-A)e\delta .
$$
The checker verifies $y(E)>0$ and the strict quadratic
$4y(e)^2>v-e(v+\delta^2)$ over $[0,E]$ by its clipped minimum. This contradicts (1), proving $x>A$. The same degree deviations were used jointly in (1).

The retained relative omission caps are $k/n,j/n$ by
$m\ge\max\{(1-A)(1-k/n),(1-j/n)/2\}$. The normalized retained density $h_K$ satisfies
$$
 L\le h_K\le H+(\sqrt{vE}+E^2/4)/(1-E)^2.
$$
The upper uses $P=2he-w-I$ and centered Cauchy. Divide by $x(1-x)\in[A(1-A),1/4]$ to bound $1-h_K/[x(1-x)]$ between $d/10^4$ and $d'/10^4$, $d'=10^4(1-4L)$. Apply [H17's chronological comparison](../round-3/FOCUS2_CLOSURE.md#chronological-certificate), with parameters $n,F,k,j,10^4A,5000,d,d'$. It uses the actual restricted history and its nested endpoint sets. The two insertion counts and active sets remain unchanged on their respective idle windows. The signed three-clock slopes, downward-rounded split debit and directed grid bounds are those of the cited proof, including both incident cells on a shared face. The replay recomputes every retained loss and checks its recorded floor in trillionths. The normalized retained score upper is $U=B_+-\text{loss}$ with $B_+=.04372729422144104837$.

### Paying for all exterior labels

Set $\lambda=.4$, $K=\lambda(2L-E/4-\lambda/2)$, $R=\lambda\sqrt{vE}$ rounded up. The tangent to $P^2/2$ at $\lambda e$ gives
$$
 P^2/2\ge\lambda eP-\lambda^2e^2/2\ge Ke^2-Re.
$$
Use the [deletion inequality](UNIFORM_DELETION.md) before taking a derivative. Give deleted labels weight $1+t$, with the prescribed positive integer $t$ for an all-order test. Keeping just the $P^2/2$ part of the prefix price gives
$$
 q\le\frac{C_+(1+te)^4+tU(1-e)^4}{1+t}
            -t(Ke^2-Re),\qquad C_+=.044978.                   \tag{2}
$$
Here the multiplier is unrestricted above one, because we use the global **upper** for the first term. The right side is increasing in $e$ by expansion. Its linear and cubic coefficients are nonnegative since $C_+>U>0$, $t\ge1$, and the quadratic coefficient is positive by $6(C_+t+U)>(1+t)K$. Evaluate at $E$ and round up. For rows marked $t=0$ instead use the necessary condition at a global maximum. Its contradiction margin is at least
$$
 (1-E)^4(B_- -U)-(6B_- -K)E^2-RE>0.                            \tag{3}
$$
Indeed $(1-4e)C-c^4U+P^2/2$ is bounded below by this expression since $e<1/4$ and $6B_->K$. It must be nonpositive at a maximizer. These are different certificates and only (2) supplies an all-order upper. The rotated root tests in (2) and the variance bound are evaluated on the same deleted set. They never add the losses of alternative deletion schemes.

All extraction arguments work first on finite sequences. Keep colors on a common subsequence and take limits of the scalars, with vanishing errors for integral deletion endpoints. When using (1), $e=0$ follows also directly by applying Cauchy to the two retained sides. The strict bipartite step operates at finite size. Induced restriction can only preserve or increase successes among retained labels. The signed clock inequality passes to limiting caps and means by its closed cell comparison, or by taking the strict upper and lower inputs in the table with vanishing errors. The [sampling and comparison argument](INDEPENDENT_PRICING.md#4-limits-and-dependencies) bounds marked laws as well.

## Replaying the two ledgers

Run `python3 -BS global5.py` from this directory and compare [the log](certificates/global5.log). The script checks SHA-256 digests of v3 and the E6 ledger, replays fifteen fixed strips using the exact Round III clock recurrence, and compares the full output bytes. The switch `--write` regenerates the CSV. In the tuples `STRIPS`, $L,H,v,E$ are scaled by $10^6$, $m,A,d/10^4,d'/10^4$ by $10^4$, and the final integer is the floor of the retained loss times $10^{12}$. A rule such as P205000v1 identifies a unique tuple by scaled $L,v$.

Each input uses the inherited $[s_l,s_u]\times[L_0,H_0]\times(d_0,D_0]$ convention. Earlier pointwise tests remain in force. For every strip containing the whole density interval, $V<L_0-4L_0^2-d_0$ since $\sigma>d_0$ and $h-4h^2$ decreases. The first whole exclusion takes the indicated score upper and gap or (3) only. The CSV gap is rounded down to $10^{-12}$. The least all-order gap is $.000024101717$ and the least global-only contradiction is $.000013303678$. A tail cut otherwise keeps the enlarged closed upper $\sigma\le L_0-4L_0^2-v$. Rules I4 and I0 impose (6) of [the independent-set test](INDEPENDENT_PRICING.md) with $H_1=H_0$ and respectively $r=3/4,1$. To encode a weak lower using the strict-input convention we subtract $10^{-12}$ after downward rounding and retain the larger of that result and $d_0$. No lower endpoint including $10^{-3412}$ is weakened. Both updated scopes give full exact endpoints, with blanks for an empty remainder. Closed shared faces can be assigned to the least original containing ID. Counts are by ID, never by volume, and a SPLIT need not be realized.

The numerical bounds depend on the analytical proofs of the chronological and split estimates as specified above. The script verifies the directed arithmetic, with no claim of a proof-assistant formalization. Inheriting the 431 boxes as a global cover requires the parent localization theorems. The strip and independent-set theorems themselves do not depend on that cover.
