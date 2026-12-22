"""Algebraic connectivity: dense reference and sparse neighbor-update estimate."""
import numpy as np
from wireless_resilience.model import Graph

def _laplacian_action(graph: Graph, vector: np.ndarray) -> np.ndarray:
    result = np.zeros(graph.n, dtype=float)
    degree = np.zeros(graph.n, dtype=float)
    for edge in graph.edges:
        w = edge.probability
        degree[edge.u] += w
        degree[edge.v] += w
        result[edge.u] -= w * vector[edge.v]
        result[edge.v] -= w * vector[edge.u]
    result += degree * vector
    return result

def lambda2_reference(graph: Graph) -> float:
    """Compute λ₂ using a dense symmetric Laplacian (small/medium graphs)."""
    if graph.n < 2 or graph.number_of_components() != 1:
        return 0.0
    laplacian = np.zeros((graph.n, graph.n), dtype=float)
    for edge in graph.edges:
        w = edge.probability
        laplacian[edge.u, edge.u] += w
        laplacian[edge.v, edge.v] += w
        laplacian[edge.u, edge.v] -= w
        laplacian[edge.v, edge.u] -= w
    values = np.linalg.eigvalsh(laplacian)
    return max(0.0, float(values[1]))

def lambda2_neighbor_iteration(
    graph: Graph, *, max_iter: int = 20000, tolerance: float = 1e-10, seed: int = 7
) -> tuple[float, int]:
    """Estimate λ₂ using local neighbor updates plus global mean/norm reductions.

    The loop is a single-process distributed-algorithm simulator: the Laplacian
    product is local-neighbor based, while reductions are centralized. A real
    deployment must implement reductions using consensus or a coordinator.
    """
    n = graph.n
    if n < 2 or graph.number_of_components() != 1:
        return 0.0, 0
    degree = np.zeros(n, dtype=float)
    for edge in graph.edges:
        degree[edge.u] += edge.probability
        degree[edge.v] += edge.probability
    spectral_bound = max(2.0 * float(degree.max()), 1e-12)
    rng = np.random.default_rng(seed)
    x = rng.normal(size=n)
    x -= x.mean()
    norm = np.linalg.norm(x)
    if norm <= 1e-15:
        x[0], x[1] = 1.0, -1.0
        norm = np.linalg.norm(x)
    x /= norm
    previous = -1.0
    estimate = 0.0
    for iteration in range(1, max_iter + 1):
        y = x - _laplacian_action(graph, x) / spectral_bound
        y -= y.mean()
        norm = np.linalg.norm(y)
        if norm <= 1e-15:
            return 0.0, iteration
        x = y / norm
        estimate = max(0.0, float(np.dot(x, _laplacian_action(graph, x))))
        if previous >= 0 and abs(estimate - previous) <= tolerance * max(1.0, estimate):
            return estimate, iteration
        previous = estimate
    return estimate, max_iter
