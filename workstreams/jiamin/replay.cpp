// Exact replay of M_7, M_8, M_9 (degree-one total persistence on complete
// edge filtrations).  Supports:
//   replay labeled n   full subset DP over all 2^C(n,2) labeled edge subsets
//   replay full n      DP over isomorphism classes (all graphs)
//   replay normal n    normal-form DP over isomorphism classes:
//                        connected triangle-free prefix (free insertions),
//                        then only legal (triangle-creating) insertions.
// All ranks are computed over GF(2).  For n <= 10 the field-independence of
// every order is cited from the published torsion classification (see the
// workstream RESULTS.md), so GF(2) determines M_n over every field.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <unordered_map>
#include <algorithm>
#include <chrono>
#include <string>
#ifdef _MSC_VER
#include <intrin.h>
#endif

using namespace std;

static int N;                 // number of vertices
static int E;                 // number of edges
static int EU[36], EV[36], EIDX[9][9];

static inline int pc32(uint32_t x) {
#ifdef _MSC_VER
    return (int)__popcnt(x);
#else
    return __builtin_popcount(x);
#endif
}
static inline int ctz64(uint64_t x) {
#ifdef _MSC_VER
    unsigned long i;
    _BitScanForward64(&i, x);
    return (int)i;
#else
    return __builtin_ctzll(x);
#endif
}
static inline int pc64(uint64_t x) {
#ifdef _MSC_VER
    return (int)__popcnt64(x);
#else
    return __builtin_popcountll(x);
#endif
}

static void initEdges(int n) {
    N = n;
    E = n * (n - 1) / 2;
    memset(EIDX, -1, sizeof(EIDX));
    int k = 0;
    for (int u = 0; u < n; ++u)
        for (int v = u + 1; v < n; ++v) {
            EU[k] = u; EV[k] = v;
            EIDX[u][v] = EIDX[v][u] = k;
            ++k;
        }
}

static inline void decode(int n, uint64_t g, uint16_t *adj, int *mOut = nullptr) {
    for (int i = 0; i < n; ++i) adj[i] = 0;
    int m = 0;
    uint64_t t = g;
    while (t) {
        int e = ctz64(t);
        t &= t - 1;
        int u = EU[e], v = EV[e];
        adj[u] |= (uint16_t)(1u << v);
        adj[v] |= (uint16_t)(1u << u);
        ++m;
    }
    if (mOut) *mOut = m;
}

// First Betti number of the clique complex over GF(2):
// beta1 = |E| - n + components - rank(boundary_2).
static int beta1Adj(int n, const uint16_t *adj, int m) {
    int seen = 0, comp = 0;
    for (int s = 0; s < n; ++s) {
        if ((seen >> s) & 1) continue;
        ++comp;
        int stack[9], sp = 0;
        stack[sp++] = s;
        seen |= 1 << s;
        while (sp) {
            int v = stack[--sp];
            int nb = adj[v] & ~seen;
            while (nb) {
                int b = nb & -nb;
                int w = ctz64((uint64_t)b);
                seen |= b;
                stack[sp++] = w;
                nb ^= b;
            }
        }
    }
    uint64_t basis[36];
    for (int i = 0; i < 36; ++i) basis[i] = 0;
    int r = 0;
    for (int u = 0; u < n; ++u) {
        int au = adj[u];
        for (int v = u + 1; v < n; ++v) {
            if (!((au >> v) & 1)) continue;
            int av = adj[v];
            for (int w = v + 1; w < n; ++w) {
                if (!((au >> w) & 1) || !((av >> w) & 1)) continue;
                uint64_t x = (1ULL << EIDX[u][v]) | (1ULL << EIDX[u][w]) |
                             (1ULL << EIDX[v][w]);
                while (x) {
                    int p = ctz64(x);
                    if (basis[p]) x ^= basis[p];
                    else { basis[p] = x; ++r; break; }
                }
            }
        }
    }
    return m - n + comp - r;
}

static int beta1Graph(int n, uint64_t g) {
    uint16_t adj[9];
    int m;
    decode(n, g, adj, &m);
    return beta1Adj(n, adj, m);
}

// ---------------- canonical labeling (partition refinement + individualization) ----
struct VItem { uint8_t sig[9]; int v; };

static bool itemLess(const VItem &a, const VItem &b, int len) {
    for (int i = 0; i < len; ++i)
        if (a.sig[i] != b.sig[i]) return a.sig[i] < b.sig[i];
    return a.v < b.v;
}
static bool sameSig(const VItem &a, const VItem &b, int len) {
    for (int i = 0; i < len; ++i)
        if (a.sig[i] != b.sig[i]) return false;
    return true;
}

