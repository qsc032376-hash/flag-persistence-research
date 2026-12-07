#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <numeric>
#include <vector>
using I=long long; using W=__int128_t;
constexpr I R=1000000, DP=500, DK=250, DY=500;
I up(W x,I y){return (x+y-1)/y;}
I g(I c,I x){return std::max(c*x,2*c*x-x*x);}
struct Case{I lo,hi,d,eta;};
int main(){
 I den=2*R*R*R;
 for(Case c:std::vector<Case>{{250000,320000,30,11000},{250000,350000,5,4500},{350000,380000,1,2000},{490000,500000,1,2000},{480000,500000,1,2000},{250000,300000,100,20000},{250000,320000,50,15000},{490000,500000,2,3000}}){
 I worst=-1,wp=0,boxes=0,cells=0;
 for(I p=c.lo;p<c.hi;p+=DP){
 I q=std::min(p+DP,c.hi),b=R-p,al=p-c.eta,bl=R-q-c.eta;
 I hlo=p*(R-p)/R-c.d,hhi=up(W(q)*(R-q),R);
 I loss=c.d+up(W(c.d)*(R-2*c.eta),c.eta);
 I sum=0;
 for(I k=0;k+DK<=hlo;k+=DK){++cells;I L=std::max<I>(0,k-loss);if(!L)continue;
 I best=INT64_MAX;
 for(I y=0;y<b;y+=DY){I Y=std::min(b,y+DY);if(W(q)*Y<W(L)*R)continue;I x=L*R/Y;best=std::min(best,g(al,x)+g(bl,y));++boxes;}
 assert(best!=INT64_MAX);sum+=best;
 }
 I u=hhi*(R-hhi)*R-DK*sum;if(u>worst){worst=u;wp=p;}
 }
 I g0=std::gcd(worst,den);bool pass=W(worst)*10000000<W(den)*437272;
 std::cout<<c.lo<<' '<<c.hi<<' '<<c.d<<' '<<c.eta<<" : "<<worst/g0<<'/'<<den/g0<<" = "<<std::setprecision(16)<<double(worst)/den<<" cell="<<wp<<" cells="<<cells<<" boxes="<<boxes<<" excluded="<<pass<<std::endl;
 }
}
