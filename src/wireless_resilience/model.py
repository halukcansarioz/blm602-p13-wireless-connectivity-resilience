"""Undirected, probability-weighted graph model and CSV loader."""
from __future__ import annotations
import csv
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

@dataclass(frozen=True, slots=True)
class Edge:
    u: int
    v: int
    probability: float

    @property
    def cost(self) -> float:
        return -math.log(self.probability)

class Graph:
    """Simple undirected graph with edge success probabilities in (0, 1]."""
    def __init__(self, n: int, edges: Iterable[Edge | tuple[int, int, float]]):
        if n < 0:
            raise ValueError("n must be non-negative")
        self.n = int(n)
        normalized: list[Edge] = []
        seen: set[tuple[int, int]] = set()
        for item in edges:
            edge = item if isinstance(item, Edge) else Edge(*item)
            u, v = sorted((int(edge.u), int(edge.v)))
            p = float(edge.probability)
            if u == v:
                raise ValueError("self-loops are not supported")
            if not (0 <= u < self.n and 0 <= v < self.n):
                raise ValueError(f"edge endpoint outside graph: {(u, v)}")
            if not math.isfinite(p) or not (0.0 < p <= 1.0):
                raise ValueError("success probability must satisfy 0 < p <= 1")
            if (u, v) in seen:
                raise ValueError(f"parallel/duplicate edge is not supported: {(u, v)}")
            seen.add((u, v))
            normalized.append(Edge(u, v, p))
        self.edges = tuple(sorted(normalized, key=lambda e: (e.u, e.v)))

    def adjacency(self) -> list[list[tuple[int, int]]]:
        """Return (neighbor, edge_id) entries; edge_id indexes self.edges."""
        adj: list[list[tuple[int, int]]] = [[] for _ in range(self.n)]
        for edge_id, edge in enumerate(self.edges):
            adj[edge.u].append((edge.v, edge_id))
            adj[edge.v].append((edge.u, edge_id))
        return adj

    @classmethod
    def from_csv(cls, path: str | Path, n: int | None = None) -> "Graph":
        rows: list[tuple[int, int, float]] = []
        max_node = -1
        with Path(path).open("r", newline="", encoding="utf-8-sig") as stream:
            reader = csv.DictReader(stream)
            required = {"u", "v", "success_probability"}
            if not reader.fieldnames or not required.issubset(reader.fieldnames):
                raise ValueError(f"CSV must contain columns: {sorted(required)}")
            for row in reader:
                u, v = int(row["u"]), int(row["v"])
                p = float(row["success_probability"])
                rows.append((u, v, p))
                max_node = max(max_node, u, v)
        inferred_n = max_node + 1
        if n is not None and n < inferred_n:
            raise ValueError("explicit n is smaller than the largest node id")
        return cls(n if n is not None else inferred_n, rows)

    def number_of_components(self) -> int:
        if self.n == 0:
            return 0
        adj = self.adjacency()
        seen = [False] * self.n
        components = 0
        for root in range(self.n):
            if seen[root]:
                continue
            components += 1
            stack = [root]
            seen[root] = True
            while stack:
                u = stack.pop()
                for v, _ in adj[u]:
                    if not seen[v]:
                        seen[v] = True
                        stack.append(v)
        return components
