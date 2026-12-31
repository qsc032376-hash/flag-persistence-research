"""Integer/rational receipts for HOLES8_REPAIR."""
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("run with assertions enabled")

u0,u1=Q('.432'),Q('.433')
b0,b1=Q('.567'),Q('.568')
e=Q('1e-9')
assert u0*b0>Q('.24')
x,y=Q('.0001'),Q('.74')
g=3*(b0*b0-u1*u1)/16
assert g>Q('.025') and g*x*Q('.01')>e
assert 2*x+e/x<Q('.001')
K=b1*(y*y/2+x*y+1-y)+Q('.001')
assert K<Q('.305')
print('Core K/h0 upper',K)
R=Q('.431')
r,s=Q('.726'),Q('.732')
assert u0*(1-x)>R
assert b0*(r-x)/2>Q('.2')
assert b0*(Q('.35')-x)/2>Q('.05')>e
advance=R-b1*s
db=e/(Q('.2')*(s-r))
slack=b1*u1*x+u1*db
paid=r*(R-slack/advance)
assert advance>Q('.015') and paid>Q('.31')
print('Early violation P/h0 lower',paid)
assert b1/R<2
assert (e+b0*Q('.7'))/(e+b0)<Q('.75')
assert b0*Q('.30')*g>Q('.004')>4*e*Q('.25')
assert Q('.404')**2>Q('.65')/4
assert Q('.404')+Q('.01')*b1<u0
assert Q('.101')<u0/4
assert Q('.99')*(b0-Q('.1'))-Q('1.01')*u1>Q('.01')
assert Q('.099')*(b0-Q('.099'))-3*u1*u1/16>Q('.01')*b1
assert Q('.01')**3==Q('1e-6')>2*e
margin=u0*u0/2-Q('.65')/8-Q('.004')/2
assert margin>Q('.01')
print('Uniform gap/e^2 lower',margin)
print('PASS coupled all-order comparison')
