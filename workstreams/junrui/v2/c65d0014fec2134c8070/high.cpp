// g++ -O3 -std=c++17 high.cpp -o high
#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
using namespace std;
using L=long long;
using Z=__int128_t;
constexpr L S=1000000000, step=100000;
L up(Z a,L b){return (a+b-1)/b;}
L root(Z a){
 L r=sqrt((long double)a);
 while(Z(r)*r<a)++r;
 while(Z(r-1)*(r-1)>=a && r>0)--r;
 return r;
}
struct Dual{
 L w,c,price; // 100 times lambda, S times center
 vector<L> table;
 L A(L x,L z){
   // y is a test value for the lower bound, via a quadratic minorant
   // min over f in [0,1-x] of w*f^2-(2wc+100y)*f+w*c^2+100(x-z)
   Z b=Z(w)*c*c+Z(100)*(x-z)*S;
   L cap=S-x;
   if(Z(w)*cap*cap<=b)
     return (b+Z(w)*cap*cap-2*Z(w)*c*cap)/(100*cap);
   L t=root(b*w);
   return max(0LL,(2*(t-1)-2*w*c)/100);
 }
 Dual(L W,L C,L P):w(W),c(C*1000000),price(P*1000000),table(5001){
   for(L j=3000;j<5000;++j){
     L z=j*step,ans=10*S;
     for(L x=z;x<S/2;x+=step)
       ans=min({ans,A(x,z-price)+A(S-x-step,z),A(x,z)+A(S-x-step,z-price)});
     table[j]=ans;
   }
 }
 L budget(L lo,L hi,L V){
   L d=max(abs(2*lo-c),abs(2*hi-c));
   return up(Z(w)*(Z(V)*S+Z(d)*d),100*S);
 }
};
struct Time{L mu,e,width;};
Time point(L i,L n){
 Z u=n+i,v=n,D=(u*u+v*v)*(u*u+v*v);
 Z m=D-(u*u*u*u-u*u*v*v+2*u*v*v*v);
 return {L((m*S+D-1)/D),L(u*v*v*v*S/D),L(m*S/D)};
}
int main(int argc,char**argv){
 if(argc!=4)return 1;
 L sig=stoll(argv[1]),dh=stoll(argv[2]),n=stoll(argv[3]);
 if(sig<38000000||sig>41200000||dh<500||dh>50000||n<500||n>20000)return 2;
 vector<Dual> ds;
 for(L w:{180,270,400,550,750,1000})
   for(L c:{350,365,375})
     ds.emplace_back(w,c,0);
 for(L w:{350,550,800,1100})
   for(L p:{80,160,250})
     ds.emplace_back(w,360,p);
 vector<Time> pts;
 for(int i=0;i<=n;i++)pts.push_back(point(i,n));
 L best=S*S,bh=0,oldbest=S*S;
 for(L lo=194500000;;lo+=dh){
   L hi=lo+dh,V=lo-4*Z(lo)*lo/S-sig;
   if(V<0)break;
   vector<L> fees;
   for(auto& d:ds)fees.push_back(d.budget(lo,hi,V));
   L loss=(S/4-hi)*(S/4-hi)/2,base=loss;
   for(L i=0;i<n;i++){
     L m=pts[i].mu,mu2=pts[i+1].mu;
     L width=(pts[i].width-mu2)/2;
     L e=pts[i+1].e;
     L a=up(2*Z(hi)*m,S),b=up(Z(m)*(S-m),S);
     auto test=[&](L l,bool dual){
       L z=(Z(4)*hi*l+Z(V)*S-root(Z(V)*V*S*S+4*Z(V)*l*(2*hi-l)*S))*S/(8*Z(hi)*hi+2*Z(V)*S);
       z=max(0LL,z);
       L r=l+2*z*max(0LL,lo-l)/S;
       L bracket=b-r-z*max(0LL,S-m-2*hi)/S;
       L diff=max(0LL,r-a);
       if(bracket<0||diff*diff>V*bracket)return false;
       if(dual&&z>=3000*step){
         L j=min(4999LL,z/step);
         // A zero-price rejection at a lower endpoint excludes the whole tail.
         // Positive prices charge the UPPER endpoint of the current interval.
         for(;j<=4999 && j*step<=m;++j){
           bool possible=true;
           for(size_t k=0;k<ds.size();k++){
             if(l*ds[k].table[j]>(m-j*step+fees[k])*S+ds[k].price*((j+1)*step)){
               if(!ds[k].price)return false;
               possible=false;
               break;
             }
           }
           if(possible)return true;
         }
         return false;
       }
       return true;
     };
     L l=0,u=min(hi,e);
     if(test(u,true)){ loss+=width*(e-u);base+=width*(e-u);continue;}
     while(u-l>1){L mid=(l+u)/2;if(test(mid,true))l=mid;else u=mid;}
     loss+=width*(e-u);
     L top=min(hi,e);
     if(!test(top,false)){
       while(top-l>1){L mid=(l+top)/2;if(test(mid,false))l=mid;else top=mid;}
     }
     base+=width*(e-top);
   }
   if(loss<best){best=loss;bh=lo;}
   oldbest=min(oldbest,base);
 }
 cout<<sig<<" "<<dh<<" "<<n<<" "<<bh<<" "<<best<<" "<<oldbest<<"\n";
 return 0;
}
