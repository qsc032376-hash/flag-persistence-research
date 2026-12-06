from pathlib import Path
src=Path(__file__).with_name('cover.py').read_text();exec(src[:src.index('rows=[]')])
import random,collections
rng=random.Random(76)
E={1:1,2:11,3:11,4:1}
def h(v):return sum(v[i]*v[(i+1)%5] for i in range(5))
def vertices(b,k):return [tuple(b[i]+(i in J) for i in range(5)) for J in itertools.combinations(range(5),k)]
def density_max4(b,k):
 vs=vertices(b,k); hs={v:h(v) for v in vs}; mx=4*max(hs.values())
 for v in vs:
  for i in range(5):
   j=(i+1)%5
   if v[i]-b[i]==v[j]-b[j]:continue
   z=list(v);z[i],z[j]=b[i]+v[j]-b[j],b[j]+v[i]-b[i];z=tuple(z)
   if hs[v]==hs[z]:mx=max(mx,4*hs[v]+1)
 return mx
# Check extrema via an independent half-integral grid (contains all extremizers).
for _ in range(2000):
 b=tuple(rng.randrange(20) for _ in range(5));k=rng.randrange(1,5)
 half=[tuple(2*x+y for x,y in zip(b,z)) for z in itertools.product(range(3),repeat=5) if sum(z)==2*k]
 assert max(h(z) for z in half)==density_max4(b,k)
 assert min(h(z) for z in half)==4*min(map(h,vertices(b,k)))
 # arbitrary rational interior mixture
 vs=vertices(b,k); a=[rng.randrange(1,30) for _ in vs]; tot=sum(a)
 w=tuple(sum(F(c,tot)*v[i] for c,v in zip(a,vs)) for i in range(5));assert 4*h(w)<=density_max4(b,k)
print('Density extremum: 2,000 half-grid comparisons and rational interior checks passed.')
# Independent exact verification of all tangent witnesses using no numerical optimizer.
betas={v for v in itertools.product(range(5),repeat=5) if sum(v)==4 and any(v[i]*v[(i+1)%5] for i in range(5))}
wb=collections.defaultdict(set); vb={d:vertex_bounds(d,True) for d in (30,35)}
for r in csv.DictReader(open(root/'persistence_phase76/tangent_witnesses.csv')):
 D,k=int(r['D']),int(r['k']); b=tuple(int(r[x]) for x in 'abcde'); beta=tuple(int(r['beta'+str(i)]) for i in range(5));p=tuple(F(r['r'+str(i)]) for i in range(5));c=tuple(F(beta[i],2*b[i]**2) for i in range(5))
 U=max(vb[D][v]/B-1+sum(c[i]*(p[i]**2+(1-2*p[i])*(v[i]-b[i])) for i in range(5)) for v in vertices(b,k)); assert U==F(r['log_ratio_upper'])<0;wb[D,k,b].add(beta)
assert all(z==betas for z in wb.values())
print('Exact tangent witnesses:',sum(map(len,wb.values())), 'canonical cells:',len(wb))
sets=collections.defaultdict(set)
for r in csv.DictReader(open(root/'persistence_phase76/cells.csv')):
 D,k=int(r['D']),int(r['k']);b=tuple(int(r[x]) for x in 'abcde');U=max(vb[D][v] for v in vertices(b,k))/(1-gap(b));assert U==F(int(r['upper_num']),int(r['upper_den']))<B;sets[D].add((k,b))
for D,k,b in wb:
 for z in orbit(b):assert (k,z) not in sets[D];sets[D].add((k,z))
for D,cells in sorted(sets.items()):
 V=F(sum(E[k] for k,b in cells),D**4);disjoint=F(sum(E[k] for k,b in cells if 2000*min(map(h,vertices(b,k)))>389*D**2),D**4)
 print('D',D,'cells',len(cells),'relative volume',V,float(V),'above density threshold',disjoint,float(disjoint))
rows=[r for r in csv.DictReader(open(root/'persistence_phase76/density.csv')) if r['D']!='D'];
for D in sorted({int(r['D']) for r in rows}):
 a=[r for r in rows if int(r['D'])==D];assert sum(int(r['weighted_total']) for r in a)==D**4
 print('density D',D,'cells',sum(int(r['total']) for r in a),'excluded',sum(int(r['density_certified']) for r in a),'volume',F(sum(int(r['weighted_certified']) for r in a),D**4))
new=list(csv.DictReader(open(root/'persistence_phase76/new.csv')));print('new centers computed',len(new),'strict',sum(F(int(r['numerator']),int(r['denominator']))<B for r in new),'activation boxes',sum(int(r['states']) for r in new))
