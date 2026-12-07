// Exact integer verification of the four-rectangle projection.
const pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
let graphs=0,states=0,cuts=0,checked=0,gain=0,strict=[0,0,0],maxGain=0,witness=null,lpChecks=0;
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
 let p=[x*y-d[0],r*y-d[1],x*s-d[2],r*s-d[3]],b1=d[1]+d[3],b2=d[2]+d[3],lc=l.reduce((a,b)=>a+b,0);
 let bs=[p[0]+b1+b2,p[0]+p[1]+b2,p[0]+p[2]+b1,p.reduce((a,b)=>a+b,0)],cap=Math.min(...bs);
 if(lc>cap)throw Error("capacity invalid");
 let brute=0;
 for(let z=0;z<=Math.min(p[3],b1,b2);z++)brute=Math.max(brute,p[0]+Math.min(p[1],b1-z)+Math.min(p[2],b2-z)+z);
 if(brute!==cap)throw Error("projection invalid");
 for(let w1=0;w1<=3;w1++)for(let w2=0;w2<=3;w2++)for(let w3=0;w3<=3;w3++){
   let zmax=Math.min(p[3],b1,b2),f=z=>w1*Math.min(p[1],b1-z)+w2*Math.min(p[2],b2-z)+w3*z;
   let exact=Math.max(...[0,zmax,Math.max(0,Math.min(zmax,b1-p[1])),Math.max(0,Math.min(zmax,b2-p[2]))].map(f));
   let brute2=0;for(let z=0;z<=zmax;z++)brute2=Math.max(brute2,f(z));
   if(exact!==brute2||w1*l[1]+w2*l[2]+w3*l[3]>exact)throw Error("weighted");
   lpChecks++;
 }
 checked++;let g=bs[0]-cap;if(g>0){gain++;for(let i=1;i<4;i++)if(bs[i]<bs[0])strict[i-1]++;if(g>maxGain){maxGain=g;witness={n,H,F,A,x,y,r,s,d,l,old:bs[0],new:cap,bs}}}
 }if(!F)break;
 }}
 console.log(JSON.stringify({n,graphs,states,cuts,checked,gain,strict,maxGain,witness,lpChecks}));
}
