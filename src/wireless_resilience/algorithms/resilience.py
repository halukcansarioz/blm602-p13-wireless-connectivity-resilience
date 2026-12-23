"""Kruskal MST and greedy augmentation toward 2-edge connectivity."""
from collections import deque
from wireless_resilience.model import Edge, Graph
from .tarjan import find_bridges

class _DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
    def union(self, a: int, b: int) -> bool:
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1
        return True

def kruskal_mst(graph: Graph) -> Graph:
    """Return an MST; reject disconnected graphs rather than returning a forest."""
    if graph.n <= 1:
        return Graph(graph.n, [])
    dsu = _DSU(graph.n)
    selected: list[Edge] = []
    for edge in sorted(graph.edges, key=lambda e: (e.cost, e.u, e.v)):
        if dsu.union(edge.u, edge.v):
            selected.append(edge)
            if len(selected) == graph.n - 1:
                break
    if len(selected) != graph.n - 1:
        raise ValueError("Kruskal MST requires a connected input graph")
    return Graph(graph.n, selected)

def _reachable_without_edge(graph: Graph, start: int,
                            excluded: tuple[int, int],
                            adj: list[list[tuple[int, int]]] | None = None) -> set[int]:
    if adj is None:
        adj = graph.adjacency()
    seen = {start}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v, edge_id in adj[u]:
            edge = graph.edges[edge_id]
            if (edge.u, edge.v) == excluded:
                continue
            if v not in seen:
                seen.add(v)
                queue.append(v)
    return seen

def augment_to_two_edge_connected(
    original: Graph,
) -> tuple[Graph, bool, list[tuple[int, int]]]:
    """Start with an MST and add cheap edges crossing bridge cuts.

    This is a feasibility-oriented greedy heuristic, not an optimal
    minimum-cost 2-edge-connected spanning subgraph solver.
    """
    current = kruskal_mst(original)
    if original.n <= 1:
        return current, True, []
    original_by_pair = {(e.u, e.v): e for e in original.edges}
    selected = {(e.u, e.v) for e in current.edges}
    added: list[tuple[int, int]] = []
    while True:
        bridges = find_bridges(current)
        if not bridges:
            return current, True, added
        current_adj = current.adjacency()
        best: Edge | None = None
        for bridge in bridges:
            side = _reachable_without_edge(current, bridge[0], bridge, current_adj)
            for pair, candidate in original_by_pair.items():
                if pair in selected:
                    continue
                if (candidate.u in side) != (candidate.v in side):
                    if best is None or (candidate.cost, pair) < (
                        best.cost, (best.u, best.v)
                    ):
                        best = candidate
        if best is None:
            return current, False, added
        pair = (best.u, best.v)
        selected.add(pair)
        added.append(pair)
        current = Graph(current.n, [*current.edges, best])


def prune_preserving_two_edge_connectivity(
    graph: Graph,
) -> tuple[Graph, list[tuple[int, int]]]:
    """Greedily remove expensive edges while preserving 2-edge connectivity.

    The input must be a simple, connected, bridgeless graph with at least
    three vertices. Edges are tried from largest -ln(p) cost to smallest.
    The result is inclusion-minimal under this greedy pass, not globally
    minimum-cost or minimum-cardinality.
    """
    if graph.n < 3:
        raise ValueError("simple 2-edge-connected graphs require at least 3 vertices")
    if graph.number_of_components() != 1 or find_bridges(graph):
        raise ValueError("pruning requires a connected, bridgeless input graph")

    current = graph
    removed: list[tuple[int, int]] = []
    for edge in sorted(graph.edges, key=lambda e: (e.cost, e.u, e.v), reverse=True):
        pair = (edge.u, edge.v)
        trial_edges = [e for e in current.edges if (e.u, e.v) != pair]
        trial = Graph(current.n, trial_edges)
        # Removing an edge from a bridgeless connected graph preserves connectivity.
        if not find_bridges(trial):
            current = trial
            removed.append(pair)
    return current, removed
