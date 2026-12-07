#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int main(){long long graphs=0,cuts=0,strict=0,branch=0;for(int n=3;n<=7;n++){
 vector<pair<int,int>> E; int id[7][7]={};for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){id[u][v]=id[v][u]=E.size();E.push_back({u,v});}int N=E.size(),V=(1<<n)-1;vector<int>T;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)for(int w=v+1;w<n;w++)T.push_back((1<<id[u][v])|(1<<id[u][w])|(1<<id[v][w]));
 for(int H=1;H<(1<<N);H++){
  bool ok=true;for(int t:T)if((H&t)==t){ok=false;break;}if(!ok)continue;graphs++;int adj[7]={};for(int j=0;j<N;j++)if(H>>j&1){auto[u,v]=E[j];adj[u]|=1<<v;adj[v]|=1<<u;}
  for(int A=1;A<V;A+=2){int B=V^A,a=pc(A),b=pc(B),ZA=0,ZB=0,D=a*b;
   for(int u=0;u<n;u++)if(A>>u&1){int c=pc(adj[u]&B);D-=c;if(2*c<=b)ZA|=1<<u;}else if(2*pc(adj[u]&A)<=a)ZB|=1<<u;
   int GA=A^ZA,GB=B^ZB,zA=pc(ZA),zB=pc(ZB),z=zA+zB,s=2*a-n,Dg=pc(GA)*pc(GB),newA=GA;
   for(int u=0;u<n;u++)if(GA>>u&1)Dg-=pc(adj[u]&GB);
   for(int u=0;u<n;u++)if((ZA|ZB)>>u&1)if(pc(adj[u]&GA)<=pc(adj[u]&GB))newA|=1<<u;
   int Inew=0;for(int j=0;j<N;j++)if(H>>j&1){auto[u,v]=E[j];Inew+=((newA>>u&1)==(newA>>v&1));}
   assert(2*Dg<=2*D-b*zA-a*zB+2*zA*zB);
   int lhs=16*Dg,rhs=16*D+s*s-4*n*z+4*z*z;assert(lhs<=rhs-(2*(zA-zB)-s)*(2*(zA-zB)-s));assert(lhs<=rhs);
   int e4=4*D+s*s;assert(lhs<=4*e4-4*n*z+4*z*z);
   int old4=4*D-2*min(a,b)*z+z*z;strict+=rhs<4*old4;
   int diff=4*Inew-z*z;assert(diff<=0||diff*diff<=16*z*z*Dg);
   if(2*e4<=min(a,b)*n){assert(2*z<=n);assert(z*z-n*z+e4>=0);branch++;}
   cuts++;
  }
 }
 cout<<n<<" "<<graphs<<" "<<cuts<<" "<<strict<<" "<<branch<<endl;
}}
