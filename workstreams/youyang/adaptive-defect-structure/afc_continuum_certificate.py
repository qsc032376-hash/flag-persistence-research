"""Rigorous continuum form of the AFC counterexample (exact rationals).
Family: s=a*2/3, c=a/3, e=4/13, v=b-e with a=3/26 (the n=130k instances).
Lower (PR #8 COUNTEREXAMPLES.md, proved polynomial for this order):
  low = h^2/2+(s+c)v e^2/2+c e^3/6+e v^2(s+c/2)+s v c^2/2+s v^3/6, h=(s+c)v+ce.
Upper for the AFC value: F(a)-D^2/2 <= a^2b^2/2 + U_N - D^2/2, U_N the sound
cell-chain bound on sup Phi (PATH_REGRET.md Lemma R1)."""
from fractions import Fraction as Fr
from path_dp import upper
a=Fr(3,26); b=1-a; s=Fr(2,3)*a; c=a/3; e=Fr(4,13); v=b-e
h=(s+c)*v+c*e
low=h*h/2+(s+c)*v*e*e/2+c*e**3/6+e*v*v*(s+c/2)+s*v*c*c/2+s*v**3/6
D=s*e
N=200
U=upper(a,N)
afc_up=a*a*b*b/2+U-D*D/2
print("lower limit of Q_H(pi_k)/n^4 :", float(low))
print("upper for F(a)-D^2/2 (N=%d)  :"%N, float(afc_up))
print("certified asymptotic gap     >=", float(low-afc_up), "(exact rational, positive)" if low>afc_up else "NOT CERTIFIED")
assert low>afc_up
