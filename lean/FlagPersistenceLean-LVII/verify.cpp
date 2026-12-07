#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;using I=long long;using W=__int128_t;
int pc(int a){return __builtin_popcount((unsigned)a);}
const I Q=1024;
bool chord(I u,I w,I l,I d,I j){if(j==Q)return true;return W(l)*(Q*Q+j*j)*(Q-j)<=W(2)*j*j*(Q-j)*u*w+W(2)*j*(Q*Q+j*j)*d;}
I sup(I num,I den,I i){ I c=8-i; if(W(64)*num>=W(c)*c*den)return min(Q,I((W(8)*num*Q+W(c)*den-1)/(W(c)*den))); I lo=0,hi=c*Q/8;while(hi-lo>1){I j=(hi+lo)/2;if((W(2)*c*j*Q-W(8)*j*j)*den>=W(8)*Q*Q*num)hi=j;else lo=j;}return hi;}
int main(){I actual[7][37][8]={},old[1025][8]={};for(I u=1;u<=6;u++)for(I m=0;m<=u*u;m++)for(I i:{I(0),I(1),I(2),I(4),I(6)})actual[u][m][i]=sup(m,u*u,i);for(I k=0;k<=Q;k++){I tn=2*k*Q,td=Q*Q+k*k;for(I i:{I(0),I(1),I(2),I(4),I(6)})old[k][i]=sup(tn*tn,td*td,i);}I thresholdChecks=0,thresholdGain=0,thresholdPositive=0;I graphs=0,states=0,cuts=0,blocks=0,strict=0,strictpos=0,strictstate=0,strict2=0;int wh=0,wf=0,wu=0,ww=0;double maxgain=0;for(int n=3;n<=6;n++){
 vector<pair<int,int>> E;int id[6][6]={};for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){id[u][v]=id[v][u]=E.size();E.push_back({u,v});}
 int N=E.size(),full=(1<<N)-1,V=(1<<n)-1;vector<int> tri;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)for(int w=v+1;w<n;w++)tri.push_back((1<<id[u][v])|(1<<id[u][w])|(1<<id[v][w]));
 for(int H=1;H<=full;H++){if(n==6&&pc(H)<6)continue;bool good=true;for(int t:tri)if((H&t)==t){good=false;break;}if(!good)continue;graphs++;int F0=full^H;
 for(int F=F0;;F=(F-1)&F0){int J=H|F,P=0;for(int t:tri)if((J&t)==t)P|=t&H;int L=H^P;states++;int ja[6]={},la[6]={};for(int i=0;i<N;i++){auto[u,v]=E[i];if(J>>i&1){ja[u]|=1<<v;ja[v]|=1<<u;}if(L>>i&1){la[u]|=1<<v;la[v]|=1<<u;}}
 for(int A=1;A<V;A+=2){cuts++;int B=V^A,X=0,Y=0;for(int u=0;u<n;u++){int opp=A>>u&1?B:A;if(pc(la[u]&opp)>pc(opp&~ja[u])){if(A>>u&1)X|=1<<u;else Y|=1<<u;}}if(!X||!Y)continue;int R=A^X,S=B^Y;bool gainstate=false;
 auto check=[&](int U,int Z){I u=pc(U),w=pc(Z);if(!u||!w)return;I l=0,d=0,eu=0,ew=0;for(int v=0;v<n;v++){if(U>>v&1){l+=pc(la[v]&Z);d+=pc(Z&~ja[v]);eu+=pc(ja[v]&U);}if(Z>>v&1)ew+=pc(ja[v]&Z);}I mu=u*u-eu,mw=w*w-ew;blocks++;assert(l+d<=u*w);assert(W(mu)*mw+W(d)*d>=W(l)*l);assert(W(mu)*mw*(l+d)>=W(u)*w*l*(l-d));if(!l)return;
 I lo=0,hi=Q;while(hi-lo>1){I j=(hi+lo)/2;if(chord(u,w,l,d,j))hi=j;else lo=j;}I tn=2*hi*Q,td=Q*Q+hi*hi;
 bool gu=W(u)*w*l*(l-d)*td*td>W(mu)*w*w*tn*tn*(l+d);bool gw=W(u)*w*l*(l-d)*td*td>W(mw)*u*u*tn*tn*(l+d);
 bool g2=W(l*l-d*d)*td*td>W(mu)*w*w*tn*tn||W(l*l-d*d)*td*td>W(mw)*u*u*tn*tn;
 if(gu||gw){strict++;strictpos+=d>0;gainstate=true;double old=double(tn)*tn/(double(td)*td),p=double(l)/(u*w),q=double(d)/(u*w);double gain=max(p*(p-q)/(p+q)/(double(mu)/(u*u)),p*(p-q)/(p+q)/(double(mw)/(w*w)))-old;if(gain>maxgain){maxgain=gain;wh=H;wf=F;wu=U;ww=Z;}}
 if(g2)strict2++;
 bool tg=false;
 for(I i:{I(0),I(1),I(2),I(4),I(6)})for(I j:{I(0),I(1),I(2),I(4),I(6)}){
 if(d && (!i||!j))continue;
 I mult=d?i*j:1,loss=d?((8-i)*j+(8-j)*i):0;
 auto test=[&](I a,I b){return W(l)*Q*Q*mult<=W(u)*w*a*b*mult+W(d)*Q*Q*loss;};
 assert(test(actual[u][mu][i],actual[w][mw][j]));thresholdChecks++;
 if(!test(actual[u][mu][i],old[hi][j])||!test(old[hi][i],actual[w][mw][j]))tg=true;
 }
 thresholdGain+=tg;thresholdPositive+=tg&&d>0;
 };check(R,Y);check(S,X);check(R,S);check(R,B);check(S,A);check(A,B);strictstate+=gainstate;
 }if(!F)break;
 }}cout<<n<<" graphs="<<graphs<<" states="<<states<<" cuts="<<cuts<<" blocks="<<blocks<<" strict_joint="<<strict<<" positive_missing="<<strictpos<<" strict_states="<<strictstate<<" pair_bound_gain="<<strict2<<" threshold_checks="<<thresholdChecks<<" threshold_gain="<<thresholdGain<<" threshold_positive="<<thresholdPositive<<" max_normalized_gain="<<maxgain<<" witness="<<wh<<","<<wf<<","<<wu<<","<<ww<<endl;
 }}
