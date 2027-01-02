# H73 companion. Escaping full-medium-orientation removal

**PARTIAL for Focus 2.** A continuation of [H68](../round-13/H68.md): six binary prefixes, in all four signatures, which evade the prior indexed profiles and **both** of H68's full-medium-orientation deletions. Their actual geometry nevertheless supports a new two-layer retained test using deletion of the low labels alone. These are not chronological witnesses to the benchmark or to global stationarity.

## Input family and realizations

Retain the H68 matrix, time-independent circular-label construction, chart orientation and variant convention. Replace its center parameters by the following:

| Parameter | Value | Parameter | Value |
|---|---:|---|---:|
| $h$ | .24007511 | $r$ | .010 |
| $x$ | .01707748 | $t$ | .00235868 |
| $w$ | .00854791 | $y$ | .01907507 |
| $m_1$ | .39869697 | $m_2$ | .23825851 |
| $n_0$ | .21098217 | $n_1$ | .14100835 |
| $v$ | .01254514 | $d_m$ | .35805297 |

As before, $p=.4999$ or $.5001$, $b=p+\delta$, $a=1-b$, and $(\delta,I)$ is one of $(0,0),(.0002,0),(0,t^2/40)$. Let all listed parameters and $p$ vary independently in closed radius $10^{-7}$ rational boxes. Nonzero $\delta$ varies by the same radius, but exact zeros and the relation $I=t^2/40$ are preserved. These are boxes in the family, not cut-distance balls.

Explicitly, the row masses are $r,t,z=x-t,v,U=a-r-x-v$ and column masses $w,y,c=b-w-y$. The union of rows of masses $t,z$ is $X$; the row of mass $v$ is $M_A$; the columns of masses $w,y$ form $M_B$. Put $e=p/b$, $d_i=b-m_i$, $u_i=a-n_i$ and
$$
G=Uc-\{h-I-rp-td_1-zd_2-vd_m-w(u_0-re)-y(u_1-re)\}.
$$
The crossing-density matrix is
$$
\begin{pmatrix}
e&e&e\\
0&0&d_1/c\\
0&0&d_2/c\\
0&0&d_m/c\\
(u_0-re)/U&(u_1-re)/U&1-G/(Uc)
\end{pmatrix}.
$$
Use local uniform coordinates and binary edges at circular column-minus-row difference in $[0,\beta)$ for density entry $\beta$. In the odd variant add original pairs in the second row class with circular distance in $[19/40,1/2)$, exactly as R13. Its internal degree is $t/20$, and its adjacent labels share no column neighbor because $d_1/c<19/40$. Three mutually adjacent labels cannot exist in that same row class since three circular gaps of at least $19/40$ exceed one. All other rows and columns have no internal originals. This establishes binary triangle-freeness. Rational centers also have finite binary step realizations by the least common multiple of 40 and all entries' denominators, using consecutive cyclic bins (not an enumeration of all bins).

The row degrees are $p,f_1=d_1+2I/t,d_2,d_m,d_3$ and column degrees are $u_0,u_1,g_3$, where
$$
 d_3=(h-I-rp-td_1-zd_2-vd_m)/U,\qquad
 g_3=(h-I-wu_0-yu_1)/c.
$$
All entries are in $[0,1]$. In particular
$$
.10<d_1\le f_1<.111<d_2<u_0<d_m<u_1<.416,\quad
.485<d_3,g_3<p.
$$
Thus each label in the first row class is an actual maximum-degree pivot and sees fraction $p/b$ of each column class. Its chart is $I_{\rm chart}=(h\delta+pI)/b$, $D_{\rm chart}=I_{\rm chart}-h+p(1-p)$. All previous chart and scalar indexed tests are checked with exact rational arithmetic in [focus14.py](focus14.py). In particular the terminal degree tail is constant throughout $[.416,.441]$ and has mass $x+w+y+v=.05724560$ at each center. The degree-defect intervals remain in the required Focus 2 range:

| Pivot | Variant | Signature | $10^{12}\sigma$ box enclosure |
|---:|---|---|---:|
| .4999 | proper | L0L | 7608940900–7611145833 |
| .4999 | proper, offset | L1L | 7608162759–7610670476 |
| .4999 | odd | L1L | 7609157267–7611362264 |
| .5001 | proper | H0L | 7608282283–7610487538 |
| .5001 | proper, offset | H1L | 7607426225–7609934269 |
| .5001 | odd | H1L | 7608498541–7610703860 |

Here $G>1.54\cdot10^{-5}$ in all six boxes. Every earlier H68 arbitrary-cut/deletion obstruction carries over by the same inequalities, verified separately on this parameter set by the new reader. In particular:

