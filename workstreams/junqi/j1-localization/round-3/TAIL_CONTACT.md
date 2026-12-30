# H18 · Charging tails at their own degrees

Let $A,B$ be a **test cut** with masses $a\le b$, $z=ab$, missing
cross mass $D$ and relative missing fractions $r_i=d_i/b$ on $A$,
$r_i=d_i/a$ on $B$. These are weighted missing degrees. Internal
originals are allowed. Fix two thresholds $0\le k_i<\ell_i\le1$ per side,
constant on that side. The three strata are
$r_i\le k_i$, $k_i<r_i\le\ell_i$, and $\ell_i<r_i$.
Delete the last two, with union $E$ of mass $e$, leaving $C$ of
mass $c=1-e$. All marks refer to the same labelled graph.
Write $u\le v$ for retained side masses after possibly interchanging
the sides, $a'=u/c$ and $D_C$ for the missing mass in their rectangle.
In particular
$$
 D_C=D-\int_E d_i\,di+\int_{(E\cap A)\times(E\cap B)}(1-W).
$$
Retain the overlap, or use $D_C\ge (D-be)_+$. Assume $a'\ge.42$,
$c>0$ and that the retained relative omissions are at most $.10$.
It suffices that the two lower thresholds divided by the corresponding
opposite side retention fractions are at most $.10$. Thus all retained
originals cross by triangle-freeness. Write $H=uv-D_C$. For a deleted
label let $t_i$ be its mass of original contacts in $C$. Put
$$
 \begin{split}
 T&=uv(v+u/2)-vD_C-D_C^2/(2v),\\
 P_i&=\min\{c^3/3,\ T+(c^2/2-H)t_i\},\\
 M(e)&=e^2c^2/2+e^3c/3+e^4/12 .
 \end{split}
$$

**Tail inequality.** For every marked order of this original,
$$
 q\le c^4F(a')-D_C^2/2-D_C^3/(6u^2)+\int_E P_i\,di+M(e). \tag{1}
$$
Use the [directional cap theorem](../refinement/asymmetric_caps.md)
on the induced order and the disjoint-label allocation of
[H16](ATTACHMENT_DECOMPOSITION.md). The restriction can only restore
a lost all-retained comparison. On contacts of a single root let
$P,Q$ denote the current contacted masses on the two retained sides,
including the step itself. A core original with both ends contacted
cannot earn, so the available mass is at most
$\min(H,uv-PQ)$. For $s=P+Q$, $PQ\ge v(s-v)_+$ by the two endpoints
of the interval for $P$. The integral of the resulting nonincreasing
bound from $s=0$ to $c$ equals
$$
 H(v+D_C/v)+H^2/(2v)=T.
$$
In particular the full rectangle approximation needlessly spends
$vD_C+D_C^2/(2v)$ per removed label. The discount here comes from
distinct root contact events. It never consumes an all-retained
deficit. Put core originals first within the prefix. The root's
originals against core events then cost at most $(c^2/2-H)t_i$.
Alternatively two credits per four-set give $c^3/3$ per label.
Use the cheaper estimate separately on each root, and the same
four-set count for all comparisons with at least two outside labels.
This proves (1). These alternatives are upper bounds on disjoint
successes and do not require independent exceptional profiles.

For a marked order the event bound can be proved first on samples
with the prescribed vertex marks, using the post-state sums and
allowing $O(1/n)$ for overlaps as in H16. Induced sample caps need
not hold exactly on a face. In that case bound the all-retained
part by the limiting envelope on the retained kernel, by marked
compactness as in [graph-limit reduction](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md)
or directly by conditioning the marked comparison on four retained
labels. Atomless event laws stay atomless after this conditioning.
The masses and integrals in the remaining bound pass by conditional
degree concentration. This proof does not replace the opposite
active set between two steps of the same side.

## Computing the payment from tails

On side $L$ let $o$ denote the opposite mass and
$\tau_L(s)=|\{i\in L:r_i>s\}|$. For its deleted part of threshold $k$,
$$
 \int_{L\cap E} d_i=o[k\tau_L(k)+\int_k^1\tau_L(w)\,dw],
 \qquad
 \int_{L\cap E} t_i\le o\int_k^1[\tau_L(k)-\tau_L(w)]\,dw+
                       \int_{L\cap E}j_i ,
$$
where $j_i$ counts **same-side** original degree to retained labels.
Both follow by integrating indicators. The $j_i$ term cannot be
dropped on a test cut. The bound can be minimized against $c^3/3$
by stratum before summing. Given only the centered energy
$E_2=\int(d_i-o_i\kappa)^2$, $\kappa=D/z$, one may deduct the measured
extreme part by the same layer formula applied to the square. In
particular when $k_i>\kappa$,
$$
 \sum_{L=A,B} o_L^2(k_L-\kappa)^2\,|\{i\in L:k_L<r_i\le\ell_L\}|
 \le E_2-\sum_L o_L^2\int_{\ell_L<r_i}(r_i-\kappa)^2 .
$$
Here and only here the last integral on each term is over side $L$.
Use the exact extreme integral or lower-bound it by its endpoint.
One can take the best of (1) for any admissible thresholds, or
cuts, since each separately majorizes the same complete history.