static void refine(int n, const uint16_t *adj, uint16_t *cells, int &nc) {
    bool changed = true;
    while (changed) {
        changed = false;
        uint16_t newcells[16];
        int nn = 0;
        for (int ci = 0; ci < nc; ++ci) {
            uint16_t cell = cells[ci];
            if (cell && ((cell & (cell - 1)) == 0)) {
                newcells[nn++] = cell;
                continue;
            }
            VItem items[9];
            int cnt = 0;
            for (int v = 0; v < n; ++v) {
                if (!((cell >> v) & 1)) continue;
                VItem it;
                it.v = v;
                for (int j = 0; j < nc; ++j)
                    it.sig[j] = (uint8_t)pc32(adj[v] & cells[j]);
                items[cnt++] = it;
            }
            sort(items, items + cnt, [nc](const VItem &a, const VItem &b) {
                for (int i = 0; i < nc; ++i)
                    if (a.sig[i] != b.sig[i]) return a.sig[i] < b.sig[i];
                return a.v < b.v;
            });
            int i = 0;
            while (i < cnt) {
                int j = i + 1;
                while (j < cnt && sameSig(items[i], items[j], nc)) ++j;
                uint16_t mask = 0;
                for (int k = i; k < j; ++k) mask |= (uint16_t)(1u << items[k].v);
                newcells[nn++] = mask;
                i = j;
            }
        }
        if (nn != nc) changed = true;
        nc = nn;
        memcpy(cells, newcells, sizeof(uint16_t) * nc);
    }
}

static uint64_t canonBest;

static void canonRec(int n, const uint16_t *adj, uint16_t *cells, int nc) {
    refine(n, adj, cells, nc);
    int idx = -1;
    for (int i = 0; i < nc; ++i)
        if (cells[i] && (cells[i] & (cells[i] - 1))) { idx = i; break; }
    if (idx < 0) {
        int p[9];
        for (int i = 0; i < n; ++i) p[i] = ctz64(cells[i]);
        uint64_t key = 0;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                if ((adj[p[i]] >> p[j]) & 1)
                    key |= 1ULL << EIDX[i][j];
        if (key < canonBest) canonBest = key;
        return;
    }
    uint16_t cell = cells[idx];
    // Twin pruning: swap of u,v with identical adjacency outside {u,v}
    // is an automorphism preserving the ordered partition.
    vector<int> reps;
    for (int v = 0; v < n; ++v) {
        if (!((cell >> v) & 1)) continue;
        bool dup = false;
        for (int u : reps) {
            uint16_t diff = adj[u] ^ adj[v];
            uint16_t mask = (uint16_t)(~((1u << u) | (1u << v)));
            if ((diff & mask) == 0) { dup = true; break; }
        }
        if (!dup) reps.push_back(v);
    }
    for (int v : reps) {
        uint16_t ncells[16];
        for (int i = 0; i < idx; ++i) ncells[i] = cells[i];
        ncells[idx] = (uint16_t)(1u << v);
        uint16_t rest = (uint16_t)(cell ^ (uint16_t)(1u << v));
        int ptr = idx + 1;
        if (rest) ncells[ptr++] = rest;
        for (int i = idx + 1; i < nc; ++i) ncells[ptr++] = cells[i];
        canonRec(n, adj, ncells, ptr);
    }
}

static uint64_t canonAdj(int n, const uint16_t *adj) {
    uint16_t cells[16];
    cells[0] = (uint16_t)((1u << n) - 1);
    canonBest = UINT64_MAX;
    canonRec(n, adj, cells, 1);
    return canonBest;
}
static uint64_t canonGraph(int n, uint64_t g) {
    uint16_t adj[9];
    decode(n, g, adj);
    return canonAdj(n, adj);
}

static bool connectedAdj(int n, const uint16_t *adj) {
    int seen = 1;
    int frontier = 1;
    while (frontier) {
        int v = ctz64((uint64_t)frontier);
        frontier &= frontier - 1;
        int nb = adj[v] & ~seen;
        if (nb) { seen |= nb; frontier |= nb; }
    }
    return seen == ((1 << n) - 1);
}

// Finds whether g is a spanning complete bipartite graph; returns p and parts.
static bool completeBipartite(int n, uint64_t g, int &p, int &A, int &B) {
    for (int mask = 1; mask < (1 << n) - 1; ++mask) {
        int a = mask, b = ((1 << n) - 1) ^ mask;
        if (pc32(a) > pc32(b)) continue;
        bool ok = true;
        for (int u = 0; u < n && ok; ++u)
            for (int v = u + 1; v < n; ++v) {
                bool want = ((a >> u) & 1) != ((a >> v) & 1);
                bool have = (g >> EIDX[u][v]) & 1;
                if (want != have) { ok = false; break; }
            }
        if (ok) { p = pc32(a); A = a; B = b; return true; }
    }
    return false;
}

