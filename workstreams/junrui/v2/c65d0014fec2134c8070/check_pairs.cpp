// Independent lower-bound test: minimize the cleared quadratic exactly.
#define main original_driver
#include "high.cpp"
#undef main
#include <cassert>
void check(const Dual& d,L x,L z,L p,L y){
 // Cost(d0) - y*d0 on [0,1-x] after clearing denominators.
 Z a=d.w,b=2*a*d.c+100*Z(y),c=a*d.c*d.c+100*Z(S)*(x-z+p);
 Z cap=S-x;
 assert(y>=0);
 if(b>=2*a*cap)assert(a*cap*cap-b*cap+c>=0);
 else assert(4*a*c>=b*b);
}
int main(){
 L count=0;
 auto run=[&](L w,L c,L p){
   Dual d(w,c,p);
   for(L j=3000;j<5000;++j){
     L z=j*step;
     for(L x=z;x<S/2;x+=step){
       for(L b:{0LL,d.price}){
         L y=d.A(x,z-b);
         check(d,x,z,b,y);
         check(d,S-x-step,z,d.price-b,max(0LL,d.table[j]-y));
         ++count;
       }
     }
   }
 };
 for(L w:{180,270,400,550,750,1000})for(L c:{350,365,375})run(w,c,0);
 for(L w:{350,550,800,1100})for(L p:{80,160,250})run(w,360,p);
 cout<<count<<" oriented intervals checked\n";
}
