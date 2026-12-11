# Delayed fills in a binary missing rectangle

**PROVED — ANALYTICAL, RESTRICTED CLASS.** Let $A=X\sqcup C,\ B=Y\sqcup U$ have masses $a,\,b=1-a$, with $s=|X|/n$ and $e=|Y|/n$. The original graph consists of every cross pair except $X\times Y$. Edges within either side are initially absent. Every pair may subsequently be inserted in an arbitrary order. Write $q=Q^*/n^4$, $D=se$ and $F(a)$ for the complete-bipartite optimum in the limit. Uniformly for
$$
 .432\le a\le.433,\qquad .12\le s\le.25,\qquad 0<e\le 10^{-16},
$$
one has
$$
 F(a)-\frac{D^2}{2}-\frac{s e^3}{6}-O(1/n)
 \ \le\ q\ \le\
 F(a)-\frac{D^2}{2}+108s e^3+O(1/n).                       \tag{D1}
$$
For $s=1/8$ the upper error $108s e^3$ can be replaced by $32s e^3$. In particular the uniform upper is $F(a)-D^2/4+O(1/n)$, and the quadratic asymptotic coefficient of the loss is exactly $1/2$ after taking the large-graph limit then $e\downarrow0$. These statements include $a=\alpha_*$ by the rational enclosure and by integer rounding in finite graphs. The constant $10^{-16}$ is a sufficient explicit width. The proof does not determine the optimal cubic term.

## Accounting on the internal clock

Use all masses in whole-graph units, dividing vertex counts by $n$ and pair counts by $n^2$. Let $u=\sqrt{2i_A},v=\sqrt{2i_B}$ for the current internal edge masses. At each internal event define $P=(a-u)(b-v)$ and let $\ell$ be the actual mass of surviving original edges. The suffix's internal steps have measure $d\tau=u\,du+v\,dv$ along their monotone radius path. The exact discrete clock puts mass $1/n^2$ on each post-step state. For a fill of a missing pair let $T_f$ be the post-step live mass and $h=ab-D$ the original mass. The original prefix and all fills together contribute
$$
 (ab)^2/2-D^2/2-\sum_f (h-T_f)/n^2+O(1/n^2)
$$
to $q$. This uses the triangular prefix area and holds with any interleaving. For a full biclique the normalized continuum score along the internal path is $(ab)^2/2+\int P\,d\tau$. At fixed counts nested clique expansion attains the two least active masses in the limit. The discrete-to-continuum errors used below are justified at the end.

Let $k=49/100$, and let $u_0$ be the $A$ radius just as $v$ first reaches $k$ (before any $A$ segment starting at that point). Full-path regret relative to $F(a)$ is at least $\gamma u_0$, with $\gamma=1/500000$. Indeed the ironed radial priorities on side mass $m$ are initially $3m^2/16$ through $3m/4$ and subsequently $z(m-z)$. The ironed comparison bounds the reward of any path above by the sum of its selected pairwise priorities, and the full optimum receives the larger priority for every pair. Each of the first $u_0$ small-side radii was scheduled before every large-side radius $v\in[.49,.491]$, where the latter's priority exceeds $3a^2/16$ by at least $.491(.567-.491)-3(.433)^2/16>.002$. Integration gives the claimed loss. [Full pairwise ironing proof](../exceptional-vertex-rigidity/SECOND_ORDER_RIGIDITY.md) · [Aspect enclosure](../exceptional-vertex-rigidity/verify_constants.log)

## Two separate terms in the internal excess

A subscript $0$ denotes the mass of the internally inactive vertices in that class. Put $t_A=a-A_0-u,\ t_B=b-B_0-v$. These are nonnegative by internal edge capacity. Let $V$ consist of the internally active vertices of $U$ all of whose internal neighbors lie in $Y$. For an inactive $\xi\in X$, let $V_\xi$ consist of those members whose internal neighbors all still lack a cross pair to $\xi$. Let $m_\xi$ be the mass of those still unfilled neighbors of $\xi$ in $Y$. In products and integrals use the same symbols for sets and their masses when specified by context. Finally let $Z$ be the mass of internally active vertices of $C$ whose internal neighbors all lie in $X$.

