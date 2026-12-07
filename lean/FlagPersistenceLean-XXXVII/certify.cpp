#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>
using I=long long; using W=__int128_t;
constexpr I R=1000000;
I ceildiv(W x,I y){assert(x>=0&&y>0);return (x+y-1)/y;}
I g(I c,I s){return std::max(c*s,2*c*s-s*s);}
// Upper bound on the normalized low-degree support in units of 1/R.
I support(I c,I cap,I missing){
 if(c<=0||g(c,cap)<=2*missing*R)return cap;
 if(!missing)return 0;
 I lo=0,hi=cap;
 while(hi-lo>1){I mid=(hi+lo)/2;if(g(c,mid)>=2*missing*R)hi=mid;else lo=mid;}
 return hi;
}
struct Result{W value;I states;};
Result box(I p,I q,I d,I step){
 I A=q,B=R-p,H=ceildiv(W(q)*(R-q),R), D=d;
 I UA=ceildiv(W(A)*A,2*R),UB=ceildiv(W(B)*B,2*R);
 I na=ceildiv(UA,step),nb=ceildiv(UB,step),nx=ceildiv(D,step);
 auto remain=[&](I i,I total,I count){return i?total-(count-i)*step:0;};
 std::vector<I> eta={0,100,250,500,750,1000,1500,2000,3000,5000,8000,12000,16000,24000,32000,48000,64000,96000,128000,192000};
 eta.erase(std::remove_if(eta.begin(),eta.end(),[&](I e){return e>=p;}),eta.end());
 std::vector<std::vector<I>> SA(na+1),SB(nb+1);
 for(I i=0;i<=na;i++)for(I e:eta)SA[i].push_back(support(p-e,A,remain(i,UA,na)));
 for(I j=0;j<=nb;j++)for(I e:eta)SB[j].push_back(support(R-q-e,B,remain(j,UB,nb)));
 I lo=0,hi=R;while(hi-lo>1){I mid=(hi+lo)/2;if(W(mid)*mid>=W(D)*R)hi=mid;else lo=mid;}I rho=D?hi:0;
 std::vector<std::vector<I>> crossExtra(nx+1,std::vector<I>(eta.size(),H));std::vector<I> internal(nx+1);
 for(I k=0;k<=nx;k++){
  I m=remain(k,D,nx);
  internal[k]=std::min(D,ceildiv(W(rho)*m,p)+ceildiv(W(rho)*m,R-q));
  for(size_t l=0;l<eta.size();l++){I e=eta[l];if(e)crossExtra[k][l]=ceildiv(W(R-2*e)*m,e);else if(m==0)crossExtra[k][l]=0;}
 }
 std::vector<I> prev((na+1)*(nb+1)),cur(prev.size());auto ix=[&](I i,I j){return i*(nb+1)+j;};
 I states=0;
 for(I k=0;k<=nx;k++){
  for(I i=0;i<=na;i++)for(I j=0;j<=nb;j++){
   if(i+j+k==0){cur[0]=0;continue;}
   auto capacity=[&](I x,I y,I z){I cross=H;for(size_t l=0;l<eta.size();l++)cross=std::min(cross,ceildiv(W(SA[x][l])*SB[y][l],R)+crossExtra[z][l]);return std::min(H,cross+internal[z]);};
   I ip=std::min(i+1,na),jp=std::min(j+1,nb),kp=std::min(k+1,nx),best=0;
   if(i)best=std::max(best,cur[ix(i-1,j)]+capacity(i,jp,kp)*(remain(i,UA,na)-remain(i-1,UA,na)));
   if(j)best=std::max(best,cur[ix(i,j-1)]+capacity(ip,j,kp)*(remain(j,UB,nb)-remain(j-1,UB,nb)));
   if(k)best=std::max(best,prev[ix(i,j)]+capacity(ip,jp,k)*(remain(k,D,nx)-remain(k-1,D,nx)));
   cur[ix(i,j)]=best;states++;
  }
  prev.swap(cur);
 }
 // numerator with denominator 2R^2
 return {W(H)*H+2*W(prev[ix(na,nb)]),states};
}
int main(int argc,char**argv){
 I p=std::stoll(argv[1]),q=std::stoll(argv[2]),d=std::stoll(argv[3]),step=std::stoll(argv[4]),width=std::stoll(argv[5]);
 W worst=-1;I pos=0,states=0;for(I a=p;a<q;a+=width){auto x=box(a,std::min(q,a+width),d,step);states+=x.states;if(x.value>worst){worst=x.value;pos=a;}}
 I num=worst,den=2*R*R,z=std::gcd(num,den);std::cout<<p<<" "<<q<<" "<<d<<" "<<step<<" "<<width<<" : "<<num/z<<"/"<<den/z<<" = "<<std::setprecision(15)<<double(num)/den<<" worst="<<pos<<" states="<<states<<" pass="<<(worst*10000000<W(437272)*den)<<"\n";
}
