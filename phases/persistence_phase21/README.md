# Phases XXI–XXIII: delayed completion, mixed-side obstruction, and activation-profile certificates

Research draft; no external or formal review. Objective Q is the sum of nontriangular edge counts in a normal edgewise filtration with fixed triangle-free prefix. The suffix inserts only edges immediately creating triangles. The prior asymptotic bipartite benchmark F and explicit lower construction are from Phases V and XVIII. New theorems below concern Q and are not an unrestricted proof of global optimality.

## 1. One-sided delayed-completion theorem
Use positive integer class sizes a,b,c,e for A,B,C,E. Let p=a+c, q=b+e, H=K_{p,q} minus C×E, ell=ce and h=pq-ell. Suppose every internal edge preceding the final missing-rectangle insertion lies in the right side B∪E; no restriction is placed on their number, their order, or on later events. Assume p>=4c. Let K be a complete-bipartite filtration using the same left/right internal-event order but canonical clique expansion on each side. Put lambda=min(a/c,b/e). Then

Q(K)-Q(P) >= (1+lambda)ell(ell+1)/2 - 32 c e^3 - 4c binom(q,2).  (1)

The reflected assertion holds with left/right exchanged.

Proof. For each early right internal event let j be the number of right internal edges inserted so far, y the number of right vertices incident with these edges, and v the number of active B vertices having no internal neighbor in B (all their internal neighbors lie in E). Each such protected vertex has at least one E neighbor, so v>0 implies v<=y-1. Every original H edge from A to an active right vertex is dead; an original C-B edge with active B endpoint can survive only if that B vertex is protected. Therefore T(P)<=p(q-y)+cv. Also j<=binom(y-v,2)+ve, because the v protected vertices have no edges to B and can only connect to at most e vertices in E. Thus 2j<=y(y-1)-v(2y-v-1-2e). Define k(j) to be the least integer k with binom(k,2)>=j (k(0)=0). If y>=4e and v>0 then the last factor is at least y/2. Since 2j>(k-1)(k-2), we have vy/2 < y(y-1)-(k-1)(k-2)=(y-k+1)(y+k-2)<=2y(y-k+1). Hence v<=4(y-k+1), also trivially true when v=0. The surplus above canonical T(K)=p(q-k) is at most cv-p(y-k)<=4c using p>=4c. If y<4e, the surplus is at most 4ce and j<8e^2. There are at most 8e^2 such early internal events; all remaining early internal events contribute at most 4c each. After completion no surplus is possible. At the kth missing-rectangle event, at least k pairs must have an internally activated endpoint. The Phase XX elementary capacity argument gives T(P)<=h-lambda*k: activated C and E vertices kill b and a original edges, respectively, in disjoint sets. Subtract the rectangle-event sums from the complete-bipartite prefix advantage h*ell+ell(ell+1)/2, then subtract the total internal surplus. This proves (1).

Normalize class sizes by n and take n→∞ with fixed positive masses, using p=alpha, q=1-alpha, c=e=t. Equation (1) gives Phi_one_side(t)<=B-alpha*t^3/2+32*t^4; explicitly, (1+lambda)ell^2/(2n^4)=alpha*t^3/2 because lambda=(alpha-t)/t. The reflected result has the same cubic constant. By the Phase XVIII explicit anchor construction, Phi_one_side(t)>=B-alpha*t^3/2-t^4/6 for sufficiently small t. Consequently

lim_(t→0+) (B-Phi_one_side(t))/t^3 = alpha/2.

This improves Phase XX: the one-sided class need not complete the rectangle early. The claim is conditional on the previously derived restricted benchmark and anchor lower bound. It does not extend automatically to mixed-side suffixes.

