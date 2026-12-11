# Prescribed-size edit under equal independent vertex blow-ups

**PROVED — ANALYTICAL.** Let $G$ be any simple graph on $n$ vertices, and let $W_G$ be its equal-block graphon with independent blocks (the within-block kernel is zero). Write $D_W(s)$ for its unordered normalized edit to a complete bipartite graphon with smaller side of measure $s$, minimized over all measurable cuts. For $k\le n/2$ an integer, write $D_G(k)$ for the finite edit to $K_{k,n-k}$ divided by $n^2$. Then
$$
             D_W(k/n)=D_G(k),\qquad
             |D_W(s)-D_G(\lfloor sn\rfloor)|\le 1/n .
$$
In particular an optimizer that may split original vertex blocks does not lower the minimum at an integral block size. No hypothesis on degrees, original support, or the local minimizing cut is required.

Let $x_i\in[0,1]$ be the fraction of the $i$-th vertex block on the smaller side. Every such vector with $\sum_i x_i=sn$ is feasible by atomlessness. With $A_{ij}$ the zero-diagonal adjacency matrix, the cost is
$$
 D(x)=\frac{|E(G)|}{n^2}+s(1-s)-
        \frac{2}{n^2}\sum_{i<j} A_{ij}(x_i+x_j-2x_ix_j).
$$
This is the sum of the two graphon edge masses less twice the intersection. The $s(1-s)$ term includes all crosses of the proposed cut, even inside split blocks. At fixed sum, change two fractional coordinates by $x_i\mapsto x_i+v$, $x_j\mapsto x_j-v$ over their feasible interval. Only their mutual quadratic term can contribute curvature, and it is $-8A_{ij}/n^2\le0$. One endpoint of this interval has cost no larger than the starting point; at that endpoint at least one coordinate becomes integral. Repeat until there is at most one fractional coordinate. If $sn$ is integral, the last one must be integral too. This proves the equality. Changing a cut's smaller mass from $s$ to $s'$ can be accomplished by moving $|s-s'|$ mass of vertices at unordered edit cost at most $|s-s'|$ since every toggled pair is incident to that moved set. Thus $D_W$ is 1-Lipschitz and the rounding estimate follows.

For a finite filtration through $G$, its optimum divided by $n^4$ is bounded above by the continuum designated-prefix score of $W_G$ plus $2/n$. In arbitrarily large equal independent blow-ups, replay each original and suffix pair as a full pair block, in the given chronology, adding within-block pairs at the end. All success credits on four distinct original labels lift. The at most $2n^3$ repeated-label credits may be discarded for an upper comparison. The compact limiting law retains the original step graphon. Consequently any continuum local upper $q(W)\le B_*-cD_W(\alpha_*)^2$ yields its finite version with additive $(2+2c)/n$ for $D_G(\lfloor\alpha_*n\rfloor)$ in a slightly smaller fixed locality radius. If the continuum theorem assumes positive distance, its zero-distance case is the complete bipartite formula. [Disjoint-credit transfer](../exceptional-vertex-rigidity/FIRST_VARIATION.md)
