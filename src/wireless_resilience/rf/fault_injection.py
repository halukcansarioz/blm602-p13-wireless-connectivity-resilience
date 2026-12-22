"""Deterministic NLOS/wall-loss perturbations for graph edges."""
from __future__ import annotations
import math
from wireless_resilience.model import Edge, Graph

def inject_nlos_faults(
    graph: Graph, added_loss_db_by_edge: dict[tuple[int, int], float], *,
    disable_below_probability: float = 0.0
) -> tuple[Graph, list[tuple[int, int]]]:
    """Apply extra dB loss to selected links using the project's logistic curve.

    Returns (weakened_graph, removed_edge_pairs). This is a scenario injector,
    not a calibrated packet-error-rate simulator.
    """
    if not (0.0 <= disable_below_probability < 1.0):
        raise ValueError("disable_below_probability must be in [0, 1)")
    loss_map = {tuple(sorted(pair)): float(loss)
                for pair, loss in added_loss_db_by_edge.items()}
    if any(not math.isfinite(x) or x < 0 for x in loss_map.values()):
        raise ValueError("added losses must be finite and non-negative")
    kept: list[Edge] = []
    removed: list[tuple[int, int]] = []
    width_db = 2.0
    for edge in graph.edges:
        key = (edge.u, edge.v)
        loss = loss_map.get(key, 0.0)
        p = min(1.0 - 1e-12, max(1e-12, edge.probability))
        logit = math.log(p / (1.0 - p))
        shifted = logit - loss / width_db
        p_after = 1.0 / (1.0 + math.exp(-max(-60.0, min(60.0, shifted))))
        if p_after <= disable_below_probability:
            removed.append(key)
        else:
            kept.append(Edge(edge.u, edge.v, p_after))
    return Graph(graph.n, kept), removed
