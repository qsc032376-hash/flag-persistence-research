# The optimal complete-bipartite prefix for degree-one flag persistence

Prescribe the graph after $pq$ edge insertions to be a spanning $K_{p,q}$, where $1\le p\le q$ and $p+q=n$. We determine its maximum degree-one total persistence $T(p,q)$ over every field. An optimal order has a nested bipartite prefix and a suffix obtained by merging two weighted sequences. Uniformly in the split,

$$
 |T(p,q)-n^4 F(p/n)|\le 3n^3 .
$$

The function $F$ has a unique maximizer $\alpha_*$ on $[0,1/2]$. Rational enclosures are

$$
 0.4325840424700965\le\alpha_*\le0.4325840424700966,\qquad
 0.0437272942214410\le B_*:=F(\alpha_*)\le0.0437272942214411 .
$$

Every sequence of optimal smaller-side proportions converges to $\alpha_*$. The proof reconstructs the finite optimization and analytic profile of Phase V, gives explicit error bounds, and certifies the constants using rational arithmetic. [Phase V](../../phases/persistence_phase5/README.md) · [Reproduction record and unrestricted investigation](BIPARTITE_RESULTS.md)

## 1. Conventions and finite theorem

All vertices are present initially. At each unit of time one edge of $K_n$ enters with every newly completed clique. Write $\beta(G)=\dim_{\mathbb F}H_1(X(G);\mathbb F)$ for the first Betti number of the clique complex. The objective sums $\beta(G)$ over the graphs **after** each insertion. It equals the sum of lengths of the half-open degree-one barcode intervals. The edgeless graph and the final simplex contribute zero. Both the order within the prescribed prefix and the whole suffix are free. Beers and Botnan's Theorem 31 treats the balanced split under a maximum-bar-count constraint. Here the split is an optimization variable. [Published paper, §§2 and 7](https://doi.org/10.4230/LIPIcs.SoCG.2025.14) · [Transfer theorem, §1](TRANSFER.md)

Set $h=pq$. For $1\le s\le n$ put $a_s=\min(p,\lfloor s/2\rfloor)$ and $C(s)=a_s(s-a_s)$. For a part of size $m\ge2$ use expansion indices $1\le i\le m-1$ and put

$$
 f_m(i)=i(m-1-i),\qquad k_m=\max(1,\lfloor3m/4\rfloor-1).
$$

Let $g_m(i)$ equal the mean of $f_m(1),\ldots,f_m(k_m)$ for $i\le k_m$, and $f_m(i)$ thereafter. For $m=1$ both sequences are empty.

**Theorem 1.** The exact finite optimum is

$$
\begin{aligned}
 P(p,q)&=\binom{h+1}{2}-(n-1)h+\sum_{s=1}^{n-1} C(s),\\
 T(p,q)&=P(p,q)+\sum_{i=1}^{p-1}\sum_{j=1}^{q-1}\max\{g_p(i),g_q(j)\}. \tag{1}
\end{aligned}
$$

Here $P$ includes the $K_{p,q}$ stage and the double sum starts after it. The construction in §§2–3 attains both terms in the same filtration. In particular $B_n=\max_{1\le p\le\lfloor n/2\rfloor} T(p,n-p)$ is the exact maximum over all spanning complete-bipartite prefixes, including ties.

## 2. Optimizing the prefix

A subgraph of $K_{p,q}$ has no triangles. With $e$ edges and $c$ components including isolates, its first Betti number is $e-r$, where $r=n-c$ is its graph incidence rank. Suppose $e>0$. Identify one vertex of the first part in each nontrivial component to a common vertex. No edge becomes a loop or repeated edge, since opposite endpoints of different components remain distinct. Discard the isolates. If the nontrivial components used $v$ vertices and there were $t$ such components, the resulting connected bipartite graph has $v-t+1=r+1$ vertices, the same edges, and respects the two side capacities.

At $s$ vertices the maximum feasible edge count is $C(s)$. Indeed, maximize $a(s-a)$ over the integer interval $\max(0,s-q)\le a\le\min(p,s)$ by taking a feasible choice closest to $s/2$. The choice $a_s$ qualifies since $s\le p+q$ and $p\le q$. Consequently $e\le C(r+1)$. Writing $s(e)=\min\{s:C(s)\ge e\}$ gives $\beta\le e-s(e)+1$.

