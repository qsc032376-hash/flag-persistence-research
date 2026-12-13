# A linear comparison on every cut

This estimate uses the loss for the interleaving on a **shortened path**. Its error is linear in the number of missing pairs, uniformly up to empty parts. A linear order of error really can be needed on a prescribed cut, even on the unique nearest cut. See the [connected examples](../global-structural-theory/ADAPTIVE_COMPARISON.md).

## Finite theorem

Use vertex mass $1/n$ and unordered pair mass $1/n^2$. On any cut of masses $a,b=1-a$, let $i$ be the internal original mass, $D$ the missing cross mass and $c=ab-D$. For every triangle-free designated prefix, with *any* order of completion,
$$
 \frac{Q_H(\pi)}{n^4}
 \le F(\min(a,b))+\frac i2-\frac{D^2}2
       +\frac{79}{6}(a^2+b^2)D+\frac{c}{2n^2}.                       \tag{1}
$$
Here $F$ is the [optimal complete-bipartite profile](../BIPARTITE_OPTIMUM.md). This estimate concerns the actual designated lifetime, without any assumption that a missing pair closes a triangle. All ensuing asymptotic upper bounds apply to marked limits by sampling. For Betti persistence the applicable limit is that of the **free graph**, as in [reverse transfer](../REVERSE_TRANSFER.md).

**Proof.** Removing the $in^2$ internal originals, replaying the suffix and appending the removed pairs costs at most $i/2$. In counting ordered (original, event) pairs one can lose at most all the events for each removed original and the old prefix events at removed edges for retained originals. More precisely, for $m$ original edges and $j$ removed, the loss through the prefix is $mj-j(j-1)/2$, and at subsequent events at most $j(\binom n2-m)$, since retained survivals persist. An empty part now gives the claim immediately. Assume $ab>0$.

The crossing prefix and all cross fills earn at most
$$
 c^2/2+c/(2n^2)+cD=(ab)^2/2-D^2/2+c/(2n^2).
$$
Consider only internal slots, using absolute radii $x,y$ with $x^2/2,y^2/2$ the respective masses inserted. For an $A$ slot the post-event live mass $\ell$ satisfies
$$
 \ell\le (a-x)(b-y)+2aD/x+\min\{(a-x)y,2bD/y\}.                     \tag{2}
$$
The minimum is zero for $y=0$. Indeed set $w=\min(1,2g/x)$ at an $A$ vertex of internal degree $g$ in mass units. Its integral $m$ on $A$ satisfies $m\ge x$. If mass $k$ has weight one then
$x^2/2\le k^2/2+(m-k)x/2\le\max(m^2,mx)/2$
by counting internal edges then using convexity in $k$. The sum of endpoint weights over live pairs is at most $2aD/x$ on this side, since all internal neighbors at the weighted endpoint must be missing across from the other endpoint. The other side works in the same way. Removing both weights by $1\le w+w'+(1-w)(1-w')$ gives one alternative in (2), and using only the first gives the other. This is the [two-weight bound](../asymptotic-rigidity/ASYMPTOTIC_RIGIDITY.md). Holding the post-event reward constant throughout the slot of length $1/n^2$ makes (2) valid at every intermediate radius, since both alternatives decrease in $x$. The analogous convention holds on $B$.

Define
$$
 u_0=\frac{3b^2}{16a},\qquad \kappa_B=\frac{2bD}{u_0},\qquad
 v_0=\frac{3a^2}{16b},\qquad \kappa_A=\frac{2aD}{v_0}.
$$
Skip the first $\kappa_A,\kappa_B$ units of the respective internal clocks, or all if insufficient. This costs at most $ab(\kappa_A+\kappa_B)=32(a^2+b^2)D/3$, even with partial slots. On the retained path use
$$
 X=\sqrt{(x^2-2\kappa_A)_+},\qquad Y=\sqrt{(y^2-2\kappa_B)_+}.
$$
The clock increments on retained slots are $X\,dX=x\,dx$ and $Y\,dY=y\,dy$. Append increasing moves to $(a,b)$ with nonnegative reference reward. Compare with the integral of $(a-X)(b-Y)$ on this whole path.

Here is the precise allowance for loss from interleaving. Write $G_a(X)=3a^2/16$ up to $3a/4$, then $X(a-X)$, and likewise for $b$. For a pair of ranks $(X,Y)$ the reference integral earns $X(a-X)$ if $X$ precedes $Y$, and $Y(b-Y)$ otherwise, by Fubini. Replacing each by its $G$ increases the integral since every initial segment gains a nonnegative amount, with primitive $X(3a/4-X)_+^2/3$ on the first side. The integral of $\max(G_a,G_b)$ plus $(ab)^2/2$ equals $F(\min(a,b))$ by the [pooled path identity](../second-order-rigidity/CORE_ORDER_STABILITY.md), also for equal aspects by continuity or taking whole tied pools in either order. Thus the unused allowance includes the integral of $[G_b-G_a]_+$ on pairs with $X$ first, plus $[G_a-G_b]_+$ on pairs with $Y$ first. This includes pairs involving appended ranks.

