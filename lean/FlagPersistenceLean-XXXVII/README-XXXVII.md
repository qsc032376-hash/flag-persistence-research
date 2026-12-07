# Lean-XXXVII — Three-coordinate monotone path certificates

Scope: arbitrary triangle-free prefix H and arbitrary suffix, prefix-only Q*. The finite path theorem is unconditional. The macroscopic certificate uses XXXIII's local-cut bounds, XXXV's internal survival bound, XXXVI's cross support bound, and the archived strict lower benchmark B0=0.0437272 (below Junqi's certified B*). No global upper constant improvement or Lean verification is asserted.

## 1. Exact block-state path relaxation

Fix a nontrivial cut A,B. Classify every suffix edge as AA, BB or AB. Let r=(r_A,r_B,r_X) be the counts of inserted suffix edges of each type and let U(r) be any upper bound on the number of surviving original edges in every completion with precisely these counts. Let R denote the total available counts. Define D(0,0,0)=0 and
 D(r)=U(r)+max_{j:r_j>0} D(r-e_j).
Every actual suffix traces a monotone unit-step path from 0 to R and earns at most its summed state caps. Induction gives
 Q*(H)<=h(h+1)/2+D(R).
For the strongest possible statewise cap U(r)=max over actual completions, this dominates the independent time-layer bound: every path visits just one state at each total r_A+r_B+r_X. It need not be exact, since maxima at consecutive block states may be attained by incompatible completions. This is a distinct relaxation from optimizing each protected cardinality independently.

## 2. A computable normalized capacity envelope

Write a=|A|/n<=1/2, b=1-a, d=D_cross/n^2, h=|H|/n^2. Take a locally stable cut (every maximum cut qualifies); XXXIII gives I/n^2<=d and h<=ab. At a suffix state write x,y,m for the normalized REMAINING missing pair counts in AA, BB and AB. Let g_c(s)=max(cs/2,cs-s^2/2), nondecreasing in c,s>=0. Define
 S_a(x,eta)=max{s in [0,a]: g_(a-eta)(s)<=x}, for 0<=eta<a.
 Analogously define S_b. For any fixed 0<eta<min(a,b), XXXVI implies cross live mass <= S_a(x,eta)*S_b(y,eta)+(1-2eta)*m/eta+o(1). At m=0 the eta=0 version is valid: any live cross edge must have both endpoints internally isolated, since there are no missing cross pairs. Uniform finite-size rounding vanishes on fixed grids; alternatively take subsequential limits of finite degrees/support sizes.
The largest balanced all-missing rectangle R satisfies R^2<=D_cross. From XXXV, internal live mass <= min(d,sqrt(d)*m*(1/a+1/b)) (up to vanishing finite normalization errors). This follows from b*x_A<=rho*m and a*x_B<=rho*m for internal protected masses x_A,x_B and rho=R/n. It is zero when m=0.
Thus a monotone-in-(x,y,m) capacity upper envelope U is the minimum of ab and
 min(d,sqrt(d)*m*(1/a+1/b))
 + min_eta [S_a(x,eta)*S_b(y,eta)+(1-2eta)*m/eta].
Use a fixed finite list of positive eta values and also eta=0 when m=0. In a parameter box a in [p,q], d<=d0, replace a by q for support cap, a-eta by p-eta for g coefficient; replace b by 1-p for cap, b-eta by 1-q-eta for coefficient. Replace ab by q(1-q), d by d0, and the two inverse sizes by 1/p,1/(1-q). All replacements increase the bound. Round outward.

## 3. Coarse path certificate with incomplete-chunk slack

Choose upper masses Amax>=a^2/2, Bmax>=b^2/2, Xmax>=d0. They upper-bound actual initial missing counts (ignoring original internal edges is safe). Partition each of these upper masses into consecutive chunks of size step, except the last which may be shorter. Equivalently pad each real block's event list by fictitious zero-reward events at the end to its upper mass. The three lists have fixed chunk lengths. Order chunks by their FIRST event in the real/padded chronology, respecting each block's list order. At the start of a chunk of type j, all earlier chunks of type j are complete, so the actual remaining mass of that type is at most the sum of its not-yet-started chunks. In another type, at most one previously started chunk can be incomplete, since chunks are consecutive in that type's event list. Thus its remaining mass is at most the sum of not-yet-started chunks PLUS the immediately preceding chunk length, clipped to its initial upper mass. Actual remaining missing counts never increase. Every real event belonging to the current chunk has reward at most the capacity U evaluated at these upper masses at the chunk start. Charge its full chunk length times this cap; the fictitious events add only nonnegative overestimate.

