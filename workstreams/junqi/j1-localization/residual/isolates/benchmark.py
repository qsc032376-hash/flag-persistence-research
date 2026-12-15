"""Exact benchmark, sharp localization endpoints and perturbation box."""
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("assertions required")

a, A = F(".43258404247009"), F(".43258404247010")
B, B_hi = F(".04372729422144"), F(".04372729422145")
k, C = F(".2116"), F("4.165")
g = lambda x: x*(1-x)
x, y, e = F(".48"), F(".5"), F(".02")
h, c = x*y, x+y
sig = h*e
assert sig == h-4*h*h-sig == F(".0048")
assert h/c == g(F(3,7)) and (1-A)*c*F(3,7) > A*y
assert h < g(a) and h*(g(A)-h)/(1-A) < sig < h*(g(a)-h)/g(a)
smin, smax = (g(a)-h, g(A)-h), (h-A**2, h-a**2)
assert sig > smax[1]**2/5
assert F(".05287104") < smax[0] <= smax[1] < F(".05287105")
assert F(".00545508") < smin[0] <= smin[1] < F(".00545509")
loss = B*(1-c**4)+k*c*c*(x-A*c)**2-e*h*(1+y)/2
assert x > A*c and loss > F(".00043347") and B_hi-loss < F(".043294")
print("peak example loss floor, 10^-12", int(loss*10**12))
print("s min and max floors, 10^-12", int(smin[0]*10**12), int(smax[0]*10**12))

def box(i, j):
    w = F(1,4000)
    x, y = F(".479")+i*w, F(".499")+j*w
    X, Y = x+w, y+w
    c, u = x+y, X+Y
    d = F(".0001")
    h, H = x*y-d, X*Y+d
    sig, SIG = x*y*(1-u)-d, X*Y*(1-c)+d
    s, S = x*y+g(a)-2*A*Y-d, X*Y+g(A)-2*a*y+d
    assert x>A and h>F(".1945") and H<F(1,4)
    assert F(".05") < s <= S < F(".056")
    assert S*S/5 < sig and F(".004") < sig <= SIG < F(".0056")
    assert H-4*H*H-SIG > F(".002")
    coeff = C*(X*X+Y*Y)-x*y+3*d/2
    assert x*y>3*d/2 and coeff>F(1,2)
    # Pay both types of perturbation out of one budget.
    bracket = B*(1+c+c*c+c**3)-X*Y*(1+Y)/2
    return min((1-u)*bracket, (1-c)*bracket)+k*c*c*(x-A*u)**2-coeff*d

least = min(box(i,j) for i in range(8) for j in range(8))
assert least > F(".00022")
print("64 closed boxes, loss floor, 10^-12", int(least*10**12))
print("PASS actual edit, density, variance, residual and score")
