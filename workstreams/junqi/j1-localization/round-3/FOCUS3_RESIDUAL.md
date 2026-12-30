# M07 · Separating target variation from pivot mismatch in Focus 3

Use the [original row 3](../../e6-chain/ledger.csv), in particular
$h\in[.24007,.24013]$, $\sigma\in[.007576368,.007636368]$,
maximum degree $p\le17/32$ in either permitted orientation and
canonical holes $D\ge1/64$. For $a=\alpha_*$, $b=1-a$,
$z=ab$, $s=D_*$, $s_0=(1-4a)h+z$, let
$$
 R=V-\frac{(s_0-s)_+^2}{4z},\qquad V=h-4h^2-\sigma .
$$
**Necessary condition.** Every such original satisfies
$R>.0000195$. This improves the
[previous structural test](../refinement/FOCUS_TILT.md) $R>10^{-5}$.
It does not itself bound the score on the remaining configurations.

## The exact second projection

Argue on convergent finite realizations, taking limiting scalars
along a common subsequence. Choose prescribed sets $A$ of mass $a$
within vanishing edit of the minimum. The pivot neighborhood $N$
is independent of mass $p$ and $v=|A\cap N|$. The target need
not respect either pivot color. Suppose $R\le r=.0000195$.
Since $V\ge.0018439644>r$, put
$$
 \lambda_0=(s_0-s)/(2z)>0,\qquad
 \lambda=\int_A(f-2h)/z\ge\lambda_0 .
$$
Use the **actual** shift $\lambda$. For $d=2h-a\lambda$,
$u=2h+b\lambda$, set $Y=f-d-\lambda 1_A$. Both target-side
integrals of $Y$ vanish, and $p\ge u$ by the full maximum-degree
bound. Now
$$
 R=z(\lambda^2-\lambda_0^2)+\|Y\|_2^2 .
$$
The first term measures excess target degree above crossing mass.
Indeed $z(\lambda-\lambda_0)$ equals twice the internal original
mass on $A$. This removes the extra mean-offset error in the
previous argument.

Let $Z=1_N-(v/a)1_A-((p-v)/b)1_{A^c}$. Its squared norm is
$K=p-v^2/a-(p-v)^2/b$. The [joint projection](GRAM_RESIDUAL.md)
gives
$$
 D=p(1-p)-\int_N f
 \le p(1-p-d)-\lambda v+\sqrt{rK}.                           \tag{1}
$$
No positive denominator is needed, even for $K=0$.

## Closed arithmetic

Use the same $a_\pm,z_\pm$ as in [MULTI_PROJECTION](MULTI_PROJECTION.md).
Split the full $h$ interval into 128 equal closed slabs $[l,H]$.
On each, round the following square root down to a multiple of
$10^{-12}$ to get $k$,
$$
 \sqrt{(H-4H^2-.007636368-r)/z_+}\ \le\lambda .
$$
This uses $z\lambda^2\ge V-r$ and decreasing $h-4h^2$.
Set $u_0=2l+(1-a_+)k$, $d_0=2l-a_+k$,
$C=u_0-u_0^2/(1-a_-)$. Since $.529<u_0\le u\le p<b$,
$$
 K\le p-p^2/b+2v\le C+2v.
$$
On every slab $k^2 C>r$, so concavity gives
$\sqrt{rK}\le\sqrt{rC}+v\sqrt{r/C}\le\sqrt{rC}+\lambda v$.
Thus (1) is bounded by $u(1-u-d)+\sqrt{rC}$ since
$p(1-p-d)$ decreases above $u$.

For fixed $a,h$, the function $u(1-u-d)$ is concave in the
shift with derivative $b-(2b-a)u-bd$. At shift $k$ this is at
most $(1-a_-)-(2-3a_+)u_0-(1-a_+)d_0<0$. Thus we may reduce
the shift to $k$ first, and then lower both $u,d$ to $u_0,d_0$
in the product. The [exact check](multi_projection.py) bounds
the maximum of $u_0(1-u_0-d_0)+\sqrt{rC}$, rounding the latter
root upward at mesh $10^{-12}$, by $.015620544266<1/64$.
This contradicts even the closed lower face of the hole interval.

## Locating remaining variation

When $s_0\le s$, set the comparison shift $\lambda_0=0$.
The same residual identity holds with the signed actual $\lambda$,
though the positive lower bound used above no longer applies.
If $K>0$, another exact split is
$$
 R=z(\lambda^2-\lambda_0^2)
   +\frac{(\int_N Y)^2}{K}
   +\left\|Y-\frac{\int_N Y}{K}Z\right\|^2 .
$$
Omit the middle term and leave $Y$ unchanged for $K=0$.
The last squared norm separates further by conditioning on the
four intersection cells of the two cuts and then on any deletion
strata. Between-cell and between-stratum mean differences and
within-stratum variances are disjoint by orthogonality.
On any final cell of the pivot partition, full degree equals
opposite mass minus missing degree plus internal degree. Thus its
conditional variance is the sum of the two conditional variances
of missing and internal degrees **minus twice their covariance**.
On retained cells one can further split full degree into retained
degree and attachment degree, this time including twice the
covariance with positive sign. These are alternative decompositions
of the same term.

In particular the residual can come from mismatch or a degree
profile without a specified number of early deaths. A separate
chronological input is needed to extract a loss. The
[attachment estimate](JOINT_ATTACHMENT.md) gives such a score
bound on its explicit absolute-deviation strip of this row.
No implication from positive $R$ alone to a timing penalty is used.
The complement remains open here.
