# A3 fractional-prefix audit: sharp transfer without a support penalty loss

Baseline 5e82b225bbc6d915d0e19c39d1e8a96b448fbe73.
This note audits only the passage from binary prefixes to fractional
triangle-free graphons, the prescribed **actual** target edit, and the
role of the fixed-support identity. The binary sharp local coefficient
and signed-square theorem are separate analytical dependencies;
this note does not supply or re-audit their full chronological proofs.

**Main result.** Assuming the uniform binary local upper with any
coefficient strictly below \(c_*=K/[2(1+K)]\), the *same* coefficient
holds for every fractional triangle-free graphon in a possibly smaller
uniform neighborhood. A2.7's recovery and exact finite lift give the
transfer directly by binary approximation in cut distance. No
additional weighted signed-square lemma, effective sampling rate, or
lower bound on the missing-support survival term is needed.
The sharp binary construction remains sharp in the enlarged class.

## 1. Inputs and normalizations

Use the conventions of [A1.6](../../../sicheng/paper-a/a1/A1_6.md)
and [A2.7](../../../sicheng/paper-a/a2/A2_7.md).
Let \(a=\alpha_*, b=1-a\) be the unique maximizing split,
\(B_*=F(a)\) and \(K=-F''(a)>0\) as in the
[biclique profile](../../BIPARTITE_OPTIMUM.md).
The prescribed edit uses **unordered mass**:
$$
 D_a(W)=\inf_{\mu(A)=a}\frac12\int |W-K_A|,
 \qquad D_*(W)=D_a(W).
$$
Allow common atomless extensions in these infima exactly as in
A1.6. The objective \(V_W\) is the marked designated-prefix envelope,
not Betti persistence on an arbitrary extension of the given prefix.
A2.7 (8) and (10), in contrast, integrate over **ordered** pairs:
their support mass \(s=\int S\) and original mass \(\tau=\int W\)
are twice the corresponding unordered edge masses. In the following
write \(\mu=\frac12\int(S-W)\) for the missing-support unordered
mass, where \(S=1_{\{W>0\}}\).

The binary input used below can be stated in either of two forms:

* For every \(c<c_*\), some \(r_c>0\) satisfies
  \(V_S\le B_*-cD_*(S)^2\) for all binary triangle-free prefixes
  with \(0<D_*(S)<r_c\).
* Equivalently the binary local-ratio infimum has lower limit
  at least \(c_*\), and one applies the first assertion with
  any fixed smaller coefficient.

These follow *if* the binary part of
[SHARP_LOCAL_MODULUS](../../low-degree-attachment-rigidity/SHARP_LOCAL_MODULUS.md)
and its
[unrestricted local comparison](../../low-degree-attachment-rigidity/UNRESTRICTED_LOCAL_RIGIDITY.md)
dependencies are accepted.
The reduction below is rigorous conditional on that binary statement
and A2.7's marked-compactness/recovery statements. It neither assumes
nor proves the conjectured unrestricted \(C=B_*\).
The
[finite rounding theorem](../../low-degree-attachment-rigidity/FINITE_EDIT_TRANSFER.md)
and [exact lift](../../effective-local-radius/EFFECTIVE_EDIT.md)
are consistent with the normalization and A2.7 (6).

## 2. Actual prescribed edit is continuous in cut distance

On a common atomless space fix \(|A|=a\). For \(U,W\in[0,1]\)
the difference of their costs at this cut is
$$
\begin{split}
 D_a(U;A)-D_a(W;A)
  =\frac12\bigg(&\int_{A\times A}(U-W)
  +\int_{A^c\times A^c}(U-W)\\
  &-\int_{A\times A^c}(U-W)
  -\int_{A^c\times A}(U-W)\bigg).
\end{split}
$$
With cut norm defined by \(\sup_{P,Q}|\int_{P\times Q}(U-W)|\),
its absolute value is at most \(2\|U-W\|_\square\).
This bound is uniform over *all* cuts of the prescribed mass,
so taking infima in both directions gives the same bound for
the optimized edit. Neither minimizer attainment nor a chosen
comparison cut is required.

