from fractions import Fraction as F
B=F('.043728')
k=F(5,8)
b=F('.568')
A=2+2/F('1.01')
margin=(1-b*k)**2/A-B*F('6.06')*k*k
assert margin>F('.00101')
print('incidence margin',float(margin))
assert B*F('6.06')*k*k+F('.00101') < (1-b*k)**2/A
assert F('6.06')*F('.16')**2 < F('.84')**4
for threshold,e in [(F('.0125'),k/4),(F('.019'),F('.02'))]:
    assert threshold*F('.432')/(F('.432')-e)<F('.02')
assert F('.0125')*F('.432')*k/2>F('.00168')
for k,ls in [(F('.55'), ['0','.07','.11','.1375']), (F(5,8),['0','.02'])]:
    for lo,hi in zip(ls,ls[1:]):
        l,u=F(lo),F(hi)
        L=5*(1+u)**2/(1-u)**2+A
        U=B*k*k*(F('6.06')-F('3.9996')*l+F('1.000001')*l*l)+F('.00101')
        assert L*U<1
        print('unaligned k, slab, squared upper:',float(k),lo,hi,float(L*U))

