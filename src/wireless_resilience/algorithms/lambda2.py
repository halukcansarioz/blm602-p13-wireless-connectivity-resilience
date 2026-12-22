"""Algebraic connectivity via dense reference and peer-to-peer consensus simulation."""
from __future__ import annotations

import numpy as np

from wireless_resilience.model import Graph


def _laplacian_action(graph: Graph, vector: np.ndarray) -> np.ndarray:
    """Compute Lx using only per-edge neighbour contributions."""
    result = np.zeros(graph.n, dtype=float)
    degree = np.zeros(graph.n, dtype=float)
    for edge in graph.edges:
        weight = edge.probability
        degree[edge.u] += weight
        degree[edge.v] += weight
        result[edge.u] -= weight * vector[edge.v]
        result[edge.v] -= weight * vector[edge.u]
    result += degree * vector
    return result


def lambda2_reference(graph: Graph) -> float:
    """Compute lambda-2 from a dense weighted Laplacian reference."""
    if graph.n < 2 or graph.number_of_components() != 1:
        return 0.0
    laplacian = np.zeros((graph.n, graph.n), dtype=float)
    for edge in graph.edges:
        weight = edge.probability
        laplacian[edge.u, edge.u] += weight
        laplacian[edge.v, edge.v] += weight
        laplacian[edge.u, edge.v] -= weight
        laplacian[edge.v, edge.u] -= weight
    values = np.linalg.eigvalsh(laplacian)
    return max(0.0, float(values[1]))


def _metropolis_weights(graph: Graph):
    adjacency = graph.adjacency()
    degrees = [len(neighbors) for neighbors in adjacency]
    weights: list[list[tuple[int, float]]] = [[] for _ in range(graph.n)]
    self_weights = [1.0] * graph.n
    for u, neighbors in enumerate(adjacency):
        total = 0.0
        for v, _ in neighbors:
            weight = 1.0 / (1.0 + max(degrees[u], degrees[v]))
            weights[u].append((v, weight))
            total += weight
        self_weights[u] = 1.0 - total
    return weights, self_weights


def _consensus_average(
    values: np.ndarray,
    neighbour_weights: list[list[tuple[int, float]]],
    self_weights: list[float],
    *,
    max_rounds: int,
    tolerance: float,
) -> tuple[float, int]:
    """Simulate synchronous Metropolis average consensus.

    Each simulated node updates from its own state and current neighbour
    states. No node reads a global sum or norm. The simulator's spread check
    is only a termination monitor; the estimate is read from node zero after
    consensus. A real deployment must transport these messages over links.
    """
    state = np.asarray(values, dtype=float).copy()
    if state.ndim != 1 or len(state) != len(neighbour_weights):
        raise ValueError("consensus vector length does not match graph")
    if len(state) == 1:
        return float(state[0]), 0

    for round_number in range(1, max_rounds + 1):
        updated = np.empty_like(state)
        for u, neighbours in enumerate(neighbour_weights):
            value = self_weights[u] * state[u]
            for v, weight in neighbours:
                value += weight * state[v]
            updated[u] = value
        state = updated
        scale = max(1.0, float(np.max(np.abs(state))))
        # A global spread monitor stops the simulation; it does not provide
        # the average used by the algorithm.
        if float(np.max(state) - np.min(state)) <= tolerance * scale:
            return float(state[0]), round_number

    spread = float(np.max(state) - np.min(state))
    scale = max(1.0, float(np.max(np.abs(state))))
    if spread > 100.0 * tolerance * scale:
        raise RuntimeError(
            f"average consensus did not converge in {max_rounds} rounds "
            f"(spread={spread:.3e})"
        )
    return float(state[0]), max_rounds


