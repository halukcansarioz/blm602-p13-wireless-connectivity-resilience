#include <algorithm>
#include <cmath>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <queue>
#include <sstream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

struct Edge { int u{}; int v{}; double probability{}; };

class DSU {
    std::vector<int> parent, rank;
public:
    explicit DSU(int n) : parent(static_cast<std::size_t>(n)), rank(static_cast<std::size_t>(n), 0) {
        std::iota(parent.begin(), parent.end(), 0);
    }
    int find(int x) {
        while (parent[static_cast<std::size_t>(x)] != x) {
            parent[static_cast<std::size_t>(x)] =
                parent[static_cast<std::size_t>(parent[static_cast<std::size_t>(x)])];
            x = parent[static_cast<std::size_t>(x)];
        }
        return x;
    }
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (rank[static_cast<std::size_t>(a)] < rank[static_cast<std::size_t>(b)]) std::swap(a, b);
        parent[static_cast<std::size_t>(b)] = a;
        if (rank[static_cast<std::size_t>(a)] == rank[static_cast<std::size_t>(b)])
            ++rank[static_cast<std::size_t>(a)];
        return true;
    }
};

struct TarjanResult {
    std::vector<std::pair<int,int>> bridges;
    std::vector<int> articulation_points;
};

struct MSTResult {
    bool connected{};
    double total_cost{};
    std::vector<std::pair<int,int>> edges;
};

class CSRGraph {
public:
    int n{};
    std::vector<Edge> edges;
    std::vector<int> offsets, to, edge_id;

    CSRGraph(int node_count, std::vector<Edge> input)
        : n(node_count), edges(std::move(input)) {
        std::vector<int> degree(static_cast<std::size_t>(n), 0);
        std::vector<std::pair<int,int>> normalized_edges;
        normalized_edges.reserve(edges.size());
        for (const auto& e : edges) {
            if (e.u < 0 || e.v < 0 || e.u >= n || e.v >= n || e.u == e.v)
                throw std::runtime_error("invalid edge endpoint");
            if (!(e.probability > 0.0 && e.probability <= 1.0))
                throw std::runtime_error("probability must satisfy 0 < p <= 1");
            normalized_edges.emplace_back(std::min(e.u, e.v), std::max(e.u, e.v));
            ++degree[static_cast<std::size_t>(e.u)];
            ++degree[static_cast<std::size_t>(e.v)];
        }
        std::sort(normalized_edges.begin(), normalized_edges.end());
        if (std::adjacent_find(normalized_edges.begin(), normalized_edges.end()) != normalized_edges.end())
            throw std::runtime_error("duplicate/parallel undirected edge is not supported");
        offsets.assign(static_cast<std::size_t>(n) + 1, 0);
        for (int i = 0; i < n; ++i)
            offsets[static_cast<std::size_t>(i + 1)] =
                offsets[static_cast<std::size_t>(i)] + degree[static_cast<std::size_t>(i)];
        to.resize(static_cast<std::size_t>(2) * edges.size());
        edge_id.resize(to.size());
        std::vector<int> cursor = offsets;
        for (int id = 0; id < static_cast<int>(edges.size()); ++id) {
            const auto& e = edges[static_cast<std::size_t>(id)];
            int a = cursor[static_cast<std::size_t>(e.u)]++;
            int b = cursor[static_cast<std::size_t>(e.v)]++;
            to[static_cast<std::size_t>(a)] = e.v; edge_id[static_cast<std::size_t>(a)] = id;
            to[static_cast<std::size_t>(b)] = e.u; edge_id[static_cast<std::size_t>(b)] = id;
        }
    }

