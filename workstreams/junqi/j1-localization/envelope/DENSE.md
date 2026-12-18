# Dense upper envelope through the repeated root

Use the definitions and estimates from [the main note](README.md).
The following domain is additional to that of Theorem 1.

**Theorem.** For $h\ge .24$ and $S=Q/h\ge 2\sqrt h$, the sharp upper is
$$
             D_a\le h+ab-2\min\{aY,\ bSp_0\}.                    \tag{D1}
$$
The same equality examples, graphon interpretation and finite rounding
allowance apply. At $S=2\sqrt h$ the smaller term is $aY=aS/2$.

Use $s=.00485$. We have $\sigma\le h(1-2\sqrt h)\le s$ by
monotonicity, $p\ge.4$, $i\le s$, $H\ge .24-s$ and
$m=pr-h+i<.015$. In particular $S\ge1-s/.24$.
At the repeated root, $p_0(1-p_0)=\sqrt h/2>.244$ implies
$p_0>.42$. Thus $bSp_0>aS/2$.

## 1. A shared bound on internal originals

Both side charges in §1 of the main note use missing crossing pairs.
Adding the charges naively can lose a factor close to two. Instead,
sum over missing pairs $uv$, $u$ in the smaller part. Then
$$
 i\le\int_{\rm missing}(j_u/r+j_v/p)
 \le \frac{m\sqrt m}{p}+
      \frac1r\int_{\rm missing}\sqrt{j_u j_v}.
$$
Indeed the larger of $j_u,j_v$ costs at most $\sqrt m/p$, and the
other costs at most $\min(j_u,j_v)/r$ after assigning the larger
coefficient to the larger degree. Cauchy and integration over the
full product bound the last integral by
$\sqrt{4mI_A I_B}\le\sqrt m\,i$. Thus
$$
                  i\le \frac{m\sqrt m}{p(1-\sqrt m/r)}.           \tag{D2}
$$

## 2. The unbalanced cases

For $p\le a$ apply §3 with $\theta=0$, so $G=H/r$ and
$v=hp-i$. In this case the exact subtraction is
$\Psi(G)-h^2/(pr)=rKi$. The interval checks below give
$v>0$ and $\min(A,B)>rK$. Hence $G\ge Sp_0$ by the same
monotonicity argument, giving (D1).

Suppose now $p\ge a$, so either side supports a selection of mass $a$.
Equation (3) and (D2) give
$$
 \sigma\ge m\left[p-m/r-\frac{(1-2p+\nu)\sqrt m}
                                     {p(1-\sqrt m/r)}\right].
$$
The interval checks below show that the bracket is positive and
$$
                 m\le\frac{ab}h\frac{b-a^2/S}{b^2-a^2/S}\sigma .
$$
Consequently $ab-m\ge\min(aY,bSp_0)$ by the contradiction argument
in §2 using $t=1-m/(ab)$. Indeed $b^2>a^2/S$ and $bt>1/2$.

On each side $Z$ of mass $z$ opposite mass $w$, write $aT_Z$ for
the crossing original mass of the top $a$ rows of $Z$. If the
remaining mass is at most $(z-a)(w-a)=pr-ab$, this gives crossing
at least $ab-m$ and we are done. Otherwise the row recombination
of §2 applies on **both** sides. Selected rows have degree at
least $w-a$, and the other rows have degree at most $T_Z$ with
$T_Z\ge H/z\ge (.24-s)/b>z-a$. Hence for either $T=T_Z$,
$$
 Q\le H(T+H/T)+(2r+\nu)i
    = h(T+h/T)-[T+(h+H)/T-2r-\nu]i.                             \tag{D3}
$$
The bracket is positive since $2\sqrt{h+H}>1.37>2b+\nu$.

## 3. No division by the root gap

Assume for contradiction both $T_Z<Y$. By (D3) each satisfies
$(T_Z-X)(T_Z-Y)\ge0$, hence $T_Z\le X$, also when $X=Y$.
The smaller side gives $H/p\le X\le\sqrt h$. Therefore
$$
 p\ge(h-s)/\sqrt h\ge(.24-s)/\sqrt{.24}>.479,\qquad r<.521.
$$
Now $ar<H$. On either side the selector of density $ag/H\le1$
has mass $a$, so the top $a$ rows have crossing mass at least
$(a/H)\int_Z g^2$. With $T=\max_Z T_Z$,
$$
 2HT\ge Q_{\rm cross}\ge hS-(2r+\nu)i,
 \qquad S/2-T\le \frac{2r+\nu-S}{2H}i\le .6i .
$$
In this range $2r+\nu<1.22$. Retaining the bracket in (D3),
$$
 .15i \ \le\ .15i\,T/h
 \ \le\ (X-T)(Y-T)
 \ =\ (S/2-T)^2-(Y-X)^2/4
 \ \le\ .36i^2,
$$
using $T\ge H/p\ge2H>h$. This is impossible for $0<i\le s$.
For $i=0$ the selector gives $T\ge S/2$, which together with
$T\le X$ forces $T=X=Y$, also impossible. This proves (D1).
The constructions in §4 of the main note use only $S\le1$ and
the existence of the real roots. They prove sharpness here as well.

## 4. Reproduction

Run **python3 -BS dense.py** in this directory and compare
[dense.log](dense.log). [The script](dense.py) imports rational
helpers from [verify.py](verify.py). It checks the displayed scalar
bounds and the following continuous interval cover.

Use 1000 closed cells $[L,U]$ of length $.0001$ covering $[.4,.5]$,
$r_-=1-U$, $r_+=1-L$, $Z=Ur_-$, $M=Z-.24+s$. As $m=pr-h+i$,
perform ten replacements
$$
 M\gets\min\{M,Z-.24+M\sqrt M/[L(1-\sqrt M/r_-)]\}
$$
by (D2), rounding each radical up to precision $10^{-8}$.
For $L\le.43259$, use $v\ge .24L-s>0$,
$$
 0< .24/U^2-Z/r_-^2\le K\le
             Z^2/[L(.24L-s)]-.24/r_+^2 .
$$
Bound $A,B$ from below as in §6 of the main note with $J=.24$
and compare with the last upper bound times $r_+$.
For $U>.43258$ lower bound the bracket in §2 above by
$$
 L-M/r_--(1-2L+\sqrt{2M})\sqrt M/[L(1-\sqrt M/r_-)] .
$$
Its product with
$(h_{*,\min}/Z)(b_{\min}-a_{\max}^2)/(b_{\max}^2-a_{\min}^2)$
exceeds one. This suffices by monotonicity of $(b-x)/(b^2-x)$
in $x=a^2/S$ and $h\le Z$. At $m=0$ the cut is complete, so no division by $m$ is needed.
