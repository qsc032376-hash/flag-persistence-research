from fractions import Fraction as Q
from itertools import product
for t in map(Q, [".005",".001",".0001"]):
    # Pick r exactly as in the proof, choose x rational near alpha, y by mass.
    # The score-density error of this rational discretization is not used.
    # Exact h is allowed to vary for the limit check; the note proves the fixed-h version.
    a=Q(".4326")
    target=a*(1-a)
    r=2*t*t/target
    x,y=a,1-r-a
    w=[r,t,y-t,x-t,t]
    E=[(i,(i+1)%5) for i in range(5)]
    h=sum(w[i]*w[j] for i,j in E)
    f=[w[i-1]+w[(i+1)%5] for i in range(5)]
    sigma=h-sum(w[i]*f[i]**2 for i in range(5))
    I=min(sum(w[i]*w[j] for i,j in E if c[i]==c[j]) for c in product((0,1),repeat=5))
    assert sigma==t*t*(1-r-2*t)+r*(x*y-t*t)
    assert I==r*t
    print("C5 scale", t, "sigma/t^2",float(sigma/t**2),"I^2/sigma^3",float(I**2/sigma**3))
