from certify import env,F,floor
R=10**12
D=list(map(F,['.0038','.00394','.00397']))
late=[11451944,1974879,265362]
def early(d):
 return floor(R*sum((env(1+F(i+1,10000))[0]-env(1+F(i,10000))[0])*max(F(0),env(1+F(i+1,10000))[1]-F(1,4)+d) for i in range(300)))
A=D[-1]**2/2+F(early(D[-1]),R)
for i,v in enumerate(late):
 loss=F(v,R)+(D[i-1]**2/2+F(early(D[i-1]),R) if i else 0)
 assert loss>=A
 print(i+1,'lower',loss,float(loss))
loss=D[-1]**2/2+F(early(D[-1]),R);assert loss>=A
print('4 lower',loss,float(loss),'early',early(D[-1]))
print('target',A,'all cases pass')
