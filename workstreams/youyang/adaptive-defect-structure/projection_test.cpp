// (mode 2) payer test: X = Q - AFC + Reg = sum(T_A+E_B-S-|M cap IxI|) - sum Dead.
// X>0 means fills+slack+isolated holes cannot pay; path regret is a necessary payer.
// Test of the activation projection P: move every late fill to the position
// just before the first internal edge at either endpoint (relative order of all
// other insertions preserved).  P(pi) is activation-respecting, so by Theorem N
// Q(P pi) <= AFC.  If Q(pi) <= Q(P pi) held for all pi, AFC would follow.
// For random prefixes and chronologies (random, locally optimised, PR #8 skew
// schedule) we record Q(pi) - Q(P pi).  Exact integer scores.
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
bool cross(pair<int,int> e){ return (e.first<p)!=(e.second<p); }
vector<pair<int,int>> project(const vector<pair<int,int>>& suf){
    // first internal-edge index at each vertex
    vector<int> firstAct(n,INT_MAX);
    for(int i=0;i<(int)suf.size();i++) if(!cross(suf[i])){ firstAct[suf[i].first]=min(firstAct[suf[i].first],i); firstAct[suf[i].second]=min(firstAct[suf[i].second],i);}
    // key: fills get key = min(own index, activation index of endpoints) - 0.5; others own index
    vector<pair<double,int>> key;
    for(int i=0;i<(int)suf.size();i++){
        double k=i;
        if(cross(suf[i])){ int act=min(firstAct[suf[i].first],firstAct[suf[i].second]); if(act<i) k=act-0.5+1e-6*i; }
        key.push_back({k,i});
    }
    sort(key.begin(),key.end());
    vector<pair<int,int>> out; for(auto&kv:key) out.push_back(suf[kv.second]); return out;
}
ll kap(ll e){ll k=0;while(k*(k-1)/2<e)k++;return k;}
ll SstarPQ(){ ll NA=(ll)p*(p-1)/2,NB=(ll)q*(q-1)/2; vector<ll> nxt(NB+1,0),cur(NB+1,0);
  for(ll a=NA;a>=0;a--){ for(ll b=NB;b>=0;b--){ if(a==NA&&b==NB){cur[b]=0;continue;} ll v=LLONG_MIN;
    if(a<NA) v=max(v,(p-kap(a+1))*(q-kap(b))+nxt[b]); if(b<NB) v=max(v,(p-kap(a))*(q-kap(b+1))+cur[b+1]); cur[b]=v;} swap(cur,nxt);} return nxt[0]; }
