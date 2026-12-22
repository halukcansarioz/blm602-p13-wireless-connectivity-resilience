# Algorithm definitions and complexity

Let V be the number of vertices and E the number of undirected edges.

| Component | Method | Time | Extra memory |
|---|---|---:|---:|
| Bridge detection | Iterative Tarjan DFS | O(V + E) | O(V + E) |
| Reliability path | Binary-heap Dijkstra with -ln(p) | O((V + E) log V) | O(V + E) |
| Minimum spanning tree | Kruskal + disjoint-set union | O(E log E) | O(V + E) |
| Bridge-cut augmentation | Repeated bridge detection and cut scans | O(K(V + E) + K E(V + E)) worst-case in this simple reference | O(V + E) |\n| 2-edge-preserving pruning | Try each edge deletion and rerun connectivity/bridge checks | O(E(V + E)) | O(V + E) |
| Dense λ₂ reference | Dense Laplacian + symmetric eigensolver | O(V³) typical | O(V²) |
| Neighbor-update λ₂ | T sparse Laplacian-vector products | O(T(V + E)) | O(V + E) |

K is the number of added edges (at most E). The augmentation implementation favors clarity and auditability over asymptotic efficiency; it is a baseline, not yet a high-performance large-graph kernel.

## Correctness invariants

1. Tarjan skips the exact DFS parent edge ID, not every edge to the parent vertex.
2. Dijkstra uses non-negative costs because 0 < p ≤ 1 implies -ln(p) ≥ 0.
3. Kruskal returns V-1 edges for a connected input graph with V > 1.
4. Augmentation reports success only after Tarjan reports no bridges.
5. The λ₂ reference returns zero for disconnected graphs and otherwise computes the second eigenvalue of the symmetric weighted Laplacian.
