// C++17. Define N12_NAUTY for the quotient search. See N12_RESULTS.md for replay.
#ifdef N12_NAUTY
#include "nauty.h"
#endif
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
constexpr int n = 12, all = (1 << n) - 1;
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
Graph decode(const std::string &code) {
    if (code.size() != 12 || code[0] != 'K')
        throw std::runtime_error("expected 12-vertex graph6");
    for (unsigned char c : code)
        if (c < 63 || c > 126)
            throw std::runtime_error("invalid graph6 byte");
    Graph g{};
    int i = 0;
    for (int v = 1; v < n; v++)
        for (int u = 0; u < v; u++, i++)
            if ((code[1 + i / 6] - 63) & (32 >> (i % 6)))
                add(g, u, v);
    return g;
}
#ifdef N12_NAUTY
Graph canonical(const Graph &g) {
    graph rows[n]{}, canon[n]{};
    int lab[n], ptn[n], orb[n];
    static DEFAULTOPTIONS_GRAPH(options);
    options.getcanon = TRUE;
    statsblk stats;
    for (int u = 0; u < n; u++)
        for (int s = g[u]; s; s &= s - 1)
            ADDELEMENT(&rows[u], first(s));
    densenauty(rows, lab, ptn, orb, &options, &stats, 1, n, canon);
    Graph out{};
    for (int u = 0; u < n; u++)
        for (int v = 0; v < n; v++)
            if (ISELEMENT(&canon[u], v))
                out[u] |= 1 << v;
    return out;
}
#endif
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
#ifdef N12_NAUTY
// A cone on the link of a vertex w increases beta1 by at most reduced beta0(link).
int link_cost(const Graph &g, int present, int w) {
    int set = g[w] & present, c = 0;
    while (set) {
        set ^= component(g, set, first(set));
        ++c;
    }
    return std::max(0, c - 1);
}
int betti_upper(const Graph &g) {
    int best = n * n;
    // A cone on the closed neighborhood, then attach its missing vertices.
    for (int v = 0; v < n; v++) {
        int present = g[v] | (1 << v), cost = 0;
        while (present != all && cost < best) {
            int choice = -1, least = n;
            for (int mask = all ^ present; mask; mask &= mask - 1) {
                int w = first(mask), c = link_cost(g, present, w);
                if (c < least) {
                    least = c;
                    choice = w;
                    if (!c)
                        break;
                }
            }
            cost += least;
            present |= 1 << choice;
        }
        best = std::min(best, cost);
        if (!best)
            break;
    }
    return best;
}
#endif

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
#ifdef N12_NAUTY
std::vector<int> side_profile(const Graph &g, int side) {
    int k = pop(side), m = 0;
    for (int t = side; t; t &= t - 1)
        m += pop(g[first(t)] & side);
    m /= 2;
    std::vector<int> sizes;
    while (side) {
        int c = component(g, side, first(side));
        side ^= c;
        sizes.push_back(pop(c));
    }
    std::sort(sizes.rbegin(), sizes.rend());
    int free = -m;
    for (int s : sizes)
        free += s * (s - 1) / 2;
    std::vector<int> profile(free + 1, (int)sizes.size() - 1);
    int joined = sizes[0];
    for (size_t i = 1; i < sizes.size(); i++) {
        profile.insert(profile.end(), joined * sizes[i], (int)(sizes.size() - 1 - i));
        joined += sizes[i];
    }
    if ((int)profile.size() != 1 + k * (k - 1) / 2 - m)
        throw std::logic_error("side profile");
    return profile;
}
int join_future(const Graph &g, int cut) {
    auto a = side_profile(g, cut), b = side_profile(g, all ^ cut);
    std::vector<int> row(b.size());
    for (size_t i = 0; i < a.size(); i++)
        for (size_t j = 0; j < b.size(); j++) {
            if (i || j)
                row[j] = std::max(i ? row[j] : 0, j ? row[j - 1] : 0) + a[i] * b[j];
        }
    return row.back();
}
#endif

