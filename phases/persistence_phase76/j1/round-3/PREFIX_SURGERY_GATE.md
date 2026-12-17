# J1: a universal lost-originals trajectory gate near the unrestricted optimum

Write \(C_*\) for the unrestricted designated-original optimum, \(q\) for the score of the given order, and \(\epsilon=C_*-q\). Start with any triangle-free designated prefix. Let \(t\) be elapsed suffix insertion mass and \(w(t)\) the mass of original edges no longer live after that cut. The dead mass uses actual triangle witnesses, not artificially shortened credit tags. Then at every suffix cut
\[
\epsilon\ge 4C_*(t+w(t))^2-\frac{w(t)^2}{2}-tw(t)+\int_0^t w(u)\,du .
\tag{1}
\]
This is a true common-chronology constraint, using all earlier deaths, no cut assumption, and the unrestricted comparison value. If \(a_0=1-8C_*>0\), then (1) implies
\[
w(t)\ \ge\ \frac{1-a_0}{a_0}
 \left(t-\sqrt{\frac{2\epsilon}{1-a_0}}\right)_+ .
\tag{2}
\]
In particular at exact global attainment the initial and subsequent loss rate must be at least \(8C_* /(1-8C_*)\) in cumulative mass. The slope is at least \(8B_*/(1-8B_*)\), about .538. If no originals die in an initial interval of mass \(t\), (1) already gives \(\epsilon\ge4 C_*t^2\). This does not assert that \(C_*=B_*\), and it is not a sufficient profile criterion.

## Why a snapshot may legally be reordered

At the selected cut the surviving old originals, of mass \(l=h-w(t)\), lie in no triangle of the entire current graph. Keep them all at the beginning of the new original prefix. The other present edges form a template \(U\) of mass \(u=t+w(t)\). Intersect \(U\) with an independently randomly relabeled optimal designated-order template on the same full vertex set, and use that template's relative insertion order for all edges of \(U\). Declare only edges that are also original in the template; they precede its suffix. The union of these new originals and the retained old originals is triangle-free: a mixed triangle would use a surviving old edge in a triangle of the original snapshot, and a triangle inside \(U\)'s prefix would contradict the template. Template credit successes on pairs present in \(U\) survive restriction, which can only remove triangle witnesses. Every retained old original earns on all \(U\) events regardless of the chosen relative order.

For each disjoint ordered pair of present \(U\) edges, the probability of a template success tends to \(4C_*\), since the same probability averaged over all such pairs defines the unrestricted optimum with its pair-normalization \(1/4\). There are asymptotically \(u^2n^4\) such ordered pairs, so some restricted order earns at least \(4C_*u^2\) on that portion. All snapshot edges are now present; replaying the original suffix after the selected cut preserves credit for every originally surviving old edge. Originally dead edges had no further credit. Any extra new-original credit after the cut may be ignored.

Subtract the new retained-old score \(l^2/2+l(t+w)\) at the cut from the original prefix plus early suffix score \(h^2/2+ht-\int_0^t w\). The difference is exactly \(w^2/2+tw-\int_0^t w\). This proves (1).

A finite version, useful for replay, uses counts: if \(w\) is the count of dead originals, \(t\) the number of suffix edges, \(N_{\rm disj}(U)\) the count of disjoint **ordered** edge pairs in \(U\), and \(p_n=Q_{n,\mathrm{disj}}/[6\binom n4]\), then the exact gain is at least
\[
p_n N_{\rm disj}(U)-\binom{w+1}{2}-tw+\sum_{j=1}^t w_j .
\]
Here \(Q_{n,\mathrm{disj}}\) is the optimal designated score counting only disjoint edge comparisons. One can use any verified template instead of optimizing to evaluate a lower bound on \(p_n\).

## Integrating the history

