// Finite checks of the full bilateral master and joint simplex dual.
const pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
let graphs=0,states=0,cuts=0,checked=0,duals=0;
for(let n=3;n<=5;n++){
 let E=[],id=Array.from({length:n},()=>Array(n).fill(-1));for(let u=0;u<n;u++)for(let v=u+1;v<n;v++){id[u][v]=id[v][u]=E.length;E.push([u,v])}
 let tri=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)for(let w=v+1;w<n;w++)tri.push((1<<id[u][v])|(1<<id[u][w])|(1<<id[v][w]));
 let full=(1<<E.length)-1,V=(1<<n)-1;
 for(let H=1;H<=full;H++){if(tri.some(t=>(H&t)===t))continue;graphs++;let M=full^H;
 for(let F=M;;F=(F-1)&M){let J=H|F,P=0;for(let t of tri)if((J&t)===t)P|=t&H;let L=H^P;states++;
 let ja=Array(n).fill(0),la=Array(n).fill(0);E.forEach(([u,v],i)=>{if(J>>i&1){ja[u]|=1<<v;ja[v]|=1<<u}if(L>>i&1){la[u]|=1<<v;la[v]|=1<<u}});
 for(let A0=1;A0<V;A0+=2){cuts++;let A=A0,B=V^A,X=0,Y=0;for(let u=0;u<n;u++){let opp=A>>u&1?B:A;if(pc(la[u]&opp)>pc(opp&~ja[u])){if(A>>u&1)X|=1<<u;else Y|=1<<u}}
 if(!X||!Y)continue;let x=pc(X),y=pc(Y);if(x<y){[A,B]=[B,A];[X,Y]=[Y,X];[x,y]=[y,x]}let R=A^X,S=B^Y,r=pc(R),s=pc(S),d=[0,0,0,0],l=[0,0,0,0];
 E.forEach(([u,v],i)=>{if((A>>u&1)===(A>>v&1))return;if(B>>u&1)[u,v]=[v,u];let k=(R>>u&1)+2*(S>>v&1);d[k]+=1-(J>>i&1);l[k]+=L>>i&1});
 let m=[x*y,r*y,x*s,r*s],D=d.reduce((a,b)=>a+b,0),Lc=l.reduce((a,b)=>a+b,0);
 if(d.some((v,i)=>v+l[i]>m[i])||l[1]+l[3]>d[1]+d[3]||l[2]+l[3]>d[2]+d[3]||l[0]+l[2]<=d[0]+d[2]||l[0]+l[1]<=d[0]+d[1])throw Error('capacity');
 let Z=32*x*x*y*y;
 let q=[-Z+Z*r/(2*y)+Z*s/(2*x),Z*x/y+Z*r/(2*y)-Z+Z*s/(4*x),Z*y/x+Z*s/(2*x)-Z+Z*r/(4*y),-Z+Z*x/(2*y)+Z*y/(2*x)];
 let k=[Z*r/y+Z*s/x,Z*(r+x)/(2*y),Z*(s+y)/(2*x),Z*x/(4*y)+Z*y/(4*x)];
 if(![...q,...k].every(Number.isSafeInteger))throw Error("scale");
 let base=Z*(n*n-x*x-y*y)/2;
 let rhs=base+q.reduce((a,v,i)=>a+v*d[i]-k[i]*l[i],0)-Z*d[1]*d[1]/(2*y*y)-Z*d[2]*d[2]/(2*x*x);
 if(Z*pc(J)>rhs)throw Error(JSON.stringify({n,H,F,A,q,k,rhs}));
 for(let t of [0,1]){let Q=q.slice();Q[1]-=t*Z/4;Q[2]-=t*Z/2;let bb=base+t*Z*(y*y+4*x*x)/32;
 for(let choice=0;choice<4;choice++){
   let w=choice*Z/2,v=k[0]+choice*Z/4,u1=choice*Z/4,u2=(3-choice)*Z/4,g1=choice*Z/4,g2=Z/2;
   let U=[0,u1,u2,u1+u2],G=[g1+g2,g2,g1,0];
   let bound=bb+w*D-v*Lc+m.reduce((a,b,i)=>a+b*Math.max(0,Q[i]-w+U[i]-G[i],v-k[i]-U[i]+G[i]),0);
   if(Z*pc(J)>bound)throw Error('dual');duals++;
 }}checked++;
 }if(!F)break;
 }}
 console.log(JSON.stringify({n,graphs,states,cuts,checked,duals}));
}
