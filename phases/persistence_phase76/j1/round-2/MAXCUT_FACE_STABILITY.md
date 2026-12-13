# J1: inverse structure at the sharp maximum-cut internal-edge scale

Use the definitions and proof of SHARP_MAXCUT_INTERNAL.md. Let \(h\to h_*\), \(0<\sigma\to0\), and suppose the maximum cut saturates the sharp scaling:
\[
\frac{I}{\sigma^{3/2}}\longrightarrow \frac{2}{3\sqrt3 h_*}.
\]
Mark vertices with at most half their possible original cross neighbors in this maximum cut. The remaining sets \(X,Y\) are independent. In unordered whole-graph units, the following is forced:

1. The retained core's one-edge-triple mass satisfies \(\sigma_C/\sigma\to1/3\). The total marked mass satisfies \(e/\sigma\to 2/(3h_*)\).
2. There is one missing core rectangle \(U\times V\) with both side masses \((1+o(1))\sqrt{\sigma/3}\), and only \(o(\sigma)\) of the core's missing area lies outside that rectangle.
3. Except for \(o(\sigma)\) of the marked mass, each marked vertex has its two ordinary neighborhoods within \(o(\sqrt\sigma)\) in symmetric-difference mass of \(U,V\), respectively. Thus this equality regime is a common almost-square witness pattern, not arbitrary independently placed rectangles.

These are consequences of saturation of the **structural maximum-cut bound**, not of a large score alone. The weighted pentagon construction in that proof shows the conclusion is nonempty.

## Recovering the equality requirements

Let \(E_+\) be the marked vertices with minority retained degree \(p\ge\sigma^{2/3}\), and let \(q\ge p\) denote their majority retained degree in this proof (not the lifetime score). Write \(e_+=|E_+|\). Original missing area \(D=O(\sigma)\) gives \(pq\le D\), hence \(q=O(\sigma^{1/3})\) on \(E_+\). For these roots the one-edge-triple integrand with two ordinary vertices is at least \(h_*-o(1)\), and the ordinary triple budget gives \(p\le(1+o(1))\sqrt{\sigma_C}\) uniformly. The complementary marked set contributes \(o(\sigma^{3/2})\) to the reassigned internal mass. Thus all steps in
\[
I\le \int_{E_+}p+o(\sigma^{3/2})
\le (1+o(1))\sqrt{\sigma_C}\,e_+ +o(\sigma^{3/2})
\le \frac{1+o(1)}{h_*}\sqrt{\sigma_C}(\sigma-\sigma_C)+o(\sigma^{3/2})
\]
must approach equality. The unique maximizing fraction for the last product is \(\sigma_C/\sigma=1/3\). Thus \(e_+=(1+o(1))\,2\sigma/(3h_*)\), and all but \(o(\sigma)\) marked vertices in \(E_+\) satisfy \(p=(1+o(1))\sqrt{\sigma_C}\) (choose the tolerance tending to zero slowly).

To bound the rest of the marked mass, the integrand \(K\) for one root in the proof of SHARP_MAXCUT_INTERNAL.md is at least
\[
c_g+(x-y)(P-Q)-(P-Q)^2
\]
with \(P,Q\) the two ordinary contact masses. Every marked vertex has both \(P,Q\le b/2\), by its marked-side degree and the single-flip condition for the maximum cut. As \(\sigma\to0\), \(x,y\to\alpha_*,1-\alpha_*\), \(c_g\to h_*\); the displayed lower is uniformly \(>.12\) for sufficiently small \(\sigma\). The \(E_+\) roots have already used \((1-o(1))(\sigma-\sigma_C)\) of the remaining one-root triple budget, so this lower forces \(e-e_+=o(\sigma)\). This proves part 1.

For any typical root from the equality step, its missing rectangle has area \(pq\ge p^2=(1-o(1))\sigma_C\). Keeping the spare term in the core count gives
\[
\sigma_C\ge pq(1-e-p-q)+(\tfrac12-2e-p-q)(D-pq).
\]
The first term is already \((1-o(1))\sigma_C\), the remaining coefficient tends to \(1/2\). Thus \(D-pq=o(\sigma)\). Also \(pq\le(1+o(1))\sigma_C\), and \(q\ge p\), so both sides have asymptotic mass \(\sqrt{\sigma/3}\). Pick one such rectangle \(U\times V\). Every other typical root's rectangle is in the same missing support and also has area \(D-o(\sigma)\). Their intersection has area \(D-o(\sigma)\) by inclusion–exclusion in the missing support (which applies to full binary holes even for a fractional kernel). An intersection of two rectangles has area equal to the product of the side intersection masses. Each side mass is asymptotic to \(\sqrt{\sigma/3}\), so each side's symmetric difference is \(o(\sqrt\sigma)\). This proves parts 2 and 3.

This is an exact description of one boundary of the middle-scale profile space. It does not identify which nonsaturating configurations can be close to the unrestricted maximum.
