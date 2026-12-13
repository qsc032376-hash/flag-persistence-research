# A persistence gap near the smallest feasible split

**Theorem.** Let $H$ be any finite triangle-free prefix with $h\ge .24007$ and $\sigma\ge .007576368$. Suppose **some maximum cut** has smaller side mass $a\le .454111$. For the designated-original lifetime score, over all suffix orders,
$$
                  Q^*(H)/n^4 \le B_*- .000005 + 1/(8n^2).           \tag{1}
$$
No maximum missing degree or bipartiteness assumption is imposed. This covers the full focused moment rectangle for the indicated splits. The [graph estimate](README.md) forces $a>.454100787$ and gives finite examples at $a=.454101$. Splits above $.454111$ require other estimates.

We use the graph estimate and the **cut** row of the [weighted internal score bound](../e5-cap/CAP.md). The latter is applied to a repaired order with its actual side weights. This argument needs no optimality of the aspect or stationary variation of the order.

## 1. How much degree variance is left?

Fix the cut. Use $b=1-a$, $P=ab$, $I$ for internal-original mass, $c=h-I$ for crossing-original mass, and $D_0=P-c$. Write $m_Z$ for the mean of $f=\deg_H/n$ on side $Z$. Define
$$
 R=V-\frac{h^2(b-a)^2}{P}=h-\sigma-\frac{h^2}P,\qquad
 S=\sum_{Z=A,B}\int_Z(f-m_Z)^2.
$$
The first-row bound (1) in the [maximum-cut proof](README.md) gives $R\ge .30 I$. The exact side variance (2) there also gives $R\ge S-.195I$ by discarding the nonnegative square in $I_A-I_B$ and using $2h(b-a)/P<.195$.

Put $P_+=.454111(1-.454111)$. The expression $h-\sigma-h^2/P$ decreases with $h$ here and increases with $P$. It is negative at $h=.24013$, $P=P_+$ and the smallest allowed $\sigma$. Therefore
$$
 h<.24013,\quad R<.00000088,\quad I<.000003,\quad D_0<.00783 .
$$

## 2. Controlling the exceptional vertices

Write $c_v,j_v$ for the crossing and internal original degrees of a vertex, in units $1/n$. On a side of mass $z$ let $w=1-z$. Mark all vertices missing **more than** $.15w$ cross neighbors and write $r$ for their total mass. Let $E$ consist of the vertices with $c_v\le w/2$, with mass $e$. Then $E$ is contained in the marked set. Every internal edge touches $E$.

By maximum-cut stability $j_v\le c_v$ and by the missing neighborhood rectangle $j_v c_v\le D_0$. Consequently $j_v<.089$, $I\le .089e$, and, on $E$,
$$
 f(v)\le w/2+2D_0/w.
$$
Indeed if $c_v\le\sqrt{D_0}$ use $f(v)\le2\sqrt{D_0}<w/2$. Otherwise $c_v+D_0/c_v$ increases up to $w/2$ in the crossing-degree variable. Since $m_Z\ge (h-I)/z$, on $E$ the difference $m_Z-f(v)$ exceeds $.17$. This uses the two ranges $z\in[.454,.455]$ and $z\in[.545,.546]$ separately. It follows that $.17^2 e\le S\le R+.195 I$, so $e<.00006$.

At a marked vertex outside $E$, all internal neighbors belong to $E$. Use $j_v\le e$ and $m_Z\ge w-D_0/z$ to obtain
$$
 m_Z-f(v)>.15w-D_0/z-e>.053 .
$$
Combining the two disjoint populations now gives
$$
 R\ge .053^2(r-e)+(.17^2-.195\cdot .089)e
   \ge .053^2\left(r+\frac{I}{2\cdot .232}\right).                 \tag{2}
$$
The last comparison uses $I\le .089e$. In particular $r<.000314$.

## 3. A finite order comparison

Sort the original prefix so crossing originals come first. Its total and all its suffix states are unchanged by triangle-freeness. Designate just the crossing originals, leaving internal originals in the order as suffix events. This loses at most $I/2$ of the normalized score, since each removed original had at most $\binom n2$ credits.

From this bipartite prefix $C$, form $C'$ by filling all original cross holes incident to marked vertices. Move these fills to the end of the prefix, and postpone to the very end of the order every internal event touching a marked vertex. Preserve the relative order of all other suffix events. Each moved fill previously earned at most $c$ in live mass, covered by its prefix reward in the new order.

At retained suffix events, a previously surviving crossing original with both ends unmarked still survives. A new triangle on it would require a newly promoted cross pair. Its marked endpoint would be the third vertex, so its other witness edge would be a postponed internal event. Hence only originals incident to marked vertices can lose credits at the retained events.

Let $r_A,r_B$ be the marked masses on the two sides. The postponed events have total mass at most $a r_A+b r_B$ and previously earned at most $c$ per unit mass. The affected originals have mass at most $.85(b r_A+a r_B)$, and the old suffix length in normalized units is at most $1/2-c$. Thus the additional loss is at most
$$
 c(a r_A+b r_B)+.85(1/2-c)(b r_A+a r_B)\le .232r .
$$
Here $.240<c<.24013$, and each coefficient is at most $.24013\cdot .546+.85\cdot .26\cdot .454$. By (2) the two repairs together cost at most $.232R/.053^2$.

## 4. Applying the weighted score bound

Every vertex of $C'$ misses at most $.15$ of its opposite side. Its mean cross omission fraction $d$ satisfies
$$
 .030<1-\frac{.24013+.546r}{.454\cdot .546}\le d
 \le 1-\frac{.24007-.000003}{P_+}<.032 .
$$
Moreover $a/b<.83201$ and $b/a<1.20216$. With normalized live crossing mass $\ell$, normalized internal radii $x,y$, and fill clock $s$ in units of $Pn^2$ pairs, the **cut** row bounds
$$
 \int\ell\left(\frac ab x\,dx+\frac ba y\,dy\right)
      -\int(1-d-\ell)\,ds\ \le\ .21075825
$$
at leading order. The recorded [numerator and denominator](../e5-cap/replay.log) are needed here. Using just the looser target of that computation would give a smaller gap. Multiplying by $P^2$ restores the original time and live-mass units. The prefix and fills at full prefix credit add $P^2(1-d^2)/2$, with the fill debit already subtracted in the display. Therefore the repaired leading upper plus both losses is bounded by
$$
 P_+^2\left(\frac{1-.030^2}{2}+.21075825\right)
       +\frac{.232\cdot .00000088}{.053^2}
 <.04372729422-.000005<B_*-.000005.
$$
The last inequality uses the [restricted benchmark](../BIPARTITE_OPTIMUM.md).

For the finite correction, blow up each vertex of the **repaired** order into $k$ independent clones, insert the corresponding $k^2$ pairs as a block for every old event, and append within-clone pairs last. All repaired fractions are unchanged. A credit with distinct event and original pairs lifts $k^4$ times, since an earlier witnessing triangle would project to one by that event in the old order. Credits at the original's own insertion lift at least $k^2(k^2+1)/2$ times. Their normalized loss as $k\to\infty$ is at most $e(C')/(2n^4)\le1/(8n^2)$. Applying the leading upper and then the finite repair comparisons proves (1).

## Replay

Run the [maximum-cut verifier](verify.py) and the [weighted cap verifier](../e5-cap/verify_cap.py) in their respective directories. Then run `python3 -BS verify_entry.py` here to check the rational comparisons, including the recorded cut-row value. [Output](entry.log). This conclusion is for the designated-original objective. Transferring it to arbitrary Betti orders requires the corresponding full free graph to satisfy the hypotheses.