def lambda2_peer_consensus(
    graph: Graph,
    *,
    max_iter: int = 20000,
    tolerance: float = 1e-9,
    seed: int = 7,
    consensus_max_rounds: int = 10000,
    consensus_tolerance: float = 1e-11,
) -> tuple[float, int, int]:
    """Estimate lambda-2 with local edge updates and Metropolis consensus.

    Returns (estimate, power_iterations, total_consensus_rounds). Each
    normalization/mean operation is computed by synchronous neighbour
    message-passing rounds. This is a single-process simulator of a
    distributed protocol, not a multi-host deployment or radio test.
    """
    if max_iter < 1 or consensus_max_rounds < 1:
        raise ValueError("iteration limits must be positive")
    if tolerance <= 0 or consensus_tolerance <= 0:
        raise ValueError("tolerances must be positive")
    n = graph.n
    if n < 2 or graph.number_of_components() != 1:
        return 0.0, 0, 0

    neighbour_weights, self_weights = _metropolis_weights(graph)
    degree = np.zeros(n, dtype=float)
    for edge in graph.edges:
        degree[edge.u] += edge.probability
        degree[edge.v] += edge.probability
    spectral_bound = max(2.0 * float(degree.max()), 1e-12)

    rng = np.random.default_rng(seed)
    vector = rng.normal(size=n)
    mean, rounds = _consensus_average(
        vector, neighbour_weights, self_weights,
        max_rounds=consensus_max_rounds, tolerance=consensus_tolerance,
    )
    total_consensus_rounds = rounds
    vector -= mean

    mean_square, rounds = _consensus_average(
        vector * vector, neighbour_weights, self_weights,
        max_rounds=consensus_max_rounds, tolerance=consensus_tolerance,
    )
    total_consensus_rounds += rounds
    scale = float(np.sqrt(max(mean_square, 0.0)))
    if scale <= 1e-15:
        return 0.0, 0, total_consensus_rounds
    vector /= scale

    previous = -1.0
    estimate = 0.0
    for iteration in range(1, max_iter + 1):
        laplacian_vector = _laplacian_action(graph, vector)
        updated = vector - laplacian_vector / spectral_bound

        mean, rounds = _consensus_average(
            updated, neighbour_weights, self_weights,
            max_rounds=consensus_max_rounds, tolerance=consensus_tolerance,
        )
        total_consensus_rounds += rounds
        updated -= mean

        mean_square, rounds = _consensus_average(
            updated * updated, neighbour_weights, self_weights,
            max_rounds=consensus_max_rounds, tolerance=consensus_tolerance,
        )
        total_consensus_rounds += rounds
        scale = float(np.sqrt(max(mean_square, 0.0)))
        if scale <= 1e-15:
            return 0.0, iteration, total_consensus_rounds
        vector = updated / scale

        laplacian_vector = _laplacian_action(graph, vector)
        numerator, rounds = _consensus_average(
            vector * laplacian_vector, neighbour_weights, self_weights,
            max_rounds=consensus_max_rounds, tolerance=consensus_tolerance,
        )
        total_consensus_rounds += rounds
        denominator, rounds = _consensus_average(
            vector * vector, neighbour_weights, self_weights,
            max_rounds=consensus_max_rounds, tolerance=consensus_tolerance,
        )
        total_consensus_rounds += rounds
        estimate = max(0.0, numerator / max(denominator, 1e-30))

        if previous >= 0 and abs(estimate - previous) <= tolerance * max(1.0, estimate):
            return estimate, iteration, total_consensus_rounds
        previous = estimate

    return estimate, max_iter, total_consensus_rounds


def lambda2_neighbor_iteration(
    graph: Graph,
    *,
    max_iter: int = 20000,
    tolerance: float = 1e-9,
    seed: int = 7,
) -> tuple[float, int]:
    """Backward-compatible wrapper for the peer-consensus lambda-2 estimate."""
    estimate, iterations, _ = lambda2_peer_consensus(
        graph, max_iter=max_iter, tolerance=tolerance, seed=seed,
    )
    return estimate, iterations
