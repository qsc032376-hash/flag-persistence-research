// Node.js, no dependencies. Exhaustive local-cut rigidity check.
let checks=0,aboveHalf=0,tight=0,graphs=0,maxcuts=0,rectangleChecks=0;
for(let n=3;n<=6;n++){
 let E=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)E.push([u,v]);
 let tri=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)for(let w=v+1;w<n;w++)tri.push([[u,v],[u,w],[v,w]].reduce((s,e)=>s|(1<<E.findIndex(f=>f[0]===e[0]&&f[1]===e[1])),0));
 for(let g=1;g<1<<E.length;g++){
  if(tri.some(t=>(t&g)===t))continue;graphs++;
  let H=E.filter((e,i)=>g>>i&1),Cmax=0,adj=Array(n).fill(0);
  for(let [u,v] of H){adj[u]|=1<<v;adj[v]|=1<<u}
  for(let a=1;a<1<<(n-1);a++)Cmax=Math.max(Cmax,H.filter(([u,v])=>((a>>u)^(a>>v))&1).length);
  for(let a=1;a<1<<(n-1);a++){
   let pop=x=>x.toString(2).replace(/0/g,"").length;
   let p=pop(a),b=n-p,c=Array(n).fill(0),i=Array(n).fill(0),IA=0,IB=0,C=0;
   for(let [u,v] of H){if(((a>>u)^(a>>v))&1){c[u]++;c[v]++;C++}else{i[u]++;i[v]++;if(a>>u&1)IA++;else IB++}}
   if(i.some((x,v)=>x>c[v]))continue;
   let D=p*b-C,I=IA+IB,high=0,B=((1<<n)-1)^a,R=0;
   for(let [u,v] of E){if(!(((a>>u)^(a>>v))&1)||((adj[u]>>v)&1))continue;let U=(a>>u&1)?u:v,V=U===u?v:u;if(3*(b-c[U])>b&&3*(p-c[V])>p)high++}
   for(let subset=a;subset;subset=(subset-1)&a){let common=B;for(let u=0;u<n;u++)if(subset>>u&1)common&=~adj[u];R=Math.max(R,Math.min(pop(subset),pop(common)))}
   if(D<2*IA||D<2*IB||2*I>D+high||high*p*b>9*D*D||Math.max(...i)>R||2*I>n*R)throw Error(JSON.stringify({n,H,a,D,I,IA,IB,high,R}));
   checks++;rectangleChecks++;if(C===Cmax)maxcuts++;
   if(D>0&&2*I===D+high)tight++;
   if(D>0&&2*I>D)aboveHalf++;
  }
 }
}
console.log(JSON.stringify({graphs,checks,maxcuts,rectangleChecks,aboveHalf,tight}));
