from certify import F,env,floor
R=10**12
D=list(map(F,['.0044','.00455','.0046']))
late=[13573391,4797610,1119910]
def early(d):
 return floor(R*sum((env(1+F(i+1,10000))[0]-env(1+F(i,10000))[0])*max(F(0),env(1+F(i+1,10000))[1]-F(1,4)+d) for i in range(300)))
A=D[-1]**2/2+F(early(D[-1]),R)
for i,v in enumerate(late):
 loss=F(v,R)+(D[i-1]**2/2+F(early(D[i-1]),R) if i else 0)
 assert loss>=A
 print('case',i+1,'loss',loss,float(loss))
print('final',A,float(A),'early',early(D[-1])); print('upper',1/48+__import__('math').pi/128-float(A))
