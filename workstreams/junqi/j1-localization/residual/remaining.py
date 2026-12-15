"""A graphon satisfying the remaining scalar tests. No inference of a score."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("assertions required")

weights = [F(".21"), F(".21"), F(".58")]
r, t = F(".82"), F(".86")
kernel = [[0,0,r], [0,0,t], [r,t,0]]


def E(values):
    return sum(w*x for w,x in zip(weights, values))


def K(values):
    return [E([p*x for p,x in zip(row,values)]) for row in kernel]


f = K([1,1,1])
h = E(f)/2
sigma = h-E([x*x for x in f])
V = h-4*h*h-sigma
assert F(".1945") < h < F(".205")
assert F(1,80) < sigma < F(".040875") and V>F("5e-9")
print("limiting h sigma V", h, sigma, V)
assert F(3,8)*h > F(1,800)
cost = F(1,2)+(2*F("4.165")-F("1.5"))*(1-t)
assert h/2-1/(16*cost) > F(".043728")

i = [h-x for x in K(f)]
D = [d*(1-d)-x for d,x in zip(f, K(f))]
assert E(i)==sigma and E(D)==2*sigma
X, Y = [v-sigma for v in i], [v-2*sigma for v in D]
R1 = E([v*(h-v) for v in i])
R3 = E([v*v for v in Y])


def residual(lam):
    return E([(y-lam*x)**2 for x,y in zip(X,Y)])


# Upper bounds on the guaranteed score loss, even taking m=.5.
k = F(".2116")/4
for C in [F("4.165"), F("6.905")]:
    P = C*R1/2+2*C*residual(F(1,2))+R3/2
    J = k-(C*(2-7*h/2)+(1-h)/2)*sigma+(2+9*C/2)*sigma**2+P
    assert J < 0
    print("moment (6) loss upper", C, J)
C = F("4.165")
lam = (2*C+1)/(4*C)
Pj = (F(1,2)+2*C*lam**2)*R1+2*C*residual(lam)
imbalance = E([v*abs(1-2*d) for d,v in zip(f,D)])
J = (k-(2*C+F(1,2)-(4*C+F(5,2)-2*C*lam**2)*h)*sigma
     +2*C*(2-lam)**2*sigma**2+Pj+F("1.27")*imbalance)
assert J < 0
print("moment (9) loss upper", J)
print("PASS outside tabulated exclusions, no lower score inferred")
