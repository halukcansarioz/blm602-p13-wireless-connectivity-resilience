#!/usr/bin/env python3
"""Run repeatable Python experiments and write host-specific evidence files."""
from __future__ import annotations
import argparse
import csv
import json
import platform
import sys
import time
import tracemalloc
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from wireless_resilience.model import Graph
from wireless_resilience.algorithms.tarjan import find_bridges
from wireless_resilience.algorithms.log_dijkstra import log_dijkstra
from wireless_resilience.algorithms.resilience import augment_to_two_edge_connected
from wireless_resilience.algorithms.lambda2 import lambda2_reference, lambda2_neighbor_iteration

def timed(function):
    start = time.perf_counter_ns()
    result = function()
    return result, (time.perf_counter_ns() - start) / 1_000_000

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="configs/demo_links.csv")
    parser.add_argument("--output-dir", default="results/generated")
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("--runs must be >= 1")
    input_path = Path(args.input)
    if not input_path.is_absolute():
        input_path = ROOT / input_path
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    graph = Graph.from_csv(input_path)
    rows = []
    for run in range(args.runs):
        seed = args.seed + run
        tracemalloc.start()
        bridges, tarjan_ms = timed(lambda: find_bridges(graph))
        (_, path, reliability), dijkstra_ms = timed(
            lambda: log_dijkstra(graph, 0, graph.n - 1)
        )
        (augmented, augmentation_ok, added), augmentation_ms = timed(
            lambda: augment_to_two_edge_connected(graph)
        )
        lambda_ref, lambda_ref_ms = timed(lambda: lambda2_reference(graph))
        (lambda_iter, iterations), lambda_iter_ms = timed(
            lambda: lambda2_neighbor_iteration(graph, seed=seed)
        )
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        rows.append({
            "experiment_id": "P13_DEMO", "run": run + 1, "seed": seed,
            "python_version": platform.python_version(),
            "platform": platform.platform(), "n": graph.n, "m": len(graph.edges),
            "bridge_count": len(bridges), "component_count": graph.number_of_components(),
            "lambda2_reference": lambda_ref, "lambda2_iterative": lambda_iter,
            "lambda2_iterations": iterations, "tarjan_runtime_ms": tarjan_ms,
            "dijkstra_runtime_ms": dijkstra_ms, "augmentation_runtime_ms": augmentation_ms,
            "lambda2_reference_runtime_ms": lambda_ref_ms,
            "lambda2_iterative_runtime_ms": lambda_iter_ms,
            "shortest_path": "->".join(map(str, path)), "path_reliability": reliability,
            "augmentation_success": augmentation_ok,
            "added_edges": ";".join(f"{u}-{v}" for u, v in added),
            "peak_tracemalloc_bytes": peak,
        })
    csv_path = output_dir / "measurements.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "input": str(input_path), "runs": args.runs, "base_seed": args.seed,
        "n": graph.n, "m": len(graph.edges),
        "warning": "Synthetic demonstration topology; timings apply only to this host.",
        "csv": str(csv_path),
    }
    (output_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
