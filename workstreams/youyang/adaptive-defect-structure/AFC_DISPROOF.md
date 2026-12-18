# The adaptive fill-first cut conjecture is false

**DISPROVED — EXACT FINITE COUNTEREXAMPLES AND A CERTIFIED INFINITE FAMILY.**

Conjecture AFC (stated in the first version of [ADAPTIVE_PARTITIONS.md](ADAPTIVE_PARTITIONS.md)) asked whether every bipartite triangle-free $H$ satisfies
$$
Q^*(H)\ \le\ \max_{(A,B):\,H\subseteq K_{A,B}}\Big[Q^*(K_{|A|,|B|})-\tfrac{m(m+1)}2\Big],\qquad m=|A||B|-|E(H)| .
$$
It holds for every $n\le7$ (Theorem A4, exhaustive). It fails at $n=13$ and along an infinite family.

## The witness

Use the skew-rectangle schedule of PR #8 (`../../junqi/second-order-rigidity/COUNTEREXAMPLES.md`, three-parameter family). Let $A=X\sqcup C$ and $B=Y\sqcup U$, with $|X|=s$, $|C|=c$, $|Y|=e$, $|U|=v$. Let $H=K_{A,B}\setminus(X\times Y)$. Every vertex of $X$ sees $U$, every vertex of $C$ sees all of $B$, and $v\ge1$. So $H$ is connected, its bipartition is forced, and the AFC maximum has a single term.

The order is:

1. a clique on $Y$;
2. $U\times Y$, one $U$ row at a time;
3. a clique on $C$;
4. a clique on $U$;
5. every remaining pair, including the holes.

$Q_H(\pi)$ is an exact lower bound for $Q^*(H)$. The AFC value uses the exact formula $Q^*(K_{p,q})=pq(pq+1)/2+S^*(p,q)$ (Theorem L).

| $(s,c,e,v)$ | $n$ | $Q_H(\pi)$ | AFC value | excess |
|---|---|---|---|---|
| (1,1,4,7) | 13 | 574 | 573 | **+1** |
| (10,5,40,75) | 130 | 5 293 125 | 5 112 505 | **+180 620** |
| (20,10,80,150) | 260 | 85 190 250 | 82 575 510 | **+2 614 740** |
| (30,15,120,225) | 390 | 432 128 625 | 419 357 758 | **+12 770 867** |

The $n=13$ instance is $K_{2,11}$ with one vertex of the 2-side missing four vertices of the 11-side. Its witness order is the one above.

For $n\ge130$ the witness score even exceeds $Q^*(K_{p,q})$ itself: removing $X\times Y$ makes this aspect *more* persistent. All values were computed twice:

- `afc_counterexample.cpp`, with incremental triangle detection and a rolling $S^*$ DP;
- `afc_check.py`, which recomputes every live original from scratch with integer bitsets and uses the separate $S^*$ of `common.py`.

The two implementations agree exactly (`afc_counterexample.log`).

## Infinite family (certified)

Take $a=3/26$, $s=a\cdot\frac23$, $c=a/3$ and $e=4/13$; these are the instances $(10k,5k,40k,75k)$. PR #8 proves that the schedule's score tends to the displayed polynomial
$$\liminf_k Q_{H_k}(\pi_k)/n^4\ \ge\ 0.0187533\ldots .$$
The AFC value satisfies $\big(Q^*(K_{p,q})-m(m+1)/2\big)/n^4\to F(a)-D^2/2$. By the sound lattice bound of [PATH_REGRET.md](PATH_REGRET.md) (Lemma R1, $N=200$, exact rationals), this limit is at most $0.0183428\ldots$. The limiting excess is therefore at least $4.105\cdot10^{-4}$ (`afc_continuum_certificate.py`). So AFC fails for every sufficiently large $k$, and its continuum form fails too.

## Where it fails, and where it does not

Scanning this family over all $(s,c,e,v)$ with $n\le40$ gives 1148 violating tuples. The largest aspect among them is $p/n=10/39\approx0.256$.

In the continuum (numerical, not certified), the best gap of the family against $F(a)-D^2/2$ is:

| $a$ | 0.10 | 0.15 | 0.20 | 0.25 | 0.28 | 0.30 | 0.35 | 0.40 | 0.4326 |
|---|---|---|---|---|---|---|---|---|---|
| gap | +3.3e-3 | +3.0e-3 | +2.1e-3 | +9.4e-4 | +3.0e-4 | −5.0e-5 | −4.2e-4 | −6.2e-4 | −8.1e-4 |

An independent randomised local search over chronologies (`afc_local_search.cpp`, `afc_local_search.log`) gives the same picture:

- at aspect $0.05$–$0.25$ it rediscovered a violation ($n=18$, $p=2$, excess 2);
- at aspect $0.38$–$0.50$ it found none in 200 instances with $n\le24$.

**Consequences.**

- The same-cut fill-first comparison is not a valid principle at skew aspect, even for connected bipartite prefixes. Being on the wrong side of the profile's maximum lets defects *help*.
- None of this approaches the benchmark: every value is far below $B_*\approx0.0437$. Theorem M (aspect $[0.42,0.45]$, capped) is unaffected.
- **Corrected conjecture AFC$_\alpha$ (OPEN).** AFC holds for cuts whose aspect lies in a fixed window around $\alpha_*$, for example $[0.30,0.50]$. The evidence is the table above and the local search; there is no proof. A global replacement must compare with $\max_aF(a)=B_*$ rather than with $F$ at the prefix's own aspect.

Proving AFC "for arbitrary size" is therefore impossible. What can be proved is Theorem A4 for $n\le7$, Theorem M in the capped window, and the identities of [UNIFIED_NONBIPARTITE.md](UNIFIED_NONBIPARTITE.md).
