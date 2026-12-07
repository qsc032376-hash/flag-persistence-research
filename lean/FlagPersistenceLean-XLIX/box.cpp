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
 if(e>0){
  I M=max(B2,B3),theta=0;
  if(B1>M)theta=min(fl(W(e)*R*1000,yu*yu),fl(W(B1-M)*1000,e));
  theta=min(theta,I(100000));
  I pen=ce(W(theta)*theta*yu*yu,2*R*1000000LL);
  if(max(B1-fl(W(e)*theta,1000),M)+pen<t)continue;
 }
 if(d>=30||cnt>250000)return {0,cnt};
 if(xu-xl>=yu-yl){I m=(xl+xu)/2;if(m==xl)return {0,cnt};st.push_back({xl,m,yl,yu,d+1});st.push_back({m,xu,yl,yu,d+1});}
 else{I m=(yl+yu)/2;if(m==yl)return {0,cnt};st.push_back({xl,xu,yl,m,d+1});st.push_back({xl,xu,m,yu,d+1});}
 }return {1,cnt};}
int main(int argc,char**argv){I t,L,e,q;I n=argc>1?stoll(argv[1]):128;while(cin>>t>>L>>e>>q){I p=R-q,cnt=0;int ok=1;for(I i=0;i<n;i++){I al=p+(q-p)*i/n,au=p+(q-p)*(i+1)/n;auto [good,c]=cell(t,L,e,al,au);cnt+=c;if(!good){ok=0;break;}}cout<<ok<<' '<<cnt<<'\n';}}