Use remaining chunk counts (i,j,k) and exact remaining chunk masses r_A(i),r_B(j),r_X(k). For each possible next type, evaluate U at its current r and the other two coordinates' r at one MORE remaining chunk, capped at the initial coordinate. Multiply by the exact length of the chosen chunk and add the optimum on the state after its removal. Maximize over the at most three next types. This backwards dynamic program bounds all real paths, not merely paths which insert a whole chunk consecutively. In particular the extra one-chunk slack is necessary to cover interleaving; charging the full grid width for the last shorter chunk is unnecessary. At finite n choose chunk lengths by rounding normalized masses times n^2 (finitely many chunks, each rounding error O(1/n^2)); pad as needed, with at most vanishing mass discrepancy from the fixed grid. Monotone capacity and compactness of support fractions give the stated limsup certificate. Alternatively use converging subsequences of chunk orderings (finite set) and normalized state quantities. No interchange of limits and an unbounded optimization is needed. Add prefix upper mass ab squared/2.

## 4. Exact arithmetic implementation

certify.cpp takes integer arguments lo hi d step width in units of 1/R, R=10^6. For each a cell [p/R,q/R] use upper masses ceil(q^2/(2R))/R, ceil((R-p)^2/(2R))/R, d/R. Upper h=ceil(q(R-q)/R)/R. Compute low-degree support upper bounds by integer binary search for the first grid point where max(c*s,2*c*s-s^2)>=2*missing*R, clipping at side upper mass; if no such point, use side upper mass. The function g is increasing (strict for c>0), so this is an upper root enclosure; zero missing gives zero support. All products of scaled supports and defect terms are rounded up, including sqrt(d/R) via integer square root ceiling. At positive missing mass the eta=0 candidate is disabled by setting its extra term to the full h cap. At each DP transition use the own-coordinate exact remaining chunk mass and one-extra-chunk masses for the other two. DP accumulates integer capacity times integer chunk mass. Prefix plus suffix upper numerator has denominator 2R^2. The comparison with B0 is exact using 128-bit integers, with decimals used only for display. No floating-point optimization is part of the certificate.

## 5. Actual runs

The companion results.txt records all 13 completed runs (seven passed). In particular:
 a in [.49,.50], d<=.000003: upper .0436873028455
 a in [.485,.50], d<=.000002: upper .043721284301
 a in [.35,.38], d<=.000001: upper .043551994476
 a in [.25,.35], d<=.000005: upper .04309049654
 a in [.25,.32], d<=.000100: upper .043709152386
All are strictly below B0. Compared specifically to XXXVI, the first and last regions extend the allowable defect threshold for the corresponding split range. This does not establish novelty of coverage relative to all earlier phases. Failure of the other cells is not a counterexample.

## 6. Independent exact finite test

test.py enumerates all nonempty labeled triangle-free prefixes for n=3,4,5, and n=6 prefixes with at least six edges. Choose one exact maximum cut with deterministic tie-break. Enumerate all suffix subsets to compute exact per-block-state caps, per-time-layer caps, and exact suffix optimum by subset DP. Independently run the block-path DP. Assert exact <= block-path <= independent layer sum for each H.
Actual outputs (n, graphs, suffix subset states, block states, strict improvement over layer sum, exact block bound, exact layer bound):
3 6 18 18 0 6 6
4 40 572 372 0 40 40
5 387 42144 10047 30 387 357
6 2335 981760 120082 1626 1831 205
Total: 2768 graphs, 1024494 suffix subsets, 130519 block states, 1656 strict improvements, 2264 exact block bounds, 608 exact independent layer bounds. Max gain in these tests was one unit. Example: H=K_{2,3} plus an isolate, n=6; exact suffix optimum 22, block path 22, independent time layer bound 23 (prefix omitted in all three). This demonstrates temporal incompatibility already on small graphs. The exact per-block caps in this test require enumeration; the continuous certificate instead uses analytic bounds, not exact caps.

## 7. Limitations

Defects certified remain very small. No elimination of macroscopic concentrated rectangles or new unrestricted asymptotic constant. The coarse path envelope loses information within each block, and its analytic capacities need not be tight. No Lean kernel verification, peer review, or originality claim. Main only; collaborator branches unchanged.