ll pathSum(const vector<pair<int,int>>& suf){ ll eA=0,eB=0,s=0; for(auto&e:suf){ if(cross(e)) continue; if(e.first<p) eA++; else eB++; s+=(p-kap(eA))*(q-kap(eB)); } return s; }
// free-time decomposition: Xhat = sum_int[(p-kA^)(q-kB^) - |M cap JxJ|] - S* - sum Dead  (>= Q-AFC)
ll xhat(const vector<pair<int,int>>& suf, ll Ss, const set<pair<int,int>>& Mset){
    vector<vector<char>> adj(n,vector<char>(n,0)), dead(n,vector<char>(n,0));
    for(auto&e:Hedges) adj[e.first][e.second]=adj[e.second][e.first]=1;
    ll h=Hedges.size(), live=h, path=0, deadsum=0, mjj=0;
    vector<char> act(n,0);
    for(auto&e:suf){int u=e.first,v=e.second; adj[u][v]=adj[v][u]=1;
        if(!cross(e)){act[u]=act[v]=1;}
        for(int w=0;w<n;w++) if(adj[u][w]&&adj[v][w]){ int ps[3][2]={{u,v},{u,w},{v,w}};
            for(auto&x:ps){int a=x[0],b=x[1]; if(isH[a][b]&&!dead[a][b]){dead[a][b]=dead[b][a]=1;live--;}}}
        if(cross(e)){ deadsum+=h-live; continue; }
        // dead-active vertices: active with no live original
        vector<char> hasLive(n,0); for(auto&f:Hedges) if(!dead[f.first][f.second]){hasLive[f.first]=1;hasLive[f.second]=1;}
        ll kA=0,kB=0; for(int x=0;x<n;x++) if(act[x]&&!hasLive[x]){ if(x<p) kA++; else kB++; }
        path+=(p-kA)*(q-kB);
        for(auto&mm:Mset){ int a=mm.first,b=mm.second; if(!(act[a]&&!hasLive[a]) && !(act[b]&&!hasLive[b])) mjj++; }
    }
    return path-Ss-deadsum-mjj;
}
int main(int argc,char**argv){
  if(argc>9){ // free-time mode: maximise Xhat
    int trials=atoi(argv[1]); unsigned seed=atoi(argv[2]); double amin=atof(argv[3]), amax=atof(argv[4]); int iters=atoi(argv[5]); int nmin=atoi(argv[6]), nmax=atoi(argv[7]);
    mt19937 rng(seed); ll best=LLONG_MIN; int pos=0,tot=0;
    for(int t=0;t<trials;t++){
      n=nmin+rng()%(nmax-nmin+1); int plo=max(1,(int)ceil(amin*n)), phi=min(n-1,(int)floor(amax*n)); if(plo>phi){t--;continue;}
      p=plo+rng()%(phi-plo+1); q=n-p; set<pair<int,int>> M; int st=rng()%3;
      if(st==0){ int xs=1+rng()%p, ys=1+rng()%max(1,q/2); for(int a=0;a<xs;a++) for(int j=0;j<ys;j++) M.insert({a,p+j}); }
      else if(st==1){ for(int a=0;a<p;a++) for(int b=p;b<n;b++) if(rng()%100<20) M.insert({a,b}); }
      else { int k0=1+rng()%2, ts=1+rng()%3; for(int a=k0;a<p;a++) for(int j=0;j<ts;j++) M.insert({a,p+j}); }
      isH.assign(n,vector<char>(n,0)); Hedges.clear();
      for(int a=0;a<p;a++) for(int b=p;b<n;b++) if(!M.count({a,b})){Hedges.push_back({a,b}); isH[a][b]=isH[b][a]=1;}
      ll Ss=SstarPQ();
      vector<pair<int,int>> rest; for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(!isH[u][v]) rest.push_back({u,v});
      shuffle(rest.begin(),rest.end(),rng);
      vector<pair<int,int>> cur=rest; ll cv=xhat(cur,Ss,M);
      for(int it=0;it<iters;it++){ auto c2=cur; size_t L=c2.size(); size_t i=rng()%L,j=rng()%L;
        if(rng()%2){auto e=c2[i]; c2.erase(c2.begin()+i); c2.insert(c2.begin()+min(j,c2.size()),e);} else swap(c2[i],c2[j]);
        ll v=xhat(c2,Ss,M); if(v>=cv){cur=c2;cv=v;} }
      tot++; if(cv>0) pos++; best=max(best,cv);
    }
    printf("# free-time test aspect [%.2f,%.2f] n in [%d,%d]: %d prefixes; Xhat>0 (needs explicit regret) in %d; max Xhat=%lld\n",amin,amax,nmin,nmax,tot,pos,best);
    return 0;
  }
  if(argc>8){ // payer mode
    int trials=atoi(argv[1]); unsigned seed=atoi(argv[2]); double amin=atof(argv[3]), amax=atof(argv[4]); int iters=atoi(argv[5]); int nmin=atoi(argv[6]), nmax=atoi(argv[7]);
    mt19937 rng(seed); ll best=LLONG_MIN; int pos=0,tot=0; ll bestReg=0, bestQmA=0; int bn=0,bp=0; set<pair<int,int>> bM; vector<pair<int,int>> bO;
    for(int t=0;t<trials;t++){
      n=nmin+rng()%(nmax-nmin+1); int plo=max(1,(int)ceil(amin*n)), phi=min(n-1,(int)floor(amax*n)); if(plo>phi){t--;continue;}
      p=plo+rng()%(phi-plo+1); q=n-p; set<pair<int,int>> M; int st=rng()%3;
      if(st==0){ int xs=1+rng()%p, ys=1+rng()%max(1,q/2); for(int a=0;a<xs;a++) for(int j=0;j<ys;j++) M.insert({a,p+j}); }
      else if(st==1){ for(int a=0;a<p;a++) for(int b=p;b<n;b++) if(rng()%100<20) M.insert({a,b}); }
      else { int k0=1+rng()%2, ts=1+rng()%3; for(int a=k0;a<p;a++) for(int j=0;j<ts;j++) M.insert({a,p+j}); }
      isH.assign(n,vector<char>(n,0)); Hedges.clear();
      for(int a=0;a<p;a++) for(int b=p;b<n;b++) if(!M.count({a,b})){Hedges.push_back({a,b}); isH[a][b]=isH[b][a]=1;}
      ll m=M.size(), Ss=SstarPQ(), afc=(ll)p*q*((ll)p*q+1)/2+Ss-m*(m+1)/2;
      vector<pair<int,int>> rest; for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(!isH[u][v]) rest.push_back({u,v});
      shuffle(rest.begin(),rest.end(),rng);
      auto X=[&](const vector<pair<int,int>>& s){ return score(s)-afc+(Ss-pathSum(s)); };
      vector<pair<int,int>> cur=rest; ll cv=X(cur);
      for(int it=0;it<iters;it++){ auto c2=cur; size_t L=c2.size(); size_t i=rng()%L,j=rng()%L;
        if(rng()%2){auto e=c2[i]; c2.erase(c2.begin()+i); c2.insert(c2.begin()+min(j,c2.size()),e);} else swap(c2[i],c2[j]);
        ll v=X(c2); if(v>=cv){cur=c2;cv=v;} }
      tot++; if(cv>0) pos++; if(cv>best){best=cv; bestReg=Ss-pathSum(cur); bestQmA=score(cur)-afc; bn=n; bp=p; bM=M; bO=cur;}
    }
    printf("# payer test aspect [%.2f,%.2f] n in [%d,%d]: %d prefixes; X=Q-AFC+Reg>0 (regret necessary) in %d; max X=%lld at n=%d p=%d (there Q-AFC=%lld, Reg=%lld)\n",amin,amax,nmin,nmax,tot,pos,best,bn,bp,bestQmA,bestReg);
    FILE* f=fopen("payer_witness.txt","w"); fprintf(f,"%d %d %zu",bn,bp,bM.size()); for(auto&e:bM) fprintf(f," %d %d",e.first,e.second);
    fprintf(f,"\n%zu",bO.size()); for(auto&e:bO) fprintf(f," %d %d",e.first,e.second); fprintf(f,"\n"); fclose(f);
    return 0;
  }
    int trials=atoi(argv[1]); unsigned seed=atoi(argv[2]); double amin=atof(argv[3]), amax=atof(argv[4]); int iters=atoi(argv[5]);
    int nmin=atoi(argv[6]), nmax=atoi(argv[7]);
    mt19937 rng(seed); ll worst=LLONG_MIN; int pos=0, tot=0;
    for(int t=0;t<trials;t++){
        n=nmin+rng()%(nmax-nmin+1); int plo=max(1,(int)ceil(amin*n)), phi=min(n-1,(int)floor(amax*n)); if(plo>phi){t--;continue;}
        p=plo+rng()%(phi-plo+1); q=n-p;
        set<pair<int,int>> M; int st=rng()%3;
        if(st==0){ int xs=1+rng()%p, ys=1+rng()%max(1,q/2); for(int a=0;a<xs;a++) for(int j=0;j<ys;j++) M.insert({a,p+j}); }
        else if(st==1){ for(int a=0;a<p;a++) for(int b=p;b<n;b++) if(rng()%100<20) M.insert({a,b}); }
        else { int k0=1+rng()%2, ts=1+rng()%3; for(int a=k0;a<p;a++) for(int j=0;j<ts;j++) M.insert({a,p+j}); }
        isH.assign(n,vector<char>(n,0)); Hedges.clear();
        for(int a=0;a<p;a++) for(int b=p;b<n;b++) if(!M.count({a,b})){Hedges.push_back({a,b}); isH[a][b]=isH[b][a]=1;}
        vector<pair<int,int>> rest; for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(!isH[u][v]) rest.push_back({u,v});
        shuffle(rest.begin(),rest.end(),rng);
        // local search maximising Q(pi) - Q(P pi)  (adversarial for the projection lemma)
        auto gap=[&](const vector<pair<int,int>>& s){ return score(s)-score(project(s)); };
        vector<pair<int,int>> cur=rest; ll cv=gap(cur);
        for(int it=0;it<iters;it++){ auto c2=cur; size_t L=c2.size(); size_t i=rng()%L,j=rng()%L;
            if(rng()%2){auto e=c2[i]; c2.erase(c2.begin()+i); c2.insert(c2.begin()+min(j,c2.size()),e);} else swap(c2[i],c2[j]);
            ll v=gap(c2); if(v>=cv){cur=c2;cv=v;} }
        tot++; if(cv>0) pos++; worst=max(worst,cv);
    }
    printf("# aspect [%.2f,%.2f] n in [%d,%d]: %d prefixes, adversarial search; projection LOSES (Q(pi)>Q(P pi)) in %d; max Q(pi)-Q(P pi) = %lld\n",amin,amax,nmin,nmax,tot,pos,worst);
}