struct SplitMix64 {
    size_t operator()(uint64_t x) const {
        x += 0x9e3779b97f4a7c15ULL;
        x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
        x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
        return (size_t)(x ^ (x >> 31));
    }
};
using HMap = unordered_map<uint64_t, int, SplitMix64>;

struct Witness {
    vector<int> edges;      // insertion order, edge indices
    vector<int> beta;       // beta after each insertion
    int switchStage = -1;   // for normal form: |E(H)|
};

static void printWitness(int n, const Witness &w, long long elapsedMs,
                         const string &mode, long long states, long long transitions) {
    uint64_t full = (E == 64) ? ~0ULL : ((1ULL << E) - 1);
    // compute total
    long long total = 0;
    for (int b : w.beta) total += b;
    printf("M,%d,%lld\n", n, total);
    printf("MODE,%s\n", mode.c_str());
    printf("STATES,%lld\n", states);
    printf("TRANSITIONS,%lld\n", transitions);
    printf("TIME_MS,%lld\n", elapsedMs);
    printf("SWITCH_STAGE,%d\n", w.switchStage);
    printf("ORDER");
    for (int e : w.edges) printf(",%d-%d", EU[e], EV[e]);
    printf("\n");
    printf("BETA");
    for (int b : w.beta) printf(",%d", b);
    printf("\n");
    // verify and report first spanning complete bipartite stage
    uint64_t g = 0;
    int hitStage = -1, hitP = -1, hitA = -1, hitB = -1;
    for (int i = 0; i < (int)w.edges.size(); ++i) {
        g |= 1ULL << w.edges[i];
        int p, a, b;
        if (completeBipartite(n, g, p, a, b)) {
            hitStage = i + 1; hitP = p; hitA = a; hitB = b;
            break;
        }
    }
    printf("BIPARTITE,%d,%d", hitStage, hitP);
    if (hitStage > 0) {
        printf(",");
        for (int v = 0; v < n; ++v) if ((hitA >> v) & 1) printf("%d", v);
        printf("|");
        for (int v = 0; v < n; ++v) if ((hitB >> v) & 1) printf("%d", v);
    }
    printf("\n");
    printf("FULL,%d,%lld\n", n, total);
    fflush(stdout);
}

// ---------------- labeled DP ----------------
static void runLabeled(int n) {
    initEdges(n);
    size_t size = size_t(1) << E;
    vector<uint16_t> dp(size, 0);
    auto t0 = chrono::steady_clock::now();
    for (uint64_t mask = 0; mask < size; ++mask) {
        int b = beta1Graph(n, mask);
        int best = 0;
        uint64_t t = mask;
        while (t) {
            int e = ctz64(t);
            t &= t - 1;
            int v = dp[mask ^ (1ULL << e)];
            if (v > best) best = v;
        }
        dp[mask] = (uint16_t)(b + best);
    }
    auto t1 = chrono::steady_clock::now();
    long long ms = chrono::duration_cast<chrono::milliseconds>(t1 - t0).count();
    // reconstruct
    uint64_t g = (1ULL << E) - 1;
    Witness w;
    while (g) {
        int b = beta1Graph(n, g);
        uint64_t t = g;
        int pick = -1;
        while (t) {
            int e = ctz64(t);
            t &= t - 1;
            uint64_t gp = g ^ (1ULL << e);
            if ((int)dp[gp] == (int)dp[g] - b) { pick = e; break; }
        }
        if (pick < 0) { printf("RECONSTRUCT_FAIL\n"); return; }
        w.edges.push_back(pick);
        w.beta.push_back(b);
        g ^= 1ULL << pick;
    }
    reverse(w.edges.begin(), w.edges.end());
    reverse(w.beta.begin(), w.beta.end());
    w.switchStage = -1;
    printWitness(n, w, ms, "labeled", (long long)size, (long long)size * E);
}

