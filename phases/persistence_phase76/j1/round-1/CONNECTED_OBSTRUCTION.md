# J1: connected equal-moment families and the missing second-order statistic

Write \(a=\alpha_*\in[.432,.433]\), \(b=1-a\), \(K=-F''(a)>0\), and use unordered pair mass. The examples below are connected, triangle-free, and have a complete ordinary core. The edit identities and the fill game are unconditional. The optimized score expansion uses the **fixed strictly partial** case of the C / LXXV G1–G3 theorem, including zero-degree roots. No arbitrary-core optimality conclusion is used.

## Templates

For \(0<e\le .01\), put \(U=1-e\). Take ordinary \(K_{Ua,Ub}\), with a fixed set \(S\) of mass \(Us\) on its smaller side, \(s=1/5\). Split the remaining mass into \(m\) equal independent classes of size \(e/m\). In the cycle graph \(R\) of the classes, each edge is a complete bipartite block. Exactly two classes, called positive, also see all of \(S\); no other exception has any ordinary original. Use:

| Name | m | R | Positive vertices |
|---|---:|---|---|
| shared | 9 or 10 | cycle of length m | 0, 2 |
| separate | 9 or 10 | cycle of length m | 0, 4 |
| split | 10 | two disjoint 5-cycles | one per cycle |

Each component of \(R\) meets a positive class, and the positive classes are nonadjacent; this proves connectedness and triangle-freeness. For \(m=10\) the first two graphs are bipartite (even classes with the ordinary large side); for \(m=9\) both contain an odd cycle. The split graph is not bipartite.

At fixed \(m\) the degree distribution, indeed the degree function after a relabeling preserving all core incidences, is identical:
\[
\begin{array}{c|ccccc}
\text{mass}&Us&U(a-s)&Ub&2e/m&(1-2/m)e\\
\text{degree}&Ub+2e/m&Ub&Ua&Us+2e/m&2e/m .
\end{array}
\]
Thus all degree moments and \(h,Q,V,\sigma=h-Q\) agree. With \(D=2s/m\),
\[
 h=U^2ab+UeD+e^2/m,\quad
 \sigma=[ab-(b-a)D-sD]e+O(e^2).
\]
The leading coefficient is positive. These are concentrated defects: the positive-mass classes with no ordinary neighbors have degrees tending to zero even though the total edit tends to zero.

## Exact edit at the optimal ratio

Write \(i_*\) for the minimum mass of originals internal to an \(a\)-cut; then \(D_*=ab-h+2i_*\). For either single cycle,
\[
 i_*=\frac{1-2a}{m}e^2.
\]
Indeed, let \(x\) be the ordinary smaller-side mass placed outside the target smaller side, \(y\) the ordinary larger-side mass placed inside. The target smaller side contains exception mass \(z=ae+x-y\). Internal core edges cost at least \(x(Ub-y)\ge x(Ub-a)\). Crossing edges in \(R\) weigh at most \((2e/m)z\), by its constant exceptional degree. Therefore the cost is at least
\[
 (1-2a)e^2/m+x(Ub-a-2e/m)+(2e/m)y.
\]
Both correction coefficients are positive. Equality occurs by placing mass \(ae\) of odd-indexed classes on the target smaller side; these classes are independent, have enough mass even for \(m=9\), and neither positive class moves there. The unrestricted minimum internal mass is zero for \(m=10\) and \(e^2/81\) for \(m=9\), achieved by putting all odd classes on the small side. The odd-cycle lower bound holds even for fractional cuts: independently assign each entire class to one side with probability its fractional share there, preserving the expected cut value.

For the split graph each 5-cycle contributes at least one internal class edge by the same rounding, hence \(i_*\ge 2e^2/100\). Label each cycle with its positive class at zero, take classes 1 and 3 in each cycle and an additional fraction \(10a-4\) of class 4 in one cycle on the target smaller side. The partial class sees one neighbor on either side, so the cost is exactly \(2e^2/100\). Consequently at \(m=10\),
\[
 D_{*,\mathrm{split}}-D_{*,\mathrm{separate}}=2(a/5-2/25)e^2>0 .
\]
For every template \(D_*=(2ab-D)e+O(e^2)\). In particular the shared and separate examples agree **exactly** in both \(D_*\) and unrestricted minimum internal mass for each fixed \(m\).

## Exact column game and score

In core and root population units the root–ordinary original mass is \(D\). The only relevant fills for their deaths are fills on \(S\) from classes adjacent in \(R\) to at least one positive class. Write \(c=3\) in the shared case and \(c=4\) otherwise for the number of these killer classes. Their total relevant fill mass is \(M=cs/m=\kappa D\), \(\kappa=c/2\).

At each column of \(S\), if both positive classes are still live, all \(c\) killer classes there must remain unfilled up to null sets. If just one is live, its two neighbors must remain unfilled. Consequently for any cut, remaining relevant fill mass is at least \(\kappa\) times surviving root–ordinary original mass. After relevant fill mass \(r\), this live mass is at most \((M-r)/\kappa\). Integrating over the relevant fills gives at most \(M^2/(2\kappa)\) credit rather than the full \(DM\). Thus the debit is at least \(\kappa D^2/2\). This is sharp: do all irrelevant fills first, then process complete columns in tiny successive blocks, so only within-block credit differs from the integral, by a total tending to zero. The fill–kill infimum is precisely
\[
 \Lambda_R^*=cD^2/4.
\]

