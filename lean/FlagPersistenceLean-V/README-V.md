# Lean-V: quantitative refinement of unrestricted schedules

## Scope and notation

Fix a finite triangle-free template F with k positive-weight classes, weights w_i>0 summing to one. Write h=sum_{ij in E(F)} w_i w_j and d_i=sum_{j in N_F(i)} w_j. For an integer blow-up with class sizes n_i, n=sum n_i, let Q count the original prefix edges that are still in no triangle after each edge insertion (including the triangle-free prefix itself). It does not count later-born edges. Phi(w) is the limsup of the optimum Q/n^4 over blow-ups with n_i/n tending to w_i, and arbitrary suffix order. The present proof concerns this lifecycle objective; it does not independently reprove its relationship to persistent homology for general filtrations.

For a positive integer vector m=(m_i), split class i into m_i equal-mass classes with weight w_i/m_i and the same prefix neighbors. Define B_m(w) as the maximum of the continuous block score from Lean-IV over **all** missing interclass block orders, with each block internally optimized and same-subclass edges appended last. The score includes the full prefix contribution h^2/2 and the original-edge lifecycle contributions during interclass blocks. If there are at least three refined classes, all prefix edges are dead when those blocks are complete, so appended edges have zero contribution. In the exceptional case of exactly two refined classes we ignore the nonnegative appended contribution: this convention is still a construction lower bound. For a scalar m we mean m_i=m for all i.

## Theorem 1: exact stratified sampling bound

For each finite blow-up and each suffix order, let D_beta be the number of successful DISJOINT pairs (e,f) where e is a prefix edge, f is a suffix edge, e remains triangle-free immediately after f, and the four endpoints have class multiplicity vector beta. Let n_i>=m_i. Define (r)_j=r(r-1)...(r-j+1) (zero when j>r). Then, at weights u_i=n_i/n,

    B_m(u) >= h(u)^2/2 + sum_beta (D_beta/n^4) * prod_i [ ((m_i)_{beta_i}/m_i^{beta_i}) / ((n_i)_{beta_i}/n_i^{beta_i}) ].       (1)

Only profiles with D_beta>0 need to be included, so every denominator is positive.

Proof. Independently choose m_i distinct vertices uniformly from class i, retaining the induced prefix and the induced suffix order. Treat each sampled vertex as a refined class of weight u_i/m_i. For any successful pair in the original graph whose four vertices are selected, the induced pair remains successful: removing vertices and their edges cannot create a triangle. Both e and f then correspond to distinct interclass blocks; in the weighted block blow-up no prefix copy of e can die before the end of f, since any triangle would project to a triangle in the sampled graph at that time. Same-subclass edges have not yet been added, so a triangle cannot project to a repeated vertex. Consequently the four disjoint selected vertices contribute the product of their four weights to the continuous block score. Distinct original successful pairs retained by a fixed sample correspond to distinct edge-pair contributions; no double counting. The prefix contribution is exactly h(u)^2/2 regardless of the sample. The probability that a given support is selected is prod_i (m_i)_{beta_i}/(n_i)_{beta_i}. Multiplying its weight by this probability and summing gives (1), because the maximum over refined block orders is at least the mean over all samples. The optimal internal block paths can only increase the score compared with the particular induced construction.

Conversely B_m(w)<=Phi(w): round the refined weights to integer class sizes and implement each interclass block with its optimal activation path (the finite sum in Lean-III converges to the continuous integral). Complete all same-subclass edges at the end. This realizes the block score to o(1) after division by n^4, and the original prefix is unchanged by refinement. Each fixed order has a continuous score as a function of positive weights: its internal extra is the integral of max(A*x,B*y), or its explicit continuous piecewise formula. Thus the finite maximum B_m is continuous. This allows the finite-sampling inequalities to be passed to the limsup even when n_i/n is merely convergent to w_i.

The prefix contributes |E|(|E|+1)/2 at finite n. The difference between the full suffix score and the disjoint suffix count is at most 2(n-2)|E|, since each prefix edge can share an endpoint with at most 2(n-2) distinct edges. Therefore the difference between Q/n^4 and h(u)^2/2+sum_beta D_beta/n^4 tends to zero uniformly (at most 1/(2n), by Mantel). In particular this sampling argument applies to the full normalized lifecycle objective, not just a disjoint-pair surrogate.

## Theorem 2: uniform refinement, a two-sided bound

For equal m>=3, put beta_m=(m-1)(m-2)/m^2. Every successful disjoint pair contains a prefix edge joining two different original classes, hence no profile has four endpoints in one class. The possible multiplicity partitions are 3+1, 2+2, 2+1+1, and 1+1+1+1. Their respective sampling factors (ignoring the denominators <=1 in (1)) are (1-1/m)(1-2/m), (1-1/m)^2, (1-1/m), and 1. All are >=beta_m. Hence

    h^2/2 + beta_m*(Phi(w)-h^2/2) <= B_m(w) <= Phi(w).       (2)

