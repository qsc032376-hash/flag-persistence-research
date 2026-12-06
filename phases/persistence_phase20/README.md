# Phase XX — Early-Block Reduction via an eventwise comparison

Research draft, not externally reviewed. The objective is Q, the sum of numbers of nontriangular edges, for a normal filtration with prescribed triangle-free prefix H. The asymptotic relation to total persistence and the restricted complete-bipartite optimum F are prior research results. This phase establishes a conditional cubic-stability result, not the unrestricted conjecture.

## Definitions
Use positive integers a,b,c,e for the four vertex-class sizes A,B,C,E; L=A union C, R=B union E, p=a+c, q=b+e, n=p+q. H is K_{p,q} with C x E deleted. Write l=ce and h=pq-l. A normal suffix inserts every edge with an existing common neighbor. Thus only original H edges can be nontriangular. Let P be any such suffix and M the number of internal (within L or R) edges inserted before the last missing C x E edge is inserted. Let r_L,r_R be the numbers of vertices activated by internal edges at this completion time. Let K be a complete-bipartite-prefix filtration: preserve the order of left/right internal-edge events of P, but within each side use canonical clique expansion. At i internal edges define k(i)=0 if i=0, and otherwise the least integer k with binom(k,2)>=i. The live count of K at the corresponding internal event (i,j) is (p-k(i))(q-k(j)).

## Theorem 1: finite eventwise inequality
Put lambda=min(a/c,b/e). Then

Q(K)-Q(P) >= (1+lambda)l(l+1)/2 - M(e r_L+c r_R).

Proof. Prefix gain is h*l+l(l+1)/2. At the kth missing-edge event at least k distinct missing pairs have been inserted. Each must have at least one internally activated endpoint, since its triangle witness belongs to one of the two sides. If x_C and x_E are the activated counts in C and E, then k<=e*x_C+c*x_E. Every activated C vertex kills all b of its C-B edges; every activated E vertex kills all a of its A-E edges, since the relevant opposite-side core vertices are adjacent to every vertex in the side. Those two sets of dead edges are disjoint. Hence the live count at the kth missing-edge event is <=h-b*x_C-a*x_E<=h-lambda*k. Summing these events cancels h*l and leaves the stated positive term.

At an internal event, compare the actual P graph with the graph obtained by completing its missing rectangle while keeping all its internal edges. The latter has (p-R_L)(q-R_R) live edges, where R_L,R_R are the current internally activated counts. No AB edge can live in P and die in the completed graph: A and B each have all their cross neighbors. An AE edge can do so only if its A endpoint is activated (an activated E endpoint already kills that edge). A CB edge can do so only if its B endpoint is activated. Thus there are at most e R_L+c R_R surplus live edges, an overcount allowed here. Since the canonical K has at least (p-R_L)(q-R_R) live edges, the surplus relative to K is at most e R_L+c R_R. After the last rectangle edge, the actual graph is complete across the partition, so the canonical comparison has no deficit. Sum the M earlier internal events, and use R_L<=r_L,R_R<=r_R. QED.

## Theorem 2: eliminate the activation-count restriction
If e/q+c/p<=1/4, and k(i)<=p/2, k(j)<=q/2 at every internal event before rectangle completion, then

Q(K)-Q(P) >= (1+lambda)l(l+1)/2 - sum_{early internal events (i,j)} [e k(i)+c k(j)].

Proof. The pointwise upper bound from Theorem 1 is f(R_L,R_R)=(p-R_L)(q-R_R)+e R_L+c R_R, on the rectangle [k(i),p] x [k(j),q]. This function is affine in either variable separately, so its maximum occurs at a corner. At the three corners where at least one coordinate is p or q, f<=ep+cq<=pq/4. At (k(i),k(j)), f>=(p-k(i))(q-k(j))>=pq/4. Therefore f is bounded above by f(k(i),k(j)); subtract the live count of K and sum as before. QED.

## Consequence: cubic optimality for early completion, independent of anchor
Now use normalized weights, p=alpha, q=1-alpha, a=alpha-t,b=1-alpha-t,c=e=t. For fixed t take n to infinity (rounding creates o(1) normalized errors); let mu=M/n^2. For sufficiently small t and mu the hypotheses of Theorem 2 hold, since k(i)<=sqrt(2i)+2. At the s-th early internal event i+j=s, k(i)+k(j)<=2 sqrt(s)+4. Hence the normalized error sum is at most (4/3)t*mu^(3/2)+o(1), using sum_{s<=M}sqrt(s)<= (2/3)(M+1)^(3/2). The normalized positive term is exactly alpha*t^3/2 in the limit. Using the earlier restricted optimum F(alpha)=B gives

Q(P)/n^4 <= B - alpha*t^3/2 + (4/3)t*mu^(3/2)+o(1).

In particular, any family with mu=o(t^(4/3)) has cubic loss at least alpha/2 asymptotically. For the class mu<=K*t^2 with fixed K>=1, the Phase XVIII construction lies in the class and gives a matching lower bound B-alpha*t^3/2-t^4/6. Hence its restricted optimum equals B-alpha*t^3/2+O(t^4). This is conditional on the previously derived Phase V and XVIII formulas. The class allows arbitrary internal edge orders on either side, arbitrary interleaving, and arbitrary activation counts; only early internal edge volume is restricted.

For a family attaining B+o(t^3) or higher, the inequality imposes liminf mu/t^(4/3)>=(3*alpha/8)^(2/3). If mu is not small enough for Theorem 2, the ratio is already divergent along that subsequence. This is a necessary condition, not evidence that such a family exists. No unrestricted early-completion reduction has been proved.

## Reproducibility
Run `python verify.py`. Uses Python bitmask adjacency, exact integer and Fraction arithmetic. All 1001 ordered positive integer partitions on 4–14 vertices each tested with two random suffix policies, plus 24 larger tests (up to 70 vertices), including 8 explicit fast anchor-completion schedules. The random suffix policies do not enumerate all suffixes. Q computed by direct triangle detection; K computed by the explicit canonical live-count formula. The code checks per-event inequalities and the resulting global bounds. Only 17 cases satisfy the hypotheses of Theorem 2 (8 produce a positive certified refined bound); these experiments are limited tests, not the proof. No external review, formal verification, new global bound, or GitHub update.
