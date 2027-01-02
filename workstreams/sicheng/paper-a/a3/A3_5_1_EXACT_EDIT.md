# Paper A · A3.5.1 · Exact edit of the biclique with isolates

Sicheng workstream · [A3.1](A3_1_DEPENDENCIES.md) · Geometry of the sharp family

We rederive [the sharp family's edit, equation (2)](../../../junqi/low-degree-attachment-rigidity/SHARP_LOCAL_MODULUS.md)
by computing the excess edit of **every** competing cut. This also
identifies all minimizing cuts and quantifies the penalty for mixing
the classes. No score estimate or assumption about the suffix is used.

## The cut problem

Throughout this note $a,b,r$ are whole-graph masses, with no core rescaling.
Let $A,B,Z$ partition an atomless vertex space into these masses with
$a+b+r=1$ and $0<k\le a\le b$. The prefix $W$ has exactly the edges
between $A$ and $B$. The set $Z$ consists of isolates. For a measurable
target side $U$ of mass $k$, let $K_U$ be the complete cut and write
$$
E(U)=\tfrac12\int |W-K_U|,\qquad
D_k(W)=\inf_{\mu(U)=k} E(U).
$$
This uses [A1's unordered edit units](../a1/A1_6.md). Put
$x=\mu(U\cap A)$, $y=\mu(U\cap B)$, $z=\mu(U\cap Z)$.
Then $x+y+z=k$. These coordinates also describe any cut on a common
atomless extension, using the pulled-back classes. Conversely all
triples satisfying the mass constraints can be realized by splitting
the three classes.

**Lemma.** The minimum and the excess over the minimum are
$$
D_k(W)=ab+k(1-k)-2kb, \tag{1}
$$
$$
E(U)-D_k(W)=2bz+2(b-a)y+4xy. \tag{2}
$$

**Proof.** The overlap of the two edge sets, counted once per unordered
pair, has mass $x(b-y)+y(a-x)$. Hence
$$
\begin{aligned}
E(U)&=ab+k(1-k)-2[x(b-y)+y(a-x)]\\
&=ab+k(1-k)-2kb+2bz+2(b-a)y+4xy.
\end{aligned}
$$
The last three terms are nonnegative. A subset of mass $k$ in $A$
exists and makes each zero. This proves both assertions. $\square$

For $a<b$ the minimizers are exactly the sets of mass $k$ contained
in $A$ up to null sets. When $k<a$ there are many such subsets. If $a=b$, one may instead take any such subset
of $B$, but mixing the two sides still costs $4xy$ when $z=0$.

For $a<b$ let $\mathcal M$ denote the minimizing cuts. An arbitrary
$U$ can be repaired by replacing the $y+z$ mass outside $A$ with an
equal mass in $A\setminus U$, possible because $a\ge k$. Every repair
must remove at least that much mass. Therefore
$$
E(U)-D_k(W)\ \ge\ (b-a)\inf_{U_0\in\mathcal M}\mu(U\triangle U_0)
=2(b-a)(y+z). \tag{3}
$$
This coefficient is attained when $U$ lies entirely in $B$.

## Specialization to A3

Take $k=\alpha_*\in(0,1/2)$, $a=k+h$, $b=1-k-h-r$,
$h,r\ge0$ and $2h+r\le1-2k$. In a minimizing cut inside $A$, delete
the edges between $A\setminus U$ and $B$ and add those from $U$ to
$(A\setminus U)\cup Z$. These operations cost $hb$ and $k(h+r)$.
Thus (1) gives the exact identity
$$
\boxed{D_*(W)=h+kr-h^2-hr.} \tag{4}
$$
For $h=0$ this gives $kr$, and for $r=0$ it gives $h(1-h)$.
In particular the edit is strictly positive whenever $h>0$ in this range.

Fix $K=-F''(k)>0$ as in A3.1. Along the proposed family $r=Kh/k$,
the strict inequality $b>a$ holds for
$$
0<h<h_0=\frac{1-2k}{2+K/k}.
$$
For such $h$,
$$
D_*(W_h)=(1+K)h-(1+K/k)h^2,\qquad
\lim_{h\downarrow0}\frac{D_*(W_h)^2}{h^2}=(1+K)^2. \tag{5}
$$
At $h=h_0$ the equal-side case of the lemma applies. The condition on
$h$ here concerns the cut geometry only. It gives no radius for a
persistence inequality.

**Handoff.** Equation (5) supplies the denominator for A3.5. The next
step must construct a legal history through the original prefix and
bound its lost credits. Pairs added to fill $A\times Z$ remain suffix
pairs. The argument above does not promote them to designated edges.

## Finite check

Run `python3 -BS workstreams/sicheng/paper-a/a3/verify_a3_5_1.py`.
[The checker](verify_a3_5_1.py) directly compares edge sets for all target
subsets for every integer split $1\le k\le a\le b$, $a+b\le n$, $2\le n\le12$.
It tests equality and ties and
checks the algebra with rational inputs. It does not use the continuous
minimization formula as its oracle for the finite minimum.
