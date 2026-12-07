from joint import *

z=json.loads(Path(__file__).with_name('separation.json').read_text())
a,x,y,D,L,k1,k2=map(F,z['params']);k=(k1,k2);M=model(a,x,y,D,L)
B=branch(M,k,k,False);base,m,forms,rows,rhs=B;v=list(map(F,z['oldvec']))
assert min(v)>=0 and all(v[i]+v[i+4]<=m[i] for i in range(4))
assert all(sum(q*p for q,p in zip(r,v))<=b for r,b in zip(rows,rhs))
old=base+min(sum(q*p for q,p in zip(f,v)) for f in forms)
new=bound(branch(M,k,k,True),list(map(F,z['weights'])),list(map(F,z['prices'])))
assert old==F(z['old']) and new==F(z['new']) and old>new
print('exact full-branch separation',old,new,'gap',float(old-new))

p,q,m=F(1,10),F(1,1000),F(9,25)
assert p<=F(1,5)+q
assert m*m>=p*p-q*q and m*m*(p+q)>=p*(p-q)
c,s,tau=F(9,10),F(23,100),F(1,10)
assert m<c*c and s<c and 2*c*s-s*s>=m
assert s*s+2*(1-tau)/tau*q==F(709,10000)<p
print('strict threshold separation: old+both products feasible, threshold upper',F(709,10000))

f=Path(__file__).with_name('cover387.json')
if f.exists():
 M=model(*map(F,['1/2','3/10','1/10','1/100','7/250']));mass=M[6];data=json.loads(f.read_text());leaves={}
 for path,w,p in data:
  assert path not in leaves
  leaves[path]=list(map(F,w)),list(map(F,p))
 used=set();vals=[];nodes=0
 def walk(lo,hi,path):
  global nodes
  nodes+=1
  if path in leaves:
   v=bound(branch(M,lo,hi,True),*leaves[path]);assert v<F(387,1000)
   vals.append(v);used.add(path);return
  assert any(s.startswith(path+'0') for s in leaves) and any(s.startswith(path+'1') for s in leaves)
  i=max(range(2),key=lambda j:mass[j]**2*(t(hi[j])**2-t(lo[j])**2));mid=(lo[i]+hi[i])/2;ll=list(lo);hh=list(hi);ll[i]=mid;hh[i]=mid
  walk(lo,tuple(hh),path+'0');walk(tuple(ll),hi,path+'1')
 walk((F(0),F(0)),(F(1),F(1)),'');assert used==set(leaves) and nodes==307 and len(vals)==154
 print('complete cover replay',nodes,len(vals),'max',max(vals),float(max(vals)))
print('PASS (no numerical optimizer imported)')
