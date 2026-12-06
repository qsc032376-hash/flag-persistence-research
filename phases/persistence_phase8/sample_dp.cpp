#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t; constexpr int LIM=10, NEG=-1000000;
struct Solver{
 int n,m=0; int edge[LIM][LIM]{}; int u[45],v[45]; U full; vector<U> tris; uint16_t adj[LIM];
 Solver(int n):n(n){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){edge[i][j]=edge[j][i]=m;u[m]=i;v[m++]=j;} full=(1ULL<<m)-1; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)tris.push_back((1ULL<<edge[i][j])|(1ULL<<edge[i][k])|(1ULL<<edge[j][k]));}
 void refine(array<int,LIM>& col,int& nc){while(nc<n){pair<U,int> sig[LIM];for(int i=0;i<n;i++){U s=(U)col[i]<<(4*n);for(unsigned a=adj[i];a;a&=a-1)s+=1ULL<<(4*col[__builtin_ctz(a)]);sig[i]={s,i};}sort(sig,sig+n);int count=0;for(int k=0;k<n;k++){if(k&&sig[k].first!=sig[k-1].first)count++;col[sig[k].second]=count;}if(count+1==nc)break;nc=count+1;}}
 U search(array<int,LIM> col,int nc){refine(col,nc);if(nc==n){U out=0;for(int i=0;i<n;i++)for(unsigned a=adj[i];a;a&=a-1){int j=__builtin_ctz(a);if(j>i)out|=1ULL<<edge[col[i]][col[j]];}return out;}
 int sizes[LIM]={};for(int i=0;i<n;i++)sizes[col[i]]++;int c=-1;for(int i=0;i<nc;i++)if(sizes[i]>1&&(c<0||sizes[i]<sizes[c]))c=i;
 U best=~0ULL;unsigned done=0;for(int i=0;i<n;i++)if(col[i]==c){bool twin=false;for(unsigned a=done;a;a&=a-1){int j=__builtin_ctz(a);if(((adj[i]^adj[j])&~((1u<<i)|(1u<<j)))==0){twin=true;break;}}if(twin)continue;done|=1u<<i;auto d=col;for(int j=0;j<n;j++)if(d[j]>c)d[j]++;d[i]=c+1;best=min(best,search(d,nc+1));}return best;}
 U canon(U g){fill(adj,adj+n,0);for(U a=g;a;a&=a-1){int k=__builtin_ctzll(a);adj[u[k]]|=1u<<v[k];adj[v[k]]|=1u<<u[k];}return search({},1);}
 struct S{int total=NEG,disj=NEG;};
 U alive(U g){U covered=0;for(U t:tris)if((t&g)==t)covered|=t;return g&~covered;}
 void run(){unordered_map<U,S> cur,next;cur[0]={0,0};uint64_t total=0; U disjoint[45]={};for(int k=0;k<m;k++)for(int l=0;l<m;l++)if(u[k]!=u[l]&&u[k]!=v[l]&&v[k]!=u[l]&&v[k]!=v[l])disjoint[k]|=1ULL<<l;
 for(int k=0;k<=m;k++){total+=cur.size();next.clear();if(k<m)next.reserve(cur.size()*2);for(auto &kv:cur){U g=kv.first;S s=kv.second;for(U a=full^g;a;a&=a-1){U bit=a&-a;int i=__builtin_ctzll(bit);U raw=g|bit;U live=alive(raw);U h=canon(raw);auto &t=next[h];t.total=max(t.total,s.total+__builtin_popcountll(live));t.disj=max(t.disj,s.disj+__builtin_popcountll(live&disjoint[i]));}}
 if(k==m){auto s=cur.begin()->second;cout<<n<<","<<total<<","<<s.total<<","<<s.disj<<endl;assert(cur.size()==1);}cur.swap(next);}}
};
int main(int argc,char**argv){int low=argc>1?stoi(argv[1]):3,high=argc>2?stoi(argv[2]):low;assert(low>=3&&high<=10);cout<<"n,unlabeled_graphs,Q,D\n";for(int n=low;n<=high;n++)Solver(n).run();}
