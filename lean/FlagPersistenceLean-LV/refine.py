from search import *
params=[('27/50','2/5','11/100','1/125'),('27/50','2/5','9/100','1/125'),('23/50','11/25','1/10','7/1000'),('49/100','23/50','1/20','7/1000'),('23/50','43/100','7/50','9/1000')]
count=0;cross=[]
for row in params:
 a,x,y,D=map(F,row);box=(a,a,x,x,y,y)
 for vi in range(220,331,2):
  v=F(vi,100);T,E=env(v)
  for gap in [F(i,10000) for i in (1,3,5,10,20,30,50)]:
   L=E-F(1,1000)-gap
   if L<=2*D or x*y<L-2*D:continue
   old,*_=solve(box,D,L,False);p=proposal(box,D,L)
   if not old.success or p is None:continue
   count+=1;ow=old_witness(box,D,L,old)
   if ow and ow[0]>T>p[0]:cross.append((min(ow[0]-T,T-p[0]),a,x,y,D,L,T,v,gap,ow,p))
print('refinement feasible',count,'strict crossings',len(cross),flush=True)
if cross:
 row=max(cross);margin,a,x,y,D,L,T,v,gap,ow,p=row
 print('best',list(map(str,row[:9])),'old',float(ow[0]),'new',float(p[0]),'target',float(T))
 for ep in [F(1,100000),F(1,20000),F(1,10000),F(1,5000),F(1,2500)]:
  box=(a-ep,a+ep,x-ep,x+ep,y-ep,y+ep);v1=v+F(1,20000);L1=env(v1)[1]-F(1,1000)-gap;q=proposal(box,D,L1)
  if q and q[0]<T:
   print('box',ep,'upper',float(q[0]));out={'box':list(map(str,box)),'D':str(D),'L':str(L1),'T':str(T),'v':str(v),'v1':str(v1),'gap':str(gap),'prices':list(map(str,q[1])),'mixture':list(map(str,q[2])),'tangents':[list(map(str,w)) for w in q[3]],'upper':str(q[0]),'oldvec':list(map(str,ow[1])),'oldval':str(ow[0])};Path(__file__).with_name('proposed_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
