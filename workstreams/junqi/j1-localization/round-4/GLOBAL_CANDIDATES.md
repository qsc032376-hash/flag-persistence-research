# M20 supplement · Thirteen additional boxes excluded for global maximizers

**CLOSED-GLOBAL only.** The 431 outer boxes in the
[arbitrary-order ledger](remaining_boxes_v3.csv) remain unchanged.
On the question of **global** maximizers, the following seven
strips discard a further thirteen of those boxes, leaving 418
candidates. The result gives no upper below $B_*$ on the thirteen.

Use $L\le h\le L+w$ and $V\le v$. The table scales $L,w,v,E$
by $10^6$, and $m,A,d,d'$ by $10^4$. The notation for the peeling
threshold $m$, deletion cap $E$, retained normalized minimum aspect
$A$, relative mean omission interval $[d,d']$ and caps $k/60,j/60$
is as in [M20](GLOBAL_ROUND4.md). Each grid uses $n=60,F=16$.

| $L$ | $w$ | $v$ | $m$ | $E$ | $A$ | $k,j$ | $d,d'$ | v3 IDs |
|---:|---:|---:|---:|---:|---:|---|---|---|
| 210000 | 5 | 3 | 4010 | 8730 | 4938 | 13,12 | 1590,1600 | 490 |
| 220000 | 15 | 10 | 4085 | 10600 | 4916 | 12,11 | 1180,1200 | 413 |
| 230000 | 38 | 30 | 4205 | 20200 | 4852 | 11,10 | 752,800 | 325 |
| 235000 | 38 | 30 | 4280 | 17900 | 4865 | 10,9 | 556,600 | 238,335 |
| 240000 | 165 | 30 | 4255 | 10610 | 4899 | 10,9 | 363,400 | 246,253,260,343,350,357 |
| 245000 | 38 | 30 | 4335 | 9870 | 4904 | 9,8 | 170,200 | 267 |
| 246000 | 38 | 30 | 4335 | 9210 | 4907 | 9,8 | 131,160 | 274 |

Run `python3 -BS global_candidates.py` and compare
[the receipt](global_candidates.log), after the v3 ledger replay.
The [checker](global_candidates.py) tests each box by closed density
containment and $V\le h_{\min}-4h_{\min}^2-\sigma_{\min}$.
No box is counted twice. A box here refers to the surviving v3
endpoints, with all inherited exclusions still in force.

## Proof

Use the M20 peeling proof through the variance obstruction to
deleting mass $E$, giving a bipartite core of mass $c=1-e$,
$e\le E$. As in [M16](FOCUS1_ROUND4.md), if its normalized smaller
part has mass at most $A$, the full degree sum on this part minus
the expected sum at constant degree $2h$ is at least
$$
 h-me-2hcA\ge L(1-2A)-E(m-2LA)>\sqrt v/2
$$
since $m>2LA$. This contradicts Cauchy on the centered indicator.
Apply the same mean and cap checks and signed chronological
comparison as M20. Denote its retained loss by $\lambda$, so the
normalized retained upper is $U=B_+-\lambda$. Here
$B_+=.04372729422144104837$, with $B_+-B_*<10^{-19}$.

Let $C\ge B_*$ be the unrestricted asymptotic designated optimum.
Suppose a maximizing marked history lies in the strip. By marked
sampling take finite sequences converging to its score and moments.
Indeed sampling gives a limiting lower score at least $C$ and the
unrestricted upper forces convergence. Apply the peeling on these
sequences and take convergent subsequences of all five scores
$q_j$ counting successful disjoint comparisons with $j$ deleted
labels. Fewer-label credits vanish. We have $\sum q_j=C$ and
$q_0\le c^4U$ by restriction.

Use the first-order consequence of
[H23](GLOBAL_VARIATIONAL_RIGIDITY.md). For each rational $t>0$
replicate the deleted labels in relative weight $1+t$ and the
others in weight one. In the blow-up replace each edge in order by
its complete block, with within-label edges last. The original
prefix is triangle-free and all successful comparisons on four
distinct labels persist with the indicated multiplicities. In
particular replicating an endpoint creates no earlier witness
inside its own block. Thus
$$
 (1+te)^4C\ge\sum_{j=0}^4(1+t)^j q_j
 \ge (1+t)C-tc^4U.
$$
The argument applies directly to the possibly sample-dependent
peeling sets. Let $t\downarrow0$ to obtain $(1-4e)C\le c^4U$.
Since $1-4e>0$, this contradicts
$$
 (1-4e)B_*-c^4U
 \ge (1-E)^4(\lambda-10^{-19})-6E^2 B_+ >10^{-6}.
$$
Here $c^4-(1-4e)=6e^2-4e^3+e^4\le6E^2$.
The final bound is checked for all seven closed inputs.
This margin measures the strict contradiction to stationarity.
It is not a score gap from the biclique benchmark.
