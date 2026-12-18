import sys
from path_dp import upper, lower
a=float(sys.argv[2]) if len(sys.argv)>2 else 0.4326; b=1-a
N=int(sys.argv[1])
lo=lower(a,N); up=upper(a,N)
print("N",N,"lo",lo,"up",up,"gap",up-lo)
xs=[a*i/N for i in range(N+1)]; ys=[b*j/N for j in range(N+1)]
for (e1,e2) in [(0.01,0.3),(0.02,0.3),(0.02,0.35),(0.03,0.35),(0.01,0.4)]:
    r1=lambda i,j: xs[i+1]>=a-e1 and ys[j]<=b-e2
    r2=lambda i,j: ys[j+1]>=b-e1 and xs[i]<=a-e2
    u1=upper(a,N,require=r1); u2=upper(a,N,require=r2)
    print(e1,e2,"A-late/B-not regret>=%.3e"%(lo-u1),"B-late/A-not regret>=%.3e"%(lo-u2))
