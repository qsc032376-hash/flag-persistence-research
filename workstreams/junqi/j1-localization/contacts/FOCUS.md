# Actual edit and applications on the three E6 rows

Use either hypothesis of [the contact theorem](CONTACT.md).
In particular $.42\le a\le.5$, $z=a(1-a)$ and $0\le D\le .025$.
All results concern every order. The mixed support hypothesis is
on the limiting kernel, not on an empirical graph with arbitrarily
filled-in zeros. Put $u=|a-\alpha_*|$ and $k_0=.2116$.
The [global split loss](../../effective-local-radius/SPLIT_CURVATURE.md)
gives
$$
 B_*-q\ge k_0u^2+D^2/2.                                        \tag{1}
$$
For the actual prescribed-size edit $s=D_*$, changing the given
cut on $u$ mass costs at most $u$, since only pairs across the
moved set can change. Thus $s\le u+D$, and completing a square
in (1) gives $B_*-q\ge k_0s^2/(1+2k_0)\ge.148s^2$.
This comparison uses an upper bound on the minimum edit. It does
not identify that minimum with a planted discrepancy.

### Arbitrary removed labels

Suppose either theorem applies on an induced part of mass $c=1-e$,
with $a,D,u$ now measured **after** renormalization. All edges
touching removed labels and all their insertion positions remain
unrestricted subject to the prefix rules. Then
$$
 B_*-q\ge c^4(k_0u^2+D^2/2)-(1-c^4)(1/12-B_*).                 \tag{2}
$$
Indeed the induced order on retained labels keeps every successful
comparison involving only those labels. On four distinct labels
at most two comparisons of disjoint edges score. Otherwise one
credited original from each matching gives three intersecting
edges forming a star by triangle-freeness. The earliest leaf pair
kills the other two spokes before their comparisons. There are
at most $(1-c^4)/24$ four-sets involving a removed label in the
limiting normalization. This proves (2), either by sampling a
marked limit including the vertex colors, or directly on finite
sequences. For the finite direct-cap case the upper on $q_n$
needs only an additional $1/(8n^2)$ as in
[the exact deletion count](../../e6-chain/tail/README.md#allowing-arbitrary-deleted-vertices).
For marked sampling, a retained comparison with credit in the
original law succeeds on the induced sample and the retained
prefix converges to the normalized restriction. The disjoint
comparisons concentrate by the overlap variance bound of
[Theorem 1](../../asymptotic-rigidity/GRAPH_LIMIT_REDUCTION.md).
An induced sample's optimal score hence has limiting upper at
most the restricted envelope. This argument does not require
the original birth law to be uniform conditional on retention.

If $e\le D^2$, then $c\ge1-.025^2$, $1-c^4\le4e$.
Thus the right side of (2) is at least $.21u^2+.34D^2$.
A cut on the retained part can be adjusted to its own target,
then extended by putting $\alpha_* e$ of the deleted labels on
the smaller side. Discrepancies on pairs touching them cost at
most $e$. Therefore
$$
 s\le c^2(u+D)+e\le u+1.025D,\qquad B_*-q\ge.127s^2.
$$
Use the exact weighted square constant
$.21\cdot.34/(.34+.21\cdot1.025^2)$. These edit statements
allow fractional cuts on atomless extensions. Finite integral
cuts rounded at the target require the usual $1/n$ edit allowance.

### An all-order test independent of the pivot

In every focused row $h\le h_+=.24013$. Assume the retained part
satisfies the hypotheses and $e\le e_0$. Put $c_0=1-e_0$ and
$g(a)=a(1-a)$. Then
$$
 D+.16u\ge d_0=g(.432584)-h_+/c_0^2,
$$
since the retained density is at most $h_+/c_0^2$ and $|g'|\le.16$
in this aspect range. The [split certificate](../../effective-local-radius/curvature_certificate.json)
encloses $\alpha_*$ between .432584 and .432585. In both rows
below $d_0>0$. Apply the weighted square bound to (2) to get
$$
 q\le B_*-c_0^4\,\frac{k_0d_0^2}{2k_0+.16^2}
                +(1-c_0^4)(1/12-B_*).
$$

| $e_0$ | Rational upper used | Strict slack against $B_-$ exceeds |
|---|---:|---:|
| 0 | .043713925 | .000013369 |
| .00008 | .043726794 | .000000500 |

[focus.py](focus.py) checks both endpoints using outward bounds
on $B_*$. No time discretization error is involved. These are
subregions of each row, with an existential qualifying cut. The
canonical pivot cut need not be the qualifying cut.

### Nonempty mixed-support regions on all three rows

Each example has $h=.2401$. Take row and column masses $a,b=1-a$
and split them into relative masses
$$
 r=(l,t,1-l-t),\qquad s'=(t,.04-t,.96).
$$
In these blocks the original cross kernel and its parameter are
$$
 G=\begin{pmatrix}
 1&1&1\\0&0&.15\\.15&1-v&1-v
 \end{pmatrix},\qquad
 v=\frac{1-h/z-.85[1-l-(1-l-t)(1-t)]-.15t(.04)}
           {(1-l-t)(1-t)} .
$$
There are no internal originals. The support holes have mass
$.04t$ in cross units and maximum relative degree $.04$.
Weighted omissions inside the support have mean
$1-h/z-.04t\in(.02,.05)$. On **each** side some positive
mass of vertices misses more than $.84$ of the opposite mass
in weighted degree. Thus the direct cap fails. Each zero
rectangle is genuine, so replacing the support by the full
crossing rectangle would also change the problem.

| Focused indices | $a$ | $l$ | $t$ | Upper on $V_G$ |
|---|---:|---:|---:|---:|
| 14 17 0 0 0 0 0 | .464 | .01 | .004248 | .043480958572 |
| 15 16 0 0 0 0 0 | .490 | 0 | .010894 | .042981085707 |
| 15 16 0 0 1 0 0 | .461 | 0 | .002951 | .043520880955 |

The last column uses the mixed cubic with factor $.9993$, the
split loss and $\alpha_*<.432585$, rounding up at $10^{-12}$.
For the chart let $R=Gs'$, $C=G^\top r$, so the two degree
vectors are $bR,aC$. Thus
$$
 \sigma=h-z\left(b\sum_i r_iR_i^2+a\sum_j s'_j C_j^2\right).
$$
The maximum is in row $i=1$ if $l>0$, otherwise row $3$, omitting
zero-mass classes. For a pivot in this class put $p=bR_i$.
The complement of its neighborhood has internal original mass
$I=z\sum_j s'_j(1-G_{ij})C_j$. Use $p(1-p)+I-h$ for the chart
hole coordinate. The two sorted masses are $p,1-p$, and the
last two coordinates are zero by the
[canonical convention](../../e6-final/domain/README.md).
The script checks strict membership in both mass intervals, the
density and triple bands and the pivot hole interval.

For a finite realization take proportional class sizes and
sample cross pairs independently with these probabilities.
The class-specific degrees and neighborhood proportions at
all vertices converge uniformly to the displayed values by
Hoeffding and a union bound. Since the maximizing type is strict,
this also holds for any maximum-degree pivot. Summing column degrees
outside its neighborhood gives $I$ as stated, with no independence
assumption on pivot selection. The kernels converge in cut distance
by the same concentration on rectangles (exponent of order $n^2$
for fixed tolerance, at most $4^n$ vertex rectangles). Thus these
are genuine limiting prefixes. The strict inequalities persist on
small parameter neighborhoods with the same support pattern and
the same nonempty classes. The bounds apply to every approaching
sequence by the marked theorem. This does not cover every graph
projecting to any one of the three cells.
