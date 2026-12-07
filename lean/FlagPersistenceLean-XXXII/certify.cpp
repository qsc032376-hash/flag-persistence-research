#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <vector>
using I=long long;
constexpr I R=100000, DP=50, DK=25, DY=50;
I up(I a,I b){return (a+b-1)/b;}
I g(I c,I x){return std::max(c*x,2*c*x-x*x);}
struct Case{I lo,hi,e;};
int main(){
  const I den=2*R*R*R;
  for(Case c: std::vector<Case>{{25000,32000,500},{25000,35000,200},{25000,38000,50},{25000,39000,50},{25000,36000,200},{25000,33000,500},{25000,30000,1000}}){
    I worst=-1,wp=0, cells=0, boxes=0;
    for(I p=c.lo;p<c.hi;p+=DP){
      I P=std::min(p+DP,c.hi),a=R-P-c.e,b=R-p;
      I Hlo=p*a/R,Hhi=up(P*(R-P)+(R-2*p)*c.e,R);
      I D=up(P*c.e,R), inside=up(b*c.e,R);
      assert(a>R/2 && Hhi<=R/2);
      I sum=0;
      for(I j=0;j+DK<=Hlo;j+=DK){
        I l=std::max<I>(0,j-inside); ++cells;
        if(!l)continue;
        I beta=p*std::max<I>(0,l-D)/l, best=INT64_MAX;
        for(I y=0;y<b;y+=DY){
          I Y=std::min(y+DY,b);
          if(P*Y<l*R)continue;
          I x=l*R/Y;
          best=std::min(best,g(beta,x)+g(a,y)); ++boxes;
        }
        assert(best!=INT64_MAX);
        sum+=best;
      }
      I u=Hhi*(R-Hhi)*R-DK*sum;
      if(u>worst){worst=u;wp=p;}
    }
    I gcd=std::gcd(worst,den);
    // 0.0437272 = 437272/10000000.
    bool pass= (__int128)worst*10000000 < (__int128)den*437272;
    std::cout<<c.lo<<' '<<c.hi<<' '<<c.e<<": "<<worst/gcd<<'/'<<den/gcd<<" = "<<std::setprecision(15)<<double(worst)/den<<" max_cell="<<wp<<" horizon_cells="<<cells<<" support_boxes="<<boxes<<" excluded="<<pass<<'\n';
  }
}
