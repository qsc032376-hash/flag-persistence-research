// Targeted search for AFC violations near alpha_* on the families where AFC is
// tight to third order (PR #7 COUNTEREXAMPLES.md):
//   F1 "nonclone":  H = K_{A,B} - (S x E),  S subset A (|S| ~ n/8), E subset B small
//   F2 "two-type":  H = K_{A,B} - (EA x EB), EA subset A, EB subset B small
//   F3 nested/overlapping rectangles with one macroscopic side
// Seeds include fill-first along an S*-optimal path and late-hole schedules
// (activate S or E before filling, grow S clique early, interleave fills at
// activation).  Local search: relocate/swap moves biased to delaying fills.
// Every reported value is an exact score of an explicit chronology, hence an
// exact lower bound for Q*(H); a violation would be a checkable counterexample.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,p,q; vector<pair<int,int>> Hedges; vector<vector<char>> isH;
ll score(const vector<pair<int,int>>& suf){
    vector<vector<char>> adj(n,vector<char>(n,0)), dead(n,vector<char>(n,0));
    for(auto&e:Hedges) adj[e.first][e.second]=adj[e.second][e.first]=1;
    ll h=Hedges.size(), live=h, Q=h*(h+1)/2;
    for(auto&e:suf){int u=e.first,v=e.second; adj[u][v]=adj[v][u]=1;
        for(int w=0;w<n;w++) if(adj[u][w]&&adj[v][w]){ int ps[3][2]={{u,v},{u,w},{v,w}};
            for(auto&x:ps){int a=x[0],b=x[1]; if(isH[a][b]&&!dead[a][b]){dead[a][b]=dead[b][a]=1;live--;}}}
        Q+=live;}
    return Q;
}
ll kap(ll e){ll k=0;while(k*(k-1)/2<e)k++;return k;}
vector<int> optPath(ll& S){ ll NA=(ll)p*(p-1)/2,NB=(ll)q*(q-1)/2; vector<vector<ll>> b(NA+1,vector<ll>(NB+1,0));
    for(ll a=NA;a>=0;a--) for(ll c=NB;c>=0;c--){ if(a==NA&&c==NB) continue; ll v=LLONG_MIN;
        if(a<NA) v=max(v,(p-kap(a+1))*(q-kap(c))+b[a+1][c]); if(c<NB) v=max(v,(p-kap(a))*(q-kap(c+1))+b[a][c+1]); b[a][c]=v;}
    S=b[0][0]; vector<int> path; ll a=0,c=0;
    while(a<NA||c<NB){ if(a<NA&&(c==NB||(p-kap(a+1))*(q-kap(c))+b[a+1][c]==b[a][c])){path.push_back(0);a++;} else {path.push_back(1);c++;}}
    return path; }
