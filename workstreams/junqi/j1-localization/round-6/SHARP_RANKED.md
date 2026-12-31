# M37 · Exact local curvature and global stability for vertex rankings

Use unordered masses on an atomless probability space. Let $W$ be any
triangle-free graphon (fractional values allowed), $h=\int W/2$,
$s=D_*(W)$ the minimum edit to a complete biclique of prescribed
smaller mass $\alpha_*$, and $r$ any coupled uniform vertex rank.
Write $Q_{\rm v}=h^2/2+\int L\,dZ$, where
$$
 L(t)=\tfrac12\int_{\min(r_x,r_y)>t}W_{xy},\qquad
 Z(t)=\tfrac12\int_{\max(r_x,r_y)\le t}(1-W_{xy}).
$$
This is the guaranteed ranked credit in [Round V §6](../round-5/ZERO_DEFECT.md).
For the suffix sorted by maximum endpoint rank the limiting score
equals this functional, as shown in [M38](COUNTEREXAMPLES.md).
A different chronological suffix can exceed it.

**Theorem.** Put $k=-F''(\alpha_*)/2$, $b=.284$, $\beta=.000272$.
For every such input
$$
 B_*-Q_{\rm v}\ \ge\
 J(s):=\min_{0\le v\le1}\{\beta v(2-v)+k(s-bv)_+^2\}
 \ \ge\ .0033s^2.                                             \tag{1}
$$
In particular
$$
 \boxed{\,B_*-Q_{\rm v}\ge k s^2\quad(0\le s\le .004)\,}.        \tag{2}
$$
Inequality (2) is strict for positive $s$, and its coefficient cannot
be increased on **any** positive neighborhood. These estimates also
bound every history satisfying the two horizon inequalities of Round V.
They do not bound arbitrary completions of $W$ without a correction.

### A minimum degree alternative

Use $m=.36365>4/11$. If the essential minimum degree is at least
$m$, either a proper bipartition exists on a pullback or $h\le25/121$.
Here are details of the one external graph-theoretic input. For finite
graphs of minimum degree strictly above $4n/11$ use [Jin's theorem as
quoted in CORE §1](../contacts/CORE.md), giving a homomorphism to the
eight-vertex graph with steps $1,-1,4$. In units of the entire graph,
let $x_i$ be class weights and $p_i$ completed neighbor weights.
If all classes occur, $p_i\ge4/11$, $\sum p_i=3$ and
$1+x_i=p_{i-1}+p_i+p_{i+1}$, giving $x_i\le2/11$ and
$h\le\sum x_ip_i/2\le23/121$. Otherwise rotate a missing class to zero
and send $1,\ldots,7$ to $1,2,3,4,0,1,2$ on a five-cycle. If a class
there is empty the graph is bipartite. Otherwise $\sum p_i=2$ and
the same three-term identity now gives $x_i\le3/11$, so
$h\le(4/11+(3/11)(2/11))/2=25/121$. Sample the graphon with its
independent pair coins. Conditional concentration at each sampled
vertex and a union bound put every degree strictly above $4n/11$
with probability tending to one. Edge density converges, and in the
high-density case one can retain bipartite colors in a subsequential
sample limit. This gives a proper split on a common pullback with the
ranked input by graphon identification. All arguments below allow
such pullbacks.

At $h\le25/121$, Mantel on the tail gives $L(t)\le(1-t)^2/4$
and $dZ\le t\,dt$, so
$$
 Q_{\rm v}\le (25/121)^2/2+1/48<B_*-.001.
$$
For use below we need the stronger comparison with $ks^2$ **or**
a fixed loss at least $\beta$. This display supplies the fixed loss.

### Hole loss for a properly split retained graph

Assume minimum degree at least $m$, a proper split $a,1-a$ and
$a\le1/2$. Put $x=|a-\alpha_*|$ and let $D=a(1-a)-h$.
Complete the crossing rectangle on the **same ranking**. Its prefix
increases by $hD+D^2/2$, its internal event credits cannot decrease,
and it loses the old hole events. Thus
$$
 B_*-Q_{\rm v}\ge B_*-F(a)+D^2/2+
       \int_{\rm holes}[h-L(\max(r_i,r_j))].                  \tag{3}
$$
Holes carry unordered weight $1-W$ on crossing pairs. At most $t^2/4$
have both endpoints among the first $t$. Counting incidences there
and subtracting its induced mass gives $h-L(t)\ge mt-t^2/4$.
Use this increasing lower bound up to $2\sqrt D$, then its endpoint
value by monotonicity of $h-L$. Indeed $D\le1/4-m/2<m^2$.
At hole mass rank $w$ in increasing maximum-rank order the argument
is at least $2\sqrt w$. This prices the integral in (3) by
$\int_0^D(2m\sqrt w-w)\,dw$, so the total hole loss is at least
$4mD^{3/2}/3$. This is stronger than paying only $D^2/2$.