The fixed strictly partial theorem applies since the profile does not depend on \(e\), ordinary degrees are either \(s<a\) or zero, and all root originals obey triangle-freeness. Its optimized designated-original score is
\[
 q^*_R=B_*-\left[Ka^2/2+(a-D)^2/2+cD^2/4\right]e^2+o(e^2).
\]
In particular
\[
 q^*_{\rm shared}-q^*_{\rm separate}
 =e^2/(25m^2)+o(e^2),
\]
which is \(e^2/2025\) for \(m=9\) and \(e^2/2500\) for \(m=10\) at leading order. At \(m=10\) the separate and split scores agree through second order despite different edit and bipartiteness.

Even without the upper theorem, the matching lower score follows by filling all root–small-side holes in the stated order, completing the root clique, then copying the expanded complete-biclique schedule with roots ranked first on the large side. Core originals survive both initial stages, and the root-internal originals' prefix credit cancels their missing clique-event credit through order two. This gives the same displayed expansion as a lower bound by the LXXV Section 5 calculation.

**Logical scope.** No uniform positive linear debit in \(D_*\) or \(\sigma\) is possible, even within the connected nonbipartite class. Even *all* degree moments plus exact \(D_*\), unrestricted internal minimum, and bipartiteness cannot determine the second-order score to \(o(e^2)\): on each matched pair any common estimate has worst error at least \(e^2/(50m^2)+o(e^2)\). An upper bound need not determine the coefficient to prove a gap. These examples neither falsify local rigidity nor exhibit a fixed positive-defect sequence attaining \(B_*\).

## Strengthening: no vanishing-degree vertices

Take \(m=9\), the same ordinary core, and three disjoint ordinary small-side blocks of mass \(Us\) each, now \(s=7/50\). Color the nine consecutive cycle vertices either **ABCABCABC** or **ABACBCABC**. Each class sees exactly the ordinary block of its color. Both colorings are proper, including at the cyclic seam, and each color occurs three times. In particular both graphs are connected nonbipartite triangle-free graphs with the same degree law: mass \(3Us\) at \(Ub+e/3\), mass \(U(a-3s)\) at \(Ub\), mass \(Ub\) at \(Ua\), and mass \(e\) at \(Us+2e/9\). In particular minimum degree exceeds .139 for all allowed \(e\). Here \(D=s\).

Both have exactly the same target and unrestricted internal minima:
\[
 i_*=Us\,ae+(1-2a)e^2/9,\qquad i_{\rm free}=e^2/9.
\]
For the prescribed cut use the previous \(x,y,z\). The internal root–ordinary mass costs at least \(Usz-ex\): only removed ordinary smaller-side vertices can spoil this count. For \(x\le Ua/2\), the core costs at least \(x(Ub-a)+yUa/2\). Together with the cycle bound \(e^2/9-2ez/9\), the resulting lower bound exceeds the stated \(i_*\) by at least
\[
 x(Ub-a+Us-e-2e/9)+y(Ua/2-Us+2e/9)\ge0 .
\]
For \(x>Ua/2\) just the core cost exceeds \(.02\), larger than the proposed minimum. Use the odd classes as before for equality. For unrestricted cuts choose the orientation with \(x\le Ua/2\); the core cost is \(xUb+(Ua-2x)y\ge xUb\). The total cost is thus at least \(e^2/9+x(Ub-e)+z(Us-2e/9)\), attained with all exceptional classes opposite ordinary \(A\).

In the first coloring, within each column each relevant killer sees only one owner class. The debit is \(s^2\). In the second coloring only the same-color pairs at positions \(0,2\) and \(3,5\) share a killer. The five singleton components and two paired components have disjoint relevant fill cells, including across colors. Their respective initial live masses are \(d_1=5s/9\), \(d_2=4s/9\); their relevant fill masses are \(2d_1,3d_2/2\). With remaining relevant mass \(w\), the live mass is bounded above by
\[
 \max\{u+v:0\le u\le d_1,\ 0\le v\le d_2,\ 2u+3v/2\le w\}.
\]
This is attained in the fine-column limit by exhausting singleton components first, then paired components, after the irrelevant fills. The debit is therefore \(d_1^2+3d_1d_2/2+3d_2^2/4\). The second coloring has the larger optimized score, by
\[
 \big(d_1d_2/2+d_2^2/4\big)e^2+o(e^2)
 =\frac{14s^2}{81}e^2+o(e^2)=\frac{343}{101250}e^2+o(e^2).
\]
Thus the obstruction is not caused by isolated or asymptotically zero-degree vertices.

### Regular incidence variant

The strongest simple example needs just **three degree classes**. Partition all of ordinary \(A\) into nine equal blocks indexed by \(i\) modulo 9. Join block \(i\) to the classes \(i+\{0,3,6\}\) in the first graph, or \(i+\{0,2,4\}\) in the second. Both sets are independent in the 9-cycle. In either graph every ordinary \(A\)-point sees exception mass \(e/3\); every exception sees ordinary mass \(Ua/3\). Thus \(s=D=a/3\), and the entire preceding proof of the two internal minima applies unchanged (both correction coefficients remain positive). All degrees and the core incidence degrees agree pointwise.

At a column the three owner classes have six distinct killers in the first graph, while the second has a chain of three owners with four killers. Any nonempty subset of \(k\) owners in that chain has at least \(k+1\ge4k/3\) killers. Thus the same relevant-fill argument gives the sharp expansion ratios 2 and \(4/3\), attained by complete columns, with debits \(s^2\) and \(2s^2/3\). The second optimized score exceeds the first by \(a^2 e^2/27+o(e^2)\). This version needs neither unequal ordinary support sizes nor different optimal-aspect or free cut costs.
