# Joint structural budgets and the positive-defect box

**Follow-up.** The [E5 and E6 results](E5_E6.md) add chronological bounds to the projection tests below. They use a new extracted partition and retain a separate unresolved ledger.

**Scope for LXXIII-E.** The reproducible source available here is [LX §1](../../lean/FlagPersistenceLean-LX/README-LX.md) with the [LIX moment definitions](../../lean/FlagPersistenceLean-LIX/README-LIX.md). The checkout and remote branches inspected for this review contain no separate LXXIII-E parameter file. I use the **positive-defect box of LX** as the named test, and distinguish that choice from any other version of the test. The calculations below require no old LP solution, and do not claim to rerun the absent LIX price files. A recorded upper on the old objective alone would not certify infeasibility.

**Results.** The positive-defect box is empty after adding two side-specific Jensen tangents, even in a single outward-relaxed LP. This remains true for the actual graph parameters through common halfwidth $.001$ by a second constant choice of tangents. The variance box is graph-empty by an independent present-versus-missing pair inequality. In both results the obstruction occurs already at the original prefix. We also give a separate continuous cover using original holes, exceptional originals and common witnesses, with all unresolved cells retained. **E remains open.** Emptiness of these boxes supplies no unrestricted persistence gap.

## 1. Original moments and two cut tests

Let $H$ be any simple triangle-free original graph. Use vertex units $1/n$, edge units $1/n^2$ for unordered edges and triple units $1/n^3$. Write $f=\deg_H/n$, $h=|H|/n^2$ with $|H|$ denoting edge count, $Q=\mathbb E f^2$, $V=Q-4h^2$, and $\sigma$ for the density of unordered triples inducing exactly one edge. Here $Q$ is a degree moment, unrelated to the lifetime objective $Q^*$. On each original edge $uv$ there are exactly $n-\deg_H(u)-\deg_H(v)$ third vertices giving such a triple. Hence
$$
 \sigma=h-Q,\qquad \sigma+V=h-4h^2 .                                  \tag{1}
$$
All inequalities also hold for triangle-free graphons by the same integrals or by sampling. The arguments allow arbitrary cuts and arbitrary later orders.

Let a cut have masses $a,b=1-a$ and original internal edge masses $i_A,i_B$, with $i=i_A+i_B\le I$. Put $c=h-i$ and $\beta=\max(a,b)$. The integrated degrees on the two sides are $F_A=h+i_A-i_B$ and $F_B=h-i_A+i_B$. For every pair of real tangencies $u,v$, integrating squared deviations gives
$$
 Q\ge2(u+v)h+2(u-v)(i_A-i_B)-au^2-bv^2 .                              \tag{2}
$$
For $ab>0$ the exact between-side variance is $(F_A-2ah)^2/(ab)$, a lower bound on $V$. Thus
$$
 abV\ge (|1-2a|h-I)_+^2 .                                             \tag{3}
$$
This also holds on the boundary, where $i=h$. Taking $u=b,v=a$ gives $\sigma\le ab-h+2|1-2a|I$. Tangents on the two sides can be added by summing rows over an arbitrary refinement into smaller blocks. Each block contributes $2uF_j-Q_j\le b_j u^2$ on side $A$ and analogously for $B$, including empty blocks.

