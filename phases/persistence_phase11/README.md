# Phase XI — Odd cycle exclusion by activation boxes
Research draft. Not externally reviewed or formally verified.

## Scope
Let T(G) count nontriangular edges and Q_n maximize the sum of T along edgewise filtrations. The earlier Phase VI asymptotic equivalence and Phase VII certified lower bound C_*>0.0437272 are assumed when comparing to the first Betti total persistence optimum. The result here concerns exact complete blow-ups of C5 as prefixes for Q_n, not arbitrary graphs containing a five-cycle, nor arbitrary Betti-maximizing filtrations. No global upper bound improvement is claimed.

## 1. General activation inequalities
Partition vertices into five nonempty independent sets V_i, indices modulo five, with masses w_i=|V_i|/n. The prefix H contains exactly all edges between V_i and V_{i+1}. Write h=sum_i w_i*w_{i+1}. Any remaining edge, whether within a set or between nonconsecutive sets, already has a common neighbor in H. Thus no suffix edge can be nontriangular. All prefix edges were nontriangular at their insertion; the normalized prefix contribution is h^2/2+O(n^-2).

For each suffix state let a_i be the fraction of V_i incident to an internal edge or to a new edge toward V_{i+2}, and b_i the fraction incident to an internal edge or to a new edge toward V_{i-2}. Let s be the number of new suffix edges divided by n^2. Every chord block i,i+2 is supported on its corresponding a_i and b_{i+2} sets. Each internal block is supported on the intersection of a_i and b_i, with at most half the square of the smaller size in edges. Consequently,

s <= sum_i w_i*w_{i+2}*a_i*b_{i+2} + (1/2)sum_i w_i^2*min(a_i,b_i)^2.

A live prefix edge between V_i and V_{i+1} must have neither endpoint in the corresponding activation set (a_i and b_{i+1}). Otherwise a triangle is completed using an existing prefix edge. Thus

T(G)/n^2 <= sum_i w_i*w_{i+1}*(1-a_i)*(1-b_{i+1}).

Additional triangles from two suffix edges may destroy more edges, so the latter is an upper bound, not necessarily an equality. These inequalities hold for arbitrary suffix order, even those interleaving all blocks.

## 2. Integer box certificate for equal weights
Let w_i=1/5 and K be a positive integer. Cover [0,1]^10 by K^10 closed boxes with lower corner coordinates A_i/K,B_i/K (integers 0 through K-1) and upper corner (A_i+1)/K,(B_i+1)/K. The previous two inequalities imply within a box:

s <= S/(50 K^2), where S=2 sum_i (A_i+1)(B_{i+2}+1)+sum_i min(A_i+1,B_i+1)^2;
T(G)/n^2 <= L/(25 K^2), where L=sum_i (K-A_i)(K-B_{i+1}).

For j=1,...,15 K^2 define L_j=max{L: S>=j}. If (j-1)/(50 K^2)<s<=j/(50 K^2), integrality of S gives the stated live upper bound L_j/(25 K^2). L_j is nonincreasing. Integrating the step upper envelope and adding the prefix yields

U_K=1/50+sum_j L_j/(1250 K^4).

For finite n, the right endpoint sum of this monotone envelope is bounded by its integral; the prefix rounding term tends to zero. Thus U_K is a rigorous asymptotic upper bound for arbitrary edgewise suffixes of an equal C5 blow-up.

The C++ program enumerates every box up to cyclic rotation: encode a pair (A_i,B_i) by A_i*K+B_i and rotate so the first code is a smallest one. Repeated minimum codes may lead to duplicates but no omissions. It stores the maximum L for each S, then forms suffix maxima. Counts for K=4,6,8 are 243848,12948594,223224352 respectively. The separate NumPy program independently enumerates all 6^10=60466176 boxes without symmetry reduction and checks each K=6 bin. The K=8 certificate gives U_8=105221/2560000=0.041101953125, below the previous lower bound 0.0437272. K=6 already suffices, with U_6=68689/1620000.

## 3. Open neighborhood exclusion
If all weights w_i <= q, replace each product w_i*w_j by q^2 in the nonnegative activation bounds. Compared with equal weights, both capacity and live mass bounds are multiplied by lambda=25 q^2. Also h^2/2 <= lambda^2/50, and the suffix length is <= (15/2)q^2=0.3 lambda (the sum of capacities of all missing blocks). Changing variables in the step envelope integral therefore bounds the full normalized score by lambda^2 U_K = (5q)^4 U_K. For q=2031/10000, K=8, this is exactly 1790367223428291141/40960000000000000000 = 0.04371013729072976..., strictly less than 0.0437272. Thus every five-cycle blow-up prefix with all w_i<=0.2031 is asymptotically excluded (for sequences satisfying that condition or limiting weights strictly inside it). The proof allows arbitrary suffixes. This is not exclusion of all positive weights.

## 4. Restricted block-model weight sweep
In the Phase IX block model, after the full C5 prefix, use 10 remaining blocks (5 chords, 5 internal clique expansions). At each state the live set of entire prefix blocks is exact. For a chord of area c, let A>=B be masses killed at the two endpoints and K0 the mass kept. The achievable optimal contiguous-block contribution is c*(K0+A/2+B^2/(6A)) (with zero bonus if A=0). For an internal block of area c=w_i^2/2, it is c*(K0+A/3). The prefix contributes h^2/2. A 1024-state DP optimizes block order. Enumerate positive integer weight compositions for denominators 5,10,20,30,40 up to the dihedral action (11155 representatives total, including repeated fractions). `search.cpp` uses floating point to identify candidates. `verify.py` recomputes the exact rational DP for the five reported weights. `certify.cpp` independently computes integer ceiling bounds for every transition on all enumerated weight vectors, in units of 10^-12; there are 11 contributions including prefix, so the accumulated overestimate is at most 11*10^-12. `weighted_upper.csv` contains certified upper bounds for the discrete sweep. This does not bound arbitrary continuous weights or arbitrary interleaved suffixes. Largest candidate on the scanned grids is 2537/60000, and largest certified upper bound is 0.042283333336. The maximizers increasingly favor small weight classes; this is suggestive, not a theorem about the limiting maximizer.

## Reproduce
From this directory with C++17 and Python 3 + NumPy:
```
g++ -O3 grid.cpp -o grid
for k in 4 6 8; do ./grid $k > grid$k.csv; done
g++ -O3 search.cpp -o search
./search 5 10 20 30 40 > weighted.csv
g++ -O3 certify.cpp -o certify
./certify 5 10 20 30 40 > weighted_upper.csv
python verify.py
```
The K=8 loop is comparatively large. No Lean proof, GitHub update, or novelty claim. Next: exclude larger weight regions using nonuniform activation boxes, and treat near-degenerate weights by comparison to bipartite constructions; do not infer general odd-cycle elimination from this result.
