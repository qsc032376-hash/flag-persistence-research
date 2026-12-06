// Exhaustive n=4 check of schedule-wise repair and union-relaxed certificate.
// Run: node verify_repair.js
let cases=0, repairs=0, strict=0;
const edges=[];
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)edges.push([i,j]);
const bit=(i,j)=>1<<edges.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
const pop=x=>x.toString(2).replace(/0/g,"").length;
const live=(h,g)=>{let l=h;edges.forEach(([i,j],k)=>{if(h>>k&1)for(let w=0;w<4;w++)if(w!==i&&w!==j&&(g&bit(i,w))&&(g&bit(j,w)))l&=~(1<<k)});return l};
function* perm(a){if(!a.length){yield [];return}for(let i=0;i<a.length;i++)for(const p of perm(a.filter((_,j)=>j!==i)))yield [a[i],...p]}
for(let j=0;j<64;j++){
 if(live(j,j)!==j)continue;
 for(let h=j;;h=(h-1)&j){
  let F=j^h,T=63^j,D=pop(F),hh=pop(h);
  for(const pi of perm(edges.map((_,k)=>k).filter(k=>!(h>>k&1)))){
   let g=h,L={},A=0,q=hh*(hh+1)/2;
   for(const f of pi){g|=1<<f;L[f]=live(h,g);q+=pop(L[f]);if(F>>f&1)A+=hh-pop(L[f])}
   let W={};for(const e of pi.filter(e=>T>>e&1)){W[e]=h&~live(h,j|(1<<e))}
   let best=Infinity;
   for(let s=T;;s=(s-1)&T){
    let gg=j,U=0,loss=0,relax=0,drop=0,qr=pop(j)*(pop(j)+1)/2;
    for(const f of pi){
     if(!(T>>f&1))continue;
     if(s>>f&1){U|=W[f];gg|=1<<f;qr+=pop(live(j,gg));loss+=pop(U&L[f]);if((L[f]&~live(h,gg))!==(U&L[f]))throw Error("witness")}
     else drop+=pop(L[f]);
     relax+=pop(U&L[f]);
    }
    for(const f of pi){if((T>>f&1)&&!(s>>f&1)){gg|=1<<f;qr+=pop(live(j,gg))}}
    if(q-qr> -D*(D+1)/2-A+drop+loss)throw Error("bound");
    best=Math.min(best,drop+relax);repairs++;
    if(s===0)break;
   }
   if(best<D*(D+1)/2+A)strict++;
   cases++;
  }
  if(h===0)break;
 }
}
console.log({cases,repairs,strict});
// Observed: {cases:43158, repairs:608184, strict:41160}.
// Includes empty H and D=0; counts are labeled schedule cases, not distinct graphs.
// Exhaustive subset minimization, not a test of a max-flow implementation.