The only possible surviving originals besides inactive–inactive originals are in $X_0\times V$ or between the $Z$ vertices and $Y_0$. In the first case the surviving neighbors of $\xi$ must lie in $V_\xi$. In fact every core vertex in $C$ or $U$ is fully adjacent across in the original. An internal neighbor in $C$ kills an original at its opposite $Y$ endpoint, and the analogous witness in $U$ kills an original to $X$. Subtracting the missing inactive rectangle and expanding $P=(A_0+t_A)(B_0+t_B)$ therefore gives
$$
 \ell-P \le Y_0(Z-t_A-X_0)+E_B,\qquad
 E_B=\int_{X_0}|V_\xi|\,d\xi-(a-u)t_B .                       \tag{D2}
$$
The remaining term $-(B_0-Y_0)t_A$ was dropped. This allocation spends the product $t_A t_B$ only once.

Here is a signed estimate for the first term. Let $L=a-A_0-Z$ count the other active $A$ vertices. The $Z$ vertices are independent and have neighbors only in active $X$, of mass $s-X_0$. Set $W=L+X_0\ge s$, since the other active vertices include all active $X$. Also $Z\le a-W$. Counting the two types of internal edges gives
$$
 u^2\le L^2+2(s-X_0)Z\le W^2+2s(a-W),\qquad
 Z-t_A-X_0=u-W\le\psi(u),
$$
where
$$
 \psi(u)=u-s-\sqrt{(u^2-2as+s^2)_+}.
$$
Write $M=\sqrt{2as-s^2}-s$. Then $\max\psi=M\le(\sqrt2-1)a<.18$, by $(s+M)^2+(a-s)^2=a^2$ and Cauchy–Schwarz, or direct maximization. Also
$$
 \int_0^a u\psi_+(u)\,du=\frac{s(a-s)^2}{2}.                   \tag{D3}
$$
Indeed $\psi$ is nonpositive on $[0,s]$ and nonnegative on $[s,a]$. Integrating $u(u-s)$ there gives $(a^3-s^3)/3-s(a^2-s^2)/2$. The square-root term integrates to $(a-s)^3/3$.

For the second term put $l=b-B_0-|V|$. Since $V$ is independent and its internal neighbors lie in $Y$,
$$
 v^2\le l^2+2e|V|,\qquad |V|-t_B=v-l\le\sqrt{2eb}.
$$
Consequently $E_B\le s\sqrt{2eb}$ at every internal event, since $a-u\ge X_0$. The individual version with $l_\xi=b-B_0-|V_\xi|$ gives
$$
 v^2\le l_\xi^2+2m_\xi |V_\xi|,\qquad
 v-l_\xi\le 2m_\xi |V_\xi|/v\quad (v>0).                    \tag{D4}
$$
These capacity counts hold with fractional normalized counts at finite $n$ as well.

## Charging an arbitrary interleaving

First suppose $u_0>1/200$. The total excess from (D2) is at most $(a^2+b^2)(.18e+s\sqrt{2eb})/2$, since $0\le Y_0\le e$. In the stated domain this is strictly less than $\gamma/200$, so the full chronological regret pays for the entire excess. All fill penalties are available in this case.

Now let $u_0\le1/200$. At early steps $v<k$ the factor $\psi(u)$ is at most $1/200-s<0$. At late steps it is bounded above by $\psi_+(u)$. Let $Y_*$ be the mass of inactive $Y$ at the passage through $k$. The earlier masses are at least $Y_*$, and the later ones at most $Y_*$. Thus, using the $v$-clock before $k$, the entire $u$-clock as an upper bound afterwards, and finally the remaining $v$-clock, we have
$$
 \int Y_0\psi(u)\,d\tau\ \le\
 Y_*\left[-(s-.005)k^2/2+s(a-s)^2/2+M(b^2-k^2)/2\right]\le0 . \tag{D5}
