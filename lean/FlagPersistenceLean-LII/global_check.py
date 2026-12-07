from certify import F,env,floor
R=10**12
D=list(map(F,['.005','.0053','.00545','.0056','.00565','.0057','.005725','.00575','.0058']))
late=[19244622,9066782,4899758,2226853,1606012,927145,880696,474082,345485]
def early(d):
 return floor(R*sum((env(1+F(i+1,10000))[0]-env(1+F(i,10000))[0])*max(F(0),env(1+F(i+1,10000))[1]-F(1,4)+d) for i in range(300)))
A=D[-1]**2/2+F(early(D[-1]),R)
for i,v in enumerate(late):
 loss=F(v,R)+(D[i-1]**2/2+F(early(D[i-1]),R) if i else 0)
 assert loss>=A,(i,loss,A)
 print('case',i+1,'loss',loss,float(loss))
print('final',A,float(A),'early',early(D[-1])); print('upper',1/48+__import__('math').pi/128-float(A));print('improvement',float(A-F(10644369,R)))
