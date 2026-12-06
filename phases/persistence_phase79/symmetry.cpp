#include <bits/stdc++.h>
using namespace std;using ll=long long;
int main(int argc,char**argv){int D=atoi(argv[1]);vector<ll>K(2501);ifstream in("thresholds.csv");string l;getline(in,l);while(getline(in,l)){stringstream ss(l);string a,b;getline(ss,a,',');getline(ss,b,',');K[stoi(a)]=stoll(b);}int euler[]={0,1,11,11,1};cout<<"D,k,total,density_certified,weighted_total,weighted_certified,new_certified,weighted_new,representatives\n";
for(int k=1;k<5;k++){ll all=0,good=0,extra=0,reps=0;vector<int> masks;for(int m=0;m<32;m++)if(__builtin_popcount((unsigned)m)==k)masks.push_back(m);int n=D-k;array<int,5>b;
for(b[0]=0;b[0]<=n/5;b[0]++)for(b[1]=b[0];b[1]<=n-4*b[0];b[1]++)for(b[2]=b[0];b[2]<=n-b[1]-3*b[0];b[2]++)for(b[3]=b[0];b[3]<=n-b[1]-b[2]-2*b[0];b[3]++){
 b[4]=n-b[0]-b[1]-b[2]-b[3];if(b[1]>b[4])continue;int stabilizer=0;bool canonical=true;for(int shift=0;shift<5&&canonical;shift++)for(int dir:{1,-1}){if(b[shift]!=b[0])continue;array<int,5>a;for(int i=0;i<5;i++)a[i]=b[(shift+dir*i+5)%5];if(a<b){canonical=false;break;}if(a==b)stabilizer++;}if(!canonical)continue;int orbit=10/stabilizer;reps++;all+=orbit;
 int h[32]={},mx=0;for(int m:masks){for(int i=0;i<5;i++)h[m]+=(b[i]+((m>>i)&1))*(b[(i+1)%5]+((m>>((i+1)%5))&1));mx=max(mx,4*h[m]);}for(int m:masks)for(int i=0;i<5;i++){int j=(i+1)%5;if(((m>>i)&1)==((m>>j)&1))continue;int l=m^(1<<i)^(1<<j);if(h[l]==h[m])mx=max(mx,4*h[m]+1);}
 if(500LL*mx<=389LL*D*D)good+=orbit;else if(b[0]>0){int H=min(2500LL,(2500LL*mx+D*D-1)/(D*D));bool ok=K[H]>0;for(int i=0;i<5&&ok;i++){ll m=b[i],p=b[(i+4)%5],q=b[(i+1)%5];if((__int128)D*D*(2*p*q+m*m)>(__int128)K[H]*2*p*q*m*m)ok=false;}if(ok)extra+=orbit;}
}cout<<D<<','<<k<<','<<all<<','<<good<<','<<all*euler[k]<<','<<good*euler[k]<<','<<extra<<','<<extra*euler[k]<<','<<reps<<endl;}}
