# M49 · Joint pricing on the two endpoint degrees

[First pass](GLOBAL_RECERTIFICATION.md) · [final ledger](boxes_final.csv) ·
[data](certificates/endpoint.json) · [reader](endpoint6.py) · [receipt](certificates/endpoint6.log).

Use unordered original density $h\ge13/64$, edit $s$, defect $\sigma$
and degrees $f$. Test a score above $.043727$ (A), or global
attainment (G). A maximizer must pass both families. Use the
[split enclosures](../../effective-local-radius/SPLIT_CURVATURE.md)
$a_-=.432584,\ b_-=.567415$ below the two target sizes and
$z_+=.245456$ above their product.

## Independent set cap

An independent set of mass $P=.662$ in A or $.612$ in G is impossible.
This includes any larger set by restriction. Use the [three-label
price](../round-5/INDEPENDENT_PRICING.md) at precisely $P$, with
$c=1-P$, internal original mass $I$ in its complement and $h\le Pc$
by the missing incidence bound there. Put $F_P(x)=P^2x/2-x^3/(3c^2)$
and $h_0=13/64$. For $w=.77$ in A or $w=1$ in G,
$$
 F_P(h-I)-hI/w\le F_P(h)\le F_P(h_0)=J
$$
since $F'_P\ge-P^2/2$ through $Pc$, $h_0/w>P^2/2$ and
$h_0^2>(Pc)^2/2$. In A the reweighting upper is
$.044832(c+Pw)^4/w^2+(1-w)J<.043727$ by the
[universal price](E6_PRICE.md). In G the necessary inequality
$(4P-2)B_-\le J$ fails, $B_-=.04372729422144104836$.
A typical neighborhood is independent, so the degree bound $P$
holds almost everywhere.

## Degree support

On $l\le h\le r$, $s\ge s_0$, $\sigma\le D$ put
$C_0=(r+z_+-s_0)/2$. Every target crossing mass is at most $C_0$
by **minimum** edit. At a typical vertex of degree $p>0$ put
$T=\int W(v,y) f(y)\,dy$. This counts exactly the crossing mass of
its independent neighborhood. For fractional kernels select neighbors
with probability $W(v,y)$ on a private coordinate.

For $p\in[x,y]$ use an interval $[L,U]$ for $T/p$. Initialize
$$
 L=\max\{0,l-(1-x)^2/4,2l-P(1-x)\}/y,\qquad
 U=\min(P,1-x,r/x).
$$
Omit division by zero. Use Mantel and the degree sum on the complement
for the lower, disjoint neighborhoods and $T\le h$ for the upper.
Reduce $U$ by each applicable bound.

* Nesting the neighborhood into or around either target changes
  crossing by at most the mass moved. Use
  $(C_0+\min(\max(1-b_- -x,y-a_-),\max(1-a_- -x,y-b_-)))/x$.
* At $x\ge1-b_-$ select the smaller target uniformly inside the
  neighborhood, giving $C_0/a_-$. At $x\ge1-a_-$ the larger
  target gives $C_0/b_-$.
* When $y\le b_-$ take $t_0=b_-$ if $y\le a_-$ and $t_0=a_-$
  otherwise. Select the corresponding target uniformly in the
  complement. Its fraction $w'$ lies in $[v,w]$ with
  $v=t_0/(1-x)>1/2$, $w=(t_0+10^{-6})/(1-y)\le1$. Crossing
  equals $w'(2w'-1)T+2w'(1-w')h$. For $x>0$ use
  $(C_0-2v(1-w)l)/(v(2v-1)x)$. A negative numerator rules
  the bin out directly.

Remove empty bins with $L>U$. Replace the degree bound in the
degree sum and upper by the largest surviving right endpoint,
repeating up to twelve times. All positive degrees are retained
unless already contradictory. Zero is never sampled as an edge
endpoint and does not raise a maximum.

## Edge constraint and price certificate

Sample a uniformly oriented random original with endpoint degrees
$p,q$. Its two neighborhoods are disjoint, including in the
fractional support sense. Their sums satisfy
$$
 T_1+T_2\ge2h-P(1-p-q).
$$
Thus on bins $i,j$ require $x_i+x_j\le1$ and
$$
 (y_iU_i-Px_i)+(y_jU_j-Px_j)\ge 2l-P .
$$
Here one may use the initial $P$. This tests a **joint** support.
Moreover $\mathbb E[q\mid\text{first vertex}]=T_1/p$,
$\mathbb E(p+q)=1-\sigma/h$, and
$\mathbb E(1/p+1/q)\le1/h$ by size bias, also with isolates.
Take nonnegative prices $\theta,u_i,v_i$. A contradiction certificate
is strict positivity on every remaining pair of the expression
$$
 1-(D+\theta)/l+
 \sum_{(i,j)\text{ both orientations}}
 [\theta/y_i-y_i+u_i(x_j-U_i)+v_i(L_i-y_j)].                 \tag{1}
$$
Include a diagonal pair twice. Indeed this is a lower bound on
the random variable obtained by using actual endpoint degrees for
$x_j,y_i,y_j$. Its expectation is at most
$1-(D+\theta)/l-1+(\sigma+\theta)/h\le0$ using conditional means.
This proves the test, with no double use of an endpoint variance.

The JSON rows contain $10^6s_0,10^6D,1000P$ and an ordered closed
slab cover. Each slab gives $10^6l,10^6r,n$ and the integer prices
in order $\theta,(u_i),(v_i)$ scaled by $S=10^{10}$. The bins are
$[i/n,(i+1)/n]$ up to $P$. Assign endpoints consistently either way.
We used floating linear programming to find trial prices. The reader
requires no solver. It recomputes support with rationals, rounds each
summand of the joint support **up** on mesh $1/S$, and the constant
and one-bin parts of (1) **down** on mesh $1/S^2$. The cross terms
are exact since $n$ divides $S$. All surviving upper-triangular
pairs must pass with positive integer slack. The receipt gives slab
and pair counts and the minimum price slack. This is a dual
contradiction margin, not a persistence gap.

## Domains and counts

| Rule | $h$ inclusive | $s$ at least | $\sigma$ at most |
|---|---|---|---|
| A1 | .235–.240 | .06 | .0041 |
| G2 | .230–.235 | .07 | .0084 |
| G3 | .2245–.230 | .08 | .0129 |
| A4 | .215–.220 | .11 | .0201 |
| G5 | .210–.215 | .12 | .0236 |
| A6 | .215–.220 | .12 | .0300 |
| G7 | .205–.210 | .13 | .0269 |
| A8 | .210–.215 | .13 | .0340 |
| A9 | .203125–.205 | .14 | .0300 |

The proof uses only these inequalities and the indicated score scope,
including the boundary. For each first-pass surviving ID, test whole
containment using its actual endpoints. Keep the first applicable
A rule, then allow G only on the global list. A rules yield the
uniform score upper $.043727$ and margin at least $B_--.043727$.
For G the margin column records (1) only. The original scopes,
intervals and reasons remain in the final CSV. A closed supplemental
row has empty remaining domain in its indicated scope, otherwise the
first-pass endpoints still apply. In addition to the first eleven
all-order exclusions, A removes 232, 329, 623, 669–671, 695–698, 708.
G additionally removes 319, 416, 659, 685 from the maximizer ledger.
Thus 394 and 377 remain respectively. These are counts of source IDs,
independent of E6.
