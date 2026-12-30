# M01 · A single independent attachment block

Let $A,B$ be a complete retained biclique of masses $a,b>0$,
$a+b=c=1-e$. Give an independent block of mass $e>0$ the same
original neighborhood $N\subset A$ of mass $\theta\in[0,a]$.
Interchange the names of the sides if needed. A triangle-free
original attachment to a complete biclique cannot meet both sides.
Use whole-graph units and take limits. The bound is for arbitrary
suffixes.

For $t\in[\theta,c]$ let $m_\theta(t)$ be the minimum of $x(t-x)$
at the endpoints $\max(\theta,t-b)$ and $\min(a,t)$ for $x$.
Set $m_\theta=0$ on $[0,\theta]$. Define
$$
 Z_\theta=abc-\int_0^c m_\theta(t)\,dt+
               \theta(a^2+b^2)/2,\qquad
 W_\theta=abc+(a^2-b^2)\theta/2-\theta^3/3 .
$$
Let $M_4$ be the integral of $G_4$ from [M02](TWO_TYPE_ATTACHMENT.md)
on sets with at least two external labels. This is a finite expression
in $a,b,e,\theta$. Sum over multiplicities of $N,A\setminus N,B,E$
totaling four, with the last at least two, weighting by the product
of block masses to those powers divided by the product of factorials.
Then
$$
 J-L\le M_4+\min\left\{
 e Z_\theta,\quad e W_\theta-
 \frac e2\min\{\theta^3/12, eb\theta/2\}\right\}.
$$

Indeed put retained originals first and all original spokes next.
The contacted mass on $A$ stays at least $\theta$ after the original
contacts to a root, so the contact integral in
[H16 §2](JOINT_ATTACHMENT.md) uses $m_\theta$. The extra star term
in $Z_\theta$ uses only retained suffix events. The other branch uses
the same $W$ as there, with the sides named by the attachment. For
the discount use the proof of M02 with two independent roots in
this same block and $D=N$. The loss is at least the expectation of
$$
 e(G_\theta(t_z)+G_\theta(t_w))/2+
 e^2 b\min(t_z,t_w)/2 .
$$
This counts a triple once per root and pairs with unordered weight.
The same threshold test at $\theta/2$ gives the claimed discount.
If $\theta=0$ no discount is needed. At $\theta=a$ the bound
respects the fact that the full original graph itself is a biclique.
It does not optimize the core order and the attachment independently
and assert simultaneous equality.

## Exact attachment optimum for isolates

For $\theta=0$, write $x=\min(a,b)$, $y=\max(a,b)$. Then
$$
                  \sup(J-L)=e\,xy(y+x/2)+e^2xy/2 .
$$
Only retained originals can be tested. The first term follows by
integrating the actual contact cap, the second by counting events
within $E$. No higher external classes contribute.

For attainment insert all pairs in $E$ immediately after the prefix,
then all contacts from $E$ to the larger side. In the smaller side
grow a clique by one vertex at a time, starting with a pair. As each
vertex first participates, insert all its contacts to $E$ after
finishing that expansion. No retained edge is killed prematurely,
since every contacted smaller-side vertex is already active in the
retained order. The first two batches earn $e^2xy/2+ey\,xy$.
The later contacts earn $e\int_0^x(x-t)y\,dt$ in the limit.
Finishing the order makes no further contribution to $J-L$.
This maximizes the attachment term alone. The retained order here
need not maximize $Q_C$.
