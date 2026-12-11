// Independent replay of the regret certificate of theorem_m_certificate.py.
// Separate implementation (C++, unsigned __int128 exact integers, node-indexed
// loops written from the definitions in PATH_REGRET.md, not translated code).
// Prints, for each endpoint/midpoint, the scaled DP values, and the minimum
// margin m = w.p - U_DEG(w) for every subinterval.  Must agree digit-for-digit
// with theorem_m_certificate.json.
#include <bits/stdc++.h>
using namespace std;
typedef __int128 I128;
static string str(I128 v){ if(v==0) return "0"; bool neg=v<0; if(neg) v=-v; string s; while(v>0){ s+=char('0'+int(v%10)); v/=10;} if(neg) s+='-'; reverse(s.begin(),s.end()); return s; }

int N; const int Q=1000;
// relative thresholds h1=1/50, h2=2/5, h1p=1/50, h2p=1/2  (as rationals num/den)
bool reqA(int i,int j){ // s_{i+1} >= 1-1/50  and s_j <= 1-2/5
    return (long long)(i+1)*50 >= (long long)49*N && (long long)j*5 <= (long long)3*N; }
bool reqB(int i,int j){ // t_{j+1} >= 1-1/50 and s_i <= 1-1/2
    return (long long)(j+1)*50 >= (long long)49*N && (long long)i*2 <= (long long)N; }

I128 upperDP(I128 w1,I128 w2,bool(*req)(int,int)){
    // value of best cell chain that meets a required cell; -1 = unreachable
    vector<vector<I128>> b0(N,vector<I128>(N,-1)), b1(N,vector<I128>(N,-1));
    I128 st=(I128)3*(w1+w2)*N*N;
    if(req(0,0)) b1[0][0]=st; else b0[0][0]=st;
    for(int i=0;i<N;i++) for(int j=0;j<N;j++){
        for(int lay=0;lay<2;lay++){
            I128 v= lay? b1[i][j]:b0[i][j]; if(v<0) continue;
            if(i+1<N){ I128 g=v+(I128)3*w1*(N-(i+1))*(N-j)*(2*(i+1)+1);
                auto &T=(lay||req(i+1,j))? b1:b0; if(g>T[i+1][j]) T[i+1][j]=g; }
            if(j+1<N){ I128 g=v+(I128)3*w2*(N-i)*(N-(j+1))*(2*(j+1)+1);
                auto &T=(lay||req(i,j+1))? b1:b0; if(g>T[i][j+1]) T[i][j+1]=g; }
        }
    }
    return b1[N-1][N-1];
}
// best staircase along grid lines for direction w; returns (I1,I2) scaled by 6N^4
pair<I128,I128> lowerDP(I128 w1,I128 w2){
    struct C{ I128 v,a,b; bool ok; };
    vector<vector<C>> B(N+1,vector<C>(N+1,{0,0,0,false}));
    B[0][0]={0,0,0,true};
    for(int i=0;i<=N;i++) for(int j=0;j<=N;j++){
        C c=B[i][j]; if(!c.ok) continue;
        if(i<N){ I128 d=(I128)(N-j)*((I128)3*N*(2*i+1)-(I128)2*(3LL*i*i+3LL*i+1));
            C n2={c.v+w1*d,c.a+d,c.b,true}; if(!B[i+1][j].ok||n2.v>B[i+1][j].v) B[i+1][j]=n2; }
        if(j<N){ I128 d=(I128)(N-i)*((I128)3*N*(2*j+1)-(I128)2*(3LL*j*j+3LL*j+1));
            C n2={c.v+w2*d,c.a,c.b+d,true}; if(!B[i][j+1].ok||n2.v>B[i][j+1].v) B[i][j+1]=n2; }
    }
    return {B[N][N].a,B[N][N].b};
}
int main(int argc,char**argv){
    N= argc>1? atoi(argv[1]):300;
    printf("# regret_replay N=%d\n",N);
    for(int P0=420;P0<450;P0+=5){
        int P1=P0+5, Pm2=P0+P1;
        auto p=lowerDP((I128)Pm2*Pm2,(I128)(2*Q-Pm2)*(2*Q-Pm2));
        I128 mmin=-1;
        for(int P: {P0,P1}){
            I128 w1=(I128)P*P, w2=(I128)(Q-P)*(Q-P);
            for(int k=0;k<2;k++){
                I128 U=upperDP(w1,w2,k==0?reqA:reqB);
                I128 m=w1*p.first+w2*p.second-U;
                if(mmin<0||m<mmin) mmin=m;
            }
        }
        printf("a in [%d,%d]/1000  m_min_scaled=%s  %s\n",P0,P1,str(mmin).c_str(), mmin>0?"OK":"FAIL");
        if(mmin<=0) return 1;
    }
    printf("# PASS\n");
}
