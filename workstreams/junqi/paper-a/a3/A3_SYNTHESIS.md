# Paper A · A3 · Local implication and scope

This note assembles the Junqi-owned A3.2–A3.4 calculations and
the fractional transfer. It independently checks the logical
implication for the local coefficient, using the upstream
complete-core and one-root theorems identified in the proof
notes. It is not a report of reviewing Sicheng's as-yet
unreceived A3.5.2/A3.6 documents. Any actual cross-review is
recorded separately by its exact source commit. No global
assertion \(C=B_*\) is assumed.

## 1. The local signed lower bound on the gap

Use the actual target-size edit \(e=D_*(W)>0\), unordered
mass convention, and any sequence \(e\downarrow0\) of binary
triangle-free prefixes. By A2.7 choose an attaining rank law
(or a score within \(o(e^2)\)). The audited A3.2 absorption
gives fixed degree gaps and the normalized core \(D,t,a\),
\(p_0=a/(1+t)\), \(T=D+t\). Let
\[
 h=|p_0-\alpha_*|,
 \qquad N'=\frac{D+tm}{(1+t)^2}.
\]
When \(t>0\) the residual gap gives \(m\ge\rho>0\);
at \(t=0\) use \(tm=0\). Thus \(N'\ge c_0T\) eventually
for fixed \(c_0>0\). The geometry yields
\(e\le h+O(T)\), and \(h+T=O(e)\) with fixed absorption
threshold. The signed A3.4 result, its division by
\((1+t)^4\) and the smooth split Taylor expansion give
\[
 B_*-q\ge \tfrac12 K h^2+\tfrac12(N')^2+
                     o(h^2)+o(T^2).                      \tag{S1}
\]
The remainder notation here is a lower bound with signed
errors tending to zero relative to their scales; it is not
a fixed-radius exact coefficient. The complete biclique
case \(T=0\) instead uses the direct upper \(F(a)\).
If \(h=T=0\) the graph is the target biclique, excluded
by \(e>0\).

If \(T=o(h)\), including \(T=0<h\), then \(e\le
h(1+o(1))\), and (S1) yields lower ratio at least \(K/2\),
strictly greater than \(K/[2(1+K)]\). We never divide by a
possibly zero \(T\) on that branch.

In the remaining case pass to subsequences with
\(h=O(T)\), \(T>0\). To prove a lower ratio, it suffices
to consider hypothetical violating subsequences whose
ratio is bounded above by some fixed constant \(M\).
Then \(q\ge B_*-M e^2-o(e^2)\ge F(p_0)-O(T^2)\) by
the geometric upper and \(F(p_0)\le B_*\).
Therefore the competition hypotheses of A3.3/A3.4-JOINT
hold. If \(D/t\) is bounded, they force
\(\mathbb E d_B=o(1)\) on this actual sequence. If
\(D/t\to\infty\), the bounded degree suffices for
\(t\mathbb E d_B=o(T)\); at \(t=0\) the term is zero.
These exhaust subsequences and no root classification
is imported into the large \(D/t\) regime.

Place all actual residual vertices on the larger side.
The exact cross omissions, residual internal original
cost and prescribed-size correction of A3.2 give
\[
 e\le h+\frac{D+tm+t\mathbb E d_B+t^2/2}{(1+t)^2}
    \le h+N'+o(T).
\]
No original exceptional edge is deleted in the chronology
to obtain this **comparison cut**. Since \(N'\ge c_0T\),
the error is \(o(h+N')\). Completing the elementary square
\[
 Kh^2+(N')^2-\frac{K}{1+K}(h+N')^2
    =\frac{(Kh-N')^2}{1+K}\ge0
\]
and applying (S1) gives
\[
 B_*-q\ge \frac{K}{2(1+K)}(h+N')^2+
                              o((h+N')^2).
\]
First divide by the positive actual comparison denominator
\((h+N')^2\); its lower limiting ratio is strictly positive.
Then \(e\le(1+o(1))(h+N')\) gives the same lower bound
for the quotient with \(e^2\), including the case where
a comparison cut overestimates the minimum. On a sequence
whose normalized actual gap is already above a fixed
upper threshold there is nothing to prove. It follows
there is no violating binary sequence, equivalently
every \(c<K/[2(1+K)]\) holds throughout a sufficiently
small positive edit neighborhood.

## 2. Sharpness and fractional compatibility

For the chosen A2.5 recovering sequence of each fixed
fractional graphon, binary graphons \(W_{H_n}\) converge
in cut distance, and exact finite lift (A2.7 (6)) makes
their \(V\) approach the fractional \(V_W\) from below
up to a vanishing error. The prescribed-cut edit is
continuous by A1.6 (1). The **same** local coefficient
therefore passes at fixed positive \(e\) to fractional
graphons, by taking the finite-to-continuum limit first,
as proved in A3_FRACTIONAL_AUDIT; no need to represent
fractional core fill constraints as binary ones.
An independent fractional skew-biclique control in that
note realizes the matching limit. The original binary
isolated-family construction in SHARP_LOCAL_MODULUS
also has the correct algebra: its edit is
\((1+K)h+O(h^2)\), and independently filling its
missing cross block before the full fast activation
schedule loses only half the square of the missing
mass plus \(O(h^3)\). The detailed cross-review of
Sicheng's new version is not claimed until received.
The fractional construction alone supplies an upper
limiting quotient in the all-graphon formulation.

The exact interval arithmetic for
\(K\in[469796085886,469796085887]/10^{12}\) comes from
the upstream curvature certificate;
\(K/[2(1+K)]\in(.1598167563505,.1598167563508)\).
The function of \(K\) is strictly increasing on positive
\(K\), and exact rational cross multiplication verifies
the endpoints. Thus the local comparison yields the
sharp proposed coefficient at the prescribed free
graph limit, **conditional on the audited upstream
analytic dependencies**. A1.6's fixed-limit envelope
identifies this with the limiting optimized Betti
score at a prescribed free graph limit, not necessarily
the Betti score of every order through a fixed finite
designated prefix. Its finite shrinking-edit statement
uses its diagonal limit, rather than any simultaneous
rate assertion.

## 3. Audit status

The calculations in A3.2–A3.4 and the fractional transfer
make no new global-extremizer premise. Pending a
cross-review of the actual peer A3.5/A3.6, and separate
upstream review of A1.6/A2.7 and the complete-core
and one-root theorems where required, this is a
mathematical dependency assembly, not a formal manuscript,
Lean certificate, exact fixed-neighborhood coefficient
or resolution of J1. A4–A7 are out of scope.
