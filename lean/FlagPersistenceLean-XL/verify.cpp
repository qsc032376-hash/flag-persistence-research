#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int main(){
 long long graphs=0,states=0,checks=0,stronger=0;int maxgain=0;
 for(int n=3;n<=6;n++){
  vector<pair<int,int>> E;int ix[6][6]={};for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){ix[u][v]=ix[v][u]=E.size();E.push_back({u,v});}
  int N=E.size(),full=(1<<N)-1;vector<int> tri;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)for(int w=v+1;w<n;w++)tri.push_back((1<<ix[u][v])|(1<<ix[u][w])|(1<<ix[v][w]));
  for(int H=1;H<=full;H++){
   bool ok=true;for(int t:tri)if((H&t)==t){ok=false;break;}if(!ok)continue;
   ++graphs;int h=__builtin_popcount((unsigned)H),rem=full^H;int adj[6]={};for(int i=0;i<N;i++)if(H>>i&1){auto [u,v]=E[i];adj[u]|=1<<v;adj[v]|=1<<u;}
   vector<int> high(n-1);for(int i=0;i<N;i++)if(rem>>i&1){auto [u,v]=E[i];int c=__builtin_popcount((unsigned)(adj[u]&adj[v]));for(int t=1;t<=c;t++)high[t]|=1<<i;}
   for(int s=rem;;s=(s-1)&rem){
    int J=H|s,live=H;for(int t:tri)if((J&t)==t)live&=~t;int dead=H&~live,q=h-__builtin_popcount((unsigned)live);++states;
    int deg[6]={};for(int i=0;i<N;i++)if(dead>>i&1){auto [u,v]=E[i];deg[u]++;deg[v]++;}
    for(int t=1;t<=n-2;t++){
     int r=__builtin_popcount((unsigned)(s&high[t]));int weak=__builtin_popcount((unsigned)(rem&~high[t]));int floor_r=max(0,__builtin_popcount((unsigned)s)-weak);assert(r>=floor_r);
     if(!r)continue;
     int support=0;for(int v=0;v<n;v++)support+=deg[v]>=t;
     assert(support*(support-1)/2>=r);assert(2*q>=t*support);assert(4*q>=4*t*support-support*support);
     int s0=0;while(s0*(s0-1)/2<r)s0++;
     int base=(t*s0+1)/2,improved=max(base,(4*t*s0-s0*s0+3)/4);
     assert(q>=improved);++checks;if(improved>base){stronger++;maxgain=max(maxgain,improved-base);}
    }
    if(!s)break;
   }
  }
  cout<<n<<" "<<graphs<<" "<<states<<" "<<checks<<" "<<stronger<<" "<<maxgain<<endl;
 }
}