- The $2u_0-a>.060$ common-row-neighbor bound and minimum row crossing degree $>.10$ preserve the proper-cut uniqueness argument under deletion through .060; in the odd variants this also proves genuine nonbipartiteness before deletion. All low groups and both medium groups must be evicted by the earlier .20/.12 cap tests with the stated deletion limits, because $u_1$ bounds their cross degrees and total mass exceeds .055.
- For U/U+/V, even the weakest column cutoff forces $X\cup Y_0$ into the exceptional row group, whose mass limit $.035\cdot.5004$ is strictly smaller than $x+w$. W forces all of $X$ into the exceptional row group by the $271/640$ column cap, $16/640$ ordinary row cap, and $x>(21/640)\cdot.5004$.
- The first low row still violates R10 A–C and P; the R11/H57 minimum retained-degree eviction applies to $X\cup Y_0$ of mass $>.025$. The exact reader retains the full list of earlier H68 numerical inequalities used in the six arbitrary-cut arguments.
- The true degree groups are $L=X$ and $M=M_A\cup M_B$. Both medium assignments have mass $>.002$, and every cross-assignment pair has zero common high-neighbor overlap. Hence H63 cannot remove an entire medium orientation within its permitted removal mass. The H67 A profile cannot retain such a large $M_B$: even after .002 removal its mass exceeds .013, which bounds .013 times any possible side width. The B profile cannot eliminate all labels of degree below .4, since all medium labels have degree below .4.

These are failures of indexed sufficient hypotheses on a genuine input, not a claim that all allowable chronological tests are met.

## Why the R13 direct deletion bridge fails

Here $X\cup M_A$ has mass
$$
 d_A=.02962262\quad\text{at each center},
$$
and the alternative whole orientation $X\cup M_B$ has mass
$$
 d_B=.04470046.
$$
Both lower endpoints throughout the boxes are above .021. Thus the exact H68 direct deletion proof cannot apply to these full-orientation choices. There is a stronger numerical limitation: even if one extends the old H63 retained-clock input to these *actual* larger deletions (checking those inputs separately), the H63 one-union reweighting formula no longer gives a positive gap.

To see this, remove $X$ first, of mass $x$, and set
$$
 A=a-x,\qquad H=h-I-td_1-zd_2.
$$
Removing $M_A$ in addition leaves row mass $a-d_A$, column mass $b$, and original mass $H-vd_m$. Its smaller normalized aspect lies in $[.478,.486]$, normalized omission is below .027, and the actual relative caps are at most $26/280,123/280$ (high side smaller). The other deletion removes $M_B$ with no shared original edges to $X$, leaving row mass $A$, column mass $b-w-y$ and original mass $H-wu_0-yu_1$. Its smaller normalized aspect lies in $[.493,.500]$, normalized omission is below .027 and the actual caps are at most $19/280,128/280$ (high side smaller). The old retained-clock table (H63, independently of its overlap/deletion hypotheses) consequently yields the respective normalized bounds
$$
 U_A=.043489371930236,\qquad U_B=.043516208991461.
$$
For the H63 one-union argument with multiplier $\xi>1$, the bound has numerator
$$
 Q(\xi,d,U)=[\xi-(1+(\xi-1)d)^4]B_--(\xi-1)(1-d)^4U
$$
whenever the benchmark substitution coefficient is positive. Convexity gives
$$
 Q(\xi,d,U)\le(\xi-1)\bigl((1-4d)B_--(1-d)^4U\bigr).
$$
For either deletion the bracket is strictly negative at the lower box endpoint for $d$, and its derivative in $d$ is negative because $U<B_-$. The exact reader checks both statements. Consequently this particular inherited estimate does not give a positive gap for **any** multiplier with valid benchmark substitution at these two deletions, even using the actual retained inputs. Neither this observation nor their large deletion masses excludes a different stronger retained argument, different deletion or stronger clock bound.

## A separate retained geometry and its implications

Delete only $X$, retaining both medium populations. On the proper cut $A|b$ the retained whole-space original mass is precisely $H$. Each medium column preserves its entire original degree; the additional medium row has no incidence to $X$ and retains its entire original degree $d_m$. The retained high column degree is
$$
 g_{mathrm{ret}}=(H-wu_0-yu_1)/c.
$$
Thus the normalized retained aspect, mean omission and exact layer caps satisfy, throughout all six boxes,
$$
\begin{aligned}
 &.491<\alpha=A/(1-x)<.492,\quad
 0\le\kappa=1-H/(Ab)<.023,\\
 &(k_{\max,A},k_{\max,B})<(.285,.403),\\
 &(k_{\mathrm{ordinary},A},k_{\mathrm{ordinary},B})<(.017,.007),\\
 &(e_A,e_B)<(.0265,.056).
\end{aligned}
$$
These are actual pointwise layer caps on the same retained cut, not a replacement by aggregate moments or separate deletions. The transpose is not needed because $A<b$ in all boxes.

They meet independently developed [H73 domain T](H73.md), which allows both medium populations, with smaller-first caps $(.305,.41)$, ordinary caps $(.025,.025)$, exceptional masses $(.035,.065)$, aspect in $[.488,.495]$ and omission at most .024. Here the deletion $d=x<.021$, so applying T to exactly this one retained cut proves $C-V_W>3.63\cdot10^{-5}$. This is the new global chronological exclusion, not an all-order ceiling below the benchmark.

In particular neither full-medium removal nor violation of H67's old profile was the true reason for global failure on this input. The relevant information is the **joint realized retained incidence after low-only deletion** and the layered clock on that one retained cut. This is a further finite collection of continuous regions of the structural complement, not a resolution of any of the four global signatures. A next candidate must evade this asymmetric two-layer profile as well, while maintaining the earlier structural conditions; a failure to find such a candidate would not prove impossibility.

To replicate the 12 rational/closed-box checks, run `python focus14.py` from this directory. It reuses only the prior exact interval-arithmetic helper and checks each displayed bound before decimal rounding.
