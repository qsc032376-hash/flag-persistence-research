# Paper A · A3.1 · Dependencies of the sharp local theorem

Sicheng workstream · Research audit · [Pinned input 5e82b22](https://github.com/qsc032376-hash/flag-persistence-research/commit/5e82b225bbc6d915d0e19c39d1e8a96b448fbe73)

**Status.** The dependency audit and reductions below are complete. The sharp
theorem remains under review. In particular, the signed comparison and the
degree conclusion in §4 are requests for proof. A label in an upstream note
does not certify these steps for this audit.

## 1. Target, units and quantifiers

For each symmetric triangle-free graphon $W$, including fractional ones, use
the optimized designated lifetime $V_W$ of [A2](../a2/A2_7.md). Set
$a_*=\alpha_*$, $B_*=F(a_*)$, $K=-F''(a_*)>0$ and $c_*=K/(2(1+K))$.
The cut $K_A$ has all pairs crossing $A,A^c$. On common atomless extensions put
$$
d=D_*(W)=\inf_{\mu(A)=a_*}\tfrac12\int |W-K_A|,\qquad
\mathcal L(W)=\frac{B_*-V_W}{d^2}\quad(d>0).
$$
Pair edits are unordered, scores use whole-graph fourth-power units.
The factor $1/4$ in the marked expectation of A2 is already included in $V_W$.

The [candidate statement (S)](../../../junqi/low-degree-attachment-rigidity/SHARP_LOCAL_MODULUS.md)
is equivalent to the conjunction of the following two statements.

- **Lower.** For every sequence $0<d_j\to0$, $\liminf_j\mathcal L(W_j)\ge c_*$.
- **Upper.** There is one sequence $0<d_j\to0$ with $\limsup_j\mathcal L(W_j)\le c_*$.

Indeed the infima over $0<d\le\varepsilon$ increase as the sets shrink.
A lower-bound violation selects a sequence in arbitrarily small sets.
For the converse choose approximate minimizers at radii $1/j$. Neither
assertion requires the exact endpoint inequality throughout a fixed ball.

Use [A1.6 I](../a1/A1_6.md) only to replace $V_W$ by
$\mathcal P_{\mathbb F}(W)$ after the designated argument. The choice of
approximating sequence is part of that envelope. A1.6 II and III consume
(S). Using them to prove it would be circular.

## 2. Reduction to binary step prefixes

**Lemma 1.** The lower statement is equivalent to its restriction to
triangle-free equal-block graphons of finite simple graphs. One may use
an attaining deterministic history on each such prefix on a common
atomless extension. The history need not respect any finite type partition.

**Proof.** Fix $W$ first. Apply A2.5 to obtain prefixes $H_n$ and orders
$\pi_n$ for which $U_n=W_{H_n}\to W$ in cut distance and
$Q_{H_n}(\pi_n)/n^4\to V_W$. For $h_n=|E(H_n)|$, A2 equation (6) gives
$$
V_{U_n}\ge \frac{Q_{H_n}(\pi_n)-h_n/2}{n^4}.
$$
Here the right side tends to $V_W$, hence $\liminf V_{U_n}\ge V_W$.
A2.4 upper semicontinuity supplies the reverse limsup. The edit comparison
in A1.1–A1.2 gives $|D_*(U_n)-D_*(W)|\le2\delta_\square(U_n,W)$.
Thus both coordinates converge along this particular recovery sequence.

For each $W_j$ with $0<d_j\to0$, choose one such $U_j$ at an increasing
size with $|V_{U_j}-V_{W_j}|\le d_j^3$ and
$|D_*(U_j)-d_j|\le d_j^4$. Write $d=d_j\le1/2$. Since $|B_*-V_W|\le1$,
$$
|\mathcal L(U_j)-\mathcal L(W_j)|
\le\frac{d+d(2+d^3)}{(1-d^3)^2}=o(1).
$$
Indeed the new denominator is at least $d^2(1-d^3)^2$ and the difference
of squared edits is at most $d^5(2+d^3)$. This even handles unbounded
quotients. The reverse implication is restriction. For binary $U_j$,
A2.6 equation (8) and its reverse construction supply a deterministic
attainer with maximal admissible deaths. This last simplification is
optional. $\square$

Two distinctions matter. We have not replaced $W$ by its positivity
support, which can change the target edit substantially. We use no
continuity of $V$ along arbitrary cut approximations. The order of limits
is recovery at fixed $W_j$, then diagonal selection as $d_j\to0$.
Binary prefixes can still have ties after projection to a core clock.

## 3. Relating the technical scale to the actual edit

**Lemma 2 (size bookkeeping).** Follow the fixed deletion and reassignment
in [the unrestricted proof, §1](../../../junqi/low-degree-attachment-rigidity/UNRESTRICTED_LOCAL_RIGIDITY.md).
Let the starting cut have exact target size and edit $E\le d+d^2$.
Fix the whole-graph missing-degree threshold $\rho=10^{-54}$ before
taking limits. Call the mass initially removed $r_0$, the residual mass
$u$, and the enlarged core mass $c=1-u$. Write $a,b=1-a$ for core
proportions, $D$ for the missing core cross area in core units and set
$$
t=u/c,\quad p_0=ca=\frac a{1+t},\quad h=|p_0-a_*|,\quad T=D+t.
$$
Label the parts by their original sides. The estimate below ensures that
the smaller side remains smaller for sufficiently small $d$. Conditional on the stated core construction,
$$
r_0\le 2E/\rho,\qquad h\le r_0,\qquad c^2D\le E+r_0,\qquad
h+T\le(4+14/\rho)E. \tag{1}
$$
Indeed the sum of cross missing degrees counts each missing cross pair twice.
Only initially removed vertices can change the smaller side. New missing
cross pairs outside the original omissions touch that removed set, at cost
at most $r_0$ in unordered mass. Eventually $c\ge1/2$, so
$D\le4(E+r_0)$ and $t\le2r_0$. This proves (1). Here $r_0\le 2E/\rho$ uses the fixed threshold. The constant is useful
for limits only. In particular $h,T=O_\rho(d)$, without comparability
of $D,t,h$. The bipartiteness and degree gaps of the enlarged core still
require A3.2.

## 4. What the lower bound actually needs from Junqi

It suffices to consider binary step prefixes with $0<d\to0$,
an attaining history $q=V_W$, and $q\ge B_*-d^2$. Any failure of the lower statement yields a violating subsequence of this
kind by Lemma 1 and $c_*<1/2$.
If $t>0$, take means under the **normalized** residual-vertex law and put
$$
m=a-\mathbb E d_A,\qquad Y=\frac{D+tm}{(1+t)^2}.
$$
Here $d_A,d_B$ measure original contacts into the two core classes in core
units. When $t=0$ set all products with $t$ to zero. Use the same enlarged
core and the same original contacts in the following two requirements.

1. **Score.** $[q-F(p_0)+Y^2/2]_+=o(d^2)$.
2. **Edit.** $t\,\mathbb E d_B=o(d)$.

A3.2 should also supply the bipartite core, the fixed degree gaps of
its residual vertices, and the row and column caps needed for the receipts.
The two displayed requirements are sufficient even if stronger estimates
are only available on competing sequences.

**How to use a conditional upstream result.** For the score one may restrict
to $T>0$ and $q\ge F(p_0)-T^2$. Outside this range the positive part is
zero because $0\le Y\le T$. On it the proposed estimate
$$
(1+t)^4(q-F(p_0))\le-\tfrac12(D+tm)^2+o(T^2) \tag{2}
$$
suffices by (1). For $T=0$ use the complete-core upper bound directly.
For the edit, if the required limit fails then along a subsequence
$t\,\mathbb E d_B\ge\eta d$ for some fixed $\eta>0$. Hence $t\ge\eta d$,
$D/t$ is bounded by (1), and
$q\ge B_*-d^2\ge F(p_0)-\eta^{-2}T^2$. On precisely such sequences the
one-root equality classification must imply $\mathbb E d_B\to0$,
contradicting $t=O_\rho(d)$. Thus a degree conclusion for each fixed
competition constant suffices. The unit constant used for the score alone
need not cover the edit argument.

**Why these are sufficient.** Put all residual vertices on the larger
side. Missing pairs to the smaller side cost $tm$, same-side contacts
to the larger side cost $t\mathbb E d_B$, and residual internal edges
cost at most $t^2/2$, all in core units. Correcting the smaller side by
mass $h$ flips $h(1-h)$ unordered pairs. Therefore
$$
d\le h+Y+\frac{t\mathbb E d_B+t^2/2}{(1+t)^2}
\le h+Y+o(d). \tag{3}
$$
With the local Taylor expansion at $a_*$ and (1), the score condition gives
$$
B_*-q\ge\tfrac12(Kh^2+Y^2)-o(d^2)
\ge c_*(h+Y)^2-o(d^2)\ge c_*d^2-o(d^2).
$$
The middle inequality follows by expanding $(Kh-Y)^2\ge0$. This conditional
argument isolates the inputs to A3.6. It does not establish (2) or the
degree classification. A uniform score estimate without the edit input
leaves an uncontrolled term in (3).

## 5. Proof dependencies and review assignments

The arrows are logical prerequisites. The order of section numbers does
not prescribe the order of proof. The A1 edit estimate and A1.6 I are
separate from the two sharp consequences.

```mermaid
flowchart TD
  A2["A2.1–5 recovery"] --> A1I["A1.6 I fixed limit"]
  A2 --> Step["A3.1 binary step reduction"]
  Edit["A1 edit continuity"] --> Step
  Step --> Core["A3.2 core"]
  Core --> Root["A3.3 uniform root estimate"]
  Root --> Joint["A3.4 score and degree"]
  Joint --> Lower["A3.6 lower bound"]
  Profile["Biclique profile and curvature"] --> Lower
  Profile --> Joint
  A2 --> Example["A3.5 sharp family"]
  Profile --> Example
  Example --> Sharp["A3.7 designated theorem"]
  Lower --> Sharp
  Sharp --> Betti["A1.6 II and III"]
  A1I --> Betti
  Edit --> Betti
```

| Stage | Inputs to audit | Required output or failure to report |
| --- | --- | --- |
| A3.2 · Junqi | [Unrestricted §1](../../../junqi/low-degree-attachment-rigidity/UNRESTRICTED_LOCAL_RIGIDITY.md), [partial-root audit §2](../../../junqi/low-degree-attachment-rigidity/PARTIAL_ROOT_AUDIT.md) | Choose one decomposition. Show unique reassignment where applicable, an induced bipartite core, fixed gaps on both sides, and the conversion of caps to core units. Keep all internal residual edges. |
| A3.3 · Junqi | [Trimmed clock (2), (8)](../../../junqi/low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md), [root chronology §1](../../../junqi/second-order-rigidity/CORE_CHRONOLOGY_STABILITY.md), [one-root classification §§3–5](../../../junqi/exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md) | The headline trimmed-clock theorem assumes vanishing maximum root degree. For general residual roots justify the passage from (8) to unrestricted (4) by selection, including varying root laws, projected ties and zero deficit. |
| A3.4 · Junqi | [Core order (6)–(7)](../../../junqi/second-order-rigidity/CORE_ORDER_STABILITY.md), [two-root face §6](../../../junqi/exceptional-vertex-rigidity/EXCEPTIONAL_PROFILE_OPTIMIZATION.md), [clock conventions §§2–4](../../../junqi/second-order-rigidity/CLONE_STOP_CLOCKS.md), [capped core (M)](../../../junqi/second-order-rigidity/MAXIMUM_MISSING_DEGREE.md) | Prove both requirements of §4. For bounded $D/t$, justify passing to the same joint face for two roots. For $D/t\to\infty$ explain why bounded second-order coefficients suffice. Treat $t=0$, $D=0$ and $T=0$ explicitly. |
| A3.5 · Sicheng | [Sharp family (2)](../../../junqi/low-degree-attachment-rigidity/SHARP_LOCAL_MODULUS.md), [biclique path §§3–5](../../../junqi/BIPARTITE_OPTIMUM.md) | Optimize the target cut over all splits, including split isolates. Exhibit one legal suffix with the asserted missing credits and an initial larger-side interval of uniformly positive length. |
| A3.6 · Sicheng | [Profile §§4–6](../../../junqi/BIPARTITE_OPTIMUM.md), [core score identity (1)](../../../junqi/second-order-rigidity/CORE_ORDER_STABILITY.md), §4 above | Verify the profile in designated units, curvature, both directions of the sharp limit and field-uniform transfer. A finite Betti optimum by itself cannot serve as a designated upper bound. |
| A3.7 · Both | The two independent directions and A1.6 I | Reconcile hypotheses, review each other's estimates and state separately which claims are conditional. |

### Concrete points for cross-review

- In the [unrestricted proof §2](../../../junqi/low-degree-attachment-rigidity/UNRESTRICTED_LOCAL_RIGIDITY.md)
  the symbol $p$ in (4) is a trimming parameter. Call it $\lambda$ to
  distinguish it from $p_0$ and the A2 designation. Keep $\rho$ fixed.
  A bound for one fixed root before integration needs a common upper
  error or an integrated substitute. The common deficit
  $R=F(a)-D^2/2-P_0$ is available once after averaging.
- First obtain $R=O(T^2)$ for competing orders. Only then does
  $t\,o(\sqrt R)=o(T^2)$ follow. Retain all of $I_+$ in the sharp
  square. Check that the radial gain $t^2 I_f(a)/2$ cancels the
  reoptimization term in the reference, leaving the direct two-root
  bound $P_2\le a/2-m^2/2+o(1)$ on the relevant face.
- The three signed contributions before division by $(1+t)^4$ must be
  $-D^2/2,-tmD,-t^2m^2/2$. At fixed $\lambda$ the additional
  $4.3\lambda atD/T^2$ is bounded by $4.3\lambda a/4$. Take the
  limsup first, then $\lambda\downarrow0$. An absolute $o(t)$ error
  does not suffice. If the comparison fails, record the first offending
  estimate and scale.
- A2.6 allows a deterministic history before projecting clocks. Reordering
  the original prefix is harmless when all originals survive to its end
  and its total birth integral stays fixed. One must still justify later
  tie comparisons in a common reference time. Binary reduction does not
  imply a deterministic law for weak limits of the decorated histories.

## 6. Checks and exclusions

Run from the repository root with assertions enabled.

```sh
python3 -BS workstreams/sicheng/paper-a/a3/verify_a3_1.py
python3 -BS workstreams/sicheng/paper-a/a1/verify_a1.py
python3 -BS workstreams/sicheng/paper-a/a2/verify_a2.py
python3 -BS workstreams/junqi/exceptional-vertex-rigidity/verify_constants.py
python3 -BS workstreams/junqi/low-degree-attachment-rigidity/verify_trimmed_clock.py
python3 -BS workstreams/junqi/low-degree-attachment-rigidity/verify_sharp_modulus.py
```

[The local checker](verify_a3_1.py) tests reference targets, the displayed
dependency graph and rational examples of the estimates. The upstream
checks cover numerical constants and finite instances, including a
curvature log read by the last checker. Regenerate and compare that log
before using the enclosure. No finite test proves a uniform little-oh
estimate or certifies the literature.

This audit uses neither global optimality (J1), a fixed-radius endpoint
(A6), nor a cubic error bound for optimized Betti scores (A7). It does
not claim peer review or formal verification.
