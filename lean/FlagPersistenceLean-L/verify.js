// Exact integer tests for both new dual families on all labeled n<=5 states.
let graphs=0,states=0,cuts=0,checked=0,gain=0,checks=0,bilateralGain=0,maxGain=0,example=null;
const pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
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
 let xy=x*y,k=r*x+s*y,lc=l.reduce((a,b)=>a+b,0),D=d.reduce((a,b)=>a+b,0);
 // Bilateral test: scale coefficients by 2xy, final expressions by 2x²y².
 let K=2*k,c=2*x*x,cp=2*y*y,den=2*xy,scale=den*xy,base=(n*n-x*x-y*y)*xy*xy;
 let old=base-K*xy*lc+D*Math.max((k+c-den)*xy,(3*k-den)*xy,K*xy);
 let best=Infinity;
 for(let b1=0;b1<=Math.min(c,k);b1++)for(let b2=0;b2<=Math.min(cp,k-b1);b2++){
 let C=[-scale+b1*r*y+b2*s*x,(K+c-den-b1)*xy,(K+cp-den-b2)*xy,(3*k-den)*xy];
 let state=base-K*xy*lc+C.reduce((a,v,i)=>a+v*d[i],0)-x*x*d[1]*d[1]-y*y*d[2]*d[2];
 if(scale*pc(J)>state)throw Error(JSON.stringify({n,H,F,A,b1,b2,state}));
 best=Math.min(best,base-K*xy*lc+D*Math.max(0,...C));
 }
 if(best<old){bilateralGain++;maxGain=Math.max(maxGain,(old-best)/scale);}
 // Surplus test: scale all coefficients by 8xy.
 K=8*k;c=8*x*x;cp=8*y*y;den=8*xy;base=4*xy*(n*n-x*x-y*y);
 let Bbase=base-K*lc;old=Bbase+D*Math.max(4*k+c-den,12*k-den,K);best=old;
 for(let tau=1;tau<=4;tau++){
  let inc=tau*s*y;
  let cs=[4*k+c-den-inc,12*k-den+inc,K+cp-den+inc,K-den,0];
  let bound=Bbase+D*Math.max(...cs);
  if(den*pc(J)>bound)throw Error(JSON.stringify({n,H,F,A,tau,bound}));
  let ub=32*Bbase+D*Math.max(32*cs[0]-8*den,...cs.slice(1).map(v=>32*v))+den*y*y;
  if(32*den*pc(J)>ub)throw Error("tangent");
  checks+=2;best=Math.min(best,bound);
 }
 checked++;if(best<old){gain++;if(!example)example={n,H,F,A,x,y,old:old/den,new:best/den,actual:pc(J)}}
 }if(!F)break;
 }}
 console.log({n,graphs,states,cuts,checked,checks,bilateralGain,maxGain,gain,example});
}
