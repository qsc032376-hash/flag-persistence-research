// Heuristic counterexample search for AFC restricted to aspects near alpha_*.
// For random bipartite prefixes H = K_{p,q} - M (rectangle unions, diffuse,
// row-concentrated), connected so that the cut is forced, we search suffix
// orders by randomised local search (moves: relocate one suffix edge; swap two)
// starting from structured seeds: fill-first + nested cliques along an
// S*-optimal lattice path, fills delayed to the end, and the PR #8 row schedule.
// Any order with Q_H(pi) > Q*(K_{p,q}) - m(m+1)/2 is an exact, checkable AFC
// violation (Q_H(pi) is an exact lower bound for Q*(H)).  EVIDENCE ONLY when
// nothing is found.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,p,q;
vector<pair<int,int>> Hedges;
vector<vector<char>> isH;

ll score(const vector<pair<int,int>>& suf){
    // bitset-free O(n) per insertion incremental scoring
    static vector<vector<char>> adj; static vector<vector<char>> dead;
    adj.assign(n,vector<char>(n,0)); dead.assign(n,vector<char>(n,0));
    for(auto&e:Hedges) adj[e.first][e.second]=adj[e.second][e.first]=1;
    ll h=Hedges.size(), live=h, Q=h*(h+1)/2;
    for(auto&e:suf){int u=e.first,v=e.second; adj[u][v]=adj[v][u]=1;
        for(int w=0;w<n;w++) if(adj[u][w]&&adj[v][w]){
            int ps[3][2]={{u,v},{u,w},{v,w}};
            for(auto&x:ps){int a=x[0],b=x[1]; if(isH[a][b]&&!dead[a][b]){dead[a][b]=dead[b][a]=1;live--;}}}
        Q+=live;}
    return Q;
}
ll kap(ll e){ll k=0;while(k*(k-1)/2<e)k++;return k;}
ll SstarPath(vector<int>& path){ // returns S* and an optimal sequence of sides (0=A,1=B)
    ll NA=(ll)p*(p-1)/2, NB=(ll)q*(q-1)/2;
    vector<vector<ll>> best(NA+1,vector<ll>(NB+1,0));
    for(ll a=NA;a>=0;a--) for(ll b=NB;b>=0;b--){ if(a==NA&&b==NB) continue; ll v=LLONG_MIN;
        if(a<NA) v=max(v,(p-kap(a+1))*(q-kap(b))+best[a+1][b]);
        if(b<NB) v=max(v,(p-kap(a))*(q-kap(b+1))+best[a][b+1]); best[a][b]=v; }
    path.clear(); ll a=0,b=0;
    while(a<NA||b<NB){ if(a<NA && (b==NB || (p-kap(a+1))*(q-kap(b))+best[a+1][b]==best[a][b])){path.push_back(0);a++;} else {path.push_back(1);b++;} }
    return best[0][0];
}
int main(int argc,char**argv){
    int trials=atoi(argv[1]); unsigned seed=atoi(argv[2]); int iters=atoi(argv[3]);
    int nmin=atoi(argv[4]), nmax=atoi(argv[5]); double amin=atof(argv[6]), amax=atof(argv[7]);
    mt19937 rng(seed);
    ll worst=LLONG_MIN; int viol=0;
    for(int t=0;t<trials;t++){
        n=nmin+rng()%(nmax-nmin+1);
        int plo=max(1,(int)ceil(amin*n)), phi=min(n/2,(int)floor(amax*n)); if(plo>phi) {t--;continue;}
        p=plo+rng()%(phi-plo+1); q=n-p;
        set<pair<int,int>> M; int style=rng()%3;
        if(style==0){ int k=1+rng()%3; for(int r=0;r<k;r++){ int xs=1+rng()%max(1,p/2), ys=1+rng()%max(1,q/2);
            vector<int> X(p),Y(q); iota(X.begin(),X.end(),0); iota(Y.begin(),Y.end(),0); shuffle(X.begin(),X.end(),rng); shuffle(Y.begin(),Y.end(),rng);
            for(int i=0;i<xs;i++) for(int j=0;j<ys;j++) M.insert({X[i],p+Y[j]});} }
        else if(style==1){ double d=0.05+0.25*(rng()%100)/100.0; for(int a=0;a<p;a++) for(int b=p;b<n;b++) if((rng()%1000)<d*1000) M.insert({a,b}); }
        else { int rows=1+rng()%max(1,p/2); for(int a=0;a<rows;a++){ int k=1+rng()%(q-1); for(int j=0;j<k;j++) M.insert({a,p+j}); } }
        // connectivity check (forced cut)
        isH.assign(n,vector<char>(n,0)); Hedges.clear();
        for(int a=0;a<p;a++) for(int b=p;b<n;b++) if(!M.count({a,b})){Hedges.push_back({a,b}); isH[a][b]=isH[b][a]=1;}
        { vector<int> comp(n,-1); vector<int> st={0}; comp[0]=0; while(!st.empty()){int u=st.back();st.pop_back(); for(int v=0;v<n;v++) if(isH[u][v]&&comp[v]<0){comp[v]=0;st.push_back(v);}}
          bool con=true; for(int v=0;v<n;v++) if(comp[v]<0) con=false; if(!con){t--;continue;} }
        ll m=M.size();
        vector<int> path; ll Ss=SstarPath(path);
        ll bound=(ll)p*q*((ll)p*q+1)/2+Ss-m*(m+1)/2;
        // seeds
        vector<pair<int,int>> intA,intB; for(int i=0;i<p;i++) for(int j=0;j<i;j++) intA.push_back({j,i});
        for(int i=p;i<n;i++) for(int j=p;j<i;j++) intB.push_back({j,i});
        auto nested=[&](vector<pair<int,int>>& v,int off,int sz){ v.clear(); vector<int> ord(sz); iota(ord.begin(),ord.end(),off); shuffle(ord.begin(),ord.end(),rng);
            for(int i=1;i<sz;i++) for(int j=0;j<i;j++) v.push_back({ord[j],ord[i]}); };
        vector<pair<int,int>> fills(M.begin(),M.end());
        vector<vector<pair<int,int>>> seeds;
        for(int sd=0;sd<4;sd++){
            nested(intA,0,p); nested(intB,p,q);
            vector<pair<int,int>> internal; size_t ia=0,ib=0; for(int s:path){ if(s==0) internal.push_back(intA[ia++]); else internal.push_back(intB[ib++]); }
            vector<pair<int,int>> suf;
            if(sd==0){ suf=fills; suf.insert(suf.end(),internal.begin(),internal.end()); }
            else if(sd==1){ suf=internal; suf.insert(suf.end(),fills.begin(),fills.end()); }
            else { suf=internal; for(auto&f:fills){ size_t pos=rng()%(suf.size()+1); suf.insert(suf.begin()+pos,f);} }
            seeds.push_back(suf);
        }
        ll best=LLONG_MIN; vector<pair<int,int>> bestS;
        for(auto&s:seeds){ ll v=score(s); if(v>best){best=v;bestS=s;} }
        vector<pair<int,int>> cur=bestS; ll cv=best;
        for(int it=0;it<iters;it++){
            vector<pair<int,int>> c2=cur; size_t L=c2.size();
            if(rng()%2){ size_t i=rng()%L, j=rng()%L; auto e=c2[i]; c2.erase(c2.begin()+i); c2.insert(c2.begin()+min(j,c2.size()),e); }
            else { size_t i=rng()%L, j=rng()%L; swap(c2[i],c2[j]); }
            ll v=score(c2); if(v>=cv){cur=c2;cv=v; if(v>best){best=v;bestS=c2;}}
        }
        ll gap=best-bound; worst=max(worst,gap); if(getenv("VERBOSE")) printf("n=%d p=%d m=%lld seedbest/best=%lld bound=%lld gap=%lld\n",n,p,m,best,bound,gap);
        if(gap>0){ viol++; printf("VIOLATION n=%d p=%d m=%lld Q>=%lld bound=%lld gap=%lld\n",n,p,m,best,bound,gap); }
    }
    printf("# trials=%d seed=%u iters=%d n in [%d,%d] aspect in [%.3f,%.3f]: violations=%d, max(best found - AFC bound)=%lld\n",trials,seed,iters,nmin,nmax,amin,amax,viol,worst);
}
