# J1: inverse stability at the sharp moment-envelope face

This is a structural theorem for prefixes near **saturation of the moment upper bound on edit distance**. It is not a claim that every \(q\)-near-maximizer saturates that bound. It identifies the incidence structure in the numerically worst edit case of the previous J1 envelope.

For a triangle-free prefix let \(h\) be its unordered edge mass, \(\sigma=h-\int f^2\) its one-edge-triple mass, and \(h_*=\alpha_*(1-\alpha_*)\). Assume \(|h-h_*|+\sigma\le.0015\). Put
\[
x=\tfrac12(1-\sqrt{1-4h}),\quad S=1-\sigma/h,\quad
Y_+=\tfrac12(S+\sqrt{S^2-4h}).
\]
Fix \(.422\le s\le x\), and let \(D_s\) be actual edit distance to the spanning biclique with side mass \(s\). The sharp upper from EXACT_MOMENT_ENVELOPE.md is \(E_s=h+s(1-s)-2sY_+\). Write \(\epsilon=E_s-D_s\ge0\).

**Theorem.** There is a complete biclique plus isolates, with nonisolated side masses exactly \(h/Y_+\) and \(Y_+\), at unordered edit cost at most \(34\epsilon\) from the given prefix. If the side masses of the comparator may float, the cost is at most \(10\epsilon\). In particular, equality in the envelope forces precisely the extremal incidence structure (up to null sets). All isomorphism/alignments here are for the unordered original prefix, with no assumption on its chronology.

## The three nonnegative moment slacks

Use the maximum cut in the exact-envelope proof: smaller mass \(p\), opposite mass \(r=1-p\), internal originals of mass \(i\), crossing edge area \(H=h-i\). Write \(T\) for the top \(s\) mass of rows by crossing degree, \(U\) for the remaining rows of mass \(l=p-s\); let \(u\) be the top crossing mass and \(Y=u/s\), \(L=H-u\). The bounds in that proof are \(r\le.578\), each top row degree in \([.344,r]\), all tail row degrees \(\le Y\), \(l\le.078\), \(Y>.515\). Allow \(l=0\).

Let \(Q_T,Q_U\) be the respective degree-square integrals of these two crossing kernels, including both row and column contributions in each. Denote their column degrees by \(d_T,d_U\). The three slacks are nonnegative:
\[
A= u(s+Y)-Q_T,\quad B=L(Y+L/Y)-Q_U,\quad
C=2sL-2\int d_T d_U .
\]
As the argument in EXACT_MOMENT_ENVELOPE.md gives, the first two are the row-width and Ferrers-transpose inequalities, and the last holds since \(d_T\le s\). Recombining the blocks gives \(Q_{\rm cross}=H(Y+H/Y)-A-B-C\). Adding the internal originals increases the degree-square integral by at most \((2r+2\sqrt m)i\), where \(m\) is the original cross omission of the maximum cut. With \(m<.0061,\ H>.2439\), this is at least \(.075 i\) **less** than the corresponding change from \(H(Y+H/Y)\) to \(h(Y+h/Y)\), since that change equals \(i[Y+(h+H)/Y]\). Therefore
\[
A+B+C+.075i\ \le\ h(Y+h/Y)-\int f^2.
\]
The exact upper proof gives \(Y\ge Y_+>\sqrt h\). The \(s\)-cut consisting of \(T\) alone crosses at least \(u\), so \(Y\le Y_++\epsilon/(2s)\). The function \(Y+h/Y\) has derivative between zero and one on this interval, and \(\int f^2=h(Y_++h/Y_+)\). Thus the sum of the three slacks and the internal debit is bounded by \(h\epsilon/(2s)\).

## Recovering the two sides

For two top rows with degrees \(g,g'\), the row lemma proof bounds its gap below by
\[
 A\ge .22\iint |g-g'|+\iint[\min(g,g')-\text{weighted overlap}].
\]
Indeed the degree range has width at most .234, and \((1-.234/.422)/2>.22\). The expected symmetric difference of two independently rounded rows (or the actual symmetric difference in a binary graph) integrates to \(\iint |g-g'|+2\iint[\min(g,g')-\text{overlap}]\le A/.22\). Taking one row and rounding it (for fractional kernels one uniform threshold realizes the required marginal) gives a column set within cost \(A/(.22s)<11A\) of completion against all top rows. Adjust it to a set \(J\) of exact mass \(Y\). Since the difference between its old mass and \(Y\), multiplied by \(s\), is at most the original error, this doubles the bound at most. Thus top cost \(C_T\le22A\).

For the tail use the Ferrers rearrangement with row lengths \(g\in[0,Y]\), which preserves row moments and increases column squares. In its transpose the column-degree function is \(d(y)=|\{g\ge y\}|\) on \([0,Y]\). The width is \(l\); the row lemma gap for the transpose gives
\[
B\ \ge\ \tfrac12(1-l/Y)\iint |d(y)-d(y')|\,dy\,dy'
    \ =\ (1-l/Y)\int_U g(Y-g).
\]
The equality follows by integrating the monotone tail function; each row supplies \(2g(Y-g)\) ordered pairs of \(y,y'\) separated by its cutoff. Hence \(\int_U\min(g,Y-g)\le 2B/(Y-l)<5B\).

To use the **same** \(J\) rather than rearranged column labels, let \(M_{\rm out}=\int_{J^c}d_U\). The column cross slack yields
\[
sM_{\rm out}\le C/2+l\int_{J^c}d_T\le C/2+l C_T .
\]
Take tail rows of degree at least \(Y/2\) into the nonisolated side, and isolate the others. Completing the tail's active rows to \(J\) costs at most \(\int\min(g,Y-g)+2M_{\rm out}\): for an active row its deficit to \(J\) is \(Y-g\) plus twice its mass outside \(J\). The internal originals are all removed. The total edit is at most
\[
22A+5B+C/s+2l(22A)/s+i
\ \le\ 31(A+B+C+.075i)
\ \le\ 10\epsilon.
\]

Finally, the current column mass differs from \(Y_+\) by at most \(\epsilon/(2s)\), and the completed other side of mass \(w\) satisfies \(|wY-h|\le10\epsilon\). Since \(Y\ge.515\) and \(Y_+\ge\sqrt h>.49\), the sum of the required two mass adjustments is at most
\[
\frac{\epsilon}{2s}+\frac{10\epsilon}{Y}+
\frac{h\epsilon}{2sYY_+}<23\epsilon.
\]
The two side masses and isolate mass may be changed by relabeling at most that much vertex mass; the cost is at most the relabeled mass. This yields the stated conservative \(34\epsilon\). The proof is incidence-level, and does not rely on edit-distance closure of graphs having a prescribed finite vertex order.
