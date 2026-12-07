from joint import *
from pathlib import Path
def run():
    a,x,y,D=map(F,['1/2','27/100','13/50','7/1000'])
    v=F(61,20);v1=v+F(1,20000);T=env(v)[0];L=env(v1)[1]-F(111,100000)
    ep=F(1,2500);root=(a-ep,a+ep,x-ep,x+ep,y-ep,y+ep)
    leaves=[];count=0
    def rec(b,depth,path):
        nonlocal count
        count+=1;res=propose(b,D,L)
        if res and res[0]<T:
            ub,w,z,theta=res
            leaves.append((path,w,z,theta));return
        assert depth<9,(b,res)
        i=max(range(0,6,2),key=lambda i:b[i+1]-b[i]);m=(b[i]+b[i+1])/2;l=list(b);r=list(b);l[i+1]=m;r[i]=m
        rec(tuple(l),depth+1,path+'0');rec(tuple(r),depth+1,path+'1')
    rec(root,0,'')
    import json
    out=[[p,list(map(str,w)),list(map(str,z)),list(map(str,th))] for p,w,z,th in leaves]
    Path(__file__).with_name('proposed_cover.json').write_text(json.dumps(out,indent=2)+'\n')
    print('nodes',count,'leaves',len(leaves))
if __name__=='__main__':run()
