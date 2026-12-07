from joint import *
M=model(*map(F,['1/2','3/10','1/10','1/100','7/250']))
ok,n,ls,un=search(M,F(387,1000),True,depth=16)
assert ok
Path(__file__).with_name('cover387.json').write_text(json.dumps([[p,list(map(str,w)),list(map(str,pp))] for p,b,w,pp in ls],separators=(',',':'))+'\n')
print('generated',n,len(ls),'max',float(max(q[1] for q in ls)))
