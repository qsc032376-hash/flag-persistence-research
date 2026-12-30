# H15 · Intersecting edit, density, moments and a retained core

Work with a triangle-free limiting designated original. Put $a=\alpha_*$,
$b=1-a$, $g=ab$, $s=D_*$, $h=\int f/2$,
$\sigma=h-\int f^2$ and $V=h-4h^2-\sigma$.
Suppose $s>0$ and $V_W\ge B_*$. This is a test for a potential
competitor. It makes no assertion of existence.

## Three new exclusions

1. [A clipped pivot](PIVOT.md) gives
   $s+1.6(h-.1997)<.147588$ when $h\ge.1997$. Below that
   density every order has a strict score upper already.
2. [Greedy deletion with first-window savings](STRATA25.md) gives
   $\sigma>s^2/4$. At $h\ge.1997$ the complementary closed
   region has loss at least $.003s^2$. The test includes a
   nonbipartite example beyond $.22s^2$.
3. [The edit-dependent degree residual](TILT.md) satisfies
   $R_\lambda>E$ for all $\lambda\in[0,\Lambda]$ in each row
   with $H\le h$. In particular $V>.00000325$ at $h\ge.24$
   and $V>.00000580$ at $h\ge.245$. The joint test excludes
   a realized box with $V>.000098$, far beyond these direct
   variance tests. The uniform score upper on all ten regions
   is $.043675$. [The Focus refinement](FOCUS_TILT.md) also
   applies in its stated density and triple interval.

Use the previous [cover](../continuation/COVER.md) as well. In
particular
$$
 .1997<h<.24925,\quad
 \max(10^{-3412},s^2/4)<\sigma<31/800,\qquad V>5\cdot10^{-9}.
$$
The entry strip here inherits the analytical inputs listed in
[ENTRY](../continuation/ENTRY.md). See [boundary audit](boundary_audit.md).
These implications use the actual minimum over spanning cuts of
specified size including fractional labels.

## Joint restrictions on a single staged peeling

Use [the decreasing cutoffs](CORE_OPTIMIZATION.md) on finite
realizations and take a subsequence on which its terminal mass
$r$ and both side masses $p\le q$, in whole-space units, converge.
Write $e=1-r$ and let $L(r)$ be the accumulated deletion integral.
Then $r\ge\sqrt{152106156168203/495000000000000}>.55433$,
$p+q=r$, $p\ge10r/29$ and with $U=h-L(r)$
$$
\begin{aligned}
 & 0<U\le pq,\qquad L(r)\le (2/11)(1-r^2),\\
 & V\ge (U-2hp)_+^2/p+(U-2hq)_+^2/q,\\
 & s\le h+g-2U\min(1,a/p,b/q).                         \tag{1}
\end{aligned}
$$
Every deletion charges only incident edges still remaining.
Consequently at least $U$ survives and contributes equally to
the two full-degree sums. Apply Cauchy on each retained class
separately. If both fit in the target, extend them using the
outside labels. If $p>a$, take a uniform fraction $a/p$ of that
side, with the entire other side opposite. If $q>b$ use fraction
$b/q$ there. At most one side can overflow. These fractional
constructions count only retained crossing edges. In the fitting
case, for $e>0$ put $w=(a-p)/e$. Uniformly splitting the outside
labels gives the extra crossing lower $\min(w,1-w)(h-U)$
on top of $U$. Indeed, with actual retained mass of edges $H_c$,
each other edge crosses with probability at least $\min(w,1-w)$,
including the outside-outside probability $2w(1-w)$, and
$H_c+\min(w,1-w)(h-H_c)$ increases in $H_c$.

For every $0<t\le e$ and every $\lambda\ge0$ there is also
the continuum of necessary inequalities
$$
 V-\lambda[(1-4a)h+g-s]+\lambda^2g
 \ \ge\ \frac{t}{1-t}
 [2h-\lambda a-4/11-(1/4-2/11)t]_+^2 .                       \tag{2}
$$
Apply [TILT (1)](TILT.md) to an initial segment of the **same**
peeling. Approximate $t$ from available lengths, including at
$t=e$. No assumption that the prescribed cut respects the core
colors enters (2). Conversely (1) uses feasible target extensions,
without charging the outside contacts a second time. These are
simultaneous restrictions, not additive losses. The larger
[anchored extension](EXTENSION.md) need not satisfy the original
deletion budget with its new size substituted for $r$.

## Exact outer ledger

Run [joint_moment_edit.py](joint_moment_edit.py) to compare every
row of [remaining_boxes.csv](remaining_boxes.csv). The complete
partition starts with $17\times14=238$ closed $(s,h)$ slabs,
covering $[0,.152176]\times[.1997,.24925]$. Use the strict
restrictions above at every point, even on shared faces.
Of these slabs 81 violate the pivot upper throughout, and another
20 violate $s\ge|g-h|$ throughout. These are structural exclusions
under the density restriction. The remaining 137 slabs give 710
outer boxes after slicing in $\sigma$. They are a cover of the
unresolved region, with no claim that each box has realizations
or that its whole interior is unresolved.

Specifically, on $[l,u]\times[L,U]$ put
$a_-=.43258404247009$, $a_+=.43258404247010$,
$g_\pm=a_\pm(1-a_\pm)$, $\delta=(1-4a_+)U+g_--u$.
Then $s_0-s\ge\delta$ in TILT. The lower bound on $\sigma$ is
strict at $\max(10^{-3412},l^2/4)$ and is further raised by
[the moment strip](../residual/moments/README.md) at $U$ when
$U\le.2245$, using the decreasing product there. The global
E6 gate $10^{-3704}$ stays positive in exact arithmetic and is
already covered through the entry strip.

For every active row of TILT,
$V>E+\max_{0\le\lambda\le\Lambda}(\lambda\delta-\lambda^2g_+)$.
Use the clipped stationary point. Take also $V>5\cdot10^{-9}$
and $V\ge\delta_+^2/(4g_+)$ by nonnegativity of the residual.
Convert these to weak upper bounds on $\sigma$ using
$h-4h^2\le L-4L^2$. Intersect with $\sigma\le u$ by the
[triple edit inequality](../LOCALIZATION.md) and the high-defect
ceiling. The optional [low-S](../low-S/README.md) test uses
$L\ge.24$, $(1-\sigma_{\rm lo}/U)^2\le4L$ before applying
$s\le U+g_+-a_-(1-\sigma_{\rm hi}/L)$. Each input interval
for $\sigma$ is split at the internal points $L-4L^2-v$ for
$v=.01,.003,.001,.0003,.0001,.00003,.00001,.000003,.000001$.
The lower endpoint is open, the upper closed. Use the separate
strict analytical restrictions above where a weak outer bound
includes a forbidden endpoint.

In each box the first retention column uses $.55433$ and the
downward millionth square root from $h\le r^2/4+(2/11)(1-r^2)$.
For the second, upper bound the left of (2) by
$L-4L^2-\sigma_{\rm lo}-\lambda\delta+\lambda^2g_+$
and lower bound the right with $L,a_+$. At any tested $t$
where the lower exceeds the upper, $e<t$. Thus $r>1-t$.
The script uses the listed rational test values only to obtain
necessary bounds, with **no** inference between tested values
of $t$ or $\lambda$. This raises the retention floor in 310 boxes.
The CSV does not enforce the remaining continuous constraints
of (1)–(2), cut-dependent gates, or chronology feasibility.
The counts here concern this new projection only. They cannot
be subtracted from the number of E6 chart rows.
