"""Iterative Tarjan bridge detection for undirected graphs."""
from wireless_resilience.model import Graph

def find_bridges(graph: Graph) -> list[tuple[int, int]]:
    """Return bridge edges as normalized (u, v) pairs in O(V + E) time."""
    n = graph.n
    adj = graph.adjacency()
    discovery = [-1] * n
    low = [-1] * n
    parent = [-1] * n
    parent_edge = [-1] * n
    timer = 0
    bridges: list[tuple[int, int]] = []
    for root in range(n):
        if discovery[root] != -1:
            continue
        discovery[root] = low[root] = timer
        timer += 1
        stack: list[list[int]] = [[root, 0]]
        while stack:
            u, cursor = stack[-1]
            if cursor < len(adj[u]):
                v, edge_id = adj[u][cursor]
                stack[-1][1] += 1
                if edge_id == parent_edge[u]:
                    continue
                if discovery[v] == -1:
                    parent[v] = u
                    parent_edge[v] = edge_id
                    discovery[v] = low[v] = timer
                    timer += 1
                    stack.append([v, 0])
                else:
                    low[u] = min(low[u], discovery[v])
            else:
                stack.pop()
                if parent[u] != -1:
                    p = parent[u]
                    low[p] = min(low[p], low[u])
                    if low[u] > discovery[p]:
                        edge = graph.edges[parent_edge[u]]
                        bridges.append((edge.u, edge.v))
    return sorted(bridges)
