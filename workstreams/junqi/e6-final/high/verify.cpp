// Fixed directed potentials for the high-density strip, scaled by 2*N*N*S.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace std;
using I=int64_t;
constexpr I S=10000000, N=1200, F=20;
constexpr I B=2*N*N;
I up(I n,I d){ assert(n>=0 && d>0); return (n+d-1)/d; }
I root(I n) {
    assert(0<=n && n<=S*S);
    I l=0,r=S+1;
    while(r-l>1){
        I t=(l+r)/2;
        (t*t<=n ? l : r)=t;
    }
    return l;
}
struct Trim { I x,fee; };
array<Trim,N+1> trim;
void verify(I l,I r,I bound) {
    I z=S*S/4-l*l;
    I step=up((bound*S-l*l)*S,z*F), M=F*step;
    I wa=up(S*(S/2-r),S/2+r), wb=up(S*(S/2+r),S/2-r);
    assert(step<=2400 && wb<=12000000);
    constexpr I absent=-100*B*S;
    static I v[N+1][F+1];
    for(int i=0;i<=N;i++) for(int j=0;j<=N;j++){
        auto a=trim[i], b=trim[j];
        I p=(S-a.x)*(S-b.x);
        for(int f=0;f<=F;f++){
            I m=M-step*max(0,f-1);
            I U=min({S,S-a.x+up(m*a.fee,S),S-b.x+up(m*b.fee,S),
                     up(p+m*(a.fee+b.fee),S)});
            I debit=max(I(0),S-M-U);
            I A=i ? v[j][f]+(2*i-1)*up(wa*U,S) : absent;
            I C=j ? v[j-1][f]+(2*j-1)*up(wb*U,S) : absent;
            I G=f ? v[j][f-1]-B*debit*step/S : absent;
            I value=i+j+f ? max({A,C,G}) : 0;
            assert(value>=A && value>=C && value>=G);
            assert(value>=0 && value<2*B*S);
            v[j][f]=value;
        }
    }
    cout<<l<<" "<<r<<" "<<bound<<" "<<M<<" "<<v[N][F]<<"/"<<B*S<<"\n";
}
int main(){
    for(int i=0;i<=N;i++){
        I x=S*max(0,i-1)/N;
        I fee=x ? up(S*max(S,S+root(S*S-x*x)+1-x),x) : 0;
        trim[i]={x,fee};
    }
    for(I l=0;l<280000;l+=10000) verify(l,l+10000,7800);
}
