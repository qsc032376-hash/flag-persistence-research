from math import comb
def active(k):
    if not k:return 0
    t=2
    while comb(t,2)<k:t+=1
    return t
def grid(p,q,x,y):
    h=p*q-x*y;D=x*y
    ra=[active(i) for i in range(comb(p,2)+1)];rb=[active(j) for j in range(comb(q,2)+1)]
    dp=[0]*len(rb)
    for i,r in enumerate(ra):
        for j,s in enumerate(rb):
            if not i and not j:continue
            live=(p-r)*(q-s)-max(0,x-r)*max(0,y-s)
            dp[j]=live+max(dp[j] if i else -1,dp[j-1] if j else -1)
    return h*(h+1)//2+D*h+dp[-1]
if __name__=='__main__':
    bad=[];count=0;raw=0
    for n in range(4,21):
        for p in range(2,n//2+1):
            q=n-p;K=grid(p,q,0,0)
            for x in range(1,p):
                for y in range(1,q):
                    D=x*y;v=grid(p,q,x,y);loss=K-D*(D+1)//2-v
                    guess=x*comb(y,3)
                    raw+=loss!=guess
                    if p==q:guess=min(guess,y*comb(x,3))
                    if loss!=guess:bad.append((n,p,q,x,y,loss,guess))
                    count+=1
        print(n,count,raw,len(bad),flush=True)
    print('first differences',bad[:30])
    assert grid(6,7,0,0)==1133 and grid(6,7,3,6)==912
