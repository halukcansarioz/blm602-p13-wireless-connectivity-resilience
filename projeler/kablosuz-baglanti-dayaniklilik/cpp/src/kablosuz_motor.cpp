// BLM602 P13 (255112046) — Saf C++20 STL CSR Kablosuz Bağlantı Dayanıklılığı Motoru
// Derleme: g++ -std=c++20 -O3 -Wall -Wextra kablosuz_motor.cpp -o kablosuz_motor
// Kullanım: ./kablosuz_motor <n> <ort_derece> <tohum>
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <queue>
#include <random>
#include <string>
#include <tuple>
#include <vector>

struct CSR {
    int32_t n = 0;
    std::vector<int32_t> indptr;
    std::vector<int32_t> indices;
    std::vector<int32_t> edge_id; // yönsüz kenar kimliği
    std::vector<double> weights; // log-risk maliyet c(e) >= 0
};

static long peak_rss_kb() {
    std::ifstream f("/proc/self/status");
    std::string line;
    while (std::getline(f, line)) {
        if (line.rfind("VmHWM:", 0) == 0) {
            long kb = 0;
            for (char ch : line) {
                if (ch >= '0' && ch <= '9') kb = kb * 10 + (ch - '0');
            }
            return kb;
        }
    }
    return 0;
}

static CSR uret_uzamsal_benzeri_csr(int32_t n, int32_t ort_derece, uint64_t tohum) {
    // 2B halka-benzeri seyrek bağ + deterministik rastgele kısa yollar (O(n*d) inşa)
    std::mt19937_64 rng(tohum);
    std::uniform_real_distribution<double> wdist(0.05, 1.25);
    std::uniform_int_distribution<int32_t> ndist(0, n - 1);

    int32_t ekstra_per = std::max<int32_t>(1, (ort_derece - 2) / 2);
    std::vector<int32_t> deg(n, 0);
    std::vector<std::tuple<int32_t, int32_t, double>> edges;
    edges.reserve(static_cast<size_t>(n) * (ekstra_per + 1));

    for (int32_t i = 0; i < n; ++i) {
        int32_t j = (i + 1) % n;
        edges.emplace_back(i, j, wdist(rng));
        deg[i]++;
        deg[j]++;
    }
    for (int32_t i = 0; i < n; ++i) {
        for (int32_t k = 0; k < ekstra_per; ++k) {
            int32_t step = 2 + static_cast<int32_t>(rng() % std::max<int32_t>(2, std::min<int32_t>(n - 2, 64)));
            int32_t j = (i + step) % n;
            if (j == i) j = (i + 2) % n;
            edges.emplace_back(i, j, wdist(rng));
            deg[i]++;
            deg[j]++;
        }
    }
    (void)ndist;

    CSR g;
    g.n = n;
    g.indptr.assign(n + 1, 0);
    for (int32_t i = 0; i < n; ++i) g.indptr[i + 1] = g.indptr[i] + deg[i];
    size_t m2 = static_cast<size_t>(g.indptr[n]);
    g.indices.resize(m2);
    g.edge_id.resize(m2);
    g.weights.resize(m2);
    std::vector<int32_t> cur(g.indptr.begin(), g.indptr.end() - 1);
    int32_t eid = 0;
    for (const auto& [u, v, w] : edges) {
        int32_t pu = cur[u]++;
        int32_t pv = cur[v]++;
        g.indices[pu] = v;
        g.weights[pu] = w;
        g.indices[pv] = u;
        g.weights[pv] = w;
        g.edge_id[pu] = eid;
        g.edge_id[pv] = eid;
        ++eid;
    }
    return g;
}

