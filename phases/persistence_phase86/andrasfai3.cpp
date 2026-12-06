#include <bits/stdc++.h>
using namespace std;
int main(){
 const int n=8; vector<pair<int,int>> E,R; int a[n][n]={},id[n][n]; memset(id,-1,sizeof(id)); int m=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(j-i>=3&&j-i<=5){E.push_back({i,j});a[i][j]=a[j][i]=1;id[i][j]=m++;id[j][i]=m++;}else R.push_back({i,j});
 vector<unsigned> req,dead; for(auto [i,j]:R){unsigned r=0;for(int l=0;l<n;l++)if(a[i][l]&&a[j][l])r|=(1u<<id[i][l])|(1u<<id[j][l]);req.push_back(r);}
 for(auto [i,j]:E)dead.push_back((1u<<id[i][j])|(1u<<id[j][i]));
 const unsigned S=1u<<m; vector<uint8_t> C(S);vector<uint16_t> D(S); unsigned h=E.size();
 for(unsigned z=0;z<S;z++){
 unsigned c=0,l=0;for(auto r:req)c+=((z&r)==r);for(auto r:dead)l+=((z&r)==0);C[z]=c;
 if(!z){D[z]=c*l;continue;} unsigned best=0;for(unsigned b=z;b;b&=b-1){unsigned bit=b&(-b),p=z^bit;best=max(best,unsigned(D[p])+(c-C[p])*l);}D[z]=best;
 }
 cout<<"Gamma3 types="<<n<<" prefix_edges="<<h<<" activation_states="<<S<<" upper="<<h*(h+1)/2+D.back()<<"\n";
}
