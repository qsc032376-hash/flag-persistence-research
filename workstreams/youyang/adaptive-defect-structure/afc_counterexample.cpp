// Exact finite test of Conjecture AFC on the skew rectangle family of PR #8.
//
// Vertices: A = X u C, B = Y u U with |X|=s,|C|=c,|Y|=e,|U|=v; n = s+c+e+v.
// Prefix H = K_{A,B} minus X x Y (connected bipartite => the cut is forced).
// Order (PR #8, COUNTEREXAMPLES.md, three-parameter family):
//   1. grow a clique on Y;  2. insert U x Y one U-row at a time;
//   3. grow a clique on C;  4. grow a clique on U;
//   5. all remaining pairs (the holes X x Y, then A-internal pairs touching X).
// Q_H(pi) is computed exactly by incremental triangle detection.
// AFC value: Q*(K_{p,q}) - m(m+1)/2 with Q*(K_{p,q}) = pq(pq+1)/2 + S*(p,q),
// S* = max over lattice paths of sum (p-kappa(eA))(q-kappa(eB))  (exact DP).
// Also computes the best fill-first-then-arbitrary value is NOT needed: the
// comparison is with the AFC bound itself.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n;
vector<vector<char>> adj, orig, dead;
ll liveCount;
void insertEdge(int u,int v){
    adj[u][v]=adj[v][u]=1;
    for(int w=0;w<n;w++) if(adj[u][w]&&adj[v][w]){
        int ps[3][2]={{u,v},{u,w},{v,w}};
        for(auto&p:ps){int a=p[0],b=p[1]; if(orig[a][b]&&!dead[a][b]){dead[a][b]=dead[b][a]=1; liveCount--;}}
    }
}
ll kappa(ll e){ ll k=0; while(k*(k-1)/2<e) k++; return k; }
ll Sstar(ll p,ll q){
    ll NA=p*(p-1)/2, NB=q*(q-1)/2;
    vector<ll> kA(NA+1),kB(NB+1);
    for(ll e=0;e<=NA;e++) kA[e]=kappa(e);
    for(ll e=0;e<=NB;e++) kB[e]=kappa(e);
    // best[ea][eb] = max remaining value from (ea,eb); roll over ea descending
    vector<ll> nxt(NB+1,0), cur(NB+1,0);
    for(ll ea=NA; ea>=0; ea--){
        for(ll eb=NB; eb>=0; eb--){
            if(ea==NA&&eb==NB){cur[eb]=0;continue;}
            ll best=LLONG_MIN;
            if(ea<NA) best=max(best,(p-kA[ea+1])*(q-kB[eb])+nxt[eb]);
            if(eb<NB) best=max(best,(p-kA[ea])*(q-kB[eb+1])+cur[eb+1]);
            cur[eb]=best;
        }
        swap(cur,nxt);
    }
    return nxt[0];
}
int main(int argc,char**argv){
    int s=atoi(argv[1]),c=atoi(argv[2]),e=atoi(argv[3]),v=atoi(argv[4]);
    n=s+c+e+v; int p=s+c,q=e+v;
    adj.assign(n,vector<char>(n,0)); orig=adj; dead=adj;
    auto X=[&](int i){return i;}; auto C=[&](int i){return s+i;};
    auto Y=[&](int i){return p+i;}; auto U=[&](int i){return p+e+i;};
    ll h=0, Q=0;
    for(int a=0;a<p;a++) for(int b=p;b<n;b++){
        bool hole = a<s && b<p+e;
        if(!hole){ adj[a][b]=adj[b][a]=1; orig[a][b]=orig[b][a]=1; h++; }
    }
    liveCount=h; Q=h*(h+1)/2;
    vector<vector<char>> done(n,vector<char>(n,0));
    for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(adj[a][b]) done[a][b]=1;
    auto step=[&](int a,int b){ if(done[a][b]) return; done[a][b]=done[b][a]=1; insertEdge(a,b); Q+=liveCount; };
    for(int i=0;i<e;i++) for(int j=0;j<i;j++) step(Y(i),Y(j));          // 1
    for(int i=0;i<v;i++) for(int j=0;j<e;j++) step(U(i),Y(j));          // 2
    for(int i=0;i<c;i++) for(int j=0;j<i;j++) step(C(i),C(j));          // 3
    for(int i=0;i<v;i++) for(int j=0;j<i;j++) step(U(i),U(j));          // 4
    for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) step(a,b);              // 5
    ll m=(ll)s*e;
    ll KQ=(ll)p*q*((ll)p*q+1)/2 + Sstar(p,q);
    ll afc=KQ - m*(m+1)/2;
    double n4=pow((double)n,4);
    printf("s=%d c=%d e=%d v=%d n=%d p=%d q=%d h=%lld m=%lld\n",s,c,e,v,n,p,q,h,m);
    printf("Q_H(pi)            = %lld   (/n^4 = %.7f)\n",Q,Q/n4);
    printf("Q*(K_{p,q})        = %lld   (/n^4 = %.7f)\n",KQ,KQ/n4);
    printf("AFC bound          = %lld   (/n^4 = %.7f)\n",afc,afc/n4);
    printf("Q_H(pi) - AFC      = %lld   %s\n",Q-afc, Q>afc?"AFC VIOLATED":"no violation");
    printf("Q_H(pi) - Q*(K_pq) = %lld\n",Q-KQ);
    return 0;
}