static std::pair<int64_t, int64_t> tarjan_iter_csr(const CSR& g) {
    int32_t n = g.n;
    std::vector<int32_t> disc(n, -1), low(n, 0), parent(n, -1), parent_edge(n, -1), child(n, 0);
    std::vector<uint8_t> cut(n, 0);
    std::vector<int32_t> cursor(g.indptr.begin(), g.indptr.end() - 1);
    std::vector<int32_t> st;
    st.reserve(n);

    int32_t timer = 0;
    int64_t bridges = 0;
    for (int32_t s = 0; s < n; ++s) {
        if (disc[s] != -1) continue;
        disc[s] = low[s] = timer++;
        st.push_back(s);
        while (!st.empty()) {
            int32_t u = st.back();
            int32_t pos = cursor[u];
            int32_t end = g.indptr[u + 1];
            if (pos < end) {
                cursor[u] = pos + 1;
                int32_t v = g.indices[pos];
                int32_t eid = g.edge_id[pos];
                if (eid == parent_edge[u]) continue;
                if (disc[v] == -1) {
                    parent[v] = u;
                    parent_edge[v] = eid;
                    child[u]++;
                    disc[v] = low[v] = timer++;
                    st.push_back(v);
                } else if (disc[v] < low[u]) {
                    low[u] = disc[v];
                }
            } else {
                st.pop_back();
                int32_t p = parent[u];
                if (p != -1) {
                    if (low[u] < low[p]) low[p] = low[u];
                    if (low[u] > disc[p]) bridges++;
                    if (parent[p] != -1 && low[u] >= disc[p]) cut[p] = 1;
                }
            }
        }
        if (child[s] > 1) cut[s] = 1;
    }
    int64_t cuts = 0;
    for (uint8_t c : cut) cuts += c;
    return {bridges, cuts};
}

static double dijkstra_csr(const CSR& g, int32_t src, int32_t dst) {
    const double INF = std::numeric_limits<double>::infinity();
    std::vector<double> dist(g.n, INF);
    using P = std::pair<double, int32_t>;
    std::priority_queue<P, std::vector<P>, std::greater<P>> pq;
    dist[src] = 0.0;
    pq.push({0.0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (d > dist[u]) continue;
        if (u == dst) break;
        for (int32_t idx = g.indptr[u]; idx < g.indptr[u + 1]; ++idx) {
            int32_t v = g.indices[idx];
            double nd = d + g.weights[idx];
            if (nd < dist[v]) {
                dist[v] = nd;
                pq.push({nd, v});
            }
        }
    }
    return dist[dst];
}

int main(int argc, char** argv) {
    int32_t n = (argc > 1) ? std::stoi(argv[1]) : 100000;
    int32_t deg = (argc > 2) ? std::stoi(argv[2]) : 10;
    uint64_t seed = (argc > 3) ? std::stoull(argv[3]) : 42;

    auto t0 = std::chrono::steady_clock::now();
    CSR g = uret_uzamsal_benzeri_csr(n, deg, seed);
    auto t1 = std::chrono::steady_clock::now();
    auto [bridges, cuts] = tarjan_iter_csr(g);
    auto t2 = std::chrono::steady_clock::now();
    double dcost = dijkstra_csr(g, 0, n - 1);
    auto t3 = std::chrono::steady_clock::now();

    double build_ms = std::chrono::duration<double, std::milli>(t1 - t0).count();
    double tarjan_ms = std::chrono::duration<double, std::milli>(t2 - t1).count();
    double dijkstra_ms = std::chrono::duration<double, std::milli>(t3 - t2).count();
    int64_t directed_edges = static_cast<int64_t>(g.indices.size());
    size_t csr_bytes = g.indptr.size() * sizeof(int32_t) +
                       g.indices.size() * sizeof(int32_t) +
                       g.edge_id.size() * sizeof(int32_t) +
                       g.weights.size() * sizeof(double);
    long rss_kb = peak_rss_kb();

    std::cout << "{"
              << "\"n\":" << n << ","
              << "\"m_undirected\":" << (directed_edges / 2) << ","
              << "\"build_ms\":" << build_ms << ","
              << "\"tarjan_ms\":" << tarjan_ms << ","
              << "\"dijkstra_ms\":" << dijkstra_ms << ","
              << "\"bridges\":" << bridges << ","
              << "\"cuts\":" << cuts << ","
              << "\"dijkstra_cost\":" << dcost << ","
              << "\"csr_bytes\":" << csr_bytes << ","
              << "\"peak_rss_kb\":" << rss_kb
              << "}\n";
    return 0;
}