For completeness the use of common representations does not
alter the infimum. Given a measure-preserving pullback of a
graphon by a map of vertex spaces, any cut on the new space
induces its conditional membership fraction \(q(x)\in[0,1]\)
on the old types, with \(\int q=a\). Because the two vertex
samples are independent, its cut cost is determined by the
products \(q(x)q(y)\), \(q(x)(1-q(y))\) and their complementary
fractions (no independence of observed incident edges is
being asserted here). The same conditional cut is realized
on an allowed atomless extension of the old graphon by
adding an independent uniform per vertex and accepting it
below \(q(x)\). Conversely old cuts pull back. Thus the
infima over allowed common extensions agree, and the fixed
cut-norm estimate passes to cut distance \(\delta_\square\):
$$
 \boxed{\ |D_*(U)-D_*(W)|\le 2\delta_\square(U,W).\ }
 \tag{FA.1}
$$
This is the continuity input of A1.6 (1) with the rounding
term omitted at continuum target size. For equal-block
finite graphs its extra rounding term is indeed at most
\(1/n\), but that term is **not** needed for the present
continuum binary approximation: use \(D_*(W_{H_n})\) at the
same prescribed continuum target mass \(a\) throughout.

When \(D_*(W)=0\), cuts with cost tending to zero show
\(\delta_\square(W,K_{a,b})=0\); the target graphons on those
cuts all have the same cut-equivalence class. By the prescribed
prefix marked-law definition in A2.4, \(V_W=V_{K_{a,b}}=B_*\).
Thus zero-distance cases have no missing local hypothesis.

## 3. Cut-dense *realizing* binary approximation preserves the sharp constant

For each fixed fractional triangle-free \(W\), choose the
finite realizing designated prefixes \(H_n\) and orders
\(\pi_n\) of A2.5. Thus
$$
 W_{H_n}\to W\quad\text{in cut distance},\qquad
 Q_{H_n}(\pi_n)/n^4\to V_W .
$$
These equal-block graphons \(S_n=W_{H_n}\) are binary and
triangle-free. One need not assume that arbitrary binary
approximants have optimized scores converging from below:
it is the **particular realizing** sequences from A2.5 that
supply the required bound. They exist for every sufficiently
large size, but a subsequence would suffice here.

A2.7 (6) lifts each actual finite designated order to a
feasible marked law on the **same** binary equal-block graphon:
$$
 V_{S_n}\ \ge\
 \frac{Q_{H_n}(\pi_n)-|E(H_n)|/2}{n^4}.
$$
The correction tends to zero, and is at most \(1/(8n^2)\)
by the triangle-free finite edge bound. Consequently
\(\liminf V_{S_n}\ge V_W\). A2.4's upper semicontinuity
under cut convergence also gives \(\limsup V_{S_n}\le V_W\).
Together with (FA.1), this proves the exact simultaneous
approximation fact
$$
 \boxed{\quad D_*(S_n)\to D_*(W),\qquad V_{S_n}\to V_W
 \quad} \tag{FA.2}
$$
for these chosen binary approximants. This conclusion
does not require lower semicontinuity on all graphons,
which A2.4 did not assert. The reverse cut approximations
and lift already ensure the needed direction for this
one sequence. No \(C=B_*\) hypothesis is involved.

Fix any \(c<c_*\) for which the binary local theorem
supplies radius \(r_c\). Take a possibly fractional
triangle-free \(W\) with
$$ 0<D_*(W)<r_c/2 . $$
For all sufficiently large \(n\), (FA.2) puts
\(0<D_*(S_n)<r_c\). Apply the binary theorem to these
actual graphon edits:
$$
 V_{S_n}\le B_*-c D_*(S_n)^2 .
$$
Pass to the limit along the realizing sequence using
(FA.2) to get
$$
 \boxed{\quad V_W\le B_*-cD_*(W)^2,\qquad
                 0<D_*(W)<r_c/2 .\quad} \tag{FA.3}
$$
This argument fixes the coefficient and its uniform
binary radius *before* considering \(W\); the rate at
which the chosen approximants realize that particular
\(W\) may depend arbitrarily on \(W\). This is sufficient
for (FA.3) on a fixed neighborhood for every such \(W\).

