// J1: normalized three clocks; based on Junqi's e5-profile integer area 
// bound (7c808e7). No step/width or separate moment hypothesis.
// Build: c++ -O3 -Wall -Wextra -pedantic -std=c++17 verify_three.cpp -o /tmp/check3
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
namespace {
using I = std::int64_t;
constexpr I R=2000, S=R/2, m=40, H=962100, D=m*S, step=1000;
constexpr I den=2*R*R*R*R;
constexpr std::array<I,15> ds={1,2,3,4,6,8,10,12,16,20,24,32,40,48,64};
static_assert(D==40000 && D%step==0 && H-S*(S-m)==2100);
static_assert(H*9984*10 >= 24013*R*R); // H/R^2 >= 0.24013/0.9984
static_assert(23*52<=25*48); // eta <= 1/23
using Row=std::array<I,S+1>;
using Table=std::vector<Row>;
I up(I a,I b) {
    assert(a>=0 && b>0);
    return (a+b-1)/b;
}
I root(I t) {
    assert(t>=0 && t<1001000000000LL);
    I v=static_cast<I>(std::sqrt(static_cast<double>(t)));
    while (v*v>t) --v;
    while ((v+1)*(v+1)<=t) ++v;
    assert(v*v<=t && (v+1)*(v+1)>t);
    return v;
}
// T=i^2. Bound inactive live credit using the current hole upper z.
I inactive(I T,I V,I z,I dead_m) {
    I w=(S-dead_m)*std::min(V,up(z,m));
    if (V*m>z) {
        I hinge=S*V;
        if (T*V>2*S*z) hinge-=z+root(T*V*V-2*S*z*V+z*z);
        w=std::max(w,hinge);
    }
    if (T<=2*S*m)
        w=std::max(w,S*V-std::max<I>(0,T*V-2*S*z)/(2*m));
    assert(w>=0 && w<=S*V);
    return std::min(w,(S-m)*V+H-S*(S-m));
}
void layer(Table &L,I z) {
    assert(z>=0 && z<=D);
    Row W,bound;
    for (I i=0;i<=S;++i) {
        const I T=i*i;
        const I dead_m=T<=2*S*m ? 0 : m+root(T-2*S*m+m*m);
        for(I V=0;V<=S;++V) W[V]=inactive(T,V,z,dead_m);
        I best=0;
        for(I v=0;v<=S;++v){
            best=std::max(best,W[v]+m*(S-v+1));
            bound[v]=std::min(H,best);
        }
        for(I d:ds){
            const I c=up(m*(d+1)*(d+1),2*d);
            best=0;
            for(I v=0;v<=S;++v){
                best=std::max(best,W[v]-c*v);
                bound[v]=std::min(bound[v],best+c*(v+1)+up(z,d));
            }
        }
        for(I j=0;j<=S;++j) L[i][j]=bound[S-j]+up(z,23);
    }
}
// F on entry has already charged previous fill starts; process all
// internal starts at this layer BEFORE advancing the entire layer.
void advance(Table &F,const Table &L,I p,I q,bool fill) {
    for (I i=0;i<=S;++i) for(I j=0;j<=S;++j) {
        const I l=L[std::max<I>(0,i-1)][std::max<I>(0,j-1)];
        assert(l>=0 && l<=H+up(D,23));
        if(i) F[i][j]=std::max(F[i][j],F[i-1][j]+up(l*(2*i-1)*p,q));
        if(j) F[i][j]=std::max(F[i][j],F[i][j-1]+up(l*(2*j-1)*q,p));
    }
    if(fill) for(I i=0;i<=S;++i) for(I j=0;j<=S;++j)
        F[i][j]+=2*step*L[std::max<I>(0,i-1)][std::max<I>(0,j-1)];
}
}
int main(){
    Table L(S+1),F(S+1),G(S+1);
    for(auto &row:F) row.fill(-100000000000000LL);
    F[0][0]=0; G=F;
    for(I z=D;z>=0;z-=step){
        layer(L,std::min(z+step,D));
        advance(F,L,495,505,z>0);
        advance(G,L,520,480,z>0);
    }
    constexpr I prefix=(S*S-D)*(S*S-D);
    const I l=F[S][S]+prefix, r=G[S][S]+prefix;
    std::cout<<"a=.495 upper "<<l<<"/"<<den<<"\na=.520 upper "<<r<<"/"<<den<<"\n";
    assert(l==1399019963407LL && r==1392339466370LL);
    assert(std::max(l,r)*100000<4372*den);
}