// ---------------- class DP (all graphs) ----------------
static void runFull(int n) {
    initEdges(n);
    auto t0 = chrono::steady_clock::now();
    vector<HMap> layers(E + 1);
    layers[0].reserve(4);
    layers[0][0] = 0;
    long long states = 0, trans = 0;
    for (int k = 0; k < E; ++k) {
        states += (long long)layers[k].size();
        auto &nxt = layers[k + 1];
        nxt.reserve(layers[k].size() * 2 + 16);
        for (auto &kv : layers[k]) {
            uint64_t g = kv.first;
            int val = kv.second;
            uint16_t adj[9];
            int m;
            decode(n, g, adj, &m);
            for (int e = 0; e < E; ++e) {
                int u = EU[e], v = EV[e];
                if ((adj[u] >> v) & 1) continue;
                ++trans;
                uint16_t nadj[9];
                memcpy(nadj, adj, sizeof(nadj));
                nadj[u] |= (uint16_t)(1u << v);
                nadj[v] |= (uint16_t)(1u << u);
                uint64_t cg = canonAdj(n, nadj);
                int nb = beta1Adj(n, nadj, m + 1);
                int cand = val + nb;
                auto it = nxt.find(cg);
                if (it == nxt.end()) nxt.emplace(cg, cand);
                else if (cand > it->second) it->second = cand;
            }
        }
    }
    states += (long long)layers[E].size();
    auto t1 = chrono::steady_clock::now();
    long long ms = chrono::duration_cast<chrono::milliseconds>(t1 - t0).count();
    uint64_t full = (1ULL << E) - 1;
    HMap &last = layers[E];
    auto itF = last.find(full);
    int M = (itF == last.end()) ? -1 : itF->second;
    // reconstruct
    uint64_t g = full;
    Witness w;
    while (g) {
        int b = beta1Graph(n, g);
        uint64_t ck = canonGraph(n, g);
        int v = layers[pc64(g)][ck];
        uint64_t t = g;
        int pick = -1;
        while (t) {
            int e = ctz64(t);
            t &= t - 1;
            uint64_t gp = g ^ (1ULL << e);
            uint64_t cgp = canonGraph(n, gp);
            auto it = layers[pc64(gp)].find(cgp);
            if (it != layers[pc64(gp)].end() && it->second == v - b) { pick = e; break; }
        }
        if (pick < 0) { printf("RECONSTRUCT_FAIL\n"); return; }
        w.edges.push_back(pick);
        w.beta.push_back(b);
        g ^= 1ULL << pick;
    }
    reverse(w.edges.begin(), w.edges.end());
    reverse(w.beta.begin(), w.beta.end());
    w.switchStage = -1;
    printf("M_CHECK,%d\n", M);
    printWitness(n, w, ms, "full", states, trans);
}

// ---------------- normal-form class DP ----------------
static bool isLegalEdge(int n, const uint16_t *adj, int u, int v) {
    return (adj[u] & adj[v]) != 0; // a common neighbor => creates a triangle
}