Equivalently, for a purported violating fractional
countersequence \(W_j\) with \(d_j=D_*(W_j)>0\to0\),
choose for each fixed \(j\) one sufficiently late binary
realizing approximant \(S_j\) such that
$$
 |D_*(S_j)-d_j|\le d_j^3,\qquad
 V_{S_j}\ge V_{W_j}-d_j^3 .
$$
These choices are allowed by (FA.2); for example also
demand the finite template size exceed \(j\).
Then \(D_*(S_j)/d_j=1+O(d_j^2)\to1\), so the binary
bound implies
$$
 B_*-V_{W_j}\ge c(d_j-d_j^3)^2-d_j^3
               =(c-o(1))d_j^2 .
$$
It contradicts a subsequence whose ratio stays strictly
below \(c\). The limit argument is therefore robust
against arbitrarily rapidly shrinking distances; no
fixed-\(n\) graphon convergence estimate at scale
\(d_j^2\) is claimed. Finally the inherited binary
sharp matching family is itself in the enlarged
fractional class. This proves, conditional on the
binary sharp theorem, the identical sharp local ratio
$$
 \lim_{\varepsilon\downarrow0}
  \inf_{\substack{W\ \text{triangle-free}\\0<D_*(W)\le\varepsilon}}
  \frac{B_*-V_W}{D_*(W)^2}
     =\frac{K}{2(1+K)} .
 \tag{FA.4}
$$
All envelopes and approximating prefixes here are
designated-original lifetimes. A1.6 I is still needed
to identify the appropriate optimized full-free-graph
Betti limit; no arbitrary per-prefix homology statement
is introduced.

## 4. Why the support-only comparison loses information

A2.7 (8) orders the positive binary support
\(S=1_{\{W>0\}}\), with maximal support score \(V_S\).
It gives the exact (10) identity for the extracted
common-support rank \(R\) of the attaining law:
$$
 V_S-V_W=V_S-\mathcal V_S(R)
       +\mu^2/2+\tfrac14\int(S-W)(D_R-s),
 \quad s=\int S,\quad \mu=\tfrac12\int(S-W).
 \tag{FA.5}
$$
The early-tag error term in (10) is zero at an
attaining marked law by its own equality argument.
One can check the sign and scale directly without
reusing an unrelated support optimizer. Since
triangle-freeness of \(W\) implies triangle-freeness
of its positive support (the triangle integrand
is nonnegative and positive exactly on the
support triangle set), every legal support rank
has \(D_R\ge s\) a.e. on the support. A2.7 (8)'s
reverse construction realizes
\(\mathcal V_W(R)=(\int WD_R-\tau^2/2)/4\)
at that same rank. Subtraction from
\(\mathcal V_S(R)=(\int SD_R-s^2/2)/4\) gives
$$
 \mathcal V_S(R)-\mathcal V_W(R)
 =\tfrac14\left[\int(S-W)(D_R-s)+(s-\tau)^2/2\right].
$$
Thus the square is \((s-\tau)^2/8=\mu^2/2\),
and its survival correction is nonnegative; at a
maximizing weighted rank the extra support regret
is also nonnegative. This verifies (FA.5)'s scale
and signs for the common rank. One must not attach
the early-tag comparison in (10) to an independently
chosen rank of the support: its premise uses the
actual conditional-birth infimum extraction.
Using only nonnegativity, the universal square-only
lower is \(\mu^2/2\) in *unordered* units.

The actual edit relation on a common target-size cut
is also explicit. Write \(M_W(A)=\int_{A\times A^c}(1-W)\)
and \(I_W(A)=\tfrac12\int_{A^2\cup (A^c)^2}W\).
Then
$$
 D_a(W;A)-D_a(S;A)=\mu_{\rm cross}(A)-\mu_{\rm int}(A),
$$
where the two \(\mu\) terms are the missing-support
mass on the respective regions in unordered units.
In particular
$$
 |D_*(W)-D_*(S)|\le\mu . \tag{FA.6}
