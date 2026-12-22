import json
import math
import subprocess
from pathlib import Path

import pytest

from wireless_resilience.algorithms.log_dijkstra import log_dijkstra
from wireless_resilience.algorithms.tarjan import find_bridges
from wireless_resilience.model import Graph


def test_cpp20_matches_python_bridges_and_log_dijkstra():
    executable = Path("build/kablosuz_motor")
    if not executable.exists():
        pytest.skip("C++ binary is built only in the C++ CI job")
    input_path = Path("configs/demo_links.csv")
    graph = Graph.from_csv(input_path)
    source, target = 0, graph.n - 1

    completed = subprocess.run(
        [str(executable), str(input_path), str(source)],
        check=True, capture_output=True, text=True,
    )
    cpp = json.loads(completed.stdout)
    _, python_path, python_reliability = log_dijkstra(graph, source, target)

    assert cpp["nodes"] == graph.n
    assert cpp["edges"] == len(graph.edges)
    assert cpp["bridges"] == [list(edge) for edge in find_bridges(graph)]
    assert cpp["path"] == python_path
    assert cpp["path_reliability"] == pytest.approx(python_reliability, rel=1e-8)
    if python_path:
        assert math.isfinite(cpp["log_cost"])
