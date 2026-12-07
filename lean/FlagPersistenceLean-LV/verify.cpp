#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;using I=long long;
int pc(int a){return __builtin_popcount((unsigned)a);}
int main(){I graphs=0,states=0,cuts=0,tests=0,strict=0,strictOther=0,positive=0;for(int n=3;n<=6;n++){
 vector<pair<int,int>> E;int id[6][6]={};for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){id[u][v]=id[v][u]=E.size();E.push_back({u,v});}
 int N=E.size(),full=(1<<N)-1,V=(1<<n)-1;vector<int> tri;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)for(int w=v+1;w<n;w++)tri.push_back((1<<id[u][v])|(1<<id[u][w])|(1<<id[v][w]));
 for(int H=1;H<=full;H++){if(n==6&&pc(H)<6)continue;bool good=true;for(int t:tri)if((H&t)==t){good=false;break;}if(!good)continue;graphs++;int M=full^H;
 for(int F=M;;F=(F-1)&M){int J=H|F,P=0;for(int t:tri)if((J&t)==t)P|=t&H;int L=H^P;states++;int ja[6]={},la[6]={};for(int i=0;i<N;i++){auto[u,v]=E[i];if(J>>i&1){ja[u]|=1<<v;ja[v]|=1<<u;}if(L>>i&1){la[u]|=1<<v;la[v]|=1<<u;}}
 for(int A=1;A<V;A+=2){cuts++;int B=V^A,X=0,Y=0;for(int u=0;u<n;u++){int opp=A>>u&1?B:A;if(pc(la[u]&opp)>pc(opp&~ja[u])){if(A>>u&1)X|=1<<u;else Y|=1<<u;}}if(!X||!Y)continue;int R=A^X,S=B^Y;bool improve=false,other=false;
 auto check=[&](int U,int W,int typ){I u=pc(U),w=pc(W);if(!u||!w)return;I l=0,d=0,e=0;for(int v=0;v<n;v++)if(U>>v&1){l+=pc(la[v]&W);d+=pc(W&~ja[v]);e+=pc(ja[v]&U);}assert(l+d<=u*w);I z=l+d;tests++;if(!z)return;assert(w*(u*u-e)*z>=u*l*l);I gain=d*d*(u*w-z);assert(gain>=0);if(typ==0&&gain>0)improve=true;if(typ==0&&l&&gain>0)positive++;if(typ==1&&l>0)other=true;
 for(I k=0;k<=4;k++)assert(16*w*(u*u-e)>=u*(8*k*l-k*k*z));};
 check(R,Y,0);check(S,X,0);check(R,S,1);check(S,R,1);check(R,B,2);check(S,A,2);strict+=improve;strictOther+=other;
 }if(!F)break;
 }}cout<<n<<" graphs="<<graphs<<" states="<<states<<" cuts="<<cuts<<" block_checks="<<tests<<" strict_states="<<strict<<" bad_bad_live_states="<<strictOther<<" positive_live_strict_blocks="<<positive<<endl;
 }}
