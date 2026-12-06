#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;
extern "C" int solve(int n,uint64_t H){
 int b[12][12]={},N=0,M=0,h=0; vector<pair<int,int>> E;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(H>>N&1) E.push_back({i,j}),h++; else b[i][j]=b[j][i]=1<<M++; N++;}
 if(M>23)return -1; if(!h)return 0;
 vector<int> single(h); vector<vector<int>> pairs(h);
 for(int i=0;i<h;i++){auto [u,v]=E[i];for(int z=0;z<n;z++)if(z!=u&&z!=v){int x=b[u][z]|b[v][z];if(!x)return -2; if(!(x&(x-1)))single[i]|=x;else pairs[i].push_back(x);}}
 vector<int> dp(1<<M);for(int s=1;s<(1<<M);s++){int live=0;for(int i=0;i<h;i++)if(!(s&single[i])){bool ok=true;for(int x:pairs[i])if((s&x)==x){ok=false;break;}live+=ok;}int best=0;for(int a=s;a;a&=a-1)best=max(best,dp[s^(a&-a)]);dp[s]=best+live;}
 return h*(h+1)/2+dp.back();
}