$$
For the sign, $(s-.005)k^2/2-s(a-s)^2/2$ increases in $s$ because its derivative is $[k^2-(a-s)(a-3s)]/2>0$. Its lower bound at $s=.12$ using $a\le.433$ exceeds $.18(.568^2-k^2)/2$. This charges the potential benefit of keeping a narrow column inactive late to the original rectangle missing throughout its early inactive time.

**Early $B$-side excess.** Use $K=6$, or $K=4$ for $s=1/8$. For $v\ge Ke$, the capacity inequality gives $v-l\le 2e|V|/v$, hence $t_B\ge(1-2/K)|V|$. On the early interval this yields $E_B\le [s-(a-.005)(1-2/K)]|V|\le0$. For $v<Ke$ one has $E_B\le s v\le Kse$, using $|V|-t_B=v-l\le v$. The $B$ slots in this range have total measure at most $K^2e^2/2$. The $A$ slots there have measure at most $u_0^2/2$. The former cost at most $K^3 s e^3/2$, and the latter at most $Kse\,u_0^2/2\le\gamma u_0$, paid by full-path inversion regret.

**Late $B$-side excess.** For $v\ge k$, (D4) implies
$$
 |V_\xi|\le b-l_\xi\le b-v+\sqrt{2eb}<.08,\qquad
 E_B\le\int_{X_0}(v-l_\xi)\,d\xi
        \le .33\int_X m_\xi\,d\xi .
$$
The last integral is the actual remaining area of $X\times Y$. At every late internal event charge $.33/n^2$ to each pair still missing, in units of normalized lost originals per fill. An individual pair's accumulated charge is at most $.33(a^2+b^2)/2<.085$, since its remaining time is bounded by the total internal clock. It must itself be filled late to receive positive charge. At that insertion $h-T_f\ge (a-s)(k-e)>.088$ because at least $k-e$ mass of $U$ is internally active and every original from $C$ to such a vertex is dead. Thus each late pair's **own** fill penalty covers all charges assigned to it. This pays no terms from (D5) and spends no inversion regret. The same dead original may be counted at different fill events because these are different credit pairs. There is only one debit for each fixed original and fill event.

Combining the estimates with the accounting on the internal clock proves the upper bound in (D1). Filling the rectangle first and then following the full optimum with $Y$ first in the initial $B$ clique gives the lower bound. The full path begins with $B$ growth of radius at least $3b/4$. The area loss during this growth equals $\int_0^e s(e-v)v\,dv=se^3/6$, in addition to the lost prefix area $D^2/2$. [Completion-first construction](../exceptional-vertex-rigidity/SECOND_ORDER_RIGIDITY.md)

**Finite errors.** Interpolate each internal step in its own radius and extend the two radii at the end from $\sqrt{a^2-a/n},\sqrt{b^2-b/n}$ to $a,b$. The appended clock has mass $O(1/n)$ uniformly, while integrands are bounded. Evaluate $u_0$ on this interpolated path. For all sufficiently large $n$ the last $B$ radius is above $.491$. A step crossing $k$ can be assigned to either part at an error $O(1/n^2)$, since it is a single internal event. The same applies at $Ke$. The positive estimates use capacities of actual post-step states. Their summed one-variable bounds on $A$ events and $B$ events are right-endpoint Riemann sums of bounded-variation functions under constant clock increments $1/n^2$. In particular $\psi_+$ increases then decreases and is uniformly bounded, so the error in (D3) is at most twice its supremum times $1/n^2$ on the discrete radius interval. The complete path reward uses $P$, monotone along the entire path, with error at most $ab/n^2$. The lower construction can be rounded via nested cliques, for which the number of nonisolated vertices at internal count $j$ differs from $\sqrt{2j}$ by at most two. Rounding each side of a continuum radial merge gives the usual $O(1/n)$ full-biclique comparison; weighting the initial $Y$ losses by the rank of each such endpoint changes the normalized cubic integral by $O(1/n)$. All these error constants can be chosen independently of $e$ and $s$ in the stated ranges. The result allows widths smaller than the discretization scale, but a strictly signed conclusion for a finite difference requires the stated $O(1/n)$ to be controlled.

