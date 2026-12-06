# Phase LXXXIII — General triangle-free prefixes, template completion, and high minimum degree

Research draft; no external peer review or formal verification. This phase is about the prefix-only lifetime objective. For a normal-form Q filtration (all triangle-free insertions precede all triangle-creating insertions), all surviving edges are prefix edges, so this is exactly Q. The earlier Phase VI argument relates the unrestricted asymptotic Q optimum to degree-one Betti total persistence. We use the earlier explicit bipartite lower benchmark B > 0.0437272 and Phase X necessary prefix density h > 0.1945 for asymptotically optimal normal-form sequences. We do not claim an improvement of the unconditional global upper bound.

## 1. Finite completion lemma

Let J be a complete blow-up of a fixed simple triangle-free template F on k classes. Let H be a spanning subgraph of J. In an arbitrary complete edge ordering beginning with all H edges, let Q_H count pairs (e,f) of edges (possibly equal or sharing an endpoint), where e is an H edge that is present and nontriangular immediately after inserting f. This is the prefix-only lifetime score; we do not require the suffix to be normal for this lemma. Let D=E(J)\E(H), m=|D|, N=binom(n,2), h0=|E(H)| and Delta=max degree of H. Choose a threshold lambda>0 and call a vertex good if its D-degree is <=lambda*n. Let H_g be H edges with two good endpoints. The number of discarded H edges is <=2m Delta/(lambda*n).

For each vertex u and template class j, consider all good H edges uv such that the class of v is adjacent in F to j. If any exist, choose one with largest last-live index t_uv in the original order. Define R_{u,j} to be all edges uz to class j outside J whose original insertion index is <=t_uv. Because uv is live immediately after insertion t_uv, vz cannot yet be present for any z in this set. Since vz belongs to J, each such vz is in D, and |R_{u,j}|<=lambda*n. In fact every uz with z in class j (z distinct from u) is outside J here, by triangle-freeness of F. Put R=union R_{u,j}; |R|<=k lambda n^2.

Construct a new order: original H prefix, then D in any order, then the original relative order of all edges outside J and R, then R in any order. This is a complete ordering with J prefix. For every original counted pair (e,f) with e in H_g and f not in R, e is live immediately after f in the new order. If f is in H or D, this follows from triangle-freeness of J and the ordering of H. Otherwise the only newly present edges compared to the original graph at f are in D. A new triangle on e would require a D edge and an edge outside J (since J is triangle-free). Write e=uv, that outside edge as uz, and the new D edge as vz, relabeling endpoints if needed. Because e was live at f, the index of uz is at most the index of f, which is at most t_uv. The chosen latest-live witness for (u,class(z)) lives at least as long as e, hence uz is in R, a contradiction. The same argument works if an edge f in R originally was a later-edge witness; we simply discard those pairs. Thus

    Q_H(original) <= Q_J(new) + (2m Delta/(lambda*n))*N + h0*|R|.

No loss term for moving D to the prefix is needed: all previously successful pairs with f in D remain successful. With h=h0/n^2, delta=Delta/n, eps=m/n^2, optimizing the resulting bound after division by n^4 yields

    Q_H/n^4 <= Q_J/n^4 + delta*eps/lambda + hk lambda,
    max Q_H/n^4 <= max Q_J/n^4 + 2 sqrt(delta*h*k*eps).

The eps=0 or h=0 cases follow directly or by taking a limit in lambda. Here Q_J is the prefix-only objective; if J is maximal triangle-free with no isolates, every suffix edge is triangular and it equals the usual lifetime score for a J-prefix filtration. The proof preserves all good counted pairs at once, without triangle-removal or a time-grid approximation. The square-root error does not prove that exact completion always improves the score.

## 2. C5 degree constraints and a stronger no-trimming repair

Suppose H is nonbipartite, triangle-free, with minimum degree >=tau*n, tau>3/8. By Haeggkvist's theorem H admits a homomorphism to C5, so its image uses all five classes (a proper induced subgraph of C5 is bipartite). Write their normalized masses w_i>0, sum=1, d_i=w_{i-1}+w_{i+1}, s_i=d_i-tau>=0. Thus sum s_i=2-5tau and max d_i<=2-4tau. Necessarily tau<=2/5. The inverse of the C5 adjacency matrix A has row i entries +1/2 at i and i±1, -1/2 at i±2. It follows that

    w_i=(d_i+d_{i-1}+d_{i+1}-d_{i-2}-d_{i+2})/2,
    w_i<=1-2tau,
    w_i>=3tau-1.

For the completed C5 template J, h_J=w^T A w/2=d^T A^{-1} d/2. Using d=tau*1+s, A^{-1}1=(1/2)1, and entries of A^{-1} bounded above by 1/2 gives

    h_J <= 5tau^2/4 + (tau/2)(2-5tau)+(2-5tau)^2/4
        = 1-4tau+5tau^2.

Every vertex in class i has D-degree <=s_i*n. In the completion construction take all vertices good and use these per-class caps rather than a uniform bound. For u in class i only j=i,i+2,i-2 can require postponing edges. The corresponding witnesses v lie in class i±1 (both possible), i+1, i-1 respectively. Therefore

    |R|/n^2 <= sum_i w_i[max(s_{i-1},s_{i+1})+s_{i-1}+s_{i+1}]
             <=2 sum_i s_i d_i <=2(2-4tau)(2-5tau).