    TarjanResult tarjan() const {
        std::vector<int> disc(static_cast<std::size_t>(n), -1), low(static_cast<std::size_t>(n), -1);
        std::vector<int> parent(static_cast<std::size_t>(n), -1), parent_edge(static_cast<std::size_t>(n), -1);
        std::vector<int> child_count(static_cast<std::size_t>(n), 0);
        std::vector<char> is_cut(static_cast<std::size_t>(n), 0);
        std::vector<std::pair<int,int>> bridges;
        int timer = 0;
        struct Frame { int u; int cursor; };
        for (int root = 0; root < n; ++root) {
            if (disc[static_cast<std::size_t>(root)] != -1) continue;
            disc[static_cast<std::size_t>(root)] = low[static_cast<std::size_t>(root)] = timer++;
            std::vector<Frame> stack{{root, offsets[static_cast<std::size_t>(root)]}};
            while (!stack.empty()) {
                Frame& frame = stack.back();
                int u = frame.u, end = offsets[static_cast<std::size_t>(u + 1)];
                if (frame.cursor < end) {
                    int pos = frame.cursor++;
                    int v = to[static_cast<std::size_t>(pos)];
                    int eid = edge_id[static_cast<std::size_t>(pos)];
                    if (eid == parent_edge[static_cast<std::size_t>(u)]) continue;
                    if (disc[static_cast<std::size_t>(v)] == -1) {
                        parent[static_cast<std::size_t>(v)] = u;
                        parent_edge[static_cast<std::size_t>(v)] = eid;
                        ++child_count[static_cast<std::size_t>(u)];
                        disc[static_cast<std::size_t>(v)] = low[static_cast<std::size_t>(v)] = timer++;
                        stack.push_back({v, offsets[static_cast<std::size_t>(v)]});
                    } else {
                        low[static_cast<std::size_t>(u)] =
                            std::min(low[static_cast<std::size_t>(u)], disc[static_cast<std::size_t>(v)]);
                    }
                } else {
                    stack.pop_back();
                    int p = parent[static_cast<std::size_t>(u)];
                    if (p != -1) {
                        low[static_cast<std::size_t>(p)] =
                            std::min(low[static_cast<std::size_t>(p)], low[static_cast<std::size_t>(u)]);
                        if (low[static_cast<std::size_t>(u)] > disc[static_cast<std::size_t>(p)]) {
                            const auto& e = edges[static_cast<std::size_t>(parent_edge[static_cast<std::size_t>(u)])];
                            bridges.emplace_back(std::min(e.u,e.v), std::max(e.u,e.v));
                        }
                        if (parent[static_cast<std::size_t>(p)] != -1 &&
                            low[static_cast<std::size_t>(u)] >= disc[static_cast<std::size_t>(p)]) {
                            is_cut[static_cast<std::size_t>(p)] = 1;
                        }
                    }
                }
            }
            if (child_count[static_cast<std::size_t>(root)] > 1)
                is_cut[static_cast<std::size_t>(root)] = 1;
        }
        std::sort(bridges.begin(), bridges.end());
        std::vector<int> articulation_points;
        for (int i = 0; i < n; ++i) {
            if (is_cut[static_cast<std::size_t>(i)]) articulation_points.push_back(i);
        }
        return {std::move(bridges), std::move(articulation_points)};
    }

    MSTResult kruskal_mst() const {
        if (n <= 1) return {true, 0.0, {}};
        std::vector<std::tuple<double,int,int>> weighted;
        weighted.reserve(edges.size());
        for (const auto& e : edges) {
            weighted.emplace_back(-std::log(e.probability), std::min(e.u, e.v), std::max(e.u, e.v));
        }
        std::sort(weighted.begin(), weighted.end());
        DSU dsu(n);
        std::vector<std::pair<int,int>> selected;
        selected.reserve(static_cast<std::size_t>(n - 1));
        double total_cost = 0.0;
        for (const auto& [cost, u, v] : weighted) {
            if (dsu.unite(u, v)) {
                selected.emplace_back(u, v);
                total_cost += cost;
                if (static_cast<int>(selected.size()) == n - 1) break;
            }
        }
        const bool connected = static_cast<int>(selected.size()) == n - 1;
        return {connected, total_cost, std::move(selected)};
    }

    std::tuple<double,std::vector<int>,double> dijkstra(int source, int target) const {
        if (source < 0 || source >= n || target < 0 || target >= n)
            throw std::runtime_error("source/target out of range");
        const double inf = std::numeric_limits<double>::infinity();
        std::vector<double> dist(static_cast<std::size_t>(n), inf);
        std::vector<int> prev(static_cast<std::size_t>(n), -1);
        using Item = std::pair<double,int>;
        std::priority_queue<Item,std::vector<Item>,std::greater<Item>> pq;
        dist[static_cast<std::size_t>(source)] = 0.0; pq.push({0.0,source});
        while (!pq.empty()) {
            auto [du,u] = pq.top(); pq.pop();
            if (du != dist[static_cast<std::size_t>(u)]) continue;
            if (u == target) break;
            for (int pos = offsets[static_cast<std::size_t>(u)];
                 pos < offsets[static_cast<std::size_t>(u + 1)]; ++pos) {
                int v = to[static_cast<std::size_t>(pos)];
                const auto& e = edges[static_cast<std::size_t>(edge_id[static_cast<std::size_t>(pos)])];
                double candidate = du - std::log(e.probability);
                if (candidate < dist[static_cast<std::size_t>(v)]) {
                    dist[static_cast<std::size_t>(v)] = candidate;
                    prev[static_cast<std::size_t>(v)] = u;
                    pq.push({candidate,v});
                }
            }
        }
        if (!std::isfinite(dist[static_cast<std::size_t>(target)])) return {inf,{},0.0};
        std::vector<int> path;
        for (int v = target; v != -1; v = prev[static_cast<std::size_t>(v)]) {
            path.push_back(v); if (v == source) break;
        }
        std::reverse(path.begin(), path.end());
        return {dist[static_cast<std::size_t>(target)],path,std::exp(-dist[static_cast<std::size_t>(target)])};
    }
};