$$
The relation is not generally equality on separately
minimizing cuts; the Lipschitz bound follows by
taking infima in both directions. Nor does a small
weighted edit imply \(S-W\) is small by positivity
alone. In the triangle-free case it *does* imply
local support closeness at a controlled scale, as
follows.

For any such cut let \(|A|=a, |A^c|=b\) and
\(m=M_W(A)\). For \(x\in A\) let
\(m_A(x)=\int_{A^c}(1-W(x,z))\,dz\).
If \(S(x,y)=1\) with \(x,y\in A\), triangle-freeness
implies \(W(x,z)W(y,z)=0\) for almost every
\(z\in A^c\) on almost every such pair, hence
\(m_A(x)+m_A(y)\ge b\). Integrate over the actual
binary internal support, with unordered
normalization:
$$
 b I_S(A\text{ internal})
 \le \int_A m_A(x) f_{S[A]}(x)\,dx
 \le a\,m .
$$
Interchanging the sides gives \(I_{S[A^c]}\le(b/a)m\).
Cross-support holes are no more than weighted cross
holes. Also missing-support mass on the cross region
is at most \(m\), and on either internal side at most
its binary support mass. Therefore, with the same cut,
$$
 \boxed{\quad
 D_a(S;A),\ \mu\le(1+a/b+b/a)m .
 \quad} \tag{FA.7}
$$
Here \(I_S(A\text{ internal})=\frac12\int_{A^2}S\).
Applying (FA.7) to arbitrarily good
prescribed-size minimizing cuts of \(W\) yields
both \(D_*(S)\) and \(\mu\) bounded by a fixed
constant times \(D_*(W)\). This proves *local-scale*
support closeness rigorously even if a tiny positive
edge weight hides a large support difference.
It does not prove \(D_*(S)=D_*(W)+o(D_*(W))\).

Combining only the binary local coefficient \(c\) at
\(S\), (FA.5)'s square and (FA.6) gives
$$
 B_*-V_W\ge cD_*(S)^2+\mu^2/2
         \ge \frac{c}{1+2c}D_*(W)^2 .
 \tag{FA.8}
$$
The last step is the exact minimum of the two quadratic
terms at fixed sum, or weighted Cauchy–Schwarz.
At the binary sharp coefficient its value is about
\(0.121107\), strictly below \(0.15981675635\).
The binary radius applies locally to \(S\) by (FA.7).
Thus this *particular* square-only support argument
does not recover the desired sharp coefficient.
It is not a counterexample to (FA.4); it just loses
information by separately optimizing two quadratic
penalties against a coarse distance sum. One cannot
assert an unused positive survival debit of the
needed order without additional proof.

## 5. Explicit fractional control with vanishing second-order survival term

A weighted variant of the skew-biclique construction
illustrates why relying on an extra survival term
is not automatic. Write \(A=a+x\), \(B=b-x\),
where \(x>0\) tends to zero, and use vertex classes of
these masses, with no originals within either class.
Select a subpopulation \(R\) of the larger class with
mass \(r>0\) tending to zero. Fix \(0<\theta<1\)
independent of \(x,r\). Take original probability
one between the two classes except for \(A\times R\),
where it is \(1-\theta\). Extend symmetrically; the
support remains the complete split \((A,B)\).
Its missing-support unordered mass is
\(\mu=A\theta r\).

For small \(x,r\) both classes exceed \(a\), and
\(B-\theta r>A\).
The exact target edit for the binary support is
$$ D_*(S)=x-x^2. $$
We also compute the **actual** weighted edit, allowing
arbitrary cuts splitting all three types. Suppose a
candidate smaller side of mass \(a\) takes amounts
\(p\) from the first class, \(q\) from the unmodified
larger class, and \(z\) from \(R\); hence
\(0\le p\le a,\ q+z=a-p\).
The original weight crossed by this cut is
$$
 L(p,q,z)=p(B-\theta r)+(A-2p)(q+(1-\theta)z).
