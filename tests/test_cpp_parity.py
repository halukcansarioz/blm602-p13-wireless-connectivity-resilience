import json
import math
import subprocess
from pathlib import Path

import pytest

from wireless_resilience.algorithms.log_dijkstra import log_dijkstra
from wireless_resilience.algorithms.tarjan import find_bridges
from wireless_resilience.algorithms.resilience import kruskal_mst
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
    assert cpp["m_undirected"] == len(graph.edges)
    assert cpp["m_directed"] == 2 * len(graph.edges)
    assert cpp["edge_convention"] == "undirected"
    assert cpp["bridges"] == [list(edge) for edge in find_bridges(graph)]
    mst = kruskal_mst(graph)
    assert cpp["articulation_point_count"] == len(cpp["articulation_points"])
    assert cpp["mst_connected"] is True
    assert cpp["mst_edge_count"] == len(mst.edges)
    assert cpp["mst_total_cost"] == pytest.approx(sum(e.cost for e in mst.edges), rel=1e-8)
    assert cpp["path"] == python_path
    assert cpp["path_reliability"] == pytest.approx(python_reliability, rel=1e-8)
    if python_path:
        assert math.isfinite(cpp["log_cost"])



def test_cpp_rejects_duplicate_undirected_edges_like_python(tmp_path):
    executable = Path("build/kablosuz_motor")
    if not executable.exists():
        pytest.skip("C++ binary is built only in the C++ CI job")
    input_path = tmp_path / "duplicate.csv"
    input_path.write_text(
        "u,v,success_probability\n"
        "0,1,0.9\n"
        "1,0,0.8\n",
        encoding="utf-8",
    )

    cpp_result = subprocess.run(
        [str(executable), str(input_path), "0"],
        capture_output=True, text=True,
    )
    assert cpp_result.returncode != 0
    assert "duplicate/parallel" in cpp_result.stderr

    with pytest.raises(ValueError, match="parallel/duplicate"):
        Graph.from_csv(input_path)

def test_cpp20_matches_python_on_bridged_graph_with_cuts(tmp_path):
    executable = Path("build/kablosuz_motor")
    if not executable.exists():
        pytest.skip("C++ binary is built only in the C++ CI job")
    input_path = tmp_path / "bridged.csv"
    input_path.write_text(
        "u,v,success_probability\n"
        "0,1,0.9\n"
        "1,2,0.9\n"
        "0,2,0.8\n"
        "2,3,0.7\n"
        "3,4,0.95\n"
        "4,5,0.95\n"
        "3,5,0.85\n",
        encoding="utf-8",
    )
    graph = Graph.from_csv(input_path)
    completed = subprocess.run(
        [str(executable), str(input_path), "0"],
        check=True, capture_output=True, text=True,
    )
    cpp = json.loads(completed.stdout)
    mst = kruskal_mst(graph)
    _, python_path, python_reliability = log_dijkstra(graph, 0, graph.n - 1)

    assert cpp["bridges"] == [list(edge) for edge in find_bridges(graph)] == [[2, 3]]
    assert cpp["articulation_points"] == [2, 3]
    assert cpp["articulation_point_count"] == 2
    assert cpp["mst_connected"] is True
    assert cpp["mst_edge_count"] == len(mst.edges) == 5
    assert cpp["mst_total_cost"] == pytest.approx(sum(e.cost for e in mst.edges), rel=1e-8)
    assert cpp["path"] == python_path
    assert cpp["path_reliability"] == pytest.approx(python_reliability, rel=1e-8)


def test_cpp20_handles_disconnected_graph(tmp_path):
    executable = Path("build/kablosuz_motor")
    if not executable.exists():
        pytest.skip("C++ binary is built only in the C++ CI job")
    input_path = tmp_path / "disconnected.csv"
    input_path.write_text(
        "u,v,success_probability\n"
        "0,1,0.9\n"
        "2,3,0.8\n",
        encoding="utf-8",
    )
    completed = subprocess.run(
        [str(executable), str(input_path), "0"],
        check=True, capture_output=True, text=True,
    )
    cpp = json.loads(completed.stdout)
    assert cpp["mst_connected"] is False
    assert cpp["log_cost"] is None
    assert cpp["path"] == []
    assert cpp["path_reliability"] == 0.0
    assert cpp["bridges"] == [[0, 1], [2, 3]]
