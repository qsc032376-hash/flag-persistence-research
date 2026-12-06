#include <iostream>
#include <vector>
#include <algorithm>
using namespace std; using ll=long long;
ll suffix(int p,int q){vector<ll> d(q+1);for(int i=1;i<=p;i++)for(int j=1;j<=q;j++){if(i==1&&j==1){d[j]=ll(p-1)*(q-1);continue;} ll w=ll(p-i)*(q-j);d[j]=max(i>1?d[j]+(i-1)*w:-1LL,j>1?d[j-1]+(j-1)*w:-1LL);}return d[q];}
ll prefix(int p,int q){ll v=0,beta=0;int a=1,b=0;while(a<p||b<q){int k;if(b<a&&b<q||a==p){k=a;b++;}else{k=b;a++;}v+=k*beta+ll(k)*(k-1)/2; beta+=k-1;}return v;}
ll total(int p,int q){return prefix(p,q)+suffix(p,q)-ll(p-1)*(q-1);}
int main(){cout<<"n,p,q,best,balanced,gain,ratio\n";for(int n=4;n<=1000;n++){if(n>120&&n%20)continue;ll best=-1;int bp=0;for(int p=1;p<=n/2;p++){ll v=total(p,n-p);if(v>best){best=v;bp=p;}}ll b=total(n/2,n-n/2);cout<<n<<','<<bp<<','<<n-bp<<','<<best<<','<<b<<','<<best-b<<','<<double(bp)/n<<'\n';}}
