// Paired live caps using the original graph inside current neighborhoods.
// Standalone verifier. Integer units P=10^8 for degree and W=10^10 for time.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>
using N = std::int64_t;
using Z = __int128_t;
constexpr N P = 100000000, W = 10000000000;
constexpr int bins = 5000, end = bins/2, start = (3*bins)/10;
constexpr N dx = P/bins;
constexpr N dh = 150, group = 8;
constexpr N threshold = 4087500;
constexpr N first = 19450000;

N ceil_div(Z x, N y) {
    assert(x >= 0 && y > 0);
    return (x+y-1)/y;
}

N root(Z x) {
    assert(x >= 0);
    N y=std::sqrt((long double)x);
    while(Z(y)*y<x) ++y;
    while(y && Z(y-1)*(y-1)>=x) --y;
    assert(Z(y)*y>=x && (y==0 || Z(y-1)*(y-1)<x));
    return y;
}
N variance(N h){ return h-4*h*h/P-threshold; }

// Bound G over the two x-intervals incident to the node k.
N cap(N h, N V, int k){
    N a=(k-1)*dx, b=std::min(P/2,(k+1)*dx);
    N r=h*(P-2*b)-root(Z(V)*b*(P-b)*P);
    if(r<=0) return P-a;
    return P-b-2*(root(r)-1);
}

struct Dual {
    N lam, c;
    N tab[end+1]{}, raw[end*2+1]{};
    Dual(N l,N center):lam(l),c(center*1000000) {
        // cost for unconstrained original degree
        for(int i=0;i<=end*2;i++)
            raw[i]=std::max<N>(0,2*(root(lam*(P*dx*i+lam*c*c))-1-lam*c));
    }
    N price(int i, N G) const {
        if(G<=0) return 10*P;  // positive live mass impossible
        const N w=P*dx*i;
        N a = G<=c ? w/G : (lam*(G*G-c*c)>=w
                             ? raw[i] : (w+lam*(G-c)*(G-c))/G);
        a=std::min(a,10*P);
        // Independent quadratic check at the proposed price. No radicals.
        const N e=std::max<N>(0,G-c);
        assert(a>=0 && a*G<=w+lam*e*e);
        if(2*lam*e>a) assert(a*(a+4*lam*c)<=4*lam*w);
        return a;
    }
    void update(N h,N V){
        std::fill(tab+start, tab+end+1, 10*P);
        for(int k=start;k<=end;k++) {
            N g=cap(h,V,k), f=std::min(P/2,(k+1)*dx);
            for(int j=start;j<=k;j++) {
                N pair=price(k-j,g)+price(bins-k-j,f);
                tab[j]=std::min(tab[j],pair);
            }
        }
    }
    N fee(N h,N V) const {
        N d=std::max(std::abs(2*h-c),std::abs(2*(h+dh)-c));
        return ceil_div(lam*(V*P+d*d),P);
    }
};

struct Point { N mu, e, width; };
std::vector<Point> times(){
    constexpr int n=20000;
    const Z v=n;
    std::vector<Point> result;
    N prev=W/2;
    for(int i=1;i<=n*3/5;i++) {
        Z u=n+i,D=(u*u+v*v)*(u*u+v*v);
        Z m=D-(u*u*u*u-u*u*v*v+2*u*v*v*v);
        N mu_hi=(m*W+D-1)/D, mu_lo=m*W/D;
        N width=(prev-mu_hi)/2;
        assert(width>=0);
        result.push_back({ceil_div(Z(prev+1)*P,W),N(u*v*v*v*P/D),width});
        prev=mu_lo;
    }
    std::reverse(result.begin(),result.end());
    return result;
}

struct Bound {
    N L, limit, K;
};
N loss(N h, N V, const std::vector<Dual>& ds, const std::vector<Point>& points){
    Bound b[end+2]{};
    for(int j=start;j<=end;j++) {
        N z=dx*j;
        b[j].L=ceil_div(2*(h+dh)*z+root(Z(V)*z*(P-z)*P),P);
    }
    for(const auto& d:ds) {
        N fee=d.fee(h,V);
        for(int j=start;j<=end;j++) {
            assert(d.tab[j]>0 || b[j].L>=h+dh);
            N line=(dx*j-fee)*P+d.tab[j]*b[j].L;
            if(line>b[j].limit) {
                b[j].limit=line;
                b[j].K=d.tab[j];
            }
        }
    }
    b[end+1]={h+dh,P*P,0};
    N base=P/4-h-dh, total=base*base*(W/P)/2;
    int j=start;
    for(const auto& point:points) {
        N mu=point.mu*P;
        while(mu>b[j].limit)++j;
        N U=std::min(h+dh,b[j].L);
        if(j>start && b[j-1].K>0) {
            const auto& p=b[j-1];
            assert(mu>p.limit);
            U=std::min(U,p.L+ceil_div(mu-p.limit,p.K));
        }
        total+=point.width*std::max<N>(0,point.e-U);
    }
    return total;
}

#ifdef NDEBUG
#error Assertions are required for the certificate.
#endif
int main(){
    static_assert(P%bins==0 && bins%10==0);
    std::cout<<"upper h endpoint, worst lower h so far, cumulative minimum loss"<<std::endl;
    const auto points=times();
    std::vector<Dual> ds;
    for(int l:{2,3,4,5})
        for(int c:{34,35,36,37,38}) ds.emplace_back(l,c);
    N best=P*W,bh=0,count=0;
    for(N h=first;variance(h)>=0;h+=dh,++count){
        if(count%group==0)
            for(auto& d:ds)d.update(h,variance(h));
        N tot=loss(h,variance(h),ds,points);
        if(tot<best) {best=tot;bh=h;}
        if(count%400==399 || variance(h+dh)<0) {
            std::cout<<h+dh<<" "<<bh<<" "<<best<<std::endl;
        }
    }
    std::cout<<"sigma cutoff, cells, worst lower h, minimum loss"<<std::endl;
    std::cout<<threshold<<" "<<count<<" "<<bh<<" "<<best<<std::endl;
}
