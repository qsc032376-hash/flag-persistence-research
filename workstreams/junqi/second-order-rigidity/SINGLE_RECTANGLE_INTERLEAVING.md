# How late a binary fill must remain effective

Let $a+b=1$, $a\le b$, and delete an arbitrary binary pattern of crosses of mass $D$ from an otherwise complete bipartite prefix. The estimates here use the actual missing pair mass, including for patterns that are not rectangles. For an internal event the radii are $x=\sqrt{2i}$, $y=\sqrt{2j}$, where $i,j$ are the cumulative internal edge masses in their two sides. Let $t=i+j$ be elapsed internal time. The reference full-biclique path, with the same internal side chronology, has live credit $P=(a-x)(b-y)$. A cut is called saved if at least one designated original is live which would already be dead with every missing cross filled and the same internal edges present. In finite graphs this is precisely $G_j>0$ in the exact [fill comparison](../exceptional-vertex-rigidity/SECOND_ORDER_RIGIDITY.md).

For an arbitrary suffix with last saved internal time $T$ (one may use the last fill time instead), set $c_0=\sqrt{2(a^2+b^2)}$. Then
$$
 q\le F(a)-D^2/2+\int_0^T(c_0\sqrt{t}-D)_+\,dt.                 \tag{1}
$$
Indeed the prefix and fills earn jointly at most $(ab)^2/2-D^2/2$. At an unsaved internal event the originals that are live have both ends inactive; pair capacity gives credit at most $P$. At every internal event the credit is also at most $ab-D$, while $P\ge ab-bx-ay\ge ab-c_0\sqrt t$ by Cauchy–Schwarz. The integral of $P$ over all internal events is at most the optimal full-biclique suffix reward. One can replace the interval $[0,T]$ in the error by just the union of saved-event times. On finite graphs the continuous integral bounds its right-endpoint sum with error at most $c_0/n^2$ (a nondecreasing function on a grid of step $1/n^2$); comparisons with the complete prefix and full radial path have an additional uniform $O(1/n)$ error after normalization.

In particular $T=o(D^{4/3})$ implies $q\le F(a)-D^2/2+o(D^2)$. For a violation of $q\le F(a)-D^2/4$ it is necessary that
$$
 T>\big(3/(8c_0)\big)^{2/3}D^{4/3}.
$$
Microscopically early witnesses can affect many vertices. This estimate still applies because it compares the original reward to the radial full-path capacity, charging its deficit once across the path. It imposes no restriction on ordering within either side before the last saved event.

For a fully deleted fast-side rectangle of any fixed width $0<s<a$ and sufficiently small $e$, the unrestricted optimum over all durations is exactly $F(a)-(se)^2/2-se^3/6$. For arbitrary binary holes in the same box the final term is $-\tfrac12\int_0^e r^2 d_0^\downarrow(r)\,dr$. [Exact optimum, proofs and ranges](RECTANGLE_INTERLEAVING.md) For the anchor $s=1/8$ see also the [direct charge proof](DELAYED_FILL_CHARGING.md).
