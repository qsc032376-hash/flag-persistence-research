# M28 · E6 row 66 and twelve other coarse cells plus row 23

**Row 66 remains OPEN.** Keep ID 66 of [the original ledger](../../e6-chain/ledger.csv), indices $(7,8,7,0,0,0,0)$ and the [full canonical domain](../../e6-final/domain/README.md):
$$
 x\in[7/16,1/2],\quad y=1-x,\quad h\in[7/32,1/4],\quad
 10^{-3704}\le\sigma\le1/128,\quad D\in[0,1/32].
$$
Both maximum-degree orientations $p=x,y$ are allowed. Keep $P_{\rm chart}=\kappa_{\rm chart}=0$ and $I=h+D-xy$ internal to the complement of the fixed pivot neighborhood. No replacement cut changes these original restrictions.

### Continuous reduction across variance levels

For the entire row, [weighted Mantel (4)](INDEPENDENT_PRICING.md) with $P=9/16$ gives
$\sigma\ge h(1-P-h/P)$. The right side decreases over the row and at $.226$ is strictly larger than $1/128$. Thus the **whole initial interval through $.226$ is infeasible**, including high-variance projections and both orientations. The actual necessary inequality is retained beyond this cutoff. At the opposite end keep the earlier high-density gate and the [Round IV high-density tests](../round-4/ROW66_ROUND4.md). Additional [M29 strips](GLOBAL_RECERTIFICATION.md) apply on their full intersections, e.g. for $h\in[.245,.245038]$ or $[.246,.246038]$ the all-order allowance is now $V\le.00003$ and for $h\in[.245,.245165]$ or $[.246,.246165]$ the global-only allowance extends to $.00010$. These are different comparisons.

Apply the [Focus tail price](FOCUS1_ROUND5.md) wherever its moment and extraction assumptions hold. The [uniform deletion criterion](UNIFORM_DELETION.md) also applies on the actual retained cut if its normalized parameters are met. In particular a deletion of mass at most $.015$ with normalized retained smaller mass at least $.45$ and relative caps at most $.10$ suffices for the global obstruction under that theorem. No degree condition on the fixed pivot alone establishes this property. The original and new exclusions overlap. Each is applied directly, without adding their score deficits. On the remaining range the all-order cap from the [source](../../e6-chain/ledger.csv) remains $11244256319404501/250000000000000000$. We cannot bridge all higher-variance labels to a controlled deletion or contact history there.

### E6 before the independent all-order upgrade for row 5

On the **52 initially open** E6 rows the [independent-set pricing theorem](INDEPENDENT_PRICING.md) disposes of these complete cells in the **global-maximizer scope**, all boundaries included:

| IDs | Coverage |
|---|---|
| 4, 5, 7, 8, 10, 11, 13, 14, 16, 17 | On $h\ge.2$, $p\ge2h>3/8$ rules out $p=x$. In the other orientation $p=y\ge5/8$ contradicts (3) with (1). |
| 18, 19 | $h\le7/32$ and $\sigma\le1/128$ contradict (6) on $h\ge.2$, including both orientations. |
| 23 | The two-moment calculation (7) covers the other orientation after the moment contradiction for $p=x$. The 97 leaves comprise 8 structural contradictions and 89 stationary contradictions, the latter with gap at least $.000102245324$. |

All three arguments use the uniform low-density comparison on $h\le.2$ as needed. Each original ID and interval is pinned by [global5.py](global5.py) and the exact ledger digest. The [receipt](certificates/global5.log) therefore leaves 39 E6 IDs in the global-maximizer accounting. These thirteen exclusions alone leave the all-order count at 52. The [separate all-order upgrade of ID 5](ROW5_ALL.md) then leaves **51** there and still **39** for global maximizers. No subtraction is made between this chart and the 431 prescribed-edit boxes.
