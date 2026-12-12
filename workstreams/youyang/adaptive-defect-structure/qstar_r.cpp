// Exact Q*(H) and R*(H) for a bipartite prefix H with a given cut A={0..p-1}.
// R* maximises only over ACTIVATION-RESPECTING chronologies: an internal edge
// may be inserted only when every hole (absent cross pair) at both of its
// endpoints has already been filled.  Theorem N says R*(H) <= AFC value.
// Input lines:  n p h u1 v1 ... uh vh      Output:  Qstar Rstar
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main(){
    string line;
    while(getline(cin,line)){
        if(line.empty()) continue;
        istringstream in(line); int n,p,h; in>>n>>p>>h;
        vector<vector<int>> id(n,vector<int>(n,-1)); vector<pair<int,int>> E;
        for(int u=0;u<n;u++) for(int v=u+1;v<n;v++){id[u][v]=id[v][u]=E.size();E.push_back({u,v});}
        int N=E.size(); vector<char> inH(N,0); vector<int> HL;
        for(int i=0;i<h;i++){int u,v;in>>u>>v;int e=id[u][v]; if(!inH[e]){inH[e]=1;HL.push_back(e);}}
        h=HL.size();
        vector<int> fr; for(int e=0;e<N;e++) if(!inH[e]) fr.push_back(e);
        int f=fr.size(); if(f>27){cerr<<"too big\n";return 1;}
        auto side=[&](int x){return x<p?0:1;};
        // for each free internal edge, mask of free cross pairs at its endpoints
        vector<unsigned> need(f,0);
        for(int j=0;j<f;j++){int u=E[fr[j]].first,v=E[fr[j]].second; if(side(u)!=side(v)) continue;
            for(int k=0;k<f;k++){int a=E[fr[k]].first,b=E[fr[k]].second; if(side(a)==side(b)) continue;
                if(a==u||a==v||b==u||b==v) need[j]|=1u<<k;}}
        vector<unsigned> base(n,0);
        for(int e:HL){base[E[e].first]|=1u<<E[e].second; base[E[e].second]|=1u<<E[e].first;}
        size_t S=size_t(1)<<f; vector<int> L(S), V(S), R(S);
        for(size_t m=0;m<S;m++){ unsigned adj[32]; for(int i=0;i<n;i++) adj[i]=base[i];
            for(int j=0;j<f;j++) if(m>>j&1){int u=E[fr[j]].first,v=E[fr[j]].second; adj[u]|=1u<<v; adj[v]|=1u<<u;}
            int c=0; for(int e:HL) if(!(adj[E[e].first]&adj[E[e].second])) c++; L[m]=c; }
        const int NEG=INT_MIN/2;
        for(size_t m=S-1;;m--){ int bv=NEG, br=NEG; bool any=false;
            for(int j=0;j<f;j++) if(!(m>>j&1)){ any=true; size_t m2=m|(size_t(1)<<j);
                bv=max(bv,L[m2]+V[m2]);
                if((need[j]&~(unsigned)m)==0 && R[m2]>NEG) br=max(br,L[m2]+R[m2]); }
            V[m]=any?bv:0; R[m]=any?br:0; if(m==0) break; }
        ll pre=(ll)h*(h+1)/2;
        cout<<pre+V[0]<<" "<<pre+R[0]<<"\n";
    }
}
