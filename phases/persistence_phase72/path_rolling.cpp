#include <bits/stdc++.h>
#include "joint.hpp"
using namespace std; using ll=long long;
// All cells; time bins k=1,...,M. Monotone cells across bins.
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int w[5];cout<<"a,b,c,d,e,D,states,time_states,numerator,denominator,upper\n";while(cin>>w[0]>>w[1]>>w[2]>>w[3]>>w[4]){
 int D=accumulate(w,w+5,0),h=0,stride[10],rad[10],S=1;int order[10];iota(order,order+10,0);int big=max_element(w,w+5)-w;swap(order[9],order[big]);for(int i=0;i<5;i++)h+=w[i]*w[(i+1)%5];for(int i=0;i<10;i++){rad[i]=w[order[i]%5];stride[i]=S;S*=rad[i];}int M=D*D-2*h, W=M+1;
 // Per-state time vector. Prefix-max across coordinates, then add a bin at this cell.
 int slice=stride[9];vector<int> dp(size_t(slice)*W,-1000000000);ll visits=0;
 for(int s=0;s<S;s++){
  int x[5],y[5],C=0,L=0,coords[10],v[10]; for(int i=0;i<10;i++)v[order[i]]=coords[i]=(s/stride[i])%rad[i];for(int i=0;i<5;i++){x[i]=v[i];y[i]=v[i+5];}
  Charge ch[5];int count=0;
  for(int i=0;i<5;i++){C+=2*(x[i]+1)*(y[(i+2)%5]+1)+(min(x[i],y[i])+1)*(min(x[i],y[i])+1);L+=(w[i]-x[i])*(w[(i+1)%5]-y[(i+1)%5]);int p=max(0,y[i]-x[i]-1),q=max(0,x[(i+1)%5]-y[(i+1)%5]-1),z=max(0,x[(i+3)%5]+y[(i+3)%5]-w[(i+3)%5]);if(p&&q&&z)ch[count++]={p*q,max(p,q),z};}
  sort_charges(ch,count);int* a=&dp[size_t(s%slice)*W];a[0]=0;
  for(int i=0;i<9;i++)if(coords[i]){int* b=&dp[size_t(s%slice-stride[i])*W];for(int k=1;k<=C;k++)a[k]=max(a[k],b[k]);}
  for(int k=1;k<=C;k++){a[k]=max(a[k],a[k-1]+L-joint_loss(ch,count,C-k+1));++visits;}
 }
 ll N=1LL*h*h+dp[size_t(slice-1)*W+M],den=2LL*D*D*D*D;
 for(int i:w)cout<<i<<',';cout<<D<<','<<S<<','<<visits<<','<<N<<','<<den<<','<<setprecision(12)<<double(N)/den<<endl;
}}
