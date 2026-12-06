#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std; using W=__int128_t;
int main(){long long graphs=0,checks=0,better=0,ranktight=0,strictLocal=0;int maxgain=0;for(int n=3;n<=7;n++){vector<pair<int,int>> E;int id[7][7]={};for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){id[u][v]=id[v][u]=E.size();E.push_back({u,v});}int N=E.size();vector<int> T;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)for(int z=v+1;z<n;z++)T.push_back((1<<id[u][v])|(1<<id[u][z])|(1<<id[v][z]));for(int H=1;H<(1<<N);H++){bool ok=true;for(int t:T)if((H&t)==t){ok=false;break;}if(!ok)continue;graphs++;int h=__builtin_popcount((unsigned)H),adj[7]={},d[7]={};for(int i=0;i<N;i++)if(H>>i&1){auto[u,v]=E[i];adj[u]|=1<<v;adj[v]|=1<<u;d[u]++;d[v]++;}int sq=0;for(int v=0;v<n;v++)sq+=d[v]*d[v];int sig=n*h-sq,ss=0;for(int i=0;i<N;i++)if(!(H>>i&1)){auto[u,v]=E[i];ss+=d[u]+d[v]-2*__builtin_popcount((unsigned)(adj[u]&adj[v]));}assert(ss==2*sig);
for(int t=1;t<=n-1;t++){int w=0,b[7]={};vector<int> weights;int obs=0;for(int i=0;i<N;i++)if(!(H>>i&1)){auto[u,v]=E[i];int c=__builtin_popcount((unsigned)(adj[u]&adj[v]));if(d[u]+d[v]<=n+t-3)weights.push_back(max(0,d[u]+d[v]-2*(t-1)));if(c<t){w++;b[u]++;b[v]++;obs+=max(0,d[u]+d[v]-2*(t-1));}}assert(obs<=2*sig);sort(weights.begin(),weights.end());int r=0,sum=0;for(int a:weights){if(sum+a>2*sig)break;sum+=a;r++;}assert(w<=r);ranktight+=r==w;
int sumlocal=0;for(int u=0;u<n;u++){int L=(n-d[u])*d[u]+2*h;for(int v=0;v<n;v++)if(adj[u]>>v&1)L-=3*d[v];int actual=0;vector<int> costs;for(int v=0;v<n;v++)if(u!=v&&!(adj[u]>>v&1)){int c=__builtin_popcount((unsigned)(adj[u]&adj[v]));actual+=d[u]+d[v]-2*c;if(d[u]+d[v]<=n+t-3)costs.push_back(max(0,d[u]+d[v]-2*(t-1)));}assert(L==actual);sort(costs.begin(),costs.end());int z=0,q=0;for(int a:costs){if(q+a>L)break;q+=a;z++;}assert(b[u]<=z);sumlocal+=z;}assert(w<=sumlocal/2);strictLocal+=sumlocal/2<r;
// (2h_norm-gamma)*w_norm <= L+ (43/250)*w_norm*(1-1/n-2h_norm-2w_norm), gamma=(t-1)/n.
auto pass=[&](int x,int k){ // k=0 old 1/8 coefficient, k=1 new 43/250
 W lhs=W(2*h-(t-1)*n)*x; W L=W(h)*n*n-4*W(h)*h;
 if(!k)return 8*(lhs-L)<=W(x)*(n*n-2*x);
 return 250*(lhs-L)<=43*W(x)*(n*n-n-2*h-2*x);
};assert(pass(w,0)&&pass(w,1));int a=0,c=0;for(int x=0;x<=N-h;x++){if(pass(x,0))a=x;if(pass(x,1))c=x;}assert(w<=a&&w<=c);better+=c<a;maxgain=max(maxgain,a-c);checks++;}
}cout<<n<<" "<<graphs<<" "<<checks<<" "<<better<<" "<<ranktight<<" "<<strictLocal<<" "<<maxgain<<endl;}}
