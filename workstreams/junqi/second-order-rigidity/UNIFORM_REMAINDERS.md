# Uniform error estimates for small defects

## Arbitrary extra vertices at the scale of the certified loss

**PROVED — ANALYTICAL, relative and finite-asymptotic.** Let $C$ be an induced bipartite core of $m$ vertices with its smaller-side proportion tending to $\alpha_*$ and cross-omission mass tending to zero in core units. Let $H$ be any triangle-free designated extension on $n=m+k$ vertices, $u=m/n=1-r\to1$. All exceptional contacts, edges between exceptions, and suffix orders are unrestricted. Write $q_n(H)=Q^*(H)/n^4$. If an available core theorem gives $q_m(C)\le B_*-G(C)+O(1/m)$, then
$$
 B_*-q_n(H)\ \ge\ u^4G(C)+r u^3\bar L+
 B_*(6r^2-8r^3+3r^4)-r\,o(1)-O(1/n).                        \tag{U1}
$$
Here $\bar L\ge0$ is the average large-side loss function of the retained roots; it can be set to zero for an unconditional weakening. The $o(1)$ tends to zero along *every* family with the stated limits. It need not be $O(r)$ and is only multiplied by $r$.

**Proof.** The imperfect-core relative tangent gives $Q^*(H)\le Q^*(C)+km^3(4B_*-\bar L+o(1))$ uniformly, including bounded nonzero $k$. It follows from projection, the one-root triangle constraints and compactness after reranking by both core and root contacts. Its retained $Q^*(C)$ is the actual finite quantity. Divide by $n^4$ and use $1-u^4-4ru^3=6r^2-8r^3+3r^4$. The case $k=0$ uses just the core bound. [Finite relative tangent, §2](../exceptional-vertex-rigidity/HIGH_DEGREE_EXCEPTIONS.md)

If $G(C)>0$ and $r\le K G(C)$ for a fixed finite $K$, then $r\,o(1)=o(G(C))$. In particular $(1-o(1))G(C)$ of the original signed loss survives. The smallness threshold may depend on $K$ and the compactness modulus; this result gives no numerical value for that threshold. The finite $O(1/n)$ stays additive. In applications to finite varying defects a strict unnormalized gap requires $1/n=o(G(C))$ or explicit comparison with the actual discretization term. Taking the graph-size limit at each fixed profile removes this issue for continuum applications.

Write $D_*(H)=D_{\alpha_*}(H)$ for the optimal-size edit in whole-graph units and $D_*(C)$ in core units. Then
$$
              |D_*(H)-u^2D_*(C)|\le r+O(1/n).                  \tag{U2}
$$
Extend a minimizing core cut by assigning exactly $\lfloor\alpha_*n\rfloor-\lfloor\alpha_*m\rfloor$ exceptions to its smaller part; at most $kn$ new pairs carry discrepancy. Conversely the restriction of an optimal full cut to the core differs in part size from $\lfloor\alpha_*m\rfloor$ by at most $k+1$. Relabel that many core vertices, affecting at most $(k+1)m$ core pairs. Thus a quadratic core estimate survives arbitrary $r\le K D_*(C)^2$ with its asymptotic coefficient and an additive $O(1/n)$. In this statement collapse of $D_*(C)$ is assumed. A bound proportional just to the number of removed quartets would lose order $r$ and would not justify arbitrary fixed $K$.

The upper comparison also tolerates *additional* internal originals of total mass $i$ removed before constructing the bipartite core. Moving those removed originals to the end of the projected schedule costs at most $i/2$ in normalized score, including any lost prefix slots. This follows from $Q^*(H)\le Q^*(H-L)+\binom n2|L|$. The corresponding error in edit is at most $i$. Use (U1) for a vertex-supported obstruction whenever that estimate is stronger. Simply inserting absent pairs lacks this one-sided Lipschitz justification. [Finite deletion comparison, §1](../exceptional-vertex-rigidity/HIGH_DEGREE_EXCEPTIONS.md)

## Structural zeroes with small fractional defects across the whole cut

**PROVED — RESTRICTED CLASS, continuum, explicit constants.** Let the smaller side have mass $.432\le a\le .433$. Suppose the zero set of the cross graphon $W$ is contained in $X\times Y$, with $|X|=s\le1/8$ and $|Y|=e\le10^{-22}$. Set $S=1_{W>0}$. In addition to these structural zeroes allow arbitrary supported fractional omission $S-W$, with total missing *fractional* mass in every row and every column at most $\kappa=10^{-8}$ (essential bounds). Write $D=\int_{A\times B}(1-W)$ and $d(v)=\int_A(1-W(u,v))\,du$. For arbitrary interleavings,
$$
 V_W\ \le\ F(a)-D^2/2-
             \tfrac12\int_0^b d^\downarrow(z)\min(z,1/8)^2\,dz. \tag{U3}
$$
In contrast to summing separate square penalties, $D^2$ here retains the product of structural and supported omissions. Conditional on the planted cut, no vertex-exception mass occurs in the error.

