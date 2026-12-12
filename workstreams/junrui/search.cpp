// Adapted from Junqi search_n12.cpp at 54be840. C++17.
#include <unordered_map>
#include <algorithm>
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
#ifndef SIZE
#define SIZE 13
#endif
constexpr int n = SIZE, all = (1 << n) - 1;
using Graph = std::array<uint16_t, n>;
int pop(int mask) { return __builtin_popcount(mask); }
int first(int mask) { return __builtin_ctz(mask); }
void add(Graph &g, int u, int v) {
    g[u] |= 1 << v;
    g[v] |= 1 << u;
}
int edge_count(const Graph &g) {
    int s = 0;
    for (int row : g)
        s += pop(row);
    return s / 2;
}
int component(const Graph &g, int available, int v, bool complement = false) {
    int todo = 1 << v, seen = todo;
    while (todo) {
        int w = first(todo);
        todo &= todo - 1;
        int next = (complement ? ~g[w] : g[w]) & available & ~seen;
        todo |= next;
        seen |= next;
    }
    return seen;
}
// At fixed incidence rank at most cap[r] edges are possible, also for
// disconnected prefix stages. Allow different component maxima to overlap.
int prefix_upper(const Graph &g) {
    int dense[n + 1]{}, counts[1 << n]{};
    for (int s = 1; s <= all; s++) {
        int t = s & (s - 1), v = first(s);
        counts[s] = counts[t] + pop(g[v] & t);
        dense[pop(s)] = std::max(dense[pop(s)], counts[s]);
    }
    int cap[n + 1][n]{};
    for (int v = 1; v <= n; v++)
        for (int r = 1; r < n; r++) {
            cap[v][r] = cap[v - 1][r];
            for (int s = 2; s <= v && s - 1 <= r; s++)
                cap[v][r] = std::max(cap[v][r], dense[s] + cap[v - s][r - s + 1]);
        }
    int total = 0, r = 0;
    const int h = edge_count(g);
    for (int m = 1; m <= h; m++) {
        while (cap[n][r] < m)
            ++r;
        total += m - r;
    }
    return total;
}
// Over any field, coboundaries set all tree coordinates to zero. Retain exclusively
// triangle combinations with unit coefficients. A discarded row costs sharpness only.
int triangle_rank_upper(const Graph &g) {
    if(edge_count(g)>n-1+64) return 36;
    using Word = uint64_t;
    int label[n];
    for (int u = 0; u < n; u++)
        label[u] = u;
    Word chord[n][n]{};
    int d = 0;
    for (int v = 1; v < n; v++)
        for (int u = 0; u < v; u++)
            if (g[u] & (1 << v)) {
                if (label[u] == label[v])
                    chord[u][v] = Word(1) << d++;
                else {
                    int was = label[v], now = label[u];
                    for (int &k : label)
                        if (k == was)
                            k = now;
                }
            }
    Word positive[64]{}, negative[64]{};
    int rank = 0;
    for (int w = 2; w < n; w++)
        for (int v = 1; v < w; v++)
            if (g[v] & (1 << w)) {
                for (int mask = g[v] & g[w] & ((1 << v) - 1); mask; mask &= mask - 1) {
                    int u = first(mask);
                    Word pos = chord[u][v] | chord[v][w], neg = chord[u][w];
                    while (pos | neg) {
                        int j = __builtin_ctzll(pos | neg);
                        if ((neg >> j) & 1)
                            std::swap(pos, neg);
                        if (!positive[j]) {
                            positive[j] = pos;
                            negative[j] = neg;
                            ++rank;
                            break;
                        }
                        if ((pos & negative[j]) || (neg & positive[j]))
                            break;
                        Word p = pos | negative[j], q = neg | positive[j];
                        pos = p & ~q;
                        neg = q & ~p;
                    }
                }
            }
    return d - rank;
}

struct Hash {
    size_t operator()(Graph const& g) const {
        size_t x=1;
        for(auto v:g) x=(x^v)*1099511628211ULL;
        return x;
    }
};
std::unordered_map<Graph,int,Hash> memo;
int env[92], tail[92][37];
long long visits,children;
bool prove(const Graph& g,int m,int budget,int b){
    if(budget<0) return false;
    if(tail[m][b]<=budget) return true;
    auto it=memo.find(g);
    if(it!=memo.end() && it->second<=budget) return true;
    ++visits;
    int twin[n];
    for(int i=0;i<n;++i){
        twin[i]=i;
        for(int j=0;j<i;++j)
            if(!((g[i]^g[j])&~((1<<i)|(1<<j)))) {twin[i]=twin[j];break;}
    }
    bool used[n][n]{};
    for(int i=0;i<n;++i)for(int j=0;j<i;++j){
        if((g[i]>>j&1)||!(g[i]&g[j]))continue;
        int x=std::min(twin[i],twin[j]),y=std::max(twin[i],twin[j]);
        if(used[x][y])continue;
        used[x][y]=true;
        Graph next=g; add(next,i,j);
        ++children;
        int c=std::min({b,env[m+1],triangle_rank_upper(next)});
        if(!prove(next,m+1,budget-c,c))return false;
    }
    memo[g]=budget;
    return true;
}
}
int main(){
    std::ifstream input(n==13?"env13.txt":"env14.txt"), graphs(n==13?"graphs13.txt":"graphs14.txt");
    const int N=n*(n-1)/2;
    for(int i=0;i<=N;++i)if(!(input>>env[i])||env[i]<0||env[i]>36)return 2;
    for(int m=N-1;m>=0;--m)for(int b=0;b<=36;++b)
        tail[m][b]=tail[m+1][b]+std::min(b,env[m+1]);
    Graph g; int count=0,failed=0;
    while(graphs>>g[0]){
        for(int i=1;i<n;++i)if(!(graphs>>g[i]))return 3;
        int h=edge_count(g), p=prefix_upper(g);
        ++count;
        bool dom=false;
        for(int i=0;i<n;++i)for(int j=0;j<i;++j)
            if((g[i]|g[j]|(1<<i)|(1<<j))==all) dom=true;
        if(n==14 && dom){
            std::cout<<count<<" "<<h<<" dominated\n";
            continue;
        }
        if(component(g,all,0,true)!=all){
            std::cout<<count<<" "<<h<<" bipartite\n";
            continue;
        }
        memo.clear(); visits=children=0;
        bool ok=prove(g,h,(n==13?755:1054)-p,h-n+1);
        std::cout<<count<<" "<<h<<" "<<p<<" "<<ok<<" "<<visits<<" "<<children<<"\n";
        if(!ok)++failed;
        if(count%100==0)std::cout.flush();
    }
    std::cerr<<"prefixes "<<count<<" unresolved "<<failed<<"\n";
    return failed||(n==13?count!=6825:count==0);
}