**Range of the argument.** The proof also works for other fixed $a<b$, $s$, and choices of $k$ when (D5) has strict slack, a slightly longer $B$ interval gives positive inversion regret, the late hole charge is smaller than $(a-s)k$, and $s<a-u_0$ on the small-$u_0$ branch. These are sufficient conditions. They leave open holes of general shape and some single-rectangle aspect ratios. The signed comparison is for designated-original lifetime; the transfer to unrestricted Betti asymptotics uses separate results.

**Reproduction.** From the repository root run `python -B -S workstreams/junqi/second-order-rigidity/verify_delayed_fill.py`. Its rational checks cover the stated full parameter ranges via the displayed monotonicity bounds. It also enumerates every suffix state for 35 nondegenerate rectangle shapes on four through seven vertices to check the finite class counts, capacities and late fill-debit witness. The finite enumeration is independent of the analytical proof for general graphs. [Verifier](verify_delayed_fill.py) · [Output](delayed_fill_checks.log)

## Near-isolated narrow columns and a second fill-debit count

For a late fill every internal $B$ edge either touches $Y$ or lies among the set $U_1$ of vertices having an internal neighbor in $U$. Hence $|U_1|\ge\sqrt{(v^2-2be)_+}$. All originals in $A\times U_1$ are dead. Consequently the late debit in (D4) can instead be paid from
$$
 h-T_f\ge a\sqrt{k^2-2be}>.20 .
$$
This estimate remains uniform when $d=a-s$ tends to zero.

More explicitly suppose $.12\le s<a$, put $\eta=\min(.005,d/2)$ and $K=4a/d$. Use $\eta$ in place of $.005$ in the branch split and $K$ in place of 6 throughout the early estimates. The inequalities needed in the proof are
$$
 e\le10^{-16},\quad Ke<k,\quad
 \frac{a^2+b^2}{2}(.18 e+s\sqrt{2eb})<\gamma\eta,\quad
 Kse\,\eta/2\le\gamma .
$$
Then
$$
 q\le F(a)-D^2/2+K^3 s e^3/2+O(1/n).                         \tag{D6}
$$
Indeed $(a-\eta)(1-2/K)\ge a-d=s$, and the budget (D5) improves at larger $s$ and smaller $\eta$. The improved late fill-debit bound closes the comparison without using $a-s$ there. For each fixed $s<a$ these hypotheses and $K^3e\le s/2$ hold for sufficiently small widths. They give the same $D^2/4$ lower bound on loss. On the diagonal $d\downarrow0$ and $e=o(d^3)$ they give leading loss $D^2/2+o(D^2)$ in the graph limit. The strong small-width condition reflects the early comparison. For $s\le.4$ one can instead use fixed $K=32$ and $\eta=.005$, since $(.432-.005)(1-2/32)>.4$. This yields uniformity on $.12\le s\le .4$ for $e\le10^{-16}$.

