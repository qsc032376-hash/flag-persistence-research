# XCIV continuation VI — exact Hessian repair and a certified nonbipartite local maximum

Scope: this report studies the continuous Q construction of Phase 92. The base triangle-free prefix and order of cross-class suffix blocks are fixed, but all block-internal activation paths are optimized simultaneously. Its value G is a realizable lower construction for the unrestricted objective. The report does not prove that an unrestricted optimum is a block construction, nor does it settle selective symmetrization or the global conjecture.

## 1. Hessian repair identity

In a suffix block with endpoint masses a,b, let A,B be the sums of masses of original neighbors killed at the respective endpoints. If Aa<=Bb and B>0, the optimal path has fractional slope r=Aa/(Bb). The path family with slope r0 in [0,1] has coefficients c=r0/3,d=1/2-r0^2/6 and extra score c A a^2 b+d B a b^2. Completing the square gives

 I_opt-I_r0 = B a b^2 (r-r0)^2/6.

Reflect the two endpoints when Aa>=Bb. At a positive base mass vector w, freeze each block's optimizing fractional path. Call the resulting homogeneous quartic P, and call the reoptimized value G. Then P(w)=G(w), grad P(w)=grad G(w), and

 Hess G(w)=Hess P(w)+sum_f [B_f a_f b_f^2/3 * grad r_f (grad r_f)^T],

where each block is oriented so Aa<=Bb at w. Terms with empty killed-neighbor lists on either side are zero (the optimal slope is constant). A,B are linear functions of the mass vector. At equality Aa=Bb>0, reversing the orientation replaces r by 1/r, changes grad r to its negative at the switch, and gives the same coefficient; both branches match in value and first two derivatives. Thus G is C^2 throughout the positive orthant, and the correction is positive semidefinite.

In particular any interior local maximum of G on the simplex satisfies grad G=4G*1 by homogeneity, and for every tangent z (sum z=0),

 z^T Hess P z <= -sum_f B_f a_f b_f^2 (grad r_f . z)^2/3.

These are necessary conditions for the restricted objective. If grad G . z=0 and the repaired curvature is strictly positive, Taylor's theorem gives a strict improving direction. Negative fixed-path curvature alone is insufficient to infer local maximality.

## 2. Actual checks on earlier templates

The supplied Phase 92 table contains 340 connected non-complete-bipartite triangle-free base graphs on 4--8 vertices. `run.py` reconstructs an exact finite-Q maximizing suffix for each and checks the Hessian identity on its uniform block lift. All 340 have nonzero projected gradients and certified rational simultaneous mass-transfer gains. 5,739 nonadjacent pair curvatures were checked; 20 change from nonpositive frozen curvature to strictly positive repaired curvature. Seven graphs have at least one such direction with zero first derivative (seven exact examples, `curvature_examples.csv`). All seven tested rational perturbations strictly increase G. In example Dh_, pair (0,2), frozen curvature=-4/75, correction=8/75, repaired curvature=4/75, step=1/500, exact gain=9899/94687500000. 136 exact rational central second-difference checks agree with the analytic Hessian to the stated tolerance. Euler identities are checked exactly. The second-difference checks are numerical sanity checks, not substitutes for the proof.

`optimize.py` runs one SLSQP optimization from equal masses per base graph, with all blocks reoptimized. All 340 returned success and all 340 rounded positive rational mass vectors strictly improve on the respective uniform construction. Numerical supports (threshold 1e-6, not certified zero coordinates): 333 bipartite, 225 complete bipartite, 7 nonbipartite; 21 full supports. These are exploratory optimizer outcomes, not a proof of global or even local optimality. The largest rational construction score in this scan is 0.03861526122259758, below the previously known complete-bipartite benchmark. No comparison with the unrestricted optimum is inferred from these outcomes.

## 3. Rigorous obstruction to local mass ascent at every nonbipartite template

For H with edges 01,04,05,12,23,34,35, use suffix order 02,13,14,24,03,15,25,45. The graph contains the induced five-cycle 0,1,2,3,4 and is triangle-free. The fixed cross-block order with all block-internal paths optimized has a strict interior local maximum of G. It is not necessarily a maximum over alternative cross-block orders or arbitrary interleaving.

Use free coordinates x=(w0,...,w4), w5=1-sum(x). The rational center w has numerator vector (216973297556,44153571221,66059748108,283695064151,125069550740,264048768224) over 10^12. Its value is about 0.03599058093056629. In the closed Euclidean ball of radius R=10^-6 in free coordinates, the Hessian satisfies H_x <= -mu I with mu=1/200. Proof by exact rational interval arithmetic (`local_certificate.py`):

* At the center, exact LDL factorization of -H_x(center)-I/100 has strictly positive pivots.
* Enclose each free coordinate by center +/- R, and w5 by center +/- 5R. All coordinates stay positive. For each block evaluate the frozen-path Hessian and rank-one correction by interval operations; take the componentwise union of both orientations when both are possible. The resulting intervals enclose all entries of H_x in the ball.
* The maximum absolute error row sum from the center matrix is strictly below 1/200 (actual bound about 0.0001854186417494034). The spectral norm of a symmetric matrix is bounded by its maximum absolute row sum, so throughout the ball H_x <= -I/200.
* The exact center gradient in free coordinates has l1 norm < mu R/2 (actual about 3.5831721309960753e-13). For every point on the sphere, the Taylor integral and Cauchy--Schwarz give G(x)-G(center) <= ||grad G(center)||_2 R - mu R^2/2 <0.

Continuity and compactness imply that the maximum on the ball is attained strictly in its interior. Strong concavity on this ball implies uniqueness and strict local maximality. All six masses there are positive, hence the prefix remains nonbipartite. The certificate does not rely on the numerical optimizer or on an approximate Hessian eigenvalue: the rational center is hardcoded and the proof checks only exact rational inequalities. This disproves the proposed general assertion that every nonbipartite weight vector in every optimized fixed-cross-block construction admits a local improving mass direction. It does not disprove unrestricted selective symmetrization or the original conjecture.

## Reproduction

Python 3, NetworkX, NumPy, SciPy, C++17 compiler. All code and input tables are in this archive.

    g++ -O3 -shared -fPIC -std=c++17 exact.cpp -o exact.so
    python run.py
    python optimize.py
    python local_certificate.py

The first two scripts reuse the Phase 92 list of graphs and reconstruct optimal finite suffix orders; they do not independently enumerate all isomorphism classes. The last script is a standalone exact rational certificate (no SciPy optimizer needed). `verification.txt`, `joint_verification.txt`, `local_verification.txt` contain actual outputs. No new unrestricted global bound, full proof, Lean verification or external review is claimed.