int envelope[67], future[67][26];
void load_envelope(const std::filesystem::path &path) {
    std::ifstream input(path);
    for (int m = 0; m <= 66; m++) {
        if (!(input >> envelope[m]) || envelope[m] < 0 || envelope[m] > 25)
            throw std::runtime_error("invalid stage envelope");
    }
    int extra;
    if (input >> extra)
        throw std::runtime_error("extra entry in stage envelope");
    for (int m = 65; m >= 0; m--)
        for (int b = 0; b <= 25; b++)
            future[m][b] = future[m + 1][b] + std::min(b, envelope[m + 1]);
}
#ifndef N12_NAUTY
// Over any field, coboundaries set all tree coordinates to zero. Retain exclusively
// triangle combinations with unit coefficients. A discarded row costs sharpness only.
int triangle_rank_upper(const Graph &g) {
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

#endif

struct Result {
    long long expanded = 0, generated = 0;
    int upper = 0;
};
#ifdef N12_NAUTY
Result solve(const Graph &start, int prefix, int cutoff) {
    int h = edge_count(start);
    std::map<Graph, int> layer{{canonical(start), prefix}};
    Result result;
    for (int m = h; !layer.empty(); m++) {
        std::map<Graph, int> next;
        for (const auto &[g, score] : layer) {
            int b = std::min(envelope[m], betti_upper(g));
            int ub = score + future[m][b];
            int cut = component(g, all, 0, true);
            if (cut != all)
                ub = std::min(ub, score + join_future(g, cut));
            if (ub <= cutoff || cut != all) {
                result.upper = std::max(result.upper, ub);
                continue;
            }
            ++result.expanded;
            // Vertices exchangeable by a transposition have identical continuations.
            int twin[n];
            for (int v = 0; v < n; v++) {
                twin[v] = v;
                for (int u = 0; u < v; u++)
                    if (((g[u] ^ g[v]) & ~(1 << u | 1 << v)) == 0) {
                        twin[v] = twin[u];
                        break;
                    }
            }
            bool used[n][n]{};
            for (int v = 1; v < n; v++)
                for (int u = 0; u < v; u++) {
                    if ((g[u] & (1 << v)) || !(g[u] & g[v]))
                        continue;
                    int x = std::min(twin[u], twin[v]), y = std::max(twin[u], twin[v]);
                    if (used[x][y])
                        continue;
                    used[x][y] = true;
                    Graph child = g;
                    add(child, u, v);
                    ++result.generated;
                    int cb = std::min({b, envelope[m + 1], betti_upper(child)});
                    int value = score + cb, bound = value + future[m + 1][cb];
                    if (bound <= cutoff) {
                        result.upper = std::max(result.upper, bound);
                        continue;
                    }
                    Graph key = canonical(child);
                    auto it = next.emplace(key, value).first;
                    it->second = std::max(it->second, value);
                }
        }
        layer.swap(next);
    }
    return result;
}
#else

// A second proof, using labeled graphs, triangle rows and recursive budgets.
// No canonicalization, transposition pruning or join terminal is used here.
struct LabeledCheck {
    std::map<Graph, int> seen;
    long long expansions = 0, generated = 0;
    bool excludes(const Graph &g, int m, int allowance) {
        if (allowance < 0)
            return false;
        int cap = std::min(envelope[m], triangle_rank_upper(g));
        if (future[m][cap] <= allowance)
            return true;
        auto entry = seen.find(g);
        if (entry != seen.end() && entry->second <= allowance)
            return true;
        ++expansions;
        for (int v = 1; v < n; v++)
            for (int u = 0; u < v; u++) {
                if ((g[u] & (1 << v)) || !(g[u] & g[v]))
                    continue;
                Graph child = g;
                add(child, u, v);
                ++generated;
                int next_cap = std::min({cap, envelope[m + 1], triangle_rank_upper(child)});
                if (next_cap + future[m + 1][next_cap] <= allowance)
                    continue;
                if (!excludes(child, m + 1, allowance - next_cap))
                    return false;
            }
        seen[g] = allowance;
        return true;
    }
};

#endif

} // namespace

int main(int argc, char **argv) {
    if (argc != 3 && argc != 6) {
        std::cerr << "usage: search_n12 prefixes.g6 envelope.txt [min_h max_h cutoff]\n";
        return 2;
    }
    int lo = argc == 6 ? std::stoi(argv[3]) : 28, hi = argc == 6 ? std::stoi(argv[4]) : 34;
    int cutoff = argc == 6 ? std::stoi(argv[5]) : 519;
    if (lo < 0 || hi > 66 || hi < lo || cutoff < 0)
        return 2;
    load_envelope(argv[2]);
    std::ifstream input(argv[1]);
    if (!input)
        throw std::runtime_error("cannot open input graph list");
    std::cout << "graph6,h,prefix_upper,upper,expanded,generated\n";
    for (std::string code; std::getline(input, code);) {
        auto g = decode(code);
        int h = edge_count(g);
        if (h < lo || h > hi)
            continue;
        if (component(g, all, 0) != all)
            throw std::runtime_error("disconnected designated prefix");
        for (int u = 0; u < n; ++u)
            for (int v = u + 1; v < n; ++v)
                if ((g[u] & (1 << v)) && (g[u] & g[v]))
                    throw std::runtime_error("designated prefix contains a triangle");
        int p = prefix_upper(g);
#ifdef N12_NAUTY
        auto r = solve(g, p, cutoff);
#else
        LabeledCheck check;
        bool ok = check.excludes(g, h, cutoff - p);
        // -1 denotes an inconclusive proof attempt, never an upper bound.
        Result r{check.expansions, check.generated, ok ? cutoff : -1};
#endif
        std::cout << code << ',' << h << ',' << p << ',' << r.upper << ',' << r.expanded << ','
                  << r.generated << '\n';
    }
}