There is another finite debit count that may be useful closer to $s=a$. For each internal $uy$ with $u\in U,\ y\in Y$, at its insertion let $p_{uy}$ be the *number* of still missing $xy$ with $x\in X$. Order those $p_{uy}$ fills after $uy$. When the $j$-th arrives, at least $|A|-p_{uy}+j$ originals of the form $u\xi$ are already dead, via $y$. Thus, using unnormalized finite counts,
$$
 \sum_{f\,{\rm fill}}\bigl(|E(H)|-\#\operatorname{live}(f)\bigr)
 \ \ge\ \sum_{uy}
 \left(|A|p_{uy}-\frac{p_{uy}(p_{uy}-1)}2\right).             \tag{D7}
$$
There is no double counting within this estimate. A charged pair $(u\xi,x'y)$ specifies $u$ and $y$. The bound includes the $j$-th row itself because the live count is post-insertion. A second copy of (D7) cannot simply be added to the late $U_1$ debit, since the same original and fill can occur in both. Temporal splitting or a convex combination of the two lower bounds is valid. Equation (D7) gives positive chronological cost for filling after $U$–$Y$ contact even if $C$ is empty and the original degree of every narrow column vanishes.

**Uniform comparison as $s$ approaches $a$.** For $.432\le a\le.433$, $.12\le s<a$ and
$$
                0<e\le\min(10^{-16},10^{-7}(a-s)),
$$
the upper bound can be taken uniform:
$$
          q\le F(a)-D^2/2+2048s e^3+O(1/n).                    \tag{D8}
$$
In particular the coefficient of $D^2$ in the loss tends to $1/2$ even if $a-s$ tends to zero in this range. This strengthening of (D6) uses disjoint fractions of the actual fill debit.

Write $d=a-s$. For $u_0>.005$ use the former gross bound with $s\le.433$. Otherwise (D5) still eliminates the $A$-side term. At early $A$ events the integral of $E_B$ is at most $s\sqrt{2eb}\,u_0^2/2\le\gamma u_0/2$. If $u_0>d/2$, the elementary capacity $v-l\le2eb/v$ bounds the early $B$-step integral by $2s b k e\le\gamma u_0/2$ via the width hypothesis. Thus in that case no other early cost is needed.

It remains to bound early $B$ events when $u_0\le d/2$. Put $K=4a/d$. For $v\ge Ke$ the earlier argument gives $E_B\le0$. For $v<16e$ it gives a total cost at most $16^3s e^3/2$. Consider the remaining window $16e\le v<Ke$, which can be empty. For $j\in V$ denote by $w_j$ the mass of $X_0$ rows for which the edge to $j$ actually survives; using the exact test $j\in V_\xi$ gives the same count. Split $V$ into $V_L$ with $w_j\le .2$ and its complement. Define $H$ to be the total mass of $U$–$Y$ internal pairs with $p_{uy}/n>.2$ in (D7). Every currently inserted pair incident to $V\setminus V_L$ belongs to this set, since all these live rows still lack their link to its $Y$ endpoint. With $l=b-B_0-|V|$ the internal edge capacity becomes
$$
 v^2\le l^2+2e|V_L|+2H.
$$
Write $r_A=a-u\ge .427$ on this early interval. Since $w_j\le X_0\le r_A$, (D2) gives
$$
 E_B\le r_A(v-l)-(r_A-.2)|V_L|
       \le 2a H/v .
$$
The last step uses $2e/v\le1/8$ and $r_A/8\le r_A-.2$. The integral over these $B$ steps is at most $2a Ke H$. Per unit of $H$ the fill debit in (D7) is at least $.2a-.2^2/2\ge.0664$, using monotonicity in $p_{uy}/n\le s\le a$. Since $2aKe=8a^2 e/d<.0332$, **half** the total debit covers this entire early cost. At late $B$ and $A$ events the charge per late fill in (D4) is less than $.085$. The improved late debit exceeds $.20$, so the **other half** suffices, even if some early bonds contribute to the same late fill. This proves (D8). With the discrete post-step clock, both occurrences of $1/v$ are on $B$-step sums and are bounded above by their improper integrals, since the integrand decreases in the squared clock coordinate. Even if a threshold falls inside a discrete step the extra contribution is bounded by $O(1/n)$ uniformly, for example $H\le eb$ and $\Delta v\le\sqrt2/n$. The finite constant does not diverge as $d\downarrow0$.