**Proof.** The support theorem allows all supported pairs present before the complementary schedule. Events comprising the original prefix and all supported fills give exactly their triangle-free areas. At remaining structural fills the available mass is $h=ab-D$. Thus the entire initial and fill contribution is $(ab)^2/2-D^2/2-\int_{\rm zero\ fills}(h-T_f)df$. Everything remaining uses the actual deterministic *present* support for triangle witnesses and the weight $W$ for credited originals. Adopt $x,y,u=a-x,v=b-y,g_A,g_B$ from the [binary charging proof](UNIFORM_LOCAL_RIGIDITY.md), and write $M$ for the current missing structural mass. Let $L(x,y)$ be the minimum missing weight $1-W$ on a rectangle of sizes $u,v$ (an infimum suffices).

At an early cut, extending either actual inactive set to its nominal mass adds at most $(e+\kappa)g_A+(s+\kappa)g_B$ missing weight to their product. Each active-endpoint term still needs a structurally absent witness. It is therefore bounded by the binary estimate $eg_A+\sqrt{2eMg_A}$ and its transpose, which count mass with unit weights. Exactly as in the binary slack allocation, $\ell\le uv-L+\lambda_1 M$ with
$$
 \lambda_1=\frac{e}{2(.02v-2e-\kappa)}+
           \frac{s}{2(.98u-2s-\kappa)}<.374.
$$
This uses $y\le.49$, $x\le.005$. For $.49\le y\le.52$ the degree-sorted column set bounds outside weight by $.161 M$. Inside it the extension of the inactive rows adds at most $(e+\kappa)g_A$ missing weight. Thus $\lambda_2=.161+e/[2(v-2e-\kappa)]<.171$. For $y\ge.52$, $x\ge.31$, both sorted sets give $\lambda_3=1.44$ exactly as in the binary proof: within their product use the true missing weight $L$ and outside it use the unweighted structural witness bounds. These arguments use no positivity lower bound on $W$ within its support.

Loss at a structural fill is at least the maximum of $(a-s-\kappa)y$, $(b-e-\kappa)x$ and $(a-\kappa)\sqrt{(y^2-2be)_+}$. For example an active column has lost its originals to every row outside $X$, a set carrying at least $a-s-\kappa$ original weight. Every column internally adjacent to a column in $B\setminus Y$ and itself in $B\setminus Y$ loses original weight at least $a-\kappa$. Integrating $\lambda_i M$ on the internal clock charges a particular hole only for time *before* its fill. For early fills the charge is at most $.374(.005+.49)\max(x,y)/2$. For middle and late fills the cumulative caps are respectively less than $.064$ and $.167$, obtained from
$$
 .374(.005^2+.49^2)/2,quad
 .171(.433^2+.52^2-.49^2)/2,quad
 1.44(.433^2+.568^2-.31^2-.52^2)/2 .
$$
The lower fill-loss bounds pay each of these caps. If one of the two binary proof's forbidden excursions occurs, the full path has regret at least $10^{-8}$. The actual weighted live mass is bounded by the unweighted support projection there. Its excess integral above the full path is below $10^{-11}$. The last term of (U3) is at most $D/128$ and $D\le se+a\kappa$, so this excursion bound suffices. All inequalities have slack; rational replay is supplied below.

On the remaining paths the integrable error $\int\lambda M$ has been paid, so only $\int(uv-L)(x\,dx+y\,dy)$ remains. At a fast radius $y\le t=1/8$, omitting $y$ columns from the rectangle can remove at most the largest $y$ ranks of $d$, and omitting $x$ rows can remove at most $x(e+\kappa)$ further missing mass. Therefore the integral of $L$ through $t$ is at least the truncated rank cost in (U3) minus $x_0(e+\kappa)t^2/2$, with $x_0$ the earlier slow radius. The inverted priorities on $[t,2/5]$ pay the latter term by (N1). [Marginal inversion calculation](NEAR_CLONE_RIGIDITY.md)

If all omissions, *including* fractional ones, lie inside the same narrow rectangle, replace the truncation using the exact binary theorem's column integration. Alternatively sample the graphon. Each sampled binary original obeys the narrow-support bound, up to arbitrarily small changes of the support thresholds, and conditional empirical column degrees converge to their law. The direct weighted charging proof requires only the stated weak bounds (fractional weights then give no additional extension cost beyond $e$ per row, $s$ per column, since those totals already bound $1-W$). It gives the exact binary formula with $d$ defined using $1-W$. The filled-clique schedule realizes it. For general fractional defects of large marginal size, (N3) remains valid without a smallness condition on either fractional marginal.

The finite uniform $2/n$ transfer for the **binary** theorem uses equal blow-ups preserving the prescribed structural caps. A finite deterministic graph with tiny but widely dispersed binary holes need not be an instance of the fractional graphon theorem. Consequently (U3) is explicitly a graphon statement; no finite sampling rate for general full-support laws is asserted. For the fixed typed instances in the continuum the ordered sampling theorem gives the correct asymptotic upper envelope.

Run `python3 -B -S workstreams/junqi/second-order-rigidity/verify_multiscale.py` for the rational sign and budget checks in (U3) and its marginal cutoff. [Exact output](multiscale_replay.log)