static CSRGraph load_csv(const std::string& path) {
    std::ifstream input(path);
    if (!input) throw std::runtime_error("cannot open input CSV: " + path);
    std::string line; std::vector<Edge> edges; int max_node = -1; bool first = true;
    while (std::getline(input,line)) {
        if (line.empty()) continue;
        std::stringstream ss(line); std::string a,b,p;
        if (!std::getline(ss,a,',') || !std::getline(ss,b,',') || !std::getline(ss,p,',')) continue;
        try {
            int u=std::stoi(a), v=std::stoi(b); double probability=std::stod(p);
            edges.push_back({u,v,probability}); max_node=std::max({max_node,u,v}); first=false;
        } catch (const std::exception&) {
            if (first) { first=false; continue; }
            throw std::runtime_error("invalid CSV row: " + line);
        }
    }
    if (max_node < 0) throw std::runtime_error("CSV contains no edge rows");
    return CSRGraph(max_node+1,std::move(edges));
}

int main(int argc,char** argv) {
    try {
        if (argc < 2 || argc > 3) {
            std::cerr << "Usage: kablosuz_motor <edges.csv> [source_node]\n"; return 2;
        }
        int source=(argc==3)?std::stoi(argv[2]):0;
        const CSRGraph graph=load_csv(argv[1]);
        int target=graph.n-1;
        const auto tarjan_res=graph.tarjan();
        const auto mst_res=graph.kruskal_mst();
        const auto [cost,path,reliability]=graph.dijkstra(source,target);
        const std::size_t m_undirected = graph.edges.size();
        const std::size_t m_directed = graph.to.size();
        std::cout<<std::fixed<<std::setprecision(10);
        std::cout<<"{\"nodes\":"<<graph.n
                 <<",\"edges\":"<<m_undirected
                 <<",\"m_undirected\":"<<m_undirected
                 <<",\"m_directed\":"<<m_directed
                 <<",\"edge_convention\":\"undirected\""
                 <<",\"bridge_count\":"<<tarjan_res.bridges.size()<<",\"bridges\":[";
        for (std::size_t i=0;i<tarjan_res.bridges.size();++i) {
            if (i) std::cout<<",";
            std::cout<<"["<<tarjan_res.bridges[i].first<<","<<tarjan_res.bridges[i].second<<"]";
        }
        std::cout<<"],\"articulation_point_count\":"<<tarjan_res.articulation_points.size()
                 <<",\"articulation_points\":[";
        for (std::size_t i=0;i<tarjan_res.articulation_points.size();++i) {
            if (i) std::cout<<",";
            std::cout<<tarjan_res.articulation_points[i];
        }
        std::cout<<"],\"mst_connected\":"<<(mst_res.connected?"true":"false")
                 <<",\"mst_edge_count\":"<<mst_res.edges.size()
                 <<",\"mst_total_cost\":"<<mst_res.total_cost
                 <<",\"mst_edges\":[";
        for (std::size_t i=0;i<mst_res.edges.size();++i) {
            if (i) std::cout<<",";
            std::cout<<"["<<mst_res.edges[i].first<<","<<mst_res.edges[i].second<<"]";
        }
        std::cout<<"],\"source\":"<<source<<",\"target\":"<<target<<",\"log_cost\":";
        if(std::isfinite(cost)) std::cout<<cost; else std::cout<<"null";
        std::cout<<",\"path_reliability\":"<<reliability<<",\"path\":[";
        for(std::size_t i=0;i<path.size();++i) { if(i) std::cout<<","; std::cout<<path[i]; }
        std::cout<<"]}\n";
    } catch(const std::exception& ex) {
        std::cerr<<"error: "<<ex.what()<<"\n"; return 1;
    }
    return 0;
}
