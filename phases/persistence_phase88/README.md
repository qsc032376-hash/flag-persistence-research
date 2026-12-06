# Phase XCIV: selective vertex symmetrization, a sufficient condition, and an asymptotic obstruction

Research draft. Q_H is the prefix-only lifetime score: count (e,f) with e an original triangle-free prefix edge and e present and nontriangular immediately after f. Q*(H) maximizes this over all suffix permutations, not necessarily triangle-creating. D counts only disjoint successful pairs; |Q_H-D|=O(n^3) uniformly. The prior normal-form result connects the asymptotic unrestricted Q objective to degree-one Betti persistence. The present phase does not re-audit that reduction or claim global optimality.

## 1. Finite selective ascent
For nonadjacent u,v, clone u into v by erasing v's neighborhood and giving v the neighborhood of u. This preserves triangle-freeness. exact.cpp implements full suffix-mask DP using the one-/two-edge triangle witnesses of Phase XCII. scan.py evaluates every connected triangle-free graph in the NetworkX atlas on 3--7 vertices (88 isomorphism classes), every nonadjacent pair with unequal neighborhoods (803 pairs), and both clone directions with fully reoptimized suffix. There are 77 non-complete-bipartite graphs; all 77 have a strictly improving clone direction whose resulting graph stays connected. Hence for this finite range repeated suitable cloning reaches a complete bipartite graph, by strict integer increase of Q*. This is a computer-assisted finite theorem for Q*, not a proof for larger n or for finite Betti persistence. Of 803 pairs, 650 admit strict increase, 56 decrease in both directions, and 97 have best value equal to the original. Minimal example: P4 with edges 01,03,12 has Q*=9; cloning its two endpoints 2 and 3 in either direction yields K1,3 with Q*=7. Because the suffix is unrestricted, these numbers differ from the normal-suffix-only P4 optimum of earlier phases.

## 2. Continuous obstruction to arbitrary pair cloning
Take four equal masses a=b=c=e=1/4, prefix edges AB, BC, AE; the nonadjacent endpoints are C,E. Merge either endpoint into the other by moving its mass and replacing its neighborhood. This produces K_{1/4,3/4} in either direction. In the original P4, choose one anchor vertex b0 in B. First insert b0-v for each v in E, then all C-v edges, then v to all previously processed E vertices. This is a legal normal suffix, with every inserted edge forming a triangle. After E is exhausted, extend the clique E union {b0} by adding remaining B vertices one at a time; complete the remaining graph arbitrarily. All suffix additions are triangle-creating. The anchor has negligible asymptotic weight.

Let p=a+c=1/2, h=ab+bc+ae=3/16. At processed E mass z, the live density is pb+a(e-z)+O(1/n), and the number of insertion events per n^2 is (c+z) dz in the continuum. In the B expansion, processed B mass y gives density p(b-y)+O(1/n), with rate (e+y)dy. Therefore the normalized score tends to

    h^2/2 + integral_0^e (c+z)(pb+a(e-z)) dz
          + integral_0^b (e+y)p(b-y) dy
      = 9/512 + 11/768 + 1/192 = 19/512.

After B expansion all original edges are dead. The explicit construction is checked up to n=512 by p4_construct.py.

For a complete bipartite prefix with masses x,y, use the previously established optimal clique expansion / smoothed block formula (Phase V, and its prefix-lifetime analogue):

    F(x) = x^2 y^2/2 + integral_[0,x]x[0,y] max(h_x(u),h_y(v)) du dv,
    h_x(u) = 3x^2/16 for u<=3x/4, u(x-u) otherwise.

For Q the analogue follows from the bound that i inserted internal edges require at least k activated vertices where binom(k,2)>=i, and clique expansion simultaneously attains it. Its block rewards differ from the Betti block rewards by O(n^3) in total, so the same asymptotic formula holds. Integrals of h_x and h_y are x^3/6 and y^3/6. For x=1/4, y=3/4, the integral of min(h_x,h_y) is at least its contribution on the joint plateau, 27x^3 y/256=81/65536. Since max=sum-min,

    F(1/4) <= 19/512 - 81/65536 = 2351/65536.