int main(int argc,char**argv){
    int fam=atoi(argv[1]); n=atoi(argv[2]); int s1=atoi(argv[3]), s2=atoi(argv[4]); int iters=atoi(argv[5]); unsigned seed=atoi(argv[6]);
    mt19937 rng(seed);
    p=(int)llround(0.4326*n); q=n-p;
    set<pair<int,int>> M;
    // A = 0..p-1, B = p..n-1
    if(fam==1){ for(int a=0;a<s1;a++) for(int j=0;j<s2;j++) M.insert({a,p+j}); }           // S x E
    else if(fam==2){ for(int a=0;a<s1;a++) for(int j=0;j<s2;j++) M.insert({a,p+j}); }      // same shape, both small
    else if(fam==4){ // near-isolated T: |T|=s2 B-vertices see only the first s1 A-vertices
           for(int a=s1;a<p;a++) for(int j=0;j<s2;j++) M.insert({a,p+j}); }
    else { for(int a=0;a<s1;a++) for(int j=0;j<s2;j++) M.insert({a,p+j});                  // nested: big S x E plus thin extra
           for(int a=0;a<max(1,s1/2);a++) for(int j=s2;j<s2+2&&j<q;j++) M.insert({a,p+j}); }
    isH.assign(n,vector<char>(n,0)); Hedges.clear();
    for(int a=0;a<p;a++) for(int b=p;b<n;b++) if(!M.count({a,b})){Hedges.push_back({a,b}); isH[a][b]=isH[b][a]=1;}
    ll m=M.size(); ll Ss; vector<int> path=optPath(Ss);
    ll afc=(ll)p*q*((ll)p*q+1)/2+Ss-m*(m+1)/2;
    vector<pair<int,int>> fills(M.begin(),M.end());
    auto nestedOrder=[&](vector<int> verts){ vector<pair<int,int>> v; for(size_t i=1;i<verts.size();i++) for(size_t j=0;j<i;j++) v.push_back({verts[j],verts[i]}); return v; };
    vector<int> Aord(p),Bord(q); iota(Aord.begin(),Aord.end(),0); iota(Bord.begin(),Bord.end(),p);
    vector<vector<pair<int,int>>> seeds;
    for(int variant=0;variant<8;variant++){
        vector<int> Ao=Aord,Bo=Bord;
        if(variant%2==1){ reverse(Ao.begin(),Ao.end()); reverse(Bo.begin(),Bo.end()); } // defect vertices last vs first
        auto iA=nestedOrder(Ao), iB=nestedOrder(Bo);
        vector<pair<int,int>> internal; size_t a=0,b=0; for(int s:path){ if(s==0) internal.push_back(iA[a++]); else internal.push_back(iB[b++]); }
        vector<pair<int,int>> suf;
        if(variant>=6){ // K_{T,Lambda} first (T = first s2 B vertices), then optimal internal order, fills last or first
            vector<pair<int,int>> tl; for(int j=0;j<s2;j++) for(int k=s2;k<q;k++) tl.push_back({p+j,p+k});
            set<pair<int,int>> used; for(auto&e:tl) used.insert({min(e.first,e.second),max(e.first,e.second)});
            if(variant==6) suf=tl; else { suf=fills; suf.insert(suf.end(),tl.begin(),tl.end()); }
            for(auto&e:internal){ auto k=make_pair(min(e.first,e.second),max(e.first,e.second)); if(!used.count(k)) suf.push_back(e); }
            if(variant==6) suf.insert(suf.end(),fills.begin(),fills.end());
        }
        else if(variant<2){ suf=fills; suf.insert(suf.end(),internal.begin(),internal.end()); }          // fill-first
        else if(variant<4){ suf=internal; suf.insert(suf.end(),fills.begin(),fills.end()); }        // all fills last (late holes)
        else { // fill each hole just after both endpoints are active (maximally late, activation-violating)
            vector<char> actv(n,0); vector<char> done(fills.size(),0);
            for(auto&e:internal){ suf.push_back(e); actv[e.first]=actv[e.second]=1;
                for(size_t k=0;k<fills.size();k++) if(!done[k]&&actv[fills[k].first]&&actv[fills[k].second]){suf.push_back(fills[k]);done[k]=1;} }
            for(size_t k=0;k<fills.size();k++) if(!done[k]) suf.push_back(fills[k]); }
        seeds.push_back(suf);
    }
    ll best=LLONG_MIN; vector<pair<int,int>> bs;
    for(auto&s:seeds){ll v=score(s); if(v>best){best=v;bs=s;}}
    vector<pair<int,int>> cur=bs; ll cv=best; set<pair<int,int>> fillset(fills.begin(),fills.end());
    for(int it=0;it<iters;it++){
        auto c2=cur; size_t L=c2.size(); int mv=rng()%3;
        if(mv==0){ size_t i=rng()%L,j=rng()%L; auto e=c2[i]; c2.erase(c2.begin()+i); c2.insert(c2.begin()+min(j,c2.size()),e);}
        else if(mv==1){ size_t i=rng()%L,j=rng()%L; swap(c2[i],c2[j]);}
        else { // move a fill to a random later position
            vector<size_t> idx; for(size_t i=0;i<L;i++) if(fillset.count(c2[i])) idx.push_back(i);
            if(idx.empty()) continue; size_t i=idx[rng()%idx.size()]; size_t j=i+rng()%(L-i); auto e=c2[i]; c2.erase(c2.begin()+i); c2.insert(c2.begin()+min(j,c2.size()),e);}
        ll v=score(c2); if(v>=cv){cur=c2;cv=v; if(v>best){best=v;bs=c2;}}
    }
    printf("fam=%d n=%d p=%d s1=%d s2=%d m=%lld seed=%u: best found %lld  AFC %lld  diff %lld %s\n",fam,n,p,s1,s2,m,seed,best,afc,best-afc,best>afc?"VIOLATION":"");
}
