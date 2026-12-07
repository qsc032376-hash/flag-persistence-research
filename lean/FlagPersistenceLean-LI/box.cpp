#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;using I=long long;using W=__int128_t;const I R=1000000000;
I fl(W x,I y){return x/y;} I ce(W x,I y){return (x+y-1)/y;}
struct Box{I xl,xu,yl,yu;int d;};
pair<int,I> cell(I t,I L,I e,I al,I au){
 I diff=max({I(0),al-R/2,R/2-au});e-=fl(W(diff)*diff,R);
 if(e<0)return {1,0};I L0=L-2*e;if(L0<=0)return {0,0};
 I X=au,Y=R-al,x0=fl(W(L0)*R,Y),y0=fl(W(L0)*R,X);if(!x0||!y0)return {0,0};
 vector<Box> st{{x0,X,y0,Y,0}};I cnt=0;
 while(!st.empty()){
 auto [xl,xu,yl,yu,d]=st.back();st.pop_back();cnt++;yu=min(yu,xu);
 if(xl>xu||yu<yl||W(xu)*yu<W(L0)*R||xl+yl>R)continue;
 I K=0;if(xu<al){K=fl(W(al-xu)*R,yu)+fl(W(R-al-yu)*R,xu);}else if(R-xu-yu>0)K=fl(W(R-xu-yu)*R,xu);
 I base=R/2-fl(W(xl)*xl+W(yl)*yl,2*R);
 I B1=base-fl(W(2*L-e)*K,2*R)+ce(W(e)*(xu-yl),yl);
 I B2=base-fl(W(2*L-3*e)*K,2*R)-e;
 I B3=base-fl(W(L-e)*K,R);
 if(max({B1,B2,B3})<t)continue;
 auto tangent=[&](I b1,I other){I theta=0;if(e>0&&b1>other)theta=min({fl(W(e)*R*1000,yu*yu),fl(W(b1-other)*1000,e),I(100000)});I pen=ce(W(theta)*theta*yu*yu,2*R*1000000LL);return max(b1-fl(W(e)*theta,1000),other)+pen;};
 if(tangent(B1,max(B2,B3))<t)continue;
 // beta=min(c,K/2+tau*B0), B0=(1-a-y)/(2x).
 I blo=fl(W(max(I(0),R-au-yu))*R,2*xu),bhi=ce(W(max(I(0),R-al-yl))*R,2*xl);
 // d0 coefficient <=K-1; d2 branch retains exact c' upper (<=1).
 I C0=B3-e;
 I C2=B3-fl(W(e)*max(I(0),xl-yu),xl);
 // tau chosen from a fixed grid, all choices safe; cap B1 alternative K-1 separately.
 bool good=false;
 for(I tau:{I(250),I(500),I(750),I(1000)}){
  I inc=ce(W(e)*tau*bhi,1000*R),dec=fl(W(e)*tau*blo,1000*R);
  I c1=B1-dec,cOther=max({B2+inc,C2+inc,C0,base-fl(W(L)*K,R)});
  if(tangent(c1,cOther)<t){good=true;break;}
  I ratio=ce(W(max(I(0),au-xl))*R,xl);
  I cross=ce(W(inc)*ratio,R);
  I cOtherNew=max({B2,C2+cross,C0,base-fl(W(L)*K,R)});
  if(tangent(c1,cOtherNew)<t){good=true;break;}
  // Support budget multiplier: L - xy <= -d0+d1+d2+2d3.
  I mass=ce(W(xu)*yu,R);
  if(mass<L-e && e>0){
    // optimize the intersection of the d3 branch and the other branches, ignoring tangent initially.
    for(I b2:{B2,B2+inc}){
     I m1=max({c1,C2+(b2==B2?cross:inc),C0,base-fl(W(L)*K,R)});
     I eta=min(I(100000),max(I(0),fl(W(max(I(0),m1-b2))*1000,e)));
     I v=ce(W(e)*eta,1000),loss=fl(W(L-mass)*eta,1000);
     if(tangent(c1+v,max({b2+2*v,C2+(b2==B2?cross:inc)+v,C0,base-fl(W(L)*K,R)}))-loss<t){good=true;break;}
    }
  }
  if(good)break;
 }
 if(good)continue;
 if(d>=30||cnt>250000)return {0,cnt};
 if(xu-xl>=yu-yl){I m=(xl+xu)/2;if(m==xl)return {0,cnt};st.push_back({xl,m,yl,yu,d+1});st.push_back({m,xu,yl,yu,d+1});}
 else{I m=(yl+yu)/2;if(m==yl)return {0,cnt};st.push_back({xl,xu,yl,m,d+1});st.push_back({xl,xu,m,yu,d+1});}
 }return {1,cnt};}
int main(int argc,char**argv){I t,L,e,q;I n=argc>1?stoll(argv[1]):128;while(cin>>t>>L>>e>>q){I p=R-q,cnt=0;int ok=1;for(I i=0;i<n;i++){I al=p+(q-p)*i/n,au=p+(q-p)*(i+1)/n;auto [good,c]=cell(t,L,e,al,au);cnt+=c;if(!good){ok=0;break;}}cout<<ok<<' '<<cnt<<'\n';}}