**Complementary lower bound.** Delete the internal originals, leaving the bipartite cross graph $K$. Count ordered choices of a present cross $uv$ and an absent cross $u'v'$ with $u,u'$ on side $A$. If $uv'$ is absent, $(u,v,v')$ is a one-edge triple of $K$ and $u'$ has at most $an$ choices. If $uv'$ is present, $(u,u',v')$ is such a triple and $v$ has at most $bn$ choices. The unique edge identifies the roles in each case, and the two types of triple are disjoint. Restoring an internal edge can destroy at most $\beta n$ of these triples. Consequently
$$
 c(ab-c)\le\beta(\sigma+\beta i),\qquad
 V\le W(h,i,\beta):=\beta h-4h^2+i+(h-i)^2/\beta .                    \tag{4}
$$
The second formula follows by substitution of $c=h-i$ in the first and (1). In particular these are valid additional graph constraints even when the original LP permits unattainable moments.

## 2. Exact certificates at the reported continuous boxes

The coordinate order is $(a,x,y,D,L,k_R,k_S,h,\sigma_{\min},V_{\min},I)$. In LX, $D$ caps **current** cross omissions, $I$ caps **original internal** edges, and the two moment thresholds are lower bounds. Every coordinate independently ranges over its center plus or minus $3/100000$, clipped below at zero. The two centers are
$$
\begin{aligned}
 &(.43,.41,.34,.015,.023,.63,.40,.2401,237699/31250000,0,.001),\\
 &(.57,.52,.19,.018,.104,.21,.75,.1971,0,1042659/25000000,.001).
\end{aligned}
$$
Equations (1)–(4) ignore the six support and suffix coordinates $x,y,D,L,k_R,k_S$. Therefore the exclusions hold uniformly over those coordinates even without their LX restrictions. In the next calculation only, we allow the support masses to vary independently to show that even a coarse outer relaxation fails.

### A certificate of infeasibility for the strengthened LP

Write $O$ for the LP total of the unordered original block variables. The sides are $X,R$ and $Y,S$ of masses $x,a-x$ and $y,1-a-y$. Upper-bound each block mass independently, so the side totals used on the tangent right sides can be $.43009$ and $.57009$. Use $u=.5,v=.4$. Add the following inequalities, already multiplied by the indicated nonnegative prices. The tangent row is the sum of the four added rows from (2), with the exact linear incidence identities substituted. These identities are definitions in the LIX variables.
$$
\begin{aligned}
 Q &\le .24013-.007576368,\\
 -Q+1.8O+.2(i_A-i_B)&\le .25(.43009)+.16(.57009),\\
 -1.8O&\le-1.8(.24007),\\
 .2(i_A+i_B)&\le.2(.00103).
\end{aligned}
$$
Their sum is $0\le.4i_A\le-.000629468$, a contradiction. The four block tangents may be inserted explicitly regardless of the old eight-point tangent grid. This excludes the entire strengthened relaxation over the box, including the case of a single fixed actual $\sigma$ in the indicated window. No claim about infeasibility of the unstrengthened LP follows.

### A stronger constant tangent on each box

For positive-defect halfwidth $\epsilon$, put $a_+=.43+\epsilon$, $h_-=.2401-\epsilon$, $I_+=.001+\epsilon$. Use
$$
 u=(h_--I_+)/a_+,\qquad v=(h_-+I_+)/(1-a_+).
$$
These are constants throughout the box. Since $u>v>0$ and $1-2(u+v)<0$, the upper on $\sigma$ from (2) is largest at the indicated endpoints. Keeping the exact complement relation between side sizes gives
$$
 \sigma\le h_--(h_--I_+)^2/a_+-(h_-+I_+)^2/(1-a_+).
$$
For $\epsilon=.00003$ the right side is $255341158657/49020839820000<.005208829$, below $.007576368$. The certificate also checks $.00005$ and $.001$. Even for $\epsilon=.001$ the lower threshold exceeds this upper by $380015343/3831859375000>.000099$. This increase concerns the parameter box alone and makes no change to the PR #9 local radius.

### Variance

On $.19707\le h\le.24013$, $0\le i\le.00103$, $1/2\le\beta\le1$, $W$ increases in $\beta$ and $i$ since $h-(h-i)^2/\beta^2>0$ and $1-2(h-i)/\beta>0$. Its $h$ derivative $\beta-8h+2(h-i)/\beta$ is convex in $\beta$ and negative at both endpoints. Thus in the variance box
$$
 V\le W(.19707,.00103,.57003)
 =580060860367/22801200000000<.025439927<.04167636\le V_{\min}.
$$
This graph-valid row rules out every realization and may be appended to an outer LP. No support witness needs to be reconstructed to apply it.

## 3. What happens if the split is released?

Keep only the intervals for $h,I,\sigma_{\min},V_{\min}$. Release all other restrictions and cover the smaller mass $a$ from zero through $1/2$ in 5,000 closed cells $[l,r]$ of width $.0001$. For each box take $h_-,I_+$ as lower density and upper internal cap, and $s_-,v_-$ as the weakest thresholds. Reject successively if
$$
\begin{aligned}
 r(1-r)&<h_--I_+,\\
 r(1-r)(h_--4h_-^2-s_-)&<((1-2r)h_--I_+)_+^2,\\
 W(h_-,I_+,1-l)&<v_- .
\end{aligned}
$$
These use cross capacity, (3) with (1), and (4). Each rejection is uniform on the closed cell. The [exact run ledger](joint_boxes.json) leaves $[.4519,.5]$ for the positive-defect projection and $[.2678,.2742]$ for the variance projection. This is an outer description. Some boundary points can be rejected by adjacent closed cells.

**Real witnesses to the weaker projections.** A balanced $250+250$ bipartite graph realizes the first center's $h,\sigma$ with $i=0$. Delete consecutive columns from each successive row of the complete cross matrix, cycling modulo 250 continuously across row boundaries. The row deletion counts are 226 zeros, three 104s, nine 103s and the two numbers $103\pm r$ for each entry of $(58,10,2,1,1,1)$. There are 2,475 deletions, so column deficits are 225 tens and 25 nines. The 60,025 edges and squared degree sum give $h=.2401$, $\sigma=.007606368$, $V=.001901592$. Equivalently a fractional kernel has active mass $u=12005/24406$ on the first side and probability $12203/12500$ from that mass to the entire second side. Its other pairs are empty. For the second projection $K_{27,73}$ has $h=.1971$, $\sigma=0$, $V=.04170636$. These examples certify neither the original split nor the LX support and chronological conditions. They show why a projection that forgets the split cannot be declared empty.

## 4. Coupling three structural budgets without a cut assumption

The next projection is independent of the named LP. Here $X,Y,E$ form **any** partition with masses $x\le y$, $e=1-x-y$. There is no independence requirement on the induced graphs. To keep the model explicit, use $D=xy-c$ for **original holes** in $X\times Y$, $c$ for the original cross mass there, $P$ for originals touching $E$, $r$ for originals within $E$, and $k$ for originals within $X$ or within $Y$. Thus $h=c+P+k$. These coordinates need not be the old LP's support or current omission parameters. All integrals are with respect to the whole vertex measure.

The first budgets satisfy
$$
 0\le k\le(x^2+y^2)/4,\quad 0\le r\le\min(P,e^2/4),\quad
 G=\int_E f=P+r,\qquad (G-2eh)^2\le e(1-e)V.                       \tag{5}
$$
The edge bounds use Mantel on the three induced graphs. The last test is covariance with the indicator of $E$. It remains valid if $e=0$ or $1$.

For $v\in E$ let $p_v,q_v$ be its original degrees into $X,Y$. Put
$$
 z=y\int_E p_v+x\int_E q_v,\qquad w=\int_E p_v q_v .
$$
Here $x(P-r)\le z\le y(P-r)$. The common-witness multiplicity $m_{ij}$ is the mass **in whole units** of vertices in $E$ adjacent to both $i\in X,j\in Y$. In a conditional kernel integrate the product of the two adjacency probabilities. It has integral $w$, is at most $e$, and vanishes on the support of the original cross edges by triangle-freeness. Put
$$
 \kappa=\frac{\int_{X\times Y}m_{ij}^2}{e^2D}
$$
if $eD>0$, and zero otherwise. Thus $0\le\kappa\le1$. Since the support of $m$ has area at most $D$, Cauchy–Schwarz and $m^2\le em$ give
$$
 \kappa eD\le w\le\sqrt{\kappa}\,eD,\qquad w\ge z-exy .                \tag{6}
$$
The last inequality integrates $(x-p_v)(y-q_v)\ge0$. The second moment counts overlaps of pairs of witness rectangles. It cannot be replaced by independent fresh hole budgets for different witnesses.

**One-edge triple constraint.** On a sampled triple $(i,j,v)\in X\times Y\times E$, predict the cross edge $ij$ by the exclusive OR of $iv,jv$. A wrong prediction means precisely one edge since a triangle is impossible. The cross edge has integrated mass $ec$ and the prediction has mass $z-2w$. The absolute difference is at most the error mass, itself at most $\sigma$ because a triple meeting three distinct classes has only one assignment to these roles. Hence
$$
                       |ec-z+2w|\le\sigma .                         \tag{7}
$$
Equations (1), (5)–(7) constrain the **same** $h,Q,V,\sigma,D,P,\kappa$. They do not add up different lower bounds on one unavailable area.

### Continuous covers and exact unresolved ledger

The [outer verifier](cover_joint_budgets.py) covers $(x,y,h,\sigma,D,P,\kappa)$ in that order. In both runs $x\in[0,1/2]$, $y\in[0,1]$, $D,P\in[0,1/4]$, $\kappa\in[0,1]$. The global grid includes all $0\le h\le1/4$ and $0\le\sigma\le1/16$ by (1). The focused grid takes the single intervals $h\in[.24007,.24013]$, $\sigma\in[.007576368,.007636368]$. This is an interval of **actual** defects. It releases the LX split and internal cap. In contrast, §2 uses $\sigma\ge\sigma_{\min}$ and keeps the split and cap.

| Cover | Closed subdivisions by coordinate | Total | Unresolved |
|---|---|---:|---:|
| [Global projection](joint_global.codes.gz) | 8, 16, 8, 8, 8, 8, 4 | 2,097,152 | 243,932 |
| [Focused projection](joint_focused.codes.gz) | 16, 32, 1, 1, 16, 16, 8 | 1,048,576 | 57,765 |

Here are the interval rules for replay, writing subscripts $-,+$ for outward endpoints.

* Discard impossible geometry, using $e\in[\max(0,1-x_+-y_+),1-x_--y_-]$, $D\le x_+y_+$, $P\le\min(e_+,h_+)$. Intersect $c=xy-D$ with $[0,\infty)$ and $h-P-[0,(x_+^2+y_+^2)/4]$. Reject empty intersections.
* Eliminate $Q=h-\sigma$. The largest $V$ allowed by (1) is $h_0-4h_0^2-\sigma_-$ with $h_0$ the projection of $1/8$ onto the density interval. Reject a negative upper or a violation of (5) using the distance between $[P_-,P_++r_+]$ and $[2e_-h_-,2e_+h_+]$, where $r_+=\min(P_+,e_+^2/4)$. The right side uses $e_+(1-e_-)V_+$.
* Put $z_-=x_-(P_--r_+)_+$ and $z_+=y_+P_+$. Start with $2w\in[0,\infty)$ and intersect with $[z_--e_+c_+-\sigma_+,z_+-e_-c_-+\sigma_+]$ by (7). Then impose $2(z_--e_+x_+y_+)\le 2w\le 2e_+D_+$. Finally impose $2\kappa_- e_-D_-\le 2w\le2\sqrt{\kappa_+}e_+D_+$. Square the nonnegative lower endpoint for the square-root comparison. An interval is rejected only at a strict contradiction. All three tests concern one scalar $w$.
* The common integer scale is $10^9$. The upper Mantel endpoints round upwards. The rest uses exact integer products with the displayed scales in the verifier. No floating tolerances or solver statuses enter.

The [manifest](joint_cover.json) gives all interval endpoints, codebook, counts and SHA-256 hashes of the decompressed ledgers. One ASCII character per closed box in lexicographic index order records the first rejecting inequality or a question mark. The last axis varies fastest. A question mark does not certify feasibility. Closed boxes may share boundaries, so the counts are neither volumes nor counts of graphs. The global grid records 152 first rejections from (7), 272 more from the ordinary hole test, and 1,860 more from the overlap test. These are conditional parameter exclusions. They do not quantify an integrated loss along an order.

## 5. Reproduction and open interface

Run from this directory with assertions enabled and the Python standard library.

```sh
python3 -BS certify_joint_boxes.py
python3 -BS verify_cut_moments.py
python3 -BS cover_joint_budgets.py
python3 -BS verify_joint_budgets.py
```

The first and third programs regenerate and compare their exact certificates. The second checks 185,589 nonempty cuts modulo exchange of 6,227 triangle-free graphs through six vertices. The fourth checks the XOR identity, witness moments and containment in a non-rejected box on 59,219 labeled assignments through five vertices, including empty blocks. [Cut checks](cut_moments_replay.log) · [Joint replay](joint_budgets_replay.log)

The unresolved cells include real prefix projections. A global extremal proof would have to bound what these prefixes can earn over a *common chronological order*, or derive a stricter obstruction to their occurrence on competing orders. This projection does not encode all 52 LP variables, the requisite support choice or the whole suffix. It neither proves sufficiency of the listed constraints for graph realization nor changes the unrestricted leading coefficient. No Lean verification is claimed.