No discarded H edges are necessary. The cost <= h_J |R|/n^2 after normalizing, so

    max Q_H/n^4 <= max Q_J/n^4 + 2(1-4tau+5tau^2)(2-4tau)(2-5tau).

Use tau=399/1000. The earlier Phase XI activation box bound for equal C5 masses, U_8=105221/2560000, has been freshly recomputed by equal_grid.cpp (223224352 boxes up to rotations with repeated minima). For completeness its proof is: for suffix activation fractions a_i,b_i (vertices incident to an internal edge or chord to i+2,i-2 respectively), s<=sum_i w_i w_{i+2} a_i b_{i+2} + (1/2)sum_i w_i^2 min(a_i,b_i)^2 and T/n^2<=sum_i w_i w_{i+1}(1-a_i)(1-b_{i+1}). Round each fraction down to A_i/K,B_i/K. For equal masses, upper capacity S/(50 K^2), live upper L/(25 K^2), where S=2 sum (A_i+1)(B_{i+2}+1)+sum min(A_i+1,B_i+1)^2 and L=sum (K-A_i)(K-B_{i+1}). At time bin (j-1)/(50K^2)<s<=j/(50K^2), L_j=max_{S>=j}L bounds live counts. Sum bins and add prefix 1/50: U_K=1/50+sum_{j=1}^{15K^2} L_j/(1250 K^4). Every box is represented by cyclic rotation starting with a minimum code. For w_i<=q, scale both capacity and live bound by (5q)^2 and prefix by (5q)^4; suffix length <=0.3*(5q)^2. Hence limsup Q_J/n^4<=(5q)^4 U_8. These arguments give a uniform O(1/n^2) rounding error for fixed K, since the number of bins is fixed.

For tau=.399, q=1-2tau=.202. Exact rational comparison gives

    limsup Q_H/n^4 <= (101/100)^4 U_8 + 2(1-4tau+5tau^2)(2-4tau)(2-5tau)
                     = 11156192624821/256000000000000
                     = 0.04357887744070703... < 0.0437272 < B.

Consequently no sequence of nonbipartite triangle-free normal prefixes with min degree >=.399n can be asymptotically optimal. This includes incomplete C5-homomorphic prefixes, not merely maximal ones. A maximal triangle-free H with min degree >3n/8 is a complete bipartite graph or a complete positive C5 blow-up, since all allowed template edges can be added without forming triangles.

## 3. Core extraction for any high-density prefix

Repeatedly delete a vertex whose degree in the current m-vertex induced graph is <=tau*m, until the remaining induced graph K is empty or has minimum degree >tau*|K|. Let |K|=m and rho=m/n. Counting edges when their first endpoint is removed,

    e(H)-e(K) <= tau [n(n+1)-m(m+1)]/2.

With tau=3/8 and Mantel's bound e(K)<=m^2/4, this gives h<=3/16+(1/16)rho^2+O(1/n). For any sequence with liminf h>=.1945, the core is nonempty for sufficiently large n and liminf rho>=sqrt(14/125)=.334664... . By Haeggkvist the core admits a C5 homomorphism. If the core is nonbipartite, the bound in Section 2 at tau=3/8 gives e(K)<=13m^2/64, and therefore h<=3/16+rho^2/64+O(1/n). On such a subsequence, liminf rho>=sqrt(56/125)=.669328... . If h>13/64 by a fixed positive amount, the core must instead be bipartite for sufficiently large n. These core bounds do not give a reduction of the entire prefix to a template: they leave edges incident to removed vertices.

For future comparisons, there is a simple finite decomposition: restrict the original ordering to K; every successful pair whose four (or fewer) endpoints all lie in K remains successful. Thus Q_H <= Q_{H[K]}(restricted) + (e(H)-e(H[K]))*binom(n,2) + e(H[K])*(binom(n,2)-binom(m,2)), using prefix-only scores. This bound is usually too weak for a global proof; a sharper estimate of contributions involving peeled vertices is the next target.

References: R. Haeggkvist, Odd cycles of specified length in non-bipartite graphs (1982), https://www.sciencedirect.com/science/chapter/bookseries/pii/S0304020808735527 ; modern statement: Triangle-free Graphs with Large Minimum Common Degree, https://arxiv.org/abs/2408.05547 . Phase VI, X, XI for previous results and notation. No novelty claim for the graph homomorphism theorem.

## 4. Reproduce

    g++ -O3 -std=c++17 equal_grid.cpp -o /tmp/phase83_grid
    /tmp/phase83_grid 8 > equal_grid8.csv
    python verify.py

The script checks 800 seeded incomplete template instances (including K2, C5, C7, the 8-vertex Andrasfai graph and P4), 75,687 original edge-event states, 2,000 exact rational C5 degree profiles, 1,000 peeling instances and the high-minimum-degree rational certificate. The tests use arbitrary suffixes and compare the actual pair-preserving repair. Four of the tested completed scores were lower than the original score under the particular repair, illustrating why the quantitative loss bound is needed; this does not disprove an optimal completion theorem. No exhaustive general prefix search, no full C5 coverage, no formal proof or external review, no GitHub changes.
