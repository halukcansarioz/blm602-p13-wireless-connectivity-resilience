"""Reliability-maximizing paths via additive -log(probability) costs."""
from __future__ import annotations
import heapq
import math
from wireless_resilience.model import Graph

def log_dijkstra(graph: Graph, source: int, target: int) -> tuple[float, list[int], float]:
    """Return (minimum negative-log cost, path vertices, path reliability).

    An unreachable target returns (inf, [], 0).
    """
    if not (0 <= source < graph.n and 0 <= target < graph.n):
        raise ValueError("source and target must be valid node indices")
    if source == target:
        return 0.0, [source], 1.0
    adj = graph.adjacency()
    distance = [math.inf] * graph.n
    previous = [-1] * graph.n
    distance[source] = 0.0
    queue: list[tuple[float, int]] = [(0.0, source)]
    while queue:
        current, u = heapq.heappop(queue)
        if current != distance[u]:
            continue
        if u == target:
            break
        for v, edge_id in adj[u]:
            candidate = current + graph.edges[edge_id].cost
            if candidate < distance[v]:
                distance[v] = candidate
                previous[v] = u
                heapq.heappush(queue, (candidate, v))
    if math.isinf(distance[target]):
        return math.inf, [], 0.0
    path = [target]
    while path[-1] != source:
        path.append(previous[path[-1]])
    path.reverse()
    return distance[target], path, math.exp(-distance[target])
