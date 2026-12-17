# J1 · Deterministic cut refinement to the prefix surgery gate

Use limiting unordered masses. Let the original triangle-free prefix have mass $h$, let $w(t)$ be the mass of dead originals after suffix mass $t$, and put $\epsilon=C_*-q$. At the cut take $U$ to consist of all dead originals and inserted suffix edges; let $M$ be its maximum cut mass. Then
$$
 \epsilon+w(t)^2/2+t w(t)-\int_0^t w(v)\,dv \ \ge\ M^2/2.        \tag{1}
$$
Indeed, put surviving originals first, then all $M$ crossing edges from $U$ as new originals, then the rest of $U$ in any order. The new prefix is triangle-free: a triangle using a survivor is impossible even in the full snapshot, and the new designated edges alone are bipartite. The survivors therefore retain their prefix credit and earn at every $U$ event. The crossings alone earn $M^2/2$ before any remaining $U$ event. After the snapshot replay the given order; all its credits after this point are for survivors and are unchanged. Comparing the old score before the cut, $h^2/2+ht-\int_0^t w$, against the new lower bound $(h-w)^2/2+(h-w)(w+t)+M^2/2$ proves (1). The same argument works with any triangle-free subgraph of $U$ in place of the cut.

Fix any cut with original internal mass $I$, and let $y(t)$ count internal suffix mass up to the snapshot. Then $M\ge (w+t-I-y)_+$, giving
$$
 (w+t)(I+y)\ge t^2/2+\int_0^t w(v)\,dv-\epsilon.
$$
The sharper left side $(w+t)b-b^2/2$ is valid with $b=\min(I+y,w+t)$. In particular, an initially bipartite schedule beginning with cross fills only, for mass $t$, loses at least $t^2/2$ from $C_*$; here $w=0$ and $M=t$. The deterministic bound can be maximized with the unrestricted template surgery bound $4C_*(w+t)^2$, not added to it: they use the same snapshot.