## 2. Exact mixed-side obstruction
The exhaustive reverse subset DP uses triangle-witness masks and scores only the original H edges. It tests 56 symmetry-filtered quadruples, n=4..10 and at most 22 missing/within-side edges (45,474,024 enumerated state slots). In 12 cases the unrestricted optimum is strictly higher than the better of the two one-sided optima, with maximum gain 6. All 56 unrestricted values lie below the exact complete-bipartite optimum for their partition. In the six-vertex example (a,b,c,e)=(1,1,2,2) the optima are 25 unrestricted, 24 left-only, 24 right-only. `mixed_witness.csv` records a literal optimal mixed order. This refutes the proposed finite exact one-sided reduction, not asymptotic cubic stability or complete-bipartite global optimality. Independent set-adjacency recursion checked 57 values on n<=7. All 44 overlapping unrestricted values agree with Phase XIX.

## 3. General activation-profile certificate (arbitrary suffix)
Define x_A,x_C and y_B,y_E as internally activated vertex counts, u and v as protected active A and B vertices (no internal neighbors in A and B respectively). Write A0=a-x_A, C0=c-x_C, B0=b-y_B, E0=e-y_E. For an incomplete rectangle after z insertions:

T <= A0 B0 + A0 E0 + C0 B0 + u min(E0,ell-z) + v min(C0,ell-z).

AB survives only when both endpoints are internally inactive; AE and CB can have an extra protected endpoint only if the small endpoint is inactive. Every inactive E vertex adjacent to any surviving protected A must have at least one missing C neighbor, so at most min(E0,ell-z) such E vertices exist. Analogous for C. This gives the formula. For a completed rectangle the exact score is (A0+C0)(B0+E0), because every added rectangle edge was triangular. For counts i,j of left/right internal edges and x=x_A+x_C, y=y_B+y_E, the following necessary conditions hold:

x<=2i, i<=binom(x,2), i<=binom(x-u,2)+u*x_C; similarly for the right side. Every inserted rectangle edge has an internally active endpoint, so z<=e*x_C+c*y_E-x_C*y_E. These are necessary conditions, not a characterization of realizability.

First relaxation: maximize the displayed live bound without the ell-z tightening over feasible profiles independently at each grid state (i,j,z), taking the exact completed-rectangle live formula when z=ell, then maximize sum over monotone paths. Every legal filtration maps to one such path. This gives a polynomial-size relaxation and a rigorous upper bound. `profile_dp.py` implements it; 49/56 strict exclusions vs the same-partition complete optimum, plus 20- and 30-vertex examples with gaps 17 and 25.

Second relaxation: keep the activation profiles in the state, and impose necessary transitions. A rectangle insertion leaves both profiles unchanged. A left internal edge is AA, AC or CC: AA activates 0–2 new A vertices and turns 0–2 previously protected endpoints unprotected (at most two endpoints in all); AC activates at most one A and one C and increases u by one only if A is newly activated; CC activates at most two C. Use the reflected rules for the right. Impose the capacity bounds at every state and the tightened live-count formula. At completion use the exact current live score and a canonical optimal continuation from (i,j), which dominates any subsequent actual score. Every actual order maps to a legal relaxed path, and each relaxed score is an upper bound. `monotone_dp.py` yields 55/56 strict exclusions, 24/56 exact matches, and 632,921 cached state entries over the 56 small instances and the 20-vertex instance. The remaining small case is (1,4,1,2): this relaxation misses strict exclusion by 1, but the exact subset solver verifies strict exclusion. No claim that the relaxation solves all sizes. The 30-vertex monotone-profile run was not completed; its weaker profile certificate was completed.

## 4. Reproduction
- python verify.py: 2004 one-sided orders with direct triangle detection, 384 satisfy the finite theorem's p>=4c condition, largest n=100; all asserted inequalities pass.
- g++ -O3 -std=c++17 exact.cpp -o exact && ./exact > exact.csv
- python independent.py: independent exact checks and mixed_witness.csv.
- python profile_dp.py; python monotone_dp.py: upper certificates. These are exact integer computations, not continuous-weight certificates.

No GitHub modification, no Lean proof, no new unconditional asymptotic global bound, and no originality claim. Next target: bound the excess from mixed-side scheduling at cubic scale, using profile transitions and the complete-bipartite scheduling regret.
