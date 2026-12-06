#include <bits/stdc++.h>
using namespace std;using U=uint32_t;
struct Solver{
 int n,p; vector<pair<int,int>> H,R;vector<U> base; U missing=0,left=0,right=0; vector<int> dp;vector<vector<U>> kill;vector<vector<U>> witness; U ALL;
 void init(int a,int b,int c,int e){p=a+c;n=p+b+e;base.resize(n);int idx[16][16];memset(idx,-1,sizeof idx);
 for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){if(u<p&&v>=p&&(u<a||v<p+b)){H.push_back({u,v});base[u]|=1u<<v;base[v]|=1u<<u;}else{U bit=1u<<R.size();if(v<p)left|=bit;else if(u>=p)right|=bit;else missing|=bit;idx[u][v]=idx[v][u]=R.size();R.push_back({u,v});}}
 ALL=(1u<<R.size())-1;
 auto requirements=[&](int u,int v){vector<U> z;for(int w=0;w<n;w++)if(w!=u&&w!=v){U m=0;if(idx[u][w]>=0)m|=1u<<idx[u][w];if(idx[v][w]>=0)m|=1u<<idx[v][w];z.push_back(m);}sort(z.begin(),z.end());z.erase(unique(z.begin(),z.end()),z.end());vector<U> keep;for(U m:z){bool good=true;for(U t:keep)if((m&t)==t){good=false;break;}if(good)keep.push_back(m);}return keep;};
 for(auto [u,v]:H)kill.push_back(requirements(u,v));for(auto [u,v]:R)witness.push_back(requirements(u,v));
 }
 bool legal(int i,U s){if(!((1u<<i)&missing))return true;for(U t:witness[i])if((t&s)==t)return true;return false;}
 int live(U s){int v=0;for(auto &z:kill){bool ok=true;for(U t:z)if((t&s)==t){ok=false;break;}v+=ok;}return v;}
 int restrict_side(U side){unordered_map<U,int> memo;function<int(U)> f=[&](U s){if((s&missing)==missing)return dp[s];if(auto it=memo.find(s);it!=memo.end())return it->second;int best=-1000000;U t=(side|missing)&~s;while(t){int i=__builtin_ctz(t);t&=t-1;if(legal(i,s))best=max(best,f(s|(1u<<i)));}return memo[s]=live(s)+best;};return f(0);}
 array<int,3> solve(){dp.resize((size_t)ALL+1);for(int64_t si=ALL-1;si>=0;--si){U s=si,t=ALL^s;int best=-1000000;while(t){int i=__builtin_ctz(t);t&=t-1;if(legal(i,s))best=max(best,dp[s|(1u<<i)]);}dp[s]=live(s)+best;}int prefix=H.size()*(H.size()-1)/2;return {dp[0]+prefix,restrict_side(left)+prefix,restrict_side(right)+prefix};}
};
int main(){cout<<"n,a,b,c,e,states,unrestricted,left_only,right_only,one_side_gap\n";for(int n=4;n<=10;n++)for(int p=2;p<=n/2;p++){int q=n-p;for(int c=1;c<p;c++)for(int e=1;e<q;e++){if(p==q&&c>e)continue;int l=n*(n-1)/2-p*q+c*e;if(l>22)continue;Solver S;S.init(p-c,q-e,c,e);auto v=S.solve();cout<<n<<","<<p-c<<","<<q-e<<","<<c<<","<<e<<","<<(1u<<l)<<","<<v[0]<<","<<v[1]<<","<<v[2]<<","<<v[0]-max(v[1],v[2])<<endl;}}}