static void runNormal(int n) {
    initEdges(n);
    auto t0 = chrono::steady_clock::now();
    vector<HMap> f0(E + 1), f1(E + 1);
    f0[0].reserve(4);
    f0[0][0] = 0;
    long long states = 0, trans = 0;
    for (int k = 0; k <= E; ++k) {
        states += (long long)f0[k].size() + (long long)f1[k].size();
        // switch: connected triangle-free phase-0 states may start suffix
        for (auto &kv : f0[k]) {
            uint64_t g = kv.first;
            uint16_t adj[9];
            decode(n, g, adj);
            if (connectedAdj(n, adj)) {
                auto it = f1[k].find(g);
                if (it == f1[k].end()) f1[k].emplace(g, kv.second);
                else if (kv.second > it->second) it->second = kv.second;
            }
        }
        if (k == E) break;
        auto &n0 = f0[k + 1];
        auto &n1 = f1[k + 1];
        n0.reserve(f0[k].size() * 2 + 16);
        n1.reserve(f1[k].size() * 2 + 16);
        // free insertions (no triangle created)
        for (auto &kv : f0[k]) {
            uint64_t g = kv.first;
            int val = kv.second;
            uint16_t adj[9];
            int m;
            decode(n, g, adj, &m);
            for (int e = 0; e < E; ++e) {
                int u = EU[e], v = EV[e];
                if ((adj[u] >> v) & 1) continue;
                if ((adj[u] & adj[v]) != 0) continue; // would create triangle
                ++trans;
                uint16_t nadj[9];
                memcpy(nadj, adj, sizeof(nadj));
                nadj[u] |= (uint16_t)(1u << v);
                nadj[v] |= (uint16_t)(1u << u);
                uint64_t cg = canonAdj(n, nadj);
                int cand = val + beta1Adj(n, nadj, m + 1);
                auto it = n0.find(cg);
                if (it == n0.end()) n0.emplace(cg, cand);
                else if (cand > it->second) it->second = cand;
            }
        }
        // legal insertions (triangle created)
        for (auto &kv : f1[k]) {
            uint64_t g = kv.first;
            int val = kv.second;
            uint16_t adj[9];
            int m;
            decode(n, g, adj, &m);
            for (int e = 0; e < E; ++e) {
                int u = EU[e], v = EV[e];
                if ((adj[u] >> v) & 1) continue;
                if ((adj[u] & adj[v]) == 0) continue; // not legal
                ++trans;
                uint16_t nadj[9];
                memcpy(nadj, adj, sizeof(nadj));
                nadj[u] |= (uint16_t)(1u << v);
                nadj[v] |= (uint16_t)(1u << u);
                uint64_t cg = canonAdj(n, nadj);
                int cand = val + beta1Adj(n, nadj, m + 1);
                auto it = n1.find(cg);
                if (it == n1.end()) n1.emplace(cg, cand);
                else if (cand > it->second) it->second = cand;
            }
        }
    }
    auto t1 = chrono::steady_clock::now();
    long long ms = chrono::duration_cast<chrono::milliseconds>(t1 - t0).count();
    uint64_t full = (1ULL << E) - 1;
    auto itF = f1[E].find(full);
    int M = (itF == f1[E].end()) ? -1 : itF->second;
    // reconstruct
    Witness w;
    uint64_t g = full;
    int layer = E;
    int phase = 1;
    vector<int> prefixRemoved, suffixRemoved;
    while (layer > 0) {
        uint64_t ck = canonGraph(n, g);
        int b = beta1Graph(n, g);
        if (phase == 1) {
            int v = -1;
            auto it1 = f1[layer].find(ck);
            if (it1 != f1[layer].end()) v = it1->second;
            // Prefer switching to the prefix when it is optimal.
            auto it0 = f0[layer].find(ck);
            if (it0 != f0[layer].end() && it0->second == v) {
                phase = 0;
                continue;
            }
            if (v < 0) { printf("RECONSTRUCT_FAIL_NORMAL\n"); return; }
            uint16_t adj[9];
            decode(n, g, adj);
            uint64_t t = g;
            int pick = -1;
            while (t) {
                int e = ctz64(t);
                t &= t - 1;
                uint64_t gp = g ^ (1ULL << e);
                uint16_t padj[9];
                decode(n, gp, padj);
                if (!isLegalEdge(n, padj, EU[e], EV[e])) continue;
                uint64_t cgp = canonAdj(n, padj);
                auto itp = f1[layer - 1].find(cgp);
                if (itp != f1[layer - 1].end() && itp->second == v - b) { pick = e; break; }
            }
            if (pick < 0) { printf("RECONSTRUCT_FAIL_NORMAL\n"); return; }
            suffixRemoved.push_back(pick);
            g ^= 1ULL << pick;
            --layer;
        } else {
            int v = f0[layer][ck];
            if (layer == 0) break;
            uint64_t t = g;
            int pick = -1;
            while (t) {
                int e = ctz64(t);
                t &= t - 1;
                uint64_t gp = g ^ (1ULL << e);
                uint64_t cgp = canonGraph(n, gp);
                auto itp = f0[layer - 1].find(cgp);
                if (itp != f0[layer - 1].end() && itp->second == v - b) { pick = e; break; }
            }
            if (pick < 0) { printf("RECONSTRUCT_FAIL_NORMAL\n"); return; }
            prefixRemoved.push_back(pick);
            g ^= 1ULL << pick;
            --layer;
        }
    }
    reverse(prefixRemoved.begin(), prefixRemoved.end());
    reverse(suffixRemoved.begin(), suffixRemoved.end());
    w.edges = prefixRemoved;
    w.switchStage = (int)prefixRemoved.size();
    w.edges.insert(w.edges.end(), suffixRemoved.begin(), suffixRemoved.end());
    // beta profile along the reconstructed order
    uint64_t gg = 0;
    for (int eidx : w.edges) {
        gg |= 1ULL << eidx;
        w.beta.push_back(beta1Graph(n, gg));
    }
    printf("M_CHECK,%d\n", M);
    printWitness(n, w, ms, "normal", states, trans);
}

int main(int argc, char **argv) {
    if (argc < 3) {
        printf("usage: replay labeled|full|normal n\n");
        return 1;
    }
    string mode = argv[1];
    int n = atoi(argv[2]);
    if (n < 2 || n > 9) { printf("n must be 2..9\n"); return 1; }
    if (mode == "labeled") runLabeled(n);
    else if (mode == "full") runFull(n);
    else if (mode == "normal") runNormal(n);
    else { printf("unknown mode\n"); return 1; }
    return 0;
}