On retained $A$ moves the own error $2aD/x$ integrates to at most $2a^2D$. Put $u=a-X$. After replacing $a-x$ by $u$ in both alternatives of (2), the remaining excess over the reference is at most
$$
 \min\{uY,\ 2bD/y-u(y-Y)\}.
$$
If $Y=0$ use the first bound. Otherwise $y-Y\ge\kappa_B/y$, so for $u\ge u_0$ there is no positive excess. For $0\le u<u_0$ set $z=3b(1-u/u_0)/4$.

* If $Y\ge z$, the second bound is at most $2bD(1-u/u_0)/y\le8D/3$. The retained clock with $u<u_0$ has length at most $a u_0$, costing at most $b^2D/2$.
* If $Y<z$, then $G_a(X)\le au$ on both branches. For this $dX$, all opposite ranks from $Y$ to $3b/4$ come later. Their unused allowance per $dX$ is at least
$$
 (3b/4-Y)(3b^2/16-au)\ \ge\ auY\ \ge\ XuY .
$$
The first inequality is exactly $Y\le z$. This pays the first bound in the **correct clock** $X\,dX$.

On retained $B$ moves the same argument interchanges sides. Only pairs with $Y$ first can be spent there. Hence no rank pair pays twice, and all charges are bounded even when a shifted radius stays zero. Summing gives $32/3+2+1/2=79/6$. This proves (1).

## A cut-free band and the released variance box

Let $h$ be the original mass, $\delta=1/4-h$, $\sigma$ the unordered one-edge triple density, $Q=\mathbb E f^2=h-\sigma$ and $V=Q-4h^2$, with $f$ the normalized original degree. Put $\gamma=1/2-\alpha_*$. In the limit
$$
 q\le B_*-\frac15(\sqrt{\delta-\sigma}-\gamma)^2
             +\frac{161}{6}\sigma-2\sigma^2.                         \tag{3}
$$
At finite order add $1/(8n^2)$. Indeed apply (1) to the neighborhood cut of a uniform vertex. Its independent side has mass $f$. The expected crossing mass is $Q$ by counting length-two walks, so $\mathbb E i=\sigma$ and $\mathbb E D=\mathbb E f(1-f)-Q=2\sigma$. Use $a^2+b^2\le1$, $\mathbb E D^2\ge4\sigma^2$, and the [global curvature inequality](../effective-local-radius/SPLIT_CURVATURE.md). The root-mean-square of $|f-1/2|$ is $\sqrt{\delta-\sigma}$, so the reverse triangle inequality in $L^2$ gives (3). This uses one common score on all cuts. It makes no hypothesis on a chosen LX partition.

Consequently at score at least $B_*$ the global residual satisfies
$$
 (\sqrt{1/4-h-\sigma}-\gamma)^2\le(805/6)\sigma-10\sigma^2.            \tag{4}
$$
There is also an inverse estimate in **actual prescribed-size edit distance**. A neighborhood cut of cost at most $3\sigma$ exists by averaging. Applying (1) on that cut and moving enough vertices to correct its aspect gives
$$
 D_*\le 3\sigma+\sqrt{5(B_*-q+79\sigma/2)}.
$$
Thus at fixed distance $\rho\in(0,1/2]$ or more, $\sigma\le\rho^2/1000$ implies $q\le B_*-\rho^2/10$ by direct substitution. This replaces the cubic cutoff in the earlier [far-set reduction](../second-order-rigidity/GLOBAL_EXCLUSION_BRIDGE.md) by a quadratic one. All these tests allow exceptional originals.

**Strict exclusion.** Throughout $.19707\le h\le .19713,\ V\ge .04167636$, (3) alone gives a strict loss. Indeed $\sigma\le .0000473004$, $\sqrt{\delta-\sigma}>.229$, and $\gamma<.068$, so $B_*-q>.0038$. The stronger independent [cut certificate](../e5-cut/README.md) gives $ab\le .198$, $a^2+b^2<.61$, $D<.000178$, $i<.00000069$. The reference integral is at most the sum of the two unlimited-opposite integrals $ab(a^2+b^2)/6$, so $F\le ab(1+ab)/6$. Inserting this into (1) gives $q<.0411$. Both bounds hold **after releasing all split, internal, support and suffix restrictions**.

Finally, the neighborhood of a maximum-degree vertex of mass $p$ gives $i\le p(1-p)-h$ by the degree sum on its complement. With $s=|p-1/2|$, this means $i\le\delta-s^2$ and $D\le2(\delta-s^2)$. For $\delta\le.000065$, (1) gives
$$
 q-B_*\le-(\gamma-s)^2/5+13.68(\delta-s^2)<0 ,
$$
where the last bound follows by completing the square. Thus any competitor has $h<.249935$. Numerical implications are replayed with rational endpoints in [verify.py](verify.py).