The part sizes $(a_s,s-a_s)$ for successive $s$ differ by one new vertex. Begin with one vertex, then attach each new vertex to every previously present vertex in the opposite part before starting the next vertex. For $C(s-1)<e\le C(s)$ the active graph is connected on precisely $s$ vertices. Thus every pointwise bound is attained. For $1\le s<n$, the number of edge counts $1\le e\le h$ with $s(e)-1\ge s$ equals $h-C(s)$. Subtracting the sum of these ranks from $\binom{h+1}{2}$ gives (1). A prefix is optimal exactly when it attains the minimum rank at every edge count, since each pointwise deficit is nonnegative.

## 3. Optimizing the suffix

Once all cross edges are present the complex is the simplicial join of the two internal flag complexes. For nonempty vertex parts with internal graph component counts $c_A,c_B$,

$$
 \beta=(c_A-1)(c_B-1). \tag{2}
$$

Indeed the augmented chain complex of the join is the suspension of the tensor product of the augmented chain complexes, using the first part before the second in simplex orientations. Over a field the Künneth formula then gives $\widetilde H_1=\widetilde H_0(A)\otimes\widetilde H_0(B)$, since both complexes are nonempty. [Beers and Botnan, Proposition 5](https://doi.org/10.4230/LIPIcs.SoCG.2025.14)

A graph on $m$ vertices with $c$ components has at most $\binom{m-c+1}{2}$ edges. To see this, give each component of size $t$ excess $t-1$ and capacity $\binom t2$. Combining excesses $u,v$ increases total capacity by $uv$. For each internal edge count $e$, put $t(e)=\min\{t\ge1:\binom t2\ge e\}$. Then $c-1\le m-t(e)$. Build nested cliques, connecting a new vertex to the preceding clique one edge at a time. This attains the bound for every $e$, including zero. Thus for every fixed side interleaving, these clique orders maximize (2) at every suffix step.

Block $i$ grows a clique from size $i$ to $i+1$ and takes $i$ edges. Only its first edge lowers $c-1$, from $m-i$ to $m-i-1$. After a block begins, move its remaining edges to immediately after the first, keeping within-side order. Moving a component-preserving edge before an opposite-side edge changes only the intermediate state, whose value weakly increases by (2). Processing blocks in order of their first edges yields an optimal whole-block interleaving.

Immediately before a block on one side, the opposite reduced component count equals its number of unperformed blocks. Block $i$ therefore contributes $f_m(i)$ for each opposite block after it. Each pair $(i,j)$ contributes $f_p(i)$ if $i$ comes first and $f_q(j)$ otherwise. These sequences need not already be decreasing.

For $1\le t\le m-1$ the initial $t$-term mean is

$$
 A_t=\frac{(t+1)(3m-2t-4)}6,\qquad A_{t+1}-A_t=\frac{3m-4t-8}{6}.
$$

The largest maximizing index is $k_m$, including $m=2,3$. Every partial sum of $g_m$ dominates that of $f_m$, since $A_t\le A_{k_m}$ for $t\le k_m$, with equality of sums for $t\ge k_m$. The sequence $g_m$ is nonincreasing. Maximality of the mean gives $f_m(k_m+1)\le A_{k_m}$ if that term exists. For $i\ge k_m+1$, $f_m(i+1)-f_m(i)=m-2i-2\le0$ by the formula for $k_m$.

For any interleaving let $w_i$ count the opposite blocks following $i$. These multipliers are nonnegative and nonincreasing. Summation by parts gives

$$
 \sum_i (g_m(i)-f_m(i))w_i
 =\sum_{i=1}^{m-2}(w_i-w_{i+1})\sum_{j\le i}(g_m(j)-f_m(j))\ge0.
$$

After both replacements each pair contributes at most the maximum in (1). Merge the decreasing lists by decreasing score, keeping each initial group of $k_m$ blocks together at ties, and preserving within-side order. Every pair now attains its larger score and the multipliers are constant on each initial group. Both comparisons are equalities. This proves Theorem 1, including integrality of the double sum. A whole-block order is optimal exactly when it takes a maximum for each smoothed pair and its multipliers never drop at a strict partial-sum surplus on either side. This tie criterion follows by equality in the two nonnegative deficits.

## 4. Uniform continuum limit

For $0\le u\le x$ define

$$
 h_x(u)=
 \begin{cases}
 3x^2/16,&0\le u\le 3x/4,\\
 u(x-u),&3x/4\le u\le x.
 \end{cases}
$$

Put $y=1-x$ and

$$
 F(x)=\frac{x^2 y^2}{2}+
 \int_0^x\!\int_0^y\max\{h_x(u),h_y(v)\}\,dv\,du. \tag{3}
$$

**Theorem 2.** For $x=p/n$ and every admissible split, $|T(p,q)/n^4-F(x)|\le3/n$. Moreover $|B_n/n^4-\max_{[0,1/2]} F|\le4/n$.

*Proof.* The prefix differs from $h^2/2$ by at most $nh$, since at each positive edge count the rank lies in $[1,n-1]$. Extend $g_m$ by $g_m(m)=0$. For every integer $1\le i\le m$ we have $|g_m(i)-h_m(i)|\le3m$. For $m=1$ the endpoint is zero. Otherwise put $k=k_m$. Then $0\le3m/4-k<2$ and

$$
 A_k=3m^2/16-(k-3m/4)^2/3+m/2-k-2/3 .
$$

This gives the bound on the initial group. For $k<i\le3m/4$, the polynomial $u(m-u)$ is $m$-Lipschitz on $[0,m]$ and takes the plateau value at $3m/4$. Replacing $i(m-i)$ by $f_m(i)$ costs another $i\le m$. Beyond the plateau only the latter error occurs, with endpoint error zero.

Padding the double sum to a $p$ by $q$ rectangle introduces at most $n$ terms each bounded by $n^2$. Replacing the padded lists by values of $h_p,h_q$ costs at most $3npq$, since taking a maximum is 1-Lipschitz in the sup norm. Each unit cell's endpoint value differs from its integral by at most $n$ since $h_p,h_q$ are respectively $p,q$-Lipschitz. Rescaling the integral gives exactly $n^4$ times the integral term of (3). The total error is at most $n^3+5npq\le3n^3$.

For the maximization, change the integral to $xy$ times the integral on the unit square of $\max(x^2h_1(s),y^2h_1(t))$. On $[0,1/2]$ the factor $xy$ is 1-Lipschitz and bounded by $1/4$. The integrand is bounded by $1/4$ and is $1/2$-Lipschitz in $x$. The prefix term has derivative of magnitude at most $1/4$. Thus $F$ is 1-Lipschitz. Every point of the interval is within $1/n$ of some admissible split for $n\ge2$. Taking the maximum proves the second bound. ∎

## 5. Unique optimizer

Set $r=x/y\in[0,1]$. Use $\max(a,b)=b+(a-b)_+$ in (3). The integral of $h_y$ is $y^3/6$ by integration of its two pieces. For $0<t<3x^2/16$ the lengths of $\{h_x>t\}$ and $\{h_y<t\}$ are $(x+\sqrt{x^2-4t})/2$ and $(y-\sqrt{y^2-4t})/2$, respectively, from the decreasing branch of the quadratic. Integrating their product gives the excess term since $(a-b)_+$ is the length of $\{t:b<t<a\}$. Substitution $z=4t/x^2$, with the zero endpoint supplied by continuity, gives

$$
 F\left(\frac{r}{1+r}\right)=\frac{H(r)}{(1+r)^4},\qquad H(r)=r^2/2+r/6+J(r),
$$

$$
 J(r)=\frac{r^3}{16}\int_0^{3/4}(1+\sqrt{1-z})(1-\sqrt{1-r^2z})\,dz. \tag{4}
$$

Write $A=3/4$, expand $1-\sqrt{1-z}=\sum_{k\ge1}a_k z^k$, and set

$$
 c_k=\frac{a_k}{16}\int_0^A z^k(1+\sqrt{1-z})\,dz .
$$

The binomial series gives $a_1=1/2$ and $a_{k+1}=a_k(2k-1)/(2k+2)$, hence $0<c_k\le A^{k+1}/(8(k+1))$. Consequently $J(r)=\sum_{k\ge1}c_k r^{2k+3}$ and all its fixed-order derivatives converge uniformly on $[0,1]$. The sign of the derivative of $F(r/(1+r))$ is the sign of

$$
 D(r)=(1+r)H'(r)-4H(r)
 =1/6+r/2-r^2+\sum_{k\ge1} c_k r^{2k+2}\big[(2k+3)+(2k-1)r\big]. \tag{5}
$$

**Theorem 3.** The maximum is unique. Its smaller-side proportion is $\alpha_*=r_*/(1+r_*)$, where $r_*$ is the unique zero of $D$ on $(0,1)$.

*Proof.* The function $D(r)/r^2$ on $(0,1]$ is strictly convex. Its terms are $1/(6r^2)+1/(2r)-1$ and a positive series of powers $r^{2k},r^{2k+1}$. It tends to positive infinity as $r\downarrow0$.

For the other endpoint use the unit-square form of (3). At $x=1/2$ the derivatives of $xy$ and of the prefix term vanish. On the set $h_1(s)\ne h_1(t)$ the contributions to the left derivative cancel under interchange of $s,t$. Equal values have positive area only on the square of the plateau, of area $9/16$. There the larger factor on approach from the left is $y^2$, whose derivative is $-1$ at $x=1/2$. Uniform Lipschitz bounds permit dominated convergence for the difference quotients. Hence $F'(1/2-)=(1/4)(9/16)(-3/16)=-27/1024$. Since $dx/dr=1/(1+r)^2$ and the derivative in (4) is $D(r)/(1+r)^5$, this gives $D(1)=-27/128$.

Continuity gives a zero. For any zero $s<1$, convexity puts the graph of $D(r)/r^2$ strictly below zero for $s<r\le1$ by the secant to the negative endpoint. Hence there is exactly one zero and the derivative changes from positive to negative there. ∎

Theorem 2 and compactness give $p_n/n\to\alpha_*$ for *every* choice of finite maximizing split, since any subsequential limit must have value $B_*$. The maximum also has strictly negative second derivative. The derivative of $D/r^2$ at $r_*$ is at most the strictly negative slope of its secant to 1. Equation (5) and the smooth change of variable give $F''(\alpha_*)<0$. Taylor's theorem and Theorem 2 therefore give $|p_n/n-\alpha_*|=O(n^{-1/2})$.

## 6. Rational certification

The moments in (5) require no floating-point square roots. Set $V_k=\int_0^A z^k\sqrt{1-z}\,dz$. Then

$$
 V_0=7/12,\quad V_k=(kV_{k-1}-A^k/8)/(k+3/2)\quad(k\ge1),\qquad
 c_k=\frac{a_k}{16}\left(\frac{A^{k+1}}{k+1}+V_k\right).
$$

The recurrence integrates the derivative of $z^k(1-z)^{3/2}$ from 0 to $A$, where its right boundary is $A^k/8$. On $[0,1]$ the tails after $K$ terms of $J$ and $D$ lie respectively in $[0,A^{K+2}/2]$ and $[0,2A^{K+2}]$. Indeed $(4k+2)c_k\le A^{k+1}/2$ for the derivative terms, and $c_k\le A^{k+1}/8$ for the value terms. Sum the geometric bounds.

The certificate computes $K=200$ rational coefficients, encloses each scaled coefficient by floor and ceiling at scale $10^{40}$, and evaluates nonnegative polynomials by Horner's rule with directed rounding after every multiplication. It bisects $[0,1]$ exactly 60 times, accepting a derivative sign only if its entire enclosure has that sign. The resulting endpoints satisfy

$$
 l=\frac{878959145394235895}{1152921504606846976},\qquad
 u=\frac{109869893174279487}{144115188075855872},\qquad D(l)>0>D(u).
$$

The outward sign bounds are $136\le10^{21}D(l)\le137$ and $-582\le10^{21}D(u)\le-581$. As endpoint checks, (3) gives $F(1/2)=1051/24576$ by integrating $2(1-t)h_1(t)$ over $[0,1]$ for the unit-square maximum, and the proof of Theorem 3 gives $D(1)=-27/128$. The certificate checks both. Theorem 3 places $r_*$ between $l$ and $u$. Increasing $r/(1+r)$ gives the stated enclosure for $\alpha_*$. The numerator $H$ in (4) is increasing by its positive series, so a lower bound on $H(l)/(1+u)^4$ and an upper bound on $H(u)/(1+l)^4$ enclose $B_*$. Outward decimal rounding gives the intervals at the beginning of the note. [Executable rational certificate](certify_constant.py)

## 7. What would settle the unrestricted conjecture?

Let $M_n(\mathbb F)$ be the unrestricted optimum. The construction gives $M_n(\mathbb F)\ge B_n$. The missing finite theorem is that every edge order on $K_n$ has total persistence at most the right hand side of (1) maximized over $p$. Equivalently, for every $n$ and field there exists a globally maximizing filtration with a spanning complete-bipartite prefix. Classifying *all* global maximizers would additionally require equality conditions outside the restricted family.

For the leading coefficient the target is weaker. By the transfer theorem, the unrestricted prefix-only optimum $Q_n=\max_H Q^*(H)$ over all triangle-free prefixes differs from $M_n(\mathbb F)$ by $O(n^{7/2})$ uniformly in the field. Consequently $\limsup Q_n/n^4\le B_*$ is necessary and sufficient for unrestricted leading-order optimality of the bipartite construction. Even an exact leading coefficient leaves room for finite improvements of smaller order. [Transfer theorem, Corollary 4](TRANSFER.md) · [Unrestricted 12-vertex bounds](BIPARTITE_RESULTS.md)
