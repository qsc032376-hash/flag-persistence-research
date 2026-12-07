#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std; using I=long long; using W=__int128_t;
int pc(int a){return __builtin_popcount((unsigned)a);}
const I Q=1024;
bool chord(I u,I w,I l,I d,I j){if(j==Q)return true;return W(l)*(Q*Q+j*j)*(Q-j)<=W(2)*j*j*(Q-j)*u*w+W(2)*j*(Q*Q+j*j)*d;}
int main(){I graphs=0,states=0,cuts=0,blocks=0,pointchecks=0,strict=0,strictpos=0,strictstate=0,zero=0;double maxgain=0;int wh=0,wf=0,wa=0,wu=0,ww=0;for(int n=3;n<=6;n++){
 vector<pair<int,int>> E;int id[6][6]={};for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){id[u][v]=id[v][u]=E.size();E.push_back({u,v});}
 int N=E.size(),full=(1<<N)-1,V=(1<<n)-1;vector<int> tri;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)for(int w=v+1;w<n;w++)tri.push_back((1<<id[u][v])|(1<<id[u][w])|(1<<id[v][w]));
 for(int H=1;H<=full;H++){if(n==6&&pc(H)<6)continue;bool good=true;for(int t:tri)if((H&t)==t){good=false;break;}if(!good)continue;graphs++;int M=full^H;
 for(int F=M;;F=(F-1)&M){int J=H|F,P=0;for(int t:tri)if((J&t)==t)P|=t&H;int L=H^P;states++;int ja[6]={},la[6]={};for(int i=0;i<N;i++){auto[u,v]=E[i];if(J>>i&1){ja[u]|=1<<v;ja[v]|=1<<u;}if(L>>i&1){la[u]|=1<<v;la[v]|=1<<u;}}
 for(int A=1;A<V;A+=2){cuts++;int B=V^A,X=0,Y=0;for(int u=0;u<n;u++){int opp=A>>u&1?B:A;if(pc(la[u]&opp)>pc(opp&~ja[u])){if(A>>u&1)X|=1<<u;else Y|=1<<u;}}if(!X||!Y)continue;int R=A^X,S=B^Y;bool gainstate=false;
 auto check=[&](int U,int Z){I u=pc(U),w=pc(Z);if(!u||!w)return;I l=0,d=0,e=0;for(int v=0;v<n;v++)if(U>>v&1)e+=pc(ja[v]&U);I m=u*u-e;
 for(int v=0;v<n;v++)if(Z>>v&1){I a=pc(la[v]&U),b=pc(U&~ja[v]);l+=a;d+=b;assert(a+b<=u);assert(m>=2*a*(u-b)-a*a);assert(m>=a*a);pointchecks++;}blocks++;
 if(!l)return;I lo=0,hi=Q;assert(!chord(u,w,l,d,lo));while(hi-lo>1){I j=(hi+lo)/2;if(chord(u,w,l,d,j))hi=j;else lo=j;}
 I j=lo,tn=2*j*Q,td=Q*Q+j*j;assert(W(m)*td*td>W(u)*u*tn*tn);
 if(W(tn)*tn*u*w*(l+d)>W(td)*td*l*l){strict++;gainstate=true;if(d)strictpos++;else zero++;double g=double(u*u)*double(tn)*tn/(double(td)*td)-double(u)*l*l/(double(w)*(l+d));if(g>maxgain){maxgain=g;wh=H;wf=F;wa=A;wu=U;ww=Z;}}
 };
 check(R,Y);check(S,X);check(R,S);check(S,R);check(R,B);check(S,A);strictstate+=gainstate;
 }if(!F)break;
 }}cout<<n<<" graphs="<<graphs<<" states="<<states<<" cuts="<<cuts<<" blocks="<<blocks<<" point_checks="<<pointchecks<<" strict_blocks="<<strict<<" strict_positive_d="<<strictpos<<" strict_zero_d="<<zero<<" strict_states="<<strictstate<<" max_gain_raw_M="<<maxgain<<" witness="<<wh<<","<<wf<<","<<wa<<","<<wu<<","<<ww<<endl;
 }}
