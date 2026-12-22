#!/usr/bin/env python3
"""Run the end-to-end RF -> graph -> resilience -> lambda-2 pipeline."""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from dataclasses import asdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from wireless_resilience.algorithms.lambda2 import (  # noqa: E402
    lambda2_peer_consensus,
    lambda2_reference,
)
from wireless_resilience.algorithms.log_dijkstra import log_dijkstra  # noqa: E402
from wireless_resilience.algorithms.resilience import (  # noqa: E402
    augment_to_two_edge_connected,
    prune_preserving_two_edge_connectivity,
)
from wireless_resilience.algorithms.tarjan import find_bridges  # noqa: E402
from wireless_resilience.rf.pipeline import build_graph_from_rf_csv  # noqa: E402


def timed(function):
    start = time.perf_counter()
    result = function()
    return result, (time.perf_counter() - start) * 1000.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="configs/rf_links_example.csv")
    parser.add_argument("--output-dir", default="results/rf_demo")
    parser.add_argument("--source", type=int, default=0)
    parser.add_argument("--target", type=int, default=None)
    parser.add_argument("--min-probability", type=float, default=1e-6)
    parser.add_argument("--gpu", action="store_true", help="also run optional CuPy GPU lambda-2")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.is_absolute():
        input_path = ROOT / input_path
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    built = build_graph_from_rf_csv(
        input_path, min_success_probability=args.min_probability,
    )
    graph = built.graph
    if graph.n < 2:
        parser.error("RF input must contain at least two vertices")
    target = graph.n - 1 if args.target is None else args.target
    (cost, path, reliability), route_ms = timed(
        lambda: log_dijkstra(graph, args.source, target)
    )
    bridges, tarjan_ms = timed(lambda: find_bridges(graph))
    dense_lambda2, dense_ms = timed(lambda: lambda2_reference(graph))
    (consensus_lambda2, consensus_iterations, consensus_rounds), consensus_ms = timed(
        lambda: lambda2_peer_consensus(graph)
    )

    augmented = None
    augmentation_success = False
    added_edges = []
    pruned = None
    removed_edges = []
    prune_ms = None
    augmentation_ms = None
    if graph.number_of_components() == 1:
        (augmentation_result, augmentation_ms) = timed(
            lambda: augment_to_two_edge_connected(graph)
        )
        augmented, augmentation_success, added_edges = augmentation_result
        if augmentation_success and graph.n >= 3:
            (pruned_result, prune_ms) = timed(
                lambda: prune_preserving_two_edge_connectivity(augmented)
            )
            pruned, removed_edges = pruned_result

    gpu_result = {"requested": bool(args.gpu), "available": False}
    if args.gpu:
        try:
            from wireless_resilience.algorithms.lambda2_gpu import lambda2_gpu
            (gpu_value, gpu_iterations), gpu_ms = timed(lambda: lambda2_gpu(graph))
            gpu_result = {
                "requested": True, "available": True, "lambda2": gpu_value,
                "iterations": gpu_iterations, "runtime_ms": gpu_ms,
            }
        except RuntimeError as exc:
            gpu_result = {"requested": True, "available": False, "reason": str(exc)}

    link_csv = output_dir / "rf_link_measurements.csv"
    with link_csv.open("w", newline="", encoding="utf-8") as stream:
        rows = [asdict(record) for record in built.measurements]
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "input": str(input_path),
        "nodes": graph.n,
        "rf_candidate_links": len(built.measurements),
        "retained_links": len(graph.edges),
        "removed_below_probability_threshold": [list(edge) for edge in built.removed_edges],
        "connected_components": graph.number_of_components(),
        "bridges_before_augmentation": [list(edge) for edge in bridges],
        "source": args.source,
        "target": target,
        "log_dijkstra": {
            "log_cost": cost if math.isfinite(cost) else None,
            "path": path,
            "path_success_probability": reliability,
            "runtime_ms": route_ms,
        },
        "tarjan_runtime_ms": tarjan_ms,
        "lambda2_dense_reference": dense_lambda2,
        "lambda2_dense_runtime_ms": dense_ms,
        "lambda2_peer_consensus": consensus_lambda2,
        "lambda2_consensus_iterations": consensus_iterations,
        "lambda2_consensus_message_rounds": consensus_rounds,
        "lambda2_consensus_runtime_ms": consensus_ms,
        "augmentation": {
            "success": augmentation_success,
            "added_edges": [list(edge) for edge in added_edges],
            "runtime_ms": augmentation_ms,
        },
        "pruning": {
            "removed_edges": [list(edge) for edge in removed_edges],
            "retained_edge_count": len(pruned.edges) if pruned is not None else None,
            "runtime_ms": prune_ms,
            "bridges_after_pruning": (
                [list(edge) for edge in find_bridges(pruned)] if pruned is not None else None
            ),
        },
        "gpu_lambda2": gpu_result,
        "evidence_note": (
            "Demonstration inputs are synthetic. The logistic RF success curve "
            "requires radio-specific calibration before field-performance claims."
        ),
        "link_measurements_csv": str(link_csv),
    }
    summary_path = output_dir / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
