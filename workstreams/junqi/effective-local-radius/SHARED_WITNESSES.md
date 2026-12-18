# Shared exceptional witnesses and a finite-error two-root bound

**PROVED — ANALYTICAL.** The formulas below use one ordinary core of total mass one, smaller and larger sides $A,B$ of masses $a,b$, and the **conditional probability measure** $\nu$ on the exceptional population. The exceptional mass in core units is $t$; an average over $\nu$ is multiplied by $t$ in the one-exception coefficient and by $t^2$ for two exceptional endpoints. Write $h=ab$, $D$ for the originally missing ordinary cross area, $M$ for the still-unfilled area at a cut, and $L=(a-x)(b-y)$ for the radial reference with ordinary radii $x,y$. Pair masses are unordered. Distinct-root sampling allows entirely correlated neighborhood profiles; in particular all roots may have the same profile. The score expansion is in the [original reference-clock convention](../low-degree-attachment-rigidity/UNRESTRICTED_LOCAL_RIGIDITY.md).

## 1. The debit at a single ordinary pair

Fix one ordinary internal event and the product $U\times V$ used for its trimmed-rectangle comparison. Within this product let $n(w)$ be the probability under $\nu$ that a root already contacts both endpoints of ordinary pair $w=(i,j)$. In a finite deterministic history this is the normalized number of such roots. In a marked graphon, with the ordinary endpoint types fixed, integrate the product of the two root contact probabilities over the root type. Independent edge marks are used conditional on the sampled vertex types. Let $h_0(w)$ be the probability that $w$ was originally missing. By the triple constraint a credited ordinary original is impossible at a pair with $n(w)>0$: by Fubini a surviving original there would admit a positive measure of root witnesses. For a finite graph use the same argument with a nonempty finite witness set. Thus the **unavailable ordinary mass** in the product is at least
$$
  \int\! \left[h_0+(1-h_0)\boldsymbol1_{n>0}\right].
$$
All integrals in this section are over the indicated product. This lower bound allows other deaths and conservative tags. If a root $z$ requests its contact-rectangle area $E_z$, the average request is precisely $\int n$. After paying that once, one may still retain
$$
 \boxed{\int h_0(1-n)+(1-h_0)(\boldsymbol1_{n>0}-n).}               \tag{W1}
$$
The first term is the part of the ordinary missing-area budget left after averaged contact charging. For any nonnegative additional event weight, the same identity holds on integration against that weight. Core fill debits are separate event slots and are not part of (W1).

