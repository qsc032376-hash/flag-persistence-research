from linear import *
z=json.loads(Path(__file__).with_name('separation.json').read_text())
*p,k1,k2=map(F,z['params']);k=(k1,k2)
B=lifted(*p,k,False);base,A,b,c,caps=B
v=list(map(F,z['oldvec']));assert len(v)==10 and min(v)>=0 and all(sum(q*u for q,u in zip(row,v))<=b0 for row,b0 in zip(A,b))
old=base+sum(q*u for q,u in zip(c,v))
new=bound(lifted(*p,k,True),list(map(F,z['dual'])))
assert old==F(z['old']) and new==F(z['new']) and old>new
BB=branch(model(*p),k,k,True);base2,m,forms,rows,rhs=BB
assert all(sum(q*u for q,u in zip(row,v[:8]))<=b0 for row,b0 in zip(rows,rhs))
assert all(v[i]+v[i+4]<=m[i] for i in range(4))
original=base2+min(sum(q*u for q,u in zip(f,v[:8])) for f in forms)
assert original>=old
print('LVII original branch feasible value:',original,float(original))
print('LVIII certified upper:',new,float(new))
print('Strict gap:',original-new,float(original-new))
print('PASS: exact Fraction replay; no numerical optimizer')
