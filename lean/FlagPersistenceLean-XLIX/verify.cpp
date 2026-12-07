#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;using I=long long;
int pc(int v){return __builtin_popcount((unsigned)v);}
int main(){I graphs=0,states=0,cuts=0,checked=0,strict=0,strictMax=0;
for(int n=3;n<=6;n++){
 vector<pair<int,int>> E;int idx[6][6]={};for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){idx[u][v]=idx[v][u]=E.size();E.push_back({u,v});}
 int N=E.size(),full=(1<<N)-1,V=(1<<n)-1;vector<int> tri;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)for(int w=v+1;w<n;w++)tri.push_back((1<<idx[u][v])|(1<<idx[u][w])|(1<<idx[v][w]));
 for(int H=1;H<=full;H++){
  if(n==6&&pc(H)<6)continue;bool ok=true;for(int t:tri)if((H&t)==t){ok=false;break;}if(!ok)continue;graphs++;
  int M=full^H;for(int F=M;;F=(F-1)&M){int J=H|F,P=0;for(int t:tri)if((J&t)==t)P|=t&H;int L=H^P;states++;
   int ja[6]={},la[6]={};for(int i=0;i<N;i++){auto[u,v]=E[i];if(J>>i&1){ja[u]|=1<<v;ja[v]|=1<<u;}if(L>>i&1){la[u]|=1<<v;la[v]|=1<<u;}}
   for(int A0=1;A0<V;A0+=2){cuts++;int A=A0,B=V^A,X=0,Y=0;for(int u=0;u<n;u++){int opp=A>>u&1?B:A;if(pc(la[u]&opp)>pc(opp&~ja[u])){if(A>>u&1)X|=1<<u;else Y|=1<<u;}}
    if(!X||!Y)continue;int a=pc(A),b=pc(B),x=pc(X),y=pc(Y);if(x<y){swap(A,B);swap(X,Y);swap(a,b);swap(x,y);}int R=A^X,S=B^Y,r=a-x,s=b-y;
    int d[4]={},l[4]={},eR=0,eS=0,eRX=0;
    for(int i=0;i<N;i++){auto[u,v]=E[i];if(((A>>u)&1)==((A>>v)&1)){if(J>>i&1){if((R>>u&1)&&(R>>v&1))eR++;if(((R>>u&1)&&(X>>v&1))||((R>>v&1)&&(X>>u&1)))eRX++;if((S>>u&1)&&(S>>v&1))eS++;assert(!((X>>u&1)&&(X>>v&1)));assert(!((Y>>u&1)&&(Y>>v&1)));}continue;}if(B>>u&1)swap(u,v);int k=2*int((S>>v)&1)+int((R>>u)&1);d[k]+=!(J>>i&1);l[k]+=(L>>i)&1;}
    assert(l[1]+l[3]<=d[1]+d[3]);assert(l[2]+l[3]<=d[2]+d[3]);
    assert(2*y*y*eR<=r*r*y*y-r*y*(l[1]-d[1])-d[1]*d[1]);
    assert(2*x*x*eS<=s*s*x*x-s*x*(l[2]-d[2])-d[2]*d[2]);
    I k=r*x+s*y,xy=x*y,den=2*xy*xy,lc=l[0]+l[1]+l[2]+l[3],base=(n*n-x*x-y*y)*xy*xy;
    I rhs=base-2*xy*k*lc+(2*xy*k+2*I(x)*x*x*y-den)*d[1]+(2*xy*k+2*I(y)*y*y*x-den)*d[2]+(3*xy*k-den)*d[3]-den*d[0]-I(x)*x*d[1]*d[1]-I(y)*y*d[2]*d[2];
    assert(den*pc(J)<=rhs);
    assert(y*eRX<=r*(x*y-l[0])+r*d[0]+x*(d[1]-l[1]+d[3]));
    I c1=2*xy*k+2*I(x)*x*x*y-den,c2=2*xy*k+2*I(y)*y*y*x-den,c3=3*xy*k-den;
    // Exact relaxation with d0 coefficient K-1 and d1 coefficient max(K/2+c-1,K-1).
    I c1new=max(xy*k+2*I(x)*x*x*y-den,2*xy*k-den),c0new=2*xy*k-den;
    I newrhs=base-2*xy*k*lc+c1new*d[1]+c2*d[2]+c3*d[3]+c0new*d[0]-I(x)*x*d[1]*d[1]-I(y)*y*d[2]*d[2];
    assert(den*pc(J)<=newrhs);
    I D=d[0]+d[1]+d[2]+d[3],B0=base-2*xy*k*lc;
    I oldMax=B0+D*max(c1,c3),B1new=xy*k+2*I(x)*x*x*y-den,B3=2*xy*k;
    I newMax=B0+D*max({B1new,c3,B3});
    assert(den*pc(J)<=newMax);strict+=newMax<oldMax;
    I tangent=32*B0+I(y)*y*den+D*max({32*B1new-8*den,32*c3,32*B3});
    assert(32*den*pc(J)<=tangent);strictMax+=tangent<32*oldMax;checked++;
   }if(!F)break;
  }
 }
 cout<<n<<" "<<graphs<<" "<<states<<" "<<cuts<<" "<<checked<<" "<<strict<<" "<<strictMax<<endl;
}}
