# H6 · Degree and orientation strata on a single deletion order

Let $s$ be actual fractional edit at $\alpha_*$ and $h,\sigma,q_n$
as in [the original annulus theorem](../residual/heavy/README.md).
For all triangle-free originals and all completions,
$$
 \boxed{\ \sigma\le 11s^2/50\quad\Longrightarrow\quad
 q_n\le B_*-k s^2+1/(8n^2),\qquad
 k=\begin{cases}.0027& h\ge.1997,\\ .000035&\text{any }h.\end{cases} }
$$
Remove the finite term for limits, including all closed faces.
This expands the sufficient ratio from $.20$ to $.22$. For
$h\le.1997$ the [degree history certificate](../../e6-chain/levels/README.md)
gives $.043725083654649687+h/(2n^2)$ unconditionally, which suffices
since $s\le1/4$. All densities below concern the remaining case.

## Proof and parameter changes

Use the original heavy theorem's equations (2)–(9), **not** its
old final numerical conclusion. In the free-size minimum coloring
write $p$ for the smaller mass and $E$ for all mismatches. With
cross-missing and same-side degrees $m,j$ and internal masses
$i_A,i_B$, use
$\sigma=E-\int(m-j)^2-4((1-p)i_A+pi_B)$.
The sign and the factor on the internal masses are essential.
Use $(\alpha_l,\alpha_u)=(.432584,.432585)$.

Partition the full edit range $[0,1/4]$ into closed intervals
$[l_s,u_s]=[i,i+1]/500$. Put $d=.22u_s^2$, setting
$U=(1-\sqrt{1-64d})/16$. The old parity argument still gives $E\le U$:
$E\le3\sigma\le3(.22)/16<1/16$, within the increasing branch of
$E/2-4E^2$. Starting at $1/2-\sqrt{.25-.1997+U}$, take eight
steps of (3) with density floor $.1997$. Indeed the upper correction
$(U(\sigma)-\sigma)/(2l)-U(\sigma)$ for a lower split bound $l$
is convex on $[0,d]$ since $l\le1/2$. The resulting lower bound $l$
excludes every $i\ge72$ by $s\le U+g(\max(1/2-\alpha_l,\alpha_u-l))$
where $g(t)=t(1-t)$. Else $p>.262$.

| Edit indices | deletion $K$ | upper $e_{\max}$ | degree cap $k_c$ | hole cap $M$ | clock mesh count |
|---|---:|---:|---:|---:|---:|
| 0–39 | .09 | .023 | .093 | .002 | 400 |
| 40–71 | .10 | .060 | .107 | .007 | 200 |

Choose the row once. Delete sequentially at remaining mismatch
degree $m_j\ge K$ in original units, keeping the same coloring.
Use deleted mass $e$, core mass $c=1-e$, core discrepancy $D$
in original units and $X=D+Ke\le E$. Equation (4) charges triples
at their first deletion. With $A_0=1-K-2U/K>1/2$ the concave
$m(1-2e-m)$ on $[K,1/2]$ is smallest at $K$, since
$e\le U/K$ and $.5-2U/K-K>0$. Hence
$\sigma\ge(1-K-2X/K)X$. Iterate $A_{j+1}=1-K-2d/(K A_j)$
six times, with $A_jX\le d$ at each step. Now $A=A_6$, $Z=d/A$,
$e_0=Z/K$ give $e\le e_0<e_{\max}$ and
$$
 AD+\sum_j m_j(1-2e_0-m_j)/n\le\sigma.
$$
Indeed $X\le d/A_5$ bounds the coefficient on $D$ in (4) from
below by $A_6$. Both sides retain more than $.262-e_{\max}>2K$,
so the retained graph is bipartite by triangle-freeness. Its
smaller normalized mass $a\ge(.262-e_{\max})/(1-e_{\max})>.21$.
In core units $K/c<k_c\le.107$ and $D/c^2\le Z/(1-e_0)^2<M$.
The [clock proof](../residual/heavy/CLOCKS.md) uses the degree cap
only as an upper bound and in $k_c\le1/8$ and $k_c\le a'/4$ for
a side $a'\ge1/2$. Thus its trim, opposite-clock and single
fill-debit argument works at both tabulated caps. The first row
uses the smaller caps throughout, including in its recomputed trim.

Use the core intervals $[l,u]=[j,j+1]/200$ of (7)–(9). Retain
the original test (8) and the same split price $r$ in §4 of that
proof. For every deletion keep its orientation $\beta$ and a
remaining mismatch interval $[m_0,m_1]=[w,w+1]/200$ from $K$ to
$1/2$. With $\beta=1$ the root's opposite degree in core units
is at least $1-u-m_1/(1-e_0)$, and with $\beta=0$ at least
$l-m_1/(1-e_0)$. Apply these restrictions to (6) using the *same*
$\beta$ for the signed edit price $L^+$ from (9). In particular a
root facing the smaller side cannot be assigned the other side's
edit discount. Let $C^+$ be the recomputed chronology price and
$W^+$ the root upper calculated as in heavy §4. With $c_0=1-e_0$
the lower coefficient of $s^2$ is
$$
 r-.22\max\left\{\frac{C^++2u_s r}{A},
 \max_{\beta,w}
 \frac{.15843-c_0^3(1/3-W^+)+2r\max(u_s L^+,l_s c_0^4 L^+)+4u_s^2r}
 {\min_{m\in\{m_0,m_1\}}m(1-m-2e_0)}\right\}.
$$
This follows by (7) and $g(|a-\alpha_*|)^2\ge s^2-2s(s-g(|a-\alpha_*|))$.
The price is a maximum against one budget. The ordinary omission
allowance inside the root bound has the factor $c^3/n$ per root,
and only retained comparisons use the core order. No extra penalty
from a pivot argument is added. Signed negative terms use the
smaller multiplier. There is no division by $s$.

[Exact verifier](strata.py) imports only the existing rational
clock, rounding and orientation functions, changing the cap, mesh
and hole parameters before each new table. It recomputes the
edit-domain argument and all root intervals. [The log](strata.log)
has 198 and 479 surviving edit/split cells and lower floors
$.00277427$ and $.01306930$. All other cells violate necessary
inequalities. At limiting equality choose a closed cell for the
limiting parameters, run its fixed threshold on the finite sequence
and pass to limits in the unrounded inequalities before applying
its bounds. This is justified by the convergent scalar and bounded
deletion-measure subsequences in heavy §4. The core hypotheses have
strict slack. Either table suffices at $s=.08$.

## Nonbipartite witness in the extension

Take a complete $.39,.60857$ biclique disjoint from a balanced
five-cycle blow-up of total mass $e=.00143$. With $x=.39$,
$y=1-x-e$, the moments are $h=xy+e^2/5$ and
$\sigma=xye+e^2/5-4e^3/25$. Replacing that pentagon by isolates
changes the edit by at most $e^2/5$. For the latter graph the
[exact edit](../residual/isolates/README.md) is
$xy+\alpha(1-\alpha)-2(1-\alpha)x$, increasing on the target
enclosure. The resulting bounds certify $s^2/5<\sigma<.22s^2$.
The earlier trial $e=.0015$ exceeded the new ratio and was
discarded as a witness for this implication. A five-cycle is
only used for this example.
