# H23 · Quantitative deletion at a global extremum

Throughout this note $C$ denotes the unrestricted asymptotic **designated**
optimum. Write $B_*\le C$ for the biclique optimum. No equality of these
numbers is assumed. The result below separates an entire class from $C$,
including nonbipartite prefixes and arbitrary external edges.

## An exclusion with a uniform gap from the global optimum

Let $W$ be a triangle-free graphon. Use an atomless pullback if needed.
Suppose one can discard a set $E$ of mass $0\le e\le .026$ so that
on the retained mass $c=1-e$ there is a bipartition with

* normalized smaller-side mass $a\in[.48,.50]$,
* relative mean crossing omission $\kappa\in[.021,.023]$,
* essential upper bounds $.34,.03$ on relative crossing omissions
  of smaller-side and larger-side vertices, respectively.

All relative omissions are measured against the **retained**
opposite side. In a tie either valid orientation suffices. In fact
the caps force independence of each side by positive common-neighbor
mass and triangle-freeness. There is no condition on internal or
incident edges of $E$ beyond triangle-freeness. Then

$$
 V_W\le C-.000005 .                                             \tag{1}
$$

This gives **CLOSED-GLOBAL** on the stated class. An upper by $C$ minus a
positive number alone cannot certify an upper below $B_*$.

### The deletion inequality

Color each label retained or discarded with an arbitrary measurable
probability depending on its vertex coordinates, using a private uniform
coordinate per label. Thus the theorem also allows fractional deletions.
By [the marked-law reduction](ZERO_DEFECT_THEOREM.md) take a maximizing
decoration for $W$. One may always raise original tags at least to the
end of the prefix, since every triple has a suffix pair. Write $q_j$
for the nonnegative symmetrized successful comparison scores involving
exactly $j$ discarded labels. Thus $\sum q_j=V_W$. Write $H,M,I$ for
the unordered original masses on retained pairs, mixed pairs and
discarded pairs, so $h=H+M+I$ and $P=M+I$.

If $U$ bounds the optimized score on the retained prefix normalized
to vertex mass one, then $q_0\le c^4U$. Indeed one can sample only from
that part, preserving each successful comparison, and any disappearing
witness can only help. Now give discarded labels weight $1+t$, with $t>0$,
retained labels weight one. Sampling with normalization $1+te$ gives

$$
 \begin{split}
 (1+te)^4 C
 &\ge\sum_{j=0}^4 (1+t)^j q_j\\
 &\ge (1+t)V_W-tc^4U+t(1+t)\Lambda(t),\\
 \Lambda(t)&=M^2/2+HI+(2+t)MI+(3+3t+t^2)I^2/2 .
 \end{split}                                                    \tag{2}
$$