Thus both mass-cloning directions lose at least 81/65536 asymptotically, even allowing optimal complete-bipartite suffix scheduling. This is a genuine obstruction to a universal arbitrary-pair, monotone Zykov rule; it does not refute a selective rule or the global bipartite conjecture. The P4 lower bound is below B. This example concerns merging entire classes, not just single-vertex moves.

## 3. New local sufficient condition for a single-vertex clone
Fix a finite filtration with H prefix (any suffix). For nonadjacent u,v let A_u (A_v) count successful disjoint pairs whose support contains u but not v (v but not u); let R_uv count those containing both. Define W_u over ordered wedges (e,f) sharing exactly u, excluding v, with e in H and e inserted before f. Assign 2 if e is live after f, 1 if e is live before but dies at f, and 0 otherwise. W_v is symmetric.

To clone u into v, restrict the order by deleting v. Replace every edge ua by two consecutive edges ua,va, and append uv last. The new order has the cloned triangle-free prefix. All disjoint successes excluding v persist in at least one copy; those containing u but not v persist in both. This follows by projecting clone triangles to the original graph on V minus v (the edge uv is absent until the end). For each wedge with score 2, the two disjoint clone realizations are both successful. For a wedge with score 1, the first insertion of a copy of f is disjoint from the opposite clone realization of e. No triangle containing that realization of e can be newly formed by an edge disjoint from it, and it was live before the block by projection. Thus at least one succeeds. Distinct pairs in these categories do not coincide. Denote the two constructed disjoint scores D_u,D_v. Then

    D_u >= D + A_u - A_v - R_uv + W_u,
    D_v >= D + A_v - A_u - R_uv + W_v.

In particular max(D_u,D_v) >= D - R_uv + (W_u+W_v)/2. A sufficient condition for nondecrease is W_u+W_v >= 2R_uv; a strict inequality ensures strict improvement. More generally either one-sided bound being positive gives an improvement, even when the average criterion fails.

Decompose each count into prefix and suffix, according to the insertion f. Nonadjacency means that a pair involving both u,v within the prefix uses distinct neighbors, so R_uv^pre=d_u d_v-|N(u) intersect N(v)|. W_u^pre=2 binom(d_u,2). Hence exactly

    W_u^pre+W_v^pre-2R_uv^pre = (d_u-d_v)^2 - |N(u) symmetric_difference N(v)|.

This yields a clean finite selection criterion

    (d_u-d_v)^2 + W_u^suf + W_v^suf
       >= |N(u) symmetric_difference N(v)| + 2R_uv^suf.

At a globally maximizing finite D filtration, the reverse inequality must hold for every nonadjacent pair, since both cloned orders are feasible. It is a necessary condition only; no proof that some pair satisfies strict ascent for all non-complete-bipartite graphs. A single-vertex improvement in D also need not improve finite Q, since overlapping pairs differ, and an ascent in finite D need not imply a uniform asymptotic improvement.

## 4. Reproduction
Dependencies: Python 3, NetworkX (atlas only), C++17 compiler. Run in this directory:

    g++ -O3 -std=c++17 -shared -fPIC exact.cpp -o exact.so
    python scan.py
    python clone_check.py
    python p4_construct.py

Actual runs in verification.txt; scan.csv, obstructions.csv, clone_checks.csv, p4_construction.csv are generated data. 600 seeded random triangle-free prefixes with random arbitrary suffix orders yield 2,302 nonadjacent pair tests and 26,804 joint pair occurrences; 645 satisfy the sufficient average criterion. All inequality assertions pass. No external academic review, Lean verification, GitHub update, or new unconditional global upper bound. The next target is a proof of selective ascent, or an alternative transformation that changes several classes at once. The continuous arbitrary-pair obstruction rules out treating ordinary Zykov symmetrization as an automatic solution.
