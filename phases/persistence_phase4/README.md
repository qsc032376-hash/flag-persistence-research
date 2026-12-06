# Infinite counterexample families for Beers–Botnan Conjecture 34

Research draft, 2026-12-05. Reference: Beers and Botnan, *Extremal Betti Numbers and Persistence in Flag Complexes*, SoCG 2025, DOI 10.4230/LIPIcs.SoCG.2025.14 (Theorems 16 and 31; Conjecture 34). https://drops.dagstuhl.de/storage/00lipics/lipics-vol332-socg2025/html/LIPIcs.SoCG.2025.14/LIPIcs.SoCG.2025.14.html

## Theorem
For every even n >= 12 and every odd n >= 21, over every coefficient field, there exists a full edgewise filtration of K_n whose degree-one total persistence strictly exceeds the maximum over filtrations passing through the balanced complete bipartite graph. In particular Conjecture 34 fails for every n >= 20. This is a mathematical draft, not a peer-reviewed or formally certified result.

## Proof
Write n=2m+epsilon, epsilon in {0,1}, and p=m, q=m+epsilon. In the balanced case construct the bipartite prefix in increasing vertex order, alternating sides and adding all edges to earlier vertices on the opposite side. Theorem 16 certifies its pointwise optimality up to pq edges. Theorem 31 certifies the balanced continuation below (the choice when n is divisible by 8 is one of two optimizers).

In the unbalanced case share the first 2m-1 vertex prefix with the balanced path (K_{m,m-1} plus isolated vertices), then put every remaining vertex on the larger side and add its edges to the smaller side. The resulting graph is K_{m-1,m+epsilon+1}. In both paths add all remaining edges internally according to the following explicit rule.

For sides of size P,Q with Q-P=d, let j be floor((3m-1)/4) if epsilon=0, or floor((3m+5)/4)-1 if epsilon=1. Maintain a distinguished clique in each side (size 1 initially), with all other vertices isolated within that side. First grow the larger side clique to size j+d, then the smaller to size j. For i=j+1,...,P, grow the larger side to i+d, then the smaller side to i. Growing a clique from k-1 to k means adding exactly k-1 edges to the next vertex, in increasing endpoint order. This gives complete K_n, one edge per step. For balanced sides take (P,Q,d)=(p,q,epsilon), and for unbalanced take (P,Q,d)=(p-1,q+1,epsilon+2). All sizes are admissible in the theorem's ranges.

For the join of the two internal graphs, the first Betti number is (c_A-1)(c_B-1) over any field by the reduced homology join formula. During an expansion to clique size i, there are i-1 consecutive edge steps with reduced component count P-i (or Q-i). Hence the inclusive suffix total is

S(P,Q,j,d) = (P-1)(Q-1)
 + sum_{i=2}^{j+d} (i-1)(P-1)(Q-i)
 + sum_{i=2}^{j} (i-1)(P-i)(Q-j-d)
 + sum_{i=j+1}^{P} [(i+d-1)(P-i+1)(Q-i-d) + (i-1)(P-i)(Q-i-d)].

Include the bipartite graph in S, exclude it from the preceding prefix. The balanced total H_n is exact by Theorems 16 and 31. Let U_n be the explicit unbalanced total. For even n the prefixes have identical Betti profiles up to stage m^2-1; the balanced exclusive prefix includes that stage but the unbalanced exclusive prefix does not. Its Betti number is m(m-2). Therefore the difference of the exclusive prefix totals is L=m(m-2).

For odd n the prefixes agree through m^2-1. At m^2 the balanced Betti number exceeds the unbalanced by 1; for stages m^2+t with 1<=t<=m-2 both Betti numbers are m^2-2m+t. The unbalanced exclusive prefix ends at m^2+m-3, and the balanced one ends at m^2+m-1. The two extra balanced stages contribute m^2-m-2 and m^2-m-1. Thus L=2m^2-2m-2.

Consequently U_n-H_n=S(p-1,q+1,j,epsilon+2)-S(p,q,j,epsilon)-L. Write m=4t+r, r in {0,1,2,3}. Expanding the finite sums with the usual formulas for sums of powers yields the following polynomial table (entries equal twice the gain).

| r | even n | odd n |
|---|---|---|
| 0 | 27t^3-50t^2+17t-2 | 27t^3-56t^2-17t+10 |
| 1 | 27t^3-29t^2-4t | 27t^3-35t^2-46t+4 |
| 2 | 27t^3-8t^2-15t-2 | 27t^3-17t^2-44t-10 |
| 3 | 27t^3+13t^2-16t-6 | 27t^3+4t^2-51t-22 |

For the even column substitute t=s+2 for r=0,1 and t=s+1 for r=2,3. For the odd column substitute t=s+3 for r=0,1 and t=s+2 for r=2,3. Every resulting polynomial has a positive constant and nonnegative coefficients. Since s>=0, the claimed inequality follows, and the theorem is proved, conditional only on the cited published theorems. Note that the gain is for an explicit family and is not the global optimality gap.

## Verification
- `python verify.py`: standard-library exact integer calculations for n=12..101; independently recomputes balanced suffix using edge-by-edge DP and checks explicit full orders and component profiles for n=12..32.
- `python rational_check.py`: exact rational triangle-boundary rank in spanning-forest cycle coordinates at every edge step for n=12,14,21.
- `python symbolic_check.py`: optional SymPy symbolic summation and positivity certificate for the eight polynomials.
- `results.csv`: gain data; negative values at some odd sizes do not rule out other counterexamples.

Not established: minimal counterexample size, global maximum, optimal unbalanced split, novelty relative to unpublished work, independent external review, Lean formalization. Previous GF(2)/GF(3) checks were rerun from Phase III. No GitHub changes made.
