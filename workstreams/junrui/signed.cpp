// Incremental signed elimination for every coefficient field.
#ifndef SIZE
#define SIZE 15
#endif
#define env oldenv
#define tail oldtail
#include <random>
#define main previous_main
#include "search.cpp"
#undef main
#undef env
#undef tail
int env[106],tail[106][43];

namespace {
using Bits=__uint128_t;
Bits edge[n][n], pos[105], neg[105];
int inserted[105], rankNow;
void initialize(const Graph &g){
    int k=0;
    int seen=1;
    Graph tree{};
    while(seen!=all){
        int was=seen;
        for(int i=0;i<n;++i)if(seen>>i&1){
            for(int mask=g[i]&~seen;mask;mask&=mask-1){
                int v=first(mask);
                seen|=1<<v;
                add(tree,i,v);
            }
        }
        if(seen==was)std::abort();
    }
    for(int i=0;i<n;++i) for(int j=0;j<i;++j)
        edge[i][j]=edge[j][i]=(tree[i]>>j&1)?Bits(0):Bits(1)<<k++;
    rankNow=0;
    std::fill_n(pos,105,Bits(0));
}
void pivot(Bits p,Bits q){
    while(p|q){
        Bits row=p|q;
        uint64_t low=row;
        int i=low?__builtin_ctzll(low):64+__builtin_ctzll(uint64_t(row>>64));
        if((q>>i)&1)std::swap(p,q);
        if(!pos[i]){
            pos[i]=p;neg[i]=q;
            inserted[rankNow++]=i;
            return;
        }
        if((p&neg[i])||(q&pos[i])){
            // Preserve nonunit coefficients until a new unit pivot is available.
            int a[105]{};
            for(int j=i;j<105;++j)a[j]=int((p>>j)&1)-int((q>>j)&1);
            for(int j=i;j<105;++j)if(a[j]){
                if(!pos[j]){
                    if(a[j]!=1&&a[j]!=-1)return;
                    Bits l=0,r=0;
                    for(int t=j;t<105;++t){
                        if(a[t]==a[j])l|=Bits(1)<<t;
                        else if(a[t]==-a[j])r|=Bits(1)<<t;
                        else if(a[t])return;
                    }
                    pos[j]=l;neg[j]=r;inserted[rankNow++]=j;return;
                }
                int f=a[j];
                if(f>1000000||f< -1000000)return;
                for(int t=j;t<105;++t)
                    a[t]-=f*(int((pos[j]>>t)&1)-int((neg[j]>>t)&1));
            }
            return;
        }
        Bits plus=p|neg[i],minus=q|pos[i];
        p=plus&~minus;q=minus&~plus;
    }
}
bool visit(const Graph &g,int m,int budget,int b){
    if(budget<0)return false;

    if(tail[m][b]<=budget)return true;
    auto it=memo.find(g);
    if(it!=memo.end()&&it->second<=budget)return true;
    ++visits;
    int twin[n];
    for(int i=0;i<n;++i){
        twin[i]=i;
        for(int j=0;j<i;++j)
            if(!((g[i]^g[j])&~((1<<i)|(1<<j)))){twin[i]=twin[j];break;}
    }
    bool used[n][n]{};
    for(int i=0;i<n;++i)for(int j=0;j<i;++j){
        int mask=g[i]&g[j];
        if((g[i]>>j&1)||!mask)continue;
        int x=std::min(twin[i],twin[j]),y=std::max(twin[i],twin[j]);
        if(used[x][y])continue;
        used[x][y]=true;
        ++children;
        int old=rankNow;
        bool pruned=false;
        for(;mask;mask&=mask-1){
            int v=first(mask);
            int lo=std::min(j,v),hi=std::max(i,v);
            int mid=i+j+v-lo-hi;
            pivot(edge[lo][mid]|edge[mid][hi],edge[lo][hi]);
            int c=std::min(b,m+1-(n-1)-rankNow);
            if(c+tail[m+1][c]<=budget){pruned=true;break;}
        }
        if(!pruned){
            Graph next=g;
            add(next,i,j);
            int c=std::min(b,m+1-(n-1)-rankNow);
            if(!visit(next,m+1,budget-c,c))return false;
        }
        while(rankNow>old)pos[inserted[--rankNow]]=0;
    }
    if(memo.size()>500000)memo.clear();
    memo[g]=budget;
    return true;
}
}
int main(){
    static_assert(n>=7&&n<=15);
    constexpr int limits[]={0,0,0,0,0,0,0,37,74,134,221,350,520,756,1055,1441};
    constexpr int N=n*(n-1)/2;
    std::ifstream input("env"+std::to_string(n)+".txt");
    for(int i=0;i<=N;++i)if(!(input>>env[i])||env[i]<0||env[i]>42)return 2;
    for(int m=N-1;m>=0;--m)for(int b=0;b<=42;++b)
        tail[m][b]=tail[m+1][b]+std::min(b,env[m+1]);
    Graph g;
    while(std::cin>>g[0]){
        for(int i=1;i<n;++i)if(!(std::cin>>g[i]))return 3;
        int h=edge_count(g),p=0;
        for(int i=1;i<=h;++i)p+=env[i];
        if(p+tail[h][h-n+1]>(limits[n]-1))p=prefix_upper(g);

        if(component(g,all,0,true)!=all)return 4;
        visits=children=0;
        std::mt19937 rng(1441);
        bool ok=false;
        int trial=0;
        for(;trial<12&&!ok;++trial){
            Graph permuted{};
            int a[n];
            for(int i=0;i<n;++i)a[i]=i;
            if(trial)for(int i=n-1;i>0;--i)std::swap(a[i],a[rng()%(i+1)]);
            for(int i=0;i<n;++i)for(int j=0;j<i;++j)
                if(g[i]>>j&1)add(permuted,a[i],a[j]);
            memo.clear();
            initialize(permuted);
            ok=visit(permuted,h,(limits[n]-1)-p,h-n+1);
        }
        std::cout<<h<<" "<<p<<" "<<ok<<" "<<visits<<" "<<children<<" "<<trial<<std::endl;
    }
}