$$
If \(A-2p\le0\), this is at most
\(p(B-\theta r)\le a(B-\theta r)\).
If \(A-2p\ge0\), use \(q+(1-\theta)z\le a-p\).
The resulting quadratic in \(p\),
\(p(B-\theta r)+(A-2p)(a-p)\),
is convex on \([0,A/2]\). Each endpoint is at
most \(a(B-\theta r)\) because
\(A<B-\theta r\) and \(A/2<a\) for small \(x\).
A cut taking all its mass \(a\) from the first
class attains the bound. Thus this compares all
competing cuts including fractional ones, and
$$
 \boxed{
 D_*(W)=x-x^2+(a-x)\theta r
       =D_*(S)+\mu-2x\theta r .
 } \tag{FA.9}
$$
In particular the distance triangle bound (FA.6)
can be asymptotically saturated jointly by the
aspect and the weighted support deficit.

For the support use the actual optimal nested-clique
schedule from the
[biclique profile §§3–4](../../BIPARTITE_OPTIMUM.md),
choosing \(R\) to be the first \(r\) activation
vertices of the larger class.
The larger side has strictly higher initial pooled
priority \(3B^2/16>3A^2/16\), so an actual optimal
schedule starts with its initial pure block of
height \(3B/4\). This height is bounded away from
zero near the optimal split. The designated original
on any support pair in \(A\times R\) dies by the
time of that endpoint's activation, at most
\(r^2\) after the support birth threshold in the
ordered clock. Indeed a positive fiber of earlier
activated larger-side labels already supplies
its witness; the first individual activation
endpoint is null. Therefore on this support rank
\(R_{\rm opt}\),
$$
 0\le \frac14\int (S-W)(D_{R_{\rm opt}}-s)
      \le \mu r^2/2 .
$$
A2.7 (8)'s reverse construction realizes its
weighted score, with exact death tags. Combining
with the universal square-only upper yields
$$
 \mu^2/2\ \le\ F(A)-V_W
          \ \le\ \mu^2/2+\mu r^2/2 .                         \tag{FA.10}
$$
This is a control on the **actual optimized**
weighted envelope, not an unachieved support-order
lower compared against an unrelated rank.
The survival term at this support-optimal rank
can be \(o(\mu^2)\) since \(\mu=A\theta r\).
For an actual \(W\)-attaining rank the
nonnegative combination of its support regret
and survival debit in (FA.5) is also at most
\(\mu r^2/2\), by (FA.10).
Thus neither term alone has a universally
positive quadratic contribution above the
square term.

Choose \(\mu=Kx\), i.e. \(r=Kx/(A\theta)\).
The split Taylor formula \(B_*-F(A)=Kx^2/2+o(x^2)\)
and (FA.9)–(FA.10) yield
$$
 D_*(W)=(1+K)x+O(x^2),\qquad
 B_*-V_W=(K+K^2)x^2/2+o(x^2).
$$
Consequently the fractional control itself reaches
\(c_*=K/[2(1+K)]\) in the limit. It is consistent
with the inheritance of the sharp binary theorem,
but shows concretely why relying on a uniform
extra second-order survival contribution from
(FA.5) alone is unnecessary and unjustified.
The stronger support curvature \(K/2\) happens
to be visible in this complete skew split; that
is not an assertion about every possible support
geometry.

## 6. Audit status and replay

The primary transfer (FA.1)–(FA.4) uses only
A2.7's **chosen** realizing sequences, exact finite
lift, prescribed-prefix upper semicontinuity,
and the accepted binary local upper. It resolves
the fractional-extension issue *conditional on*
those dependencies; no additional uniform
support survival lemma is required. The
support estimates and control (FA.5)–(FA.10)
are separate mathematical observations,
not ingredients that weaken the sharp transfer.

The [exact arithmetic checker](verify_a3_fractional.py)
exercises the four-rectangle cut inequality,
actual cut minimization and support bound on
finite rational kernels, the mixed fractional
skew-cut optimization and curvature algebra,
and the diagonal tolerance arithmetic. It does
not prove graphon compactness, the realizing
sampling result, or the binary signed-square
theorem. These are their own stated upstream
analytical dependencies. See the recorded
[receipt](certificates/a3_fractional.log).
