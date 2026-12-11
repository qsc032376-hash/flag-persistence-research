// Exact chronological DP. Input: n, maximal number of suffix bits, then an n-by-n
// symmetric character matrix (o original, f candidate fill, . other).
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Edge = std::pair<int,int>;
using Mask = uint32_t;

int main() {
  int n, limit;
  while (std::cin >> n >> limit) {
    if (n<2 || n>30 || limit<0 || limit>26) throw std::runtime_error("invalid size or limit");
    std::vector<std::string> g(n);
    for (auto &s:g) {std::cin >> s; if ((int)s.size()!=n) throw std::runtime_error("matrix width");}
    std::vector<Edge> original, suffix;
    std::vector<std::vector<Mask>> code(n,std::vector<Mask>(n));
    Mask fill=0;
    for (int a=0;a<n;a++) {
      if(g[a][a]!='.') throw std::runtime_error("loops forbidden");
      for (int b=a+1;b<n;b++) {
        if(g[a][b]!=g[b][a]) throw std::runtime_error("asymmetric input");
        if(g[a][b]=='o') {original.emplace_back(a,b);continue;}
        if(g[a][b]!='.' && g[a][b]!='f') throw std::runtime_error("invalid mark");
        if((int)suffix.size()>=limit) throw std::runtime_error("exact state budget exceeded");
        Mask bit=Mask(1)<<suffix.size();
        code[a][b]=code[b][a]=bit;
        if(g[a][b]=='f') fill|=bit;
        suffix.emplace_back(a,b);
      }
    }
    for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) for(int z=b+1;z<n;z++)
      if(g[a][b]!='.' && g[a][z]!='.' && g[b][z]!='.')
        throw std::runtime_error("the completed candidate prefix is not triangle free");
    const int m=suffix.size(), h=original.size();
    Mask all=(Mask(1)<<m)-1;
    // For a single original edge its eligible states avoid each 1- or 2-bit witness.
    // Population counts are invariant throughout every permuted subproblem.
    std::vector<uint16_t> live(all+1,0);
    for(auto [a,b]:original) {
      Mask forbid=0;
      std::vector<Mask> conflicts(m,0);
      for (int z=0;z<n;z++) if(z!=a && z!=b) {
        Mask u=code[a][z],v=code[b][z];
        if(((u|v)&~fill)==0) throw std::runtime_error("the completed candidate prefix is not triangle free");
        if(!u || !v) forbid|=u|v;
        else {conflicts[std::countr_zero(u)]|=v; conflicts[std::countr_zero(v)]|=u;}
      }
      auto add=[&](auto&& self, Mask now, Mask remaining)->void {
        live[now]++;
        while(remaining) {
          Mask v=remaining & -remaining;
          remaining^=v;
          self(self,now|v,remaining&~conflicts[std::countr_zero(v)]);
        }
      };
      add(add,0,all&~forbid);
    }
    // Group vertices with identical marked incidences to every third vertex.
    // All within-class permutations are automorphisms of the marked pair matrix.
    std::vector<int> color(n,-1);
    std::vector<std::vector<int>> classes;
    for(int a=0;a<n;a++) if(color[a]<0) {
      std::vector<int> cl{a};
      color[a]=classes.size();
      for(int b=a+1;b<n;b++) if(color[b]<0) {
        bool twin=true;
        for(int z=0;z<n;z++) if(z!=a && z!=b && g[a][z]!=g[b][z]) twin=false;
        if(twin) {color[b]=color[a];cl.push_back(b);}
      }
      classes.push_back(cl);
    }
    // Precompute actions of adjacent transpositions (generators). Orbit BFS costs
    // at most one action per generator per state, irrespective of group order.
    using Table = std::array<std::array<Mask,256>,4>;
    std::vector<Table> generators;
    for(const auto &cl:classes) for(size_t i=1;i<cl.size();i++) {
      int x=cl[i-1],y=cl[i];
      auto swapv=[&](int a) {return a==x?y:(a==y?x:a);};
      Table tab{};
      for(int byte=0;byte<4;byte++) for(unsigned t=1;t<256;t++) {
        int j=8*byte+std::countr_zero(t);
        Mask f=0;
        if(j<m) {auto [a,b]=suffix[j];f=code[swapv(a)][swapv(b)];}
        tab[byte][t]=tab[byte][t&(t-1)]|f;
      }
      generators.push_back(tab);
    }
    // mode 0: unrestricted; 1: fills first; 2: unrestricted improvement over
    // its OWN projected fill-first order (no optimizer penalty).
    const int invalid=-1000000000;
    struct Entry {int arbitrary,front,advantage;};
    std::vector<Entry> d(all+1,{invalid,invalid,invalid});
    d[0]={0,0,0};
    std::vector<Mask> orbits;
    uint64_t evaluated=1;
    for(Mask s=1;s<=all;s++) {
      if(d[s].arbitrary!=invalid) continue;
      // Some orbit mates of a predecessor may have larger integer index than s.
      // Its lexicographically smallest orbit representative is always below s.
      int v=invalid,w=invalid,z=invalid;
      bool reachable=!(s&~fill) || (s&fill)==fill;
      for(Mask rest=s;rest;rest&=rest-1) {
        Mask f=rest&-rest;
        const auto prev=d[s^f];
        if(prev.arbitrary==invalid) throw std::runtime_error("predecessor not evaluated");
        v=std::max(v,prev.arbitrary+live[s]);
        if(reachable && prev.front!=invalid) w=std::max(w,prev.front+live[s]);
        int gain=int(live[s])-((f&fill)?h:int(live[s|fill]));
        z=std::max(z,prev.advantage+gain);
      }
      Entry ans{v,w,z};
      evaluated++;
      d[s]=ans;
      orbits.clear();orbits.push_back(s);
      for(size_t i=0;i<orbits.size();i++) for(const auto &tab:generators) {
        Mask t=orbits[i];
        Mask u=tab[0][t&255]|tab[1][(t>>8)&255]|tab[2][(t>>16)&255]|tab[3][t>>24];
        if(d[u].arbitrary==invalid) {d[u]=ans;orbits.push_back(u);}
      }
    }
    int prefix=h*(h+1)/2;
    std::cout<<prefix+d[all].arbitrary<<" "<<prefix+d[all].front<<" "<<d[all].advantage
             <<" "<<evaluated<<" "<<(uint64_t(all)+1);
    for(int mode=0; mode<3; mode++) {
      std::vector<int> order;
      Mask s=all;
      while(s) {
        bool found=false;
        for(Mask rest=s;rest;rest&=rest-1) {
          Mask f=rest&-rest;
          auto prev=d[s^f], cur=d[s];
          int gain=int(live[s])-((f&fill)?h:int(live[s|fill]));
          if((mode==0 && cur.arbitrary==prev.arbitrary+live[s]) ||
             (mode==1 && prev.front!=invalid && cur.front==prev.front+live[s]) ||
             (mode==2 && cur.advantage==prev.advantage+gain)) {
            order.push_back(std::countr_zero(f));
            s^=f;found=true;break;
          }
        }
        if(!found) throw std::runtime_error("no witness");
      }
      for(auto it=order.rbegin();it!=order.rend();++it) std::cout<<" "<<*it;
    }
    std::cout<<"\n";
  }
}