Set \(F(t)=t^2+2\int_0^t w\), so \(F'(t)=2(t+w(t))\) almost everywhere. Completing the square in (1) gives \(a_0(t+w)^2\ge F-2\epsilon\). On any interval with \(F>2\epsilon\), \((\sqrt{F-2\epsilon})'\ge1/\sqrt{a_0}\). Take \(t_0=\sqrt{2\epsilon/(1-a_0)}\). Then \(F(t_0)\ge t_0^2\) gives \(\sqrt{F(t_0)-2\epsilon}\ge\sqrt{a_0}t_0\); integrate onward and substitute in the original inequality to obtain (2). If \(t_0\) exceeds the suffix length the bound is vacuous. At \(\epsilon=0\) use continuity from \(t_0>0\) or integrate from an arbitrarily small positive time. The finite replay independently checks the gain formula on whole small graphs, not just on a fitted profile.

## Stronger version: count all currently nontriangular pairs

At the cut let \(r(t)\) denote the mass of already added suffix pairs that are still in no triangle of the **whole** snapshot. Promote them to originals along with the surviving originals. Every promoted and retained original lies in no triangle of this snapshot, so the same replay proof applies. Its complement template now has mass \(t+w-r\). The protected prefix and event reward is \((h+t)^2/2-(t+w-r)^2/2\), giving the stronger necessary inequality
\[
a_0(t+w(t)-r(t))^2\ge F(t)-2\epsilon .
\]
Since \(r\ge0\), the previous differential integration for \(F\) still works. For \(t\ge t_0\) this yields \(w(t)-r(t)\ge (1-a_0)(t-t_0)/a_0\). Equivalently the **total** nontriangular mass of the current graph is at most \(h-(1-a_0)(t-t_0)/a_0\) after the transient. For \(t<t_0\) one must not clip \(w-r\) to zero. At exact attainment this condition holds from time zero.

## Cut-aware strengthening and an initial-clock obstruction

A second legal way to order the triangular remainder \(U\) is to declare **all** its edges crossing any one cut, and then insert its remaining edges. Together with the protected nontriangular pairs this is triangle-free. If \(m_U\) denotes the unrestricted maximum-crossing mass in \(U\), this gives a reward at least \(m_U^2/2\) on the remainder alone. In the strengthened version above,
\[
\epsilon\ \ge\ \max\{4C_* u^2,m_U^2/2\}
                -u^2/2+t^2/2+\int_0^t w,\qquad u=t+w-r.
\tag{3}
\]
For any *fixed* cut of the original prefix let \(I\) be its original internal edge mass, and \(y(t)\) the inserted internal mass on it by time \(t\). Then \(m_U\ge(u-I-y(t))_+\). Since \(u^2-(u-z)_+^2\le2uz\), (3) gives the cut-aware necessary condition
\[
 (t+w-r)(I+y(t))\ge t^2/2+\int_0^t w-\epsilon .
\tag{4}
\]
In particular on a bipartite original cut a fill-first interval of mass \(t\) with no internal edges costs at least \(t^2/2\) relative to \(C_*\), with or without positive new nontriangular pairs.

A sharper memory consequence is that **at exact global attainment**, on every original bipartition the initial internal fraction satisfies
\[
\limsup_{t\downarrow0} y(t)/t\ge \tfrac12.
\tag{5}
\]
Indeed if \(y(t)\le\beta t\) for all sufficiently small \(t>0\) with a fixed \(0<\beta<1/2\), use \(I=0\), \(t+w-r\le t+w=F'(t)/2\) and (4) to get \(F'/F\ge1/(\beta t)\). For any fixed \(T\) in that region, integrating from \(t_0\) and using \(F(t_0)\ge t_0^2\) gives \(F(T)\ge T^{1/\beta}t_0^{\,2-1/\beta}\), impossible as \(t_0\downarrow0\). The case \(y\equiv0\) is already ruled out by (4). This does not require the ratio to have a limit. For near-attainment one can check the explicit necessary inequality
\[
 F(T)-2\epsilon\ \ge\ (F(t_0)-2\epsilon)
 \left(\frac{I+\beta T}{I+\beta t_0}\right)^{1/\beta}
\]
whenever \(F(t_0)>2\epsilon\) and \(y(t)\le\beta t\) throughout \([t_0,T]\). Bound the left by \(T^2+2hT-2\epsilon\) if only \(h\) is known. This is compatible with local quadratic loss of good fill-first constructions at vanishing defect; the hypothesis is proximity to the unrestricted maximum, not just a nearly optimized order within a given defective prefix.