Taking m to infinity proves B_m(w)->Phi(w), without requiring B_m to be monotone. Inverting (2) gives the certified upper bound

    Phi(w) <= h^2/2 + (B_m(w)-h^2/2)/beta_m.

Unlike an ordinary block construction, an exactly optimized refined block value can be used on both sides. A numerical or feasible lower estimate of B_m must NOT be substituted into the upper bound. This is a weight-preserving approximation theorem for each fixed template, not a claim that a finite refinement suffices for exact equality.

## Theorem 3: adaptive additive bound

For any positive integer m_i (including 1 or 2), the sampling factor for a given support is at least 1-sum_i binom(beta_i,2)/m_i. To see this, (m_i)_r/m_i^r is the probability that r draws with replacement from m_i positions are distinct. Apply the union bound for collisions over all same-class pairs; the finite-population denominators in (1) can only improve the result. Thus the loss is at most sum_i T_i/(m_i n^4), where T_i=sum_beta D_beta binom(beta_i,2).

For a successful pair e,f, let a be the number of endpoints of e in class i (0 or 1), and b the number of endpoints of f in class i (0,1,2). Then binom(a+b,2)=a*b+binom(b,2). Bound by ALL ordered pairs consisting of one prefix edge and one suffix edge, whether successful or not. There are n_i D_i prefix edges incident with i (D_i=sum_{j~i}n_j), and the sum of endpoint incidences of suffix edges in i is n_i(n-1-D_i). There are binom(n_i,2) suffix edges within class i. Hence

    T_i <= (n_i D_i)*n_i*(n-1-D_i) + |E|*binom(n_i,2).

Normalize and pass to the limit, using the same argument as Theorem 2. This proves

    0 <= Phi(w)-B_m(w) <= sum_i (w_i^2/m_i) [d_i(1-d_i)+h/2] <= (3/8)*sum_i w_i^2/m_i.       (3)

The last inequality follows from d(1-d)<=1/4 and h<=1/4. One may take the minimum of the bounds (2) and (3) when both apply. Unlike (2), (3) permits low-mass classes to remain unrefined.

For a budget parameter R>0, choose m_i=ceil(R*w_i). Then sum_i m_i<=R+k, and

    Phi(w)-B_m(w) <= (3/8)/R.

A more targeted allocation is available: put c_i=d_i(1-d_i)+h/2 and S=sum_i w_i sqrt(c_i). If S>0, use m_i=max(1,ceil(R*w_i sqrt(c_i)/S)). This has total <=R+k and error <=S^2/R. The proportional allocation before integer rounding minimizes sum_i w_i^2 c_i/m_i at fixed positive total R, by Cauchy-Schwarz; rounding upwards keeps the inequality valid. The h=0 case is trivial. This is a complexity/accuracy guarantee, not an efficient algorithm at such sizes: the contiguous-block DP can still require 2^(number of missing refined interclass edges) states.

## Consequence for the global structural task

The inequality Phi(w)<=B (bipartite benchmark) for all triangle-free templates and positive weights is equivalent to the same inequality for all finite refined block constructions. One implication is feasibility. For the other, apply (2) and take m->infinity for each fixed template. It suffices to check rational weights for each finite block order, by continuity. This consequence concerns the template problem; the prior general-graph-to-template reduction is still a separate dependency for the full extremal persistence conjecture. A proof that a whole class of finite block schedules never exceeds B would now automatically handle arbitrary interleavings of that template. No such universal comparison has been proved here. This result does not show a strictly improving structural transformation exists for each nonbipartite prefix.

## Verification and Lean

`refinement.py` independently enumerates sample selections, checks every retained original successful pair is still successful, calculates its expected weighted contribution exactly, checks the profile factors, and verifies the additive incidence bound. It also runs 8 exact small refined-template order DPs. 48 test cases, 962 sample selections, 29,177 retained pair checks, 25,655 sample suffix events, 2,607 original disjoint suffix pairs, and 5,383 DP states; all assertions passed. `allocation.py` checks the rational budget allocation inequality in a biased C5 example and random cases. Logs are in `verification-V.txt` and `allocation-verification-V.txt`.

Seven new Lean drafts in `FlagPersistence/Refinement.lean` cover profile-factor inequalities, finite product collision bound, upper-bound inversion, collision coefficient, mass allocation, and summation. They do NOT formalize the graph-to-sampling argument or limsup theorem yet. No Lean compiler or Lake is available: `bash check.sh` actually exited 127, recorded in `build-attempt-V.txt`. All 35 named theorem drafts remain uncompiled. The static source scan found no forbidden proof placeholders or custom trust extensions. This is not a Lean kernel audit. No external review or GitHub update was performed. Global extremal upper and lower bounds are not improved by this phase.

Reproduce with Python 3 and the previous project dependencies (networkx, numpy, scipy):

    python refinement.py
    python allocation.py

For eventual Lean compilation, use the existing pinned toolchain and `lake update`, `lake exe cache get`, `bash check.sh`. Treat errors as open tasks, not as certified results.
