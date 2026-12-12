// Exact prefix-only lifetime optimum Q*(H) by subset dynamic programming.
//
// Q_H(pi) = sum over e in H of (first-triangle index - insertion index),
// maximized over all edge orders of K_n whose first |H| edges are H.
// Equivalently Q*(H) = h(h+1)/2 + V(H), where V(S) is the maximum over
// completions of S of the sum, after each further insertion, of the number of
// edges of H lying in no triangle of the current graph.
//
// Input (stdin), one instance per line:
//   n h u1 v1 ... uh vh  [s u1 v1 ... us vs]
// The optional second list is an extra start set S0 (a superset part); when it
// is present the program also prints V(H u S0) (used for fill-first values).
// Output per line: Qstar V(H) [V(H u S0)]
// All arithmetic is in 64-bit integers. Independent of the Junqi code base.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream in(line);
        int n, h;
        in >> n >> h;
        vector<pair<int,int>> E;  // all pairs
        vector<vector<int>> id(n, vector<int>(n, -1));
        for (int u = 0; u < n; u++)
            for (int v = u + 1; v < n; v++) { id[u][v] = id[v][u] = E.size(); E.push_back({u, v}); }
        int N = E.size();
        vector<char> inH(N, 0);
        vector<int> Hlist;
        for (int i = 0; i < h; i++) {
            int u, v; in >> u >> v;
            int e = id[u][v];
            if (!inH[e]) { inH[e] = 1; Hlist.push_back(e); }
        }
        vector<char> inS0(N, 0);
        int s = 0; bool haveS0 = false;
        if (in >> s) {
            haveS0 = true;
            for (int i = 0; i < s; i++) { int u, v; in >> u >> v; inS0[id[u][v]] = 1; }
        }
        h = Hlist.size();
        // triangle-free check of H
        {
            vector<unsigned> adj(n, 0);
            for (int e : Hlist) { adj[E[e].first] |= 1u << E[e].second; adj[E[e].second] |= 1u << E[e].first; }
            for (int e : Hlist) if (adj[E[e].first] & adj[E[e].second]) { cerr << "H not triangle-free\n"; return 1; }
        }
        vector<int> fr;  // free edges (not in H)
        for (int e = 0; e < N; e++) if (!inH[e]) fr.push_back(e);
        int f = fr.size();
        if (f > 27) { cerr << "too many free edges: " << f << "\n"; return 1; }
        size_t S = size_t(1) << f;
        vector<int> V(S, 0);
        vector<unsigned> base(n, 0);
        for (int e : Hlist) { base[E[e].first] |= 1u << E[e].second; base[E[e].second] |= 1u << E[e].first; }
        auto live = [&](size_t mask) {
            unsigned adj[32];
            for (int i = 0; i < n; i++) adj[i] = base[i];
            for (int j = 0; j < f; j++) if (mask >> j & 1) {
                int u = E[fr[j]].first, v = E[fr[j]].second;
                adj[u] |= 1u << v; adj[v] |= 1u << u;
            }
            int c = 0;
            for (int e : Hlist) if (!(adj[E[e].first] & adj[E[e].second])) c++;
            return c;
        };
        vector<int> L(S);
        for (size_t m = 0; m < S; m++) L[m] = live(m);
        for (size_t m = S - 1; ; m--) {
            int best = 0;  // full mask: no further insertions
            bool any = false;
            for (int j = 0; j < f; j++) if (!(m >> j & 1)) {
                size_t m2 = m | (size_t(1) << j);
                int val = L[m2] + V[m2];
                if (!any || val > best) { best = val; any = true; }
            }
            V[m] = any ? best : 0;
            if (m == 0) break;
        }
        ll Q = ll(h) * (h + 1) / 2 + V[0];
        cout << Q << " " << V[0];
        if (haveS0) {
            size_t m0 = 0;
            for (int j = 0; j < f; j++) if (inS0[fr[j]]) m0 |= size_t(1) << j;
            cout << " " << V[m0];
        }
        cout << "\n";
        cout.flush();
    }
    return 0;
}
