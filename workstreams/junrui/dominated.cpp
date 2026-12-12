// Replay the 14-vertex dominated cases with rollback binary elimination.
#define SIZE 14
#define main previous_main
#include "search.cpp"
#undef main

namespace {
using Bits=__uint128_t;
Bits edge[n][n], basis[91];
int inserted[91], rankNow;
void initialize(const Graph &g){
    int k=0;
    for(int i=0;i<n;++i) for(int j=0;j<i;++j)
        edge[i][j]=edge[j][i]=Bits(1)<<k++;
    rankNow=0;
    std::fill_n(basis,91,Bits(0));
}
void pivot(Bits row){
    while(row){
        uint64_t low=row;
        int i=low?__builtin_ctzll(low):64+__builtin_ctzll(uint64_t(row>>64));
        if(!basis[i]){
            basis[i]=row;
            inserted[rankNow++]=i;
            return;
        }
        row^=basis[i];
    }
}
bool visit(const Graph &g,int m,int budget){
    if(budget<0)return false;
    int b=m-13-rankNow;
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
            pivot(edge[i][j]^edge[i][v]^edge[j][v]);
            int c=m+1-13-rankNow;
            if(c+tail[m+1][c]<=budget){pruned=true;break;}
        }
        if(!pruned){
            Graph next=g;
            add(next,i,j);
            if(!visit(next,m+1,budget-(m+1-13-rankNow)))return false;
        }
        while(rankNow>old)basis[inserted[--rankNow]]=0;
    }
    if(memo.size()>500000)memo.clear();
    memo[g]=budget;
    return true;
}
}
int main(){
    std::ifstream input("env14.txt");
    for(auto &v:env)if(!(input>>v)||v<0||v>36)return 2;
    for(int m=90;m>=0;--m)for(int b=0;b<=36;++b)
        tail[m][b]=tail[m+1][b]+std::min(b,env[m+1]);
    Graph g;
    while(std::cin>>g[0]){
        for(int i=1;i<n;++i)if(!(std::cin>>g[i]))return 3;
        int h=edge_count(g),p=prefix_upper(g);
        bool dom=false;
        for(int i=0;i<n;++i)for(int j=0;j<i;++j)
            if((g[i]|g[j]|(1<<i)|(1<<j))==all)dom=true;
        if(!dom||component(g,all,0,true)!=all)return 4;
        memo.clear();visits=children=0;
        initialize(g);
        bool ok=visit(g,h,1054-p);
        std::cout<<h<<" "<<p<<" "<<ok<<" "<<visits<<" "<<children<<std::endl;
        if(!ok)return 5;
    }
}
