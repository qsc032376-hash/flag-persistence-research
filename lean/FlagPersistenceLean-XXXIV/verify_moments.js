// Node.js, standard library only. Exact integer checks for small graphs.
let graphs=0,stable=0,maxcuts=0,positive=0,ratio=0;
for(let n=3;n<=6;n++){
 let E=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)E.push([u,v]);
 let tri=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)for(let w=v+1;w<n;w++)tri.push([[u,v],[u,w],[v,w]].reduce((s,e)=>s|(1<<E.findIndex(f=>f[0]===e[0]&&f[1]===e[1])),0));
 for(let g=1;g<1<<E.length;g++){
  if(tri.some(t=>(t&g)===t))continue;graphs++;
  let H=E.filter((e,i)=>g>>i&1),Cmax=0;
  for(let a=1;a<1<<(n-1);a++)Cmax=Math.max(Cmax,H.filter(([u,v])=>((a>>u)^(a>>v))&1).length);
  for(let a=1;a<1<<(n-1);a++){
   let p=a.toString(2).replace(/0/g,"").length,b=n-p,c=Array(n).fill(0),i=Array(n).fill(0),IA=0,IB=0,C=0;
   for(let [u,v] of H){if(((a>>u)^(a>>v))&1){c[u]++;c[v]++;C++}else{i[u]++;i[v]++;if(a>>u&1)IA++;else IB++}}
   if(i.some((x,v)=>x>c[v]))continue;
   stable++;let D=p*b-C,I=IA+IB;
   for(let side of [1,0]){
    let t=side?b:p,j=side?IA:IB,slack=D-2*j,xsum=0,isum=0,band=0,outer=0;
    for(let v=0;v<n;v++){if((a>>v&1)!==side)continue;let w=(2*c[v]-t)**2;xsum+=(t-c[v])*w;isum+=i[v]*w;if(8*c[v]>=3*t&&8*c[v]<=5*t)band++;else outer+=i[v]}
    if(xsum>slack*t*t||isum>slack*t*t||8*D>5*t*band+128*slack||j*4>band*band+4*outer)throw Error("bad moments");
   }
   if(C===Cmax){maxcuts++;if(D>0){positive++;if(2000*I>=1993*D)throw Error("bad global");ratio=Math.max(ratio,I/D)}}
  }
 }
}
console.log(JSON.stringify({graphs,stable,maxcuts,positive,ratio}));
// Recorded output: {"graphs":6221,"stable":26426,"maxcuts":13028,"positive":12972,"ratio":0.5}
