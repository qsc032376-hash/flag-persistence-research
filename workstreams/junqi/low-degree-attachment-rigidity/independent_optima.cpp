// Forward labeled-state recurrence, with explicit common-neighbor recount in Gray order.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

int main() {
    int n; uint32_t original_bits;
    while(std::cin>>n>>original_bits) {
        if(n<2 || n>8) throw std::runtime_error("requires 2 through 8 vertices");
        std::vector<std::pair<int,int>> original,missing;
        std::vector<int> adjacent(n);
        int index=0;
        for(int i=0;i<n;i++) for(int j=i+1;j<n;j++,index++) {
            if(original_bits & (1U<<index)) {
                original.emplace_back(i,j);
                adjacent[i]|=1<<j; adjacent[j]|=1<<i;
            } else missing.emplace_back(i,j);
        }
        if(missing.size()>23) throw std::runtime_error("too many suffix pairs for the replay budget");
        const uint32_t full=(1U<<missing.size())-1;
        std::vector<unsigned char> live(full+1);
        uint32_t previous=0;
        for(uint32_t i=0;i<=full;i++) {
            const uint32_t state=i^(i>>1);
            if(i) {
                auto [u,v]=missing[std::countr_zero(state^previous)];
                adjacent[u]^=1<<v; adjacent[v]^=1<<u;
            }
            for(auto [a,b]:original) live[state]+=(adjacent[a]&adjacent[b])==0;
            previous=state;
        }
        std::vector<int> best(full+1);
        best[0]=original.size()*(original.size()+1)/2;
        for(uint32_t s=0;s<full;s++) for(uint32_t left=full^s;left;left&=left-1) {
            uint32_t t=s|(left&-left);
            best[t]=std::max(best[t],best[s]+live[t]);
        }
        std::cout<<best[full]<<"\n";
    }
}
