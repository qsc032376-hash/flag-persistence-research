#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint32_t;
int C2(int x){return x*(x-1)/2;} int C3(int x){return x*(x-1)*(x-2)/6;}
int active(int k){if(!k)return 0;int t=2;while(C2(t)<k)++t;return t;}
int grid(int p,int q,int x,int y){int h=p*q-x*y,D=x*y;vector<vector<int>> a(C2(p)+1,vector<int>(C2(q)+1));for(int i=0;i<=C2(p);i++)for(int j=0;j<=C2(q);j++){if(!i&&!j)continue;int r=p-active(i),s=q-active(j);int live=r*s-max(0,x-active(i))*max(0,y-active(j));a[i][j]=live+max(i?a[i-1][j]:-1,j?a[i][j-1]:-1);}return h*(h+1)/2+D*h+a.back().back();}
int exact(int p,int q,int x,int y){int n=p+q,idx[10][10]={},m=0;vector<pair<int,int>> E;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){bool orig=i<p&&j>=p&&!(i<x&&j<p+y);if(orig){E.emplace_back(i,j);idx[i][j]=idx[j][i]=-1;}else idx[i][j]=idx[j][i]=m++;}assert(m<31);vector<vector<U>> wit;for(auto [u,v]:E){vector<U> w;for(int z=0;z<n;z++)if(z!=u&&z!=v){U mask=0;if(idx[u][z]>=0)mask|=1u<<idx[u][z];if(idx[v][z]>=0)mask|=1u<<idx[v][z];assert(mask);w.push_back(mask);}wit.push_back(w);}U N=1u<<m;vector<int> dp(N);for(U S=1;S<N;S++){int live=0;for(auto &w:wit){bool ok=true;for(U r:w)if((S&r)==r){ok=false;break;}live+=ok;}int best=0;for(U b=S;b;b&=b-1)best=max(best,dp[S^(b&-b)]);dp[S]=best+live;}int h=E.size();return h*(h+1)/2+dp.back();}
int main(){int count=0,eq=0,formula=0;for(int n=4;n<=8;n++){int cn=0;for(int p=2;p<=n/2;p++){int q=n-p,K=grid(p,q,0,0);assert(K==exact(p,q,0,0));for(int x=1;x<p;x++)for(int y=1;y<q;y++){int a=exact(p,q,x,y),b=grid(p,q,x,y),D=x*y,guess=K-D*(D+1)/2-x*C3(y);assert(a>=b);count++;cn++;eq+=a==b;formula+=a==guess;if(a!=b||a!=guess)cout<<"DIFF "<<p<<" "<<q<<" "<<x<<" "<<y<<" exact "<<a<<" fill "<<b<<" formula "<<guess<<endl;}}cout<<"n="<<n<<" cases="<<cn<<" cumulative="<<count<<" fill_equal="<<eq<<" formula_equal="<<formula<<endl;}}