By [the split quotient proof](../../effective-local-radius/SPLIT_CURVATURE.md),
$(B_*-F(a))/x^2-k(1-x)^2$ is concave in $x$ on either side of the
optimum, zero at the optimum, and greater than $.158$ and $.00737$
at the left and right endpoints of the aspect interval respectively.
Both chords therefore give a lower bound $.109x$. Writing $u=x(1-x)$,
$$
 B_*-Q_{\rm v}\ge ku^2+.109 x^3+(4m/3)D^{3/2}\ \ge\ k(u+D)^2.
$$
Indeed $k<.235$, $\sqrt D<.262$, and after paying $kD^2$
the remaining coefficient of $D^{3/2}$ exceeds $.423$.
The maximum of $.47xD-.423D^{3/2}$ is
$4(.47)^3x^3/(27(.423)^2)<.109x^3$. The comparison is strict unless
$x=D=0$. Changing the split to $\alpha_*$ costs $u$ by nesting,
hence $s\le u+D$.

### A telescoping deletion argument

At any current normalized ranked input the first variation integrand
is given by [Round V (16)](../round-5/ZERO_DEFECT.md), without assuming
that the root value is constant. Its integral is $4Q_{\rm v}$.
For degree at most $m$ its value is at most $.17382$ by the
[closed rectangle computation](rank6.py). To recall the estimate,
at rank $t$ write $L(t)=p(1-t-p)$ with $p\ge(1-t)/2$. Every
independent subset of the tail has mass at most $p$, by charging
each internal edge of its complement against missing incidences to
that subset when its size exceeds half the tail. The early-to-tail
original neighborhoods are independent. Thus $h+Z(t)\le
M=t^2/2+p(1-p)$. The original endpoint rate is bounded by
$h+Z(\min(t,r_y))$, the suffix rate by $L(\max(t,r_y))$.
The former dominates the latter and their difference is nondecreasing
in $r_y$. Assign original mass to the last $m$ ranks. With $v=1-r_y$,
the resulting upper is
$$
 \int_0^m\min(M,(1-v^2)/2)\,dv+
 \int_m^1\min(L(t),v^2/4)\,dv .
$$
Here $h+Z(1-v)\le(1-v^2)/2$ when $v\le m$, since the larger root for
that tail is at most $v<1/2$. The reader integrates one upper branch
on each side of a rational trial switch. It checks the entire
$(t,p)$ domain, including both extreme admissible roots.

Repeatedly remove mass $e$ equal to the smaller of $10^{-6}$ and
the current probability of degrees at most $m$. Stop if zero.
Under reranking on the remainder the comparisons are unchanged there.
Every lost four-label credit occurs at least once in the integrated
root values of deleted vertices. Since
$$
 .17382 e\le (B_*-\beta)[1-(1-e)^4],
$$
the unnormalized loss at current mass $c_i$ is at most
$(B_*-\beta)(c_i^4-c_{i+1}^4)$. Summing gives for final mass $c$
$$
 B_*-Q_{\rm v}\ge \beta(1-c^4)+c^4(B_*-Q_{{\rm v},K}).        \tag{4}
$$
If $c=0$ the last term is zero by boundedness. Otherwise in an
infinite run $e_i\to0$, the normalized degrees on the intersection
converge by dominated convergence, and positive mass of limiting
degrees strictly below $m$ would contradict Fatou. Comparisons on
the intersection give the limiting unnormalized score by dominated
convergence with the original ranks. Thus the minimum degree
alternative applies.

If $c=0$ or the retained low-density bound applies, (4) gives
at least $\beta\ge J(s)$ by testing $v=1$ **when $s\le b$**.
In fact $s\le b$ always. An independent random target coloring on
a pullback gives edit
$h+\alpha_*(1-\alpha_*)(1-4h)\le1/4$.
For the properly split case extend any prescribed-size target on
the retained graph by assigning the removed population independently
to its smaller side with probability $\alpha_*$. Every pair touching
the removed part disagrees with probability at most $1-\alpha_*$,
including two removed endpoints. This assignment is a deterministic
cut on a product extension. Taking infima gives
$s\le c^2s_K+b(1-c^2)$. Insert the retained result into (4) and use
$v=1-c^2$ to prove (1).

Finally $\beta v(2-v)\ge\beta v^2$ gives the uniform coefficient
$k\beta/(\beta+kb^2)>.0033$ by weighted Cauchy. On $v\le s/b$
the minimized expression is a convex quadratic with derivative
$2(\beta-kbs)$ at zero. On the rest it is increasing.
For $s\le .004$ the derivative is positive, giving (2) strictly
when $s>0$ by the split comparison or $v>0$. On complete bicliques
the sharp ranked schedule attains $F(a)$ and $s=x(1-x)$.
Letting $x\to0$ proves optimality of the local constant.
