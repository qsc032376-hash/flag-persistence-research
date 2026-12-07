#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;using I=long long;
int pc(int v){return __builtin_popcount((unsigned)v);}
int main(){I graphs=0,states=0,cuts=0,checked=0,strict=0,strictMax=0,sgain=0,tests=0;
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
    // All-live-neighbor coupling.
    assert(y*eRX<=r*(x*y-l[0])+r*(d[0]+d[2])+x*(d[1]+d[3]-l[1]-l[3]));
    I D=d[0]+d[1]+d[2]+d[3],Bbase=base-2*xy*k*lc;
    // Coefficients in units 1/(8xy), multiplied by x for the additional r/x factor.
    I den2=8*xy*x,bb=4*xy*x*(n*n-x*x-y*y)-8*k*x*lc;
    assert(lc<=xy-d[0]+d[1]+d[2]+2*d[3]-l[3]);
    I oldbest=bb+D*max({(4*k+8*I(x)*x-8*xy)*x,(12*k-8*xy)*x,8*k*x}),newbest=oldbest;
    for(I tau=1;tau<=4;tau++){
      I inc=tau*s*y, main=(4*k+8*I(x)*x-8*xy-inc)*x, c0=(8*k-8*xy)*x;
      I c2old=(8*k+8*I(y)*y-8*xy+inc)*x,c3old=(12*k-8*xy+inc)*x;
      I c2new=(8*k+8*I(y)*y-8*xy)*x+inc*r,c3new=(12*k-8*xy)*x;
      I old=bb+D*max({I(0),main,c0,c2old,c3old}),newb=bb+D*max({I(0),main,c0,c2new,c3new});
      assert(den2*pc(J)<=newb);
      I tangent=32*bb+D*max({I(0),32*main-8*den2,32*c0,32*c2new,32*c3new})+den2*y*y;
      assert(32*den2*pc(J)<=tangent);
      oldbest=min(oldbest,old);newbest=min(newbest,newb);
      // support multiplier eta = 1/4, 1/2, 1, 2, both old and new branches, theta=0 or 1/4.
      for(I eta4:{I(1),I(2),I(4),I(8)})for(int mode=0;mode<2;mode++){
        I C2=mode?c2new:c2old,C3=mode?c3new:c3old;
        I base4=4*bb+eta4*den2*(xy-lc), m1=4*main+eta4*den2,m2=4*C2+eta4*den2,m3=4*C3+2*eta4*den2,m0=4*c0-eta4*den2;
        I bound=base4+D*max({I(0),m1,m2,m3,m0});
        assert(4*den2*pc(J)<=bound);
        assert(128*den2*pc(J)<=32*base4+D*max({I(0),32*m1-32*den2,32*m2,32*m3,32*m0})+4*den2*y*y);
        tests+=2;
        // Compare to the running old bound over processed tau choices.
        if(bound<4*oldbest)sgain++;
      }
    }
    strict+=newbest<oldbest;strictMax+=newbest<bb+D*max({(4*k+8*I(x)*x-8*xy)*x,(12*k-8*xy)*x,8*k*x});checked++;
   }if(!F)break;
  }
 }
 cout<<n<<" "<<graphs<<" "<<states<<" "<<cuts<<" "<<checked<<" "<<strict<<" "<<strictMax<<" "<<tests<<" "<<sgain<<endl;
}}