For the last line keep just the disjoint **prefix** successes in the
extra coefficients $(1+t)^j-(1+t)$ for $j\ge2$. The prefix polynomial
is $(H+(1+t)M+(1+t)^2 I)^2/2$ because every two originals earn one
comparison regardless of their order. Its coefficients in powers of
$1+t$ are exact, including for correlated external neighborhoods.
The discarded-vertex count refers to four distinct sampled labels,
not a count of witnesses. No death or credit is deducted twice.
In particular $\Lambda(0)=P^2/2+hI$, improving the prefix term
$P^2/2+HI$ in [the stationary test](../../e6-joint/README.md#3-charging-exceptional-contacts)
by $PI$. Keeping $t$ positive also controls **near** maximizers.
In finite approximating sequences the same inequality holds in the
limit for any sequence of binary deletion colors, by taking a joint
marked subsequence. Overlapping labels have vanishing normalized weight.

### Exact retained score certificate

Use the continuous path upper of [H17](../round-3/FOCUS2_CLOSURE.md#chronological-certificate)
on the **retained** prefix, with its actual projected chronology.
The proof only uses the two caps, their common relative mean interval
and the side interval. Neither Focus membership nor a full-graph
minimum degree is required. Both caps are positive and below $1/2$,
and the mean upper is below both. The closed inputs to
[the integer comparison](../round-3/focus2_certificate.py) are

| $n$ | fill cells | $nk,nl$ | $10^4a$ | $10^4\kappa$ | lower loss in trillionths |
|---:|---:|---|---|---|---:|
|100|46|34, 3|4800–4850|210–230|278730366|
|100|46|34, 3|4850–5000|210–230|348873242|

For clarity, the loss is relative to $B_*$. It is bounded below by
$.2116(a_- - .432585)^2+[a_-(1-a_-)\kappa_-]^2/2$
minus the potential increment times the upper $a(1-a)$ for a
nonnegative increment and the lower for a negative one.
Here both lower aspect endpoints exceed $.432585$. This uses
[the split theorem](../../effective-local-radius/SPLIT_CURVATURE.md),
[the state inequalities](../refinement/THREE_CLOCK.md) with
[the improved strips](../round-3/CONSISTENT_CLOCKS.md) and H17's
quadratic fill nodes. The integer slopes take the maximum over
incident closed cells. Trilinear interpolation in the actual three
coordinates then bounds all continuous increasing paths, including
idle windows and simultaneous advances. The slopes include the
directed rounding allowances. There is no trajectory discretization
remainder. These are analytical dependencies, not properties
established by running the script.

Take $B_-=.04372729422144104836$, $B_+=.04372729422144104837$
and $U=B_+-.000278$. Put $t=.1$. Since $1+t-(1+te)^4>0$,

$$
 C-V_W\ge
 \frac{[1+t-(1+te)^4]B_- -t(1-e)^4U}{1+t}.
$$

The right side decreases with $e$ since $(1+te)^3B_->(1-e)^3U$.
Its value at $.026$ exceeds $.000005$. This proves (1) without
using any credit from $\Lambda$. At a global maximum taking $t$
down to zero in (2) also gives
$c^4U\ge (1-4e)C+P^2/2+hI$ for **every** such deletion.

## Application to the five-class construction and its cut neighborhood

Let $W_0$ be any realization of the stated five classes and biregular
bands, allowing weighted bands. Remove just $Y$. The retained
rectangles have side masses $.47,.508$, omissions $.00526$ in total,
at most $.17$ per row and exactly $d=.00526/.508$ per column.
Thus the normalized retained density is $.2335/.978^2$.
Keeping $X$ is essential to this particular certificate.

In fact (1) holds throughout the **closed cut-distance ball of radius
$10^{-6}$** about each $W_0$, intersected with triangle-free graphons.
Use the cut norm given by a supremum over measurable rectangles.
Choose a common pullback with discrepancy at most
$\delta=.00000101$ to allow an unattained distance infimum.
On the retained rectangle discard all rows for which the signed
increase of missing degree exceeds $.001$, measured against the
whole original column set. Discard bad columns by the transposed
test on the whole original row set. Each discarded mass is at most
$w=\delta/.001=.00101$, by testing precisely the bad set against
the opposite side. The surviving masses $x,y$ therefore satisfy

$$
 .47-w\le x\le .47,\qquad .508-w\le y\le .508 .
$$

In particular $1-x-y\le .026$ and $.48\le x/(x+y)<.5$.
Removing additional opposite endpoints cannot increase **absolute**
omissions. Thus the two relative caps are at most $.171/y<.34$
and $(d+.001)/x<.03$. On the final rectangle compare the two
graphons once, using the cut discrepancy on that rectangle.
The missing mass lies in
$$
 [.00526-(.17+d)w-\delta,\ .00526+\delta].
$$
Dividing the lower endpoint by $.47\cdot .508$ and the upper by
$(.47-w)(.508-w)$ gives strict containment in $[.021,.023]$.
This handles arbitrary changes of the external attachments and
arbitrary correlations within the masks. The neighborhood is
relative to the global optimum as in (1). For the fixed construction
[the separate all-order theorem](FIVE_CLASS_THEOREM.md) compares
directly with $B_*$.

The analytical argument uses only vertex reweighting and a restricted
upper on the induced prefix. It does not use a global zero-defect
conclusion. [The script](variation_verify.py) checks the constants,
and [the root analysis](ROOT_STATIONARITY.md) gives additional
conditions for histories outside this exclusion.