For binary contact sets $R_z$ the second term is at least $\int(1-h_0)n(1-n)$, which equals
$$
 \tfrac12\iint\!\int(1-h_0)\,\boldsymbol1_{R_z\triangle R_{z'}}\,
                                        d\nu(z)d\nu(z').
$$
Use two conditionally independent root draws for random incidence kernels. This gives an explicit reserve when the contact rectangles differ, even when their ordinary neighborhoods are strongly correlated. On the originally present weight $d\mu=(1-h_0)\,dw$, Cauchy–Schwarz gives a second lower bound on the union mass, $(\int n\,d\mu)^2/\int n^2\,d\mu$ when the denominator is nonzero. The denominator is the averaged pairwise intersection, with each root's two contact incidences kept together. One may take the better available lower bound for the union, then subtract $\int n\,d\mu$ once. One cannot add both bounds. If all roots have the same binary rectangle, the dispersion reserve vanishes. With $N$ identical roots whose shared rectangle has area $v$, unnormalized summation would falsely request $Nv$ at one core event; the conditional average requests exactly $v$.

There is also an exact allocation when a union debit is desired. At each pair with $n>0$ assign to $z$ the weight $\boldsymbol1_{R_z}/n$ (or its conditional contact probability divided by $n$). Its $\nu$-integral is exactly one; assign zero at $n=0$. Thus no ordinary pair is debited more than once. Such an allocation need not be uniformly bounded root by root. The root comparison uses the unrescaled average request $\int n$ above. The branches of the [trimmed-clock receipt](../low-degree-attachment-rigidity/UNIFORM_TRIMMED_CLOCK.md) select the same rectangle and the same activation slack for every root at a fixed core event. Their common slack is included once after averaging, making the reserve (W1) available without changing any other debit.

**Integrated heterogeneity bound.** At internal time $\sigma$ let $Z_z=E_z+S_0$ in the active branch of the trimmed-clock receipt, with $S_0$ its common nonnegative activation slack. Replacing $E_z$ by the union before summing gives the strengthened budget
$$
 R\ge I_++I_-/2+.004X_D+
     \int\!\left(\mathbb E_\nu Z_z+\operatorname{reserve}_{\rm W1}\right)d\sigma .
$$
For a quantitative consequence, sample time with law $d\sigma/T$ and a pair of independent roots. If the originally present area where their two witness indicators differ by this time is at least $\xi>0$ with probability $\beta$, then the core budget must retain at least $T\beta\xi/2$ **beyond** the average root receipt. This follows from the weighted symmetric-difference bound above and does not assume that the roots lie in disjoint classes. The reserve and the missing term must be evaluated in the branch's actual rectangle. A root witnessing a pair outside that rectangle is not charged to it.

## 2. Finite-error mixed term of the one-root score

At each reference-clock time $C_{A,z}, C_{B,z}$ are the present contact masses of a root; both include original contacts. For this paragraph assume the explicit core corridor and receipt (2)–(3) of the trimmed-clock comparison. Their uniform fee on an insertion is at most $3.3M+\epsilon x\boldsymbol1_{y\le.49}$ above $L$. Let
$$
 \Delta_B=\int \sup_{\rm cuts}(C_{B,z}-y)_+\,d\nu(z),\qquad
 A_{\rm late}=\int \#\{\hbox{$A$ contact mass of $z$ inserted at } y>.48\}\,d\nu(z).
$$
Here and below a count of contact mass means the measure of the affected vertices, including any atom in the reference time. Write $X_D=\int(x_f+y_f)\,df$ over the ordinary fill events and $d_A,d_B$ for the *mean* two ordinary original degrees of a root. Exact Fubini gives
$$
  \int\!\int M\,d C_{B,z}\,d\nu(z)
   \le \int \mathbb E_\nu C_{B,z}(f)\,df
   \le X_D+D\Delta_B .                                             \tag{W2}
$$
Use an inclusive count at a tie for this upper bound. This fee counts multiple root contacts while a pair is missing as one normalized contact mass: a fill $f$ receives exactly the mean prior contact mass, irrespective of overlap. On early $A$ contacts take the convex combination of the constant upper $h-D$ with weight $1-p$ and the trimmed live bound with weight $p$, for fixed $0<p<1$. This spends at most $3.3paD$ on the early $M$ term and $3.3A_{\rm late}D$ on late $A$ contacts. At least $(1-p)(a-A_{\rm late})D$ of lost ordinary credit remains from the constant upper. Root originals earn at most $(d_A+d_B)D$ at the **distinct** ordinary fill events. Consequently the combined ordinary-hole and root-fill term in the averaged coefficient $J$, after charging $3.3X_D$ separately, is bounded above by
$$
 -\left[(a-d_A)-4.3pa-4.3A_{\rm late}-3.3\Delta_B-d_B\right]D .    \tag{W3}
$$
This ledger leaves the contact-delay integral with multiplier $p$ on the early range and one afterwards, and the separately accounted root originals on internal events, exactly as in (5) of the trimmed-clock proof. It also leaves the $\epsilon x$ fee, at most $\epsilon x_0$ since a root's total contact mass is one, where $x_0$ is the maximal $A$ radius before $.49$ on $B$. Equation (W3) does not bound these other terms silently. For a lower gap $m=a-d_A\ge\rho$, setting $4.3pa+4.3A_{\rm late}+3.3\Delta_B+d_B\le\rho/4$ retains at least $3tmD/4$ of the negative mixed term in the total score.

## 3. Explicit gate for $P_2$, including internal exceptional originals

Let $\sigma$ be the ordinary internal time at **one chosen reference-clock cut** after the original prefix, with $B$ radius $y>0$. Put $T=(a^2+b^2)/2$. Define observable errors at this cut
$$
 A_0=\mathbb E_\nu(a-C_{A,z}),\qquad B_0=\mathbb E_\nu|C_{B,z}-y|.
$$
Let $i$ be the unordered mass of exceptional-to-exceptional originals under $\nu$, and $g(z)$ its degree. Then $i\le1/4$ by Mantel (or sampling), and $g\le1$. The following bound is deterministic for the marked masses and **does not assume first-order equality**:
$$
 \begin{split}
 P_2\le{}& (ab-D)/2+a d_A-d_A^2/2 + e_2,\\
 e_2={}&d_B+d_A(y+B_0)+b\left(2X_D/y^2+2aB_0/y\right)
              +i(D+\sigma)+T A_0/a .                             \tag{W4}
 \end{split}
$$

There are three cases for which of the two tested pairs is the original.

1. An ordinary original tested at an exceptional-pair event earns at most $(ab-D)/2$. All unordered exceptional pairs have mass $1/2$.
2. Consider two pairs with one exceptional endpoint each. A $B$-original as the tested original contributes at most $d_B$ on all event types. The contribution of $A$-originals at $A$ events is at most $d_A^2/2+d_A(a-d_A)$. In the first term the independent disjoint original pairs can only be ordered one way, and exchanging them gives the factor $1/2$. For $B$ events through the chosen cut, $A$ originals contribute at most $d_A\mathbb E C_{B,z}\le d_A(y+B_0)$. Beyond the cut only $A$ originals already alive at the cut can contribute. For each $z$, their mass $l_{A,z}$ satisfies $l_{A,z} C_{B,z}\le M$: every pair in that product must still be absent. The roots with $C_{B,z}<y/2$ have mass at most $2B_0/y$, while all others have $l_{A,z}\le2M/y$. Every future ordinary fill has radius at least $y$, giving $M\le X_D/y$. Multiply the mean resulting bound by at most $b$ future $B$ event mass. These product bounds use independent disjoint draws of original and event endpoints and their common reference order, without any assumption about overlap of the root neighborhoods.
3. For an exceptional internal original tested on an ordinary event, ordinary original events precede its birth. The ordinary fills contribute at most $iD$ and the ordinary internal events through the cut at most $i\sigma$. If $zw$ remains live, its present $A$ neighborhoods are disjoint. Hence $(a-C_{A,z})+(a-C_{A,w})\ge a$. Summing over live undirected originals gives $a\ell_I\le\int g(z)(a-C_{A,z})d\nu(z)\le A_0$. Surviving mass can only decrease. This proves the final term in (W4). The actual weighted incidence integral may be retained instead of $A_0$. [Exact internal demotion](../low-degree-attachment-rigidity/INTERNAL_EXCEPTIONAL_ORIGINALS.md)

For stochastic pair marks, an alive internal-original mark at fixed root types enforces disjoint support of their opposite contact probabilities almost surely. The same degree integral bound follows by conditioning on those types, using the product kernel for the triple. The independent draws in case 2 correspond precisely to the disjoint-pair coefficient. In finite graphs overlapping pairs are handled separately by the usual additive $O(1/n)$ on the whole normalized score.

## 4. A rational tolerance example

Integrated errors suffice for the cut in (W4). Parametrize by the radial increments $dy$ and put
$$
 U_A=\int_0^b\mathbb E_\nu(a-C_{A,z})\,dy,\qquad
 U_B=\int_0^b\mathbb E_\nu |C_{B,z}-y|\,dy .
$$
For all reference cuts, $\Delta_B\le\sqrt{2U_B}$ and $B_0\le\sqrt{2U_B}$. Indeed a nondecreasing $C_B$ lying $v$ above the diagonal cannot return below it before accumulating over $[y,y+v]$ discrepancy at least $v^2/2$. An undershoot gives the same bound on $[y-v,y]$. This also covers contacts inside a plateau by using later coordinates for overshoots and earlier ones for undershoots. Apply the bound rootwise then use Jensen. Likewise $A_0\le U_A/y$ by monotonicity, and $A_{\rm late}\le U_A/.48$.

For $.432\le a\le.433$ and $0<\delta\le1/10$, assume
$$
 D,d_B\le\delta/20,\quad X_D\le\delta^3/100,\quad
 U_A\le\delta^2/100,\quad U_B\le\delta^4/200,\quad
 I_-\le2\cdot10^{-6}\delta.
$$
Take a cut at $y=\delta$. The corridor's early inversion estimate gives $x\le\delta$, so $\sigma\le\delta^2$. Substitution in (W4) gives $e_2<.61\delta$. This is an explicit sufficient gate usable with any quantitative contact-stability estimate; the listed average tolerances must actually be proved or checked for a candidate class. No radius follows from these conditional tolerance implications alone.

The [verifier](verify_shared.py) checks the exact multiplicity identity on 65,536 two-cohort configurations, tests (W4) against disjoint-pair chronology counts for 240 schedules including mixed and internal originals, and certifies the bound $e_2/\delta\le1277171033/2160000000<.61$ in the displayed tolerance regime. [Recorded output](shared_witness_checks.json)

### A gate allowing an arbitrary bad population

Suppose the good roots have conditional mass at least $1-\delta^2/100$, and each of them satisfies $d_{B,z}\le\delta/40$, $\sup|C_{B,z}-y|\le\delta^2/100$, and $a-C_{A,z}\le\delta/40$ at a cut with $y=\delta$. The remaining roots and their exceptional edges are unrestricted. Then $d_B\le\delta/40+b\delta^2/100$, $B_0,\Delta_B\le(1+b)\delta^2/100$ and $A_0,A_{\rm late}\le\delta/40+a\delta^2/100$. These follow by probability averaging and monotonicity, since $\delta\le.1<.48$. With $D,X_D,I_-$ as in §4, substitution in (W4) gives $e_2<.55\delta$. The error in the mixed prefactor in (W3) other than $4.3pa$ is less than $.15\delta$. Joint edges touching the bad population are already covered by the degree-incidence bound; they require no independence assumption or new per-root fee.

For example, on an exactly optimal core the [ideal-star estimates](IDEAL_ROOT_MODULUS.md) give these three good-root hypotheses whenever their combined score and aspect tolerance is at most
$$
 \min\{10^{-9}\rho^3,\ \delta/4000,\ \rho\delta^6/10^{13},
                              \ \delta^2/(4\cdot10^6)\}.
$$
Here $\rho$ is the missing-degree gap in the ideal-star lemma. This implication refers to the actual curves on which the ideal estimates hold. Transferring the gate to perturbed curves requires adding their quantitative comparison errors first.
