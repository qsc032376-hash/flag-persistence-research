// Exact bound for H_n = {03,12,23} union {0i,1i : 4<=i<n}.
function family(n){
 if(!Number.isInteger(n)||n<5||n>500)throw Error("requires 5..500");
 const k=n-4,choose=t=>t*(t-1)/2,m=3+2*k+choose(k),h=3+2*k;
 const G=Array.from({length:8},()=>[]);
 for(let s=0;s<8;++s)for(let u=0;u<8;++u){
   const A=s&1,B=s&2,C=s&4,x=u&1,y=u&2,z=u&4;
   if((A&&!(x&&(y||z)))||(B&&!(y&&(x||z)))||(C&&!(x&&y)))continue;
   let cost=[+!!x + +!!y + +!!z];
   for(let i=0;i<4;++i){
    const P=i&1,R=i&2;let best=Infinity;
    for(let v=0;v<4;++v){
      const p=v&1,q=v&2;
      if((A&&!q)||(B&&!p)||(C&&!p&&!q)||(P&&!(z&&q&&(x||p)))||(R&&!(z&&p&&(y||q))))continue;
      best=Math.min(best,+!!p + +!!q);
    }
    cost.push(best);
   }
   G[s].push(cost);
 }
 let stride=8*(k+1),prev=new Float64Array(stride*(k+1)),cur=new Float64Array(prev.length);
 let states=0;
 for(let t=0;t<=k;++t){
   for(let d=0;d<=t;++d)for(let a=0;a<=t-d;++a){
     const b=t-d-a,i=d*stride+8*a;
     for(let s=0;s<8;++s){
       states++;
       if(!t&&!s){cur[i]=0;continue}
       let u=Infinity;
       for(let [v,v0,v1,v2,v3] of G[s]){
         if(t&&v3===Infinity)continue;
         u=Math.min(u,v+(k-t)*v0+(a?a*v1:0)+(b?b*v2:0)+(d?d*v3:0));
       }
       const tau=choose(k)-choose(k-t)+u;
       let best=Infinity;
       if(a)best=Math.min(best,prev[i-8+s]);
       if(b)best=Math.min(best,prev[i+s]);
       if(d)best=Math.min(best,cur[i-stride+s],cur[i-stride+8+s]);
       for(let z=s;z;z&=z-1)best=Math.min(best,cur[i+(s^(z&-z))]);
       cur[i+s]=best+tau;
     }
   }
   [prev,cur]=[cur,prev];
 }
 const bound=prev[k*stride+7];
 let loss=3*m-1;
 for(let t=1;t<=k;t++)loss+=2*(1+2*t+choose(k)-choose(k-t));
 const base=h*(h+1)/2 + m*h;
 return {n,k,h,m,states,upper:base-bound,lower:base-loss};
}
for(const n of [5,6,7,8,9,10,12,20,30,50,70,100,200,300]){
 const r=family(n);
 if(r.lower!==r.upper||r.states!==8*(r.k+1)*(r.k+2)*(r.k+3)/6)throw Error(JSON.stringify(r));
 console.log(JSON.stringify(r));
}
