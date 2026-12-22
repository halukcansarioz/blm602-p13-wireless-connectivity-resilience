import csv

import pytest

from wireless_resilience.algorithms.lambda2 import (
    lambda2_peer_consensus,
    lambda2_reference,
)
from wireless_resilience.model import Graph
from wireless_resilience.rf.pipeline import build_graph_from_rf_csv


def test_rf_csv_builds_probability_weighted_graph(tmp_path):
    path = tmp_path / "rf.csv"
    rows = [
        {
            "u": 0, "v": 1, "frequency_mhz": 1800, "distance_km": 1.0,
            "base_station_height_m": 50, "mobile_height_m": 2, "tx_power_dbm": 46,
            "tx_gain_dbi": 3, "rx_gain_dbi": 3, "noise_floor_dbm": -100,
            "required_snr_db": 10, "transition_width_db": 2,
            "metropolitan": "true", "large_city": "false", "wall_losses_db": "0",
        },
        {
            "u": 1, "v": 2, "frequency_mhz": 1800, "distance_km": 1.0,
            "base_station_height_m": 50, "mobile_height_m": 2, "tx_power_dbm": 46,
            "tx_gain_dbi": 3, "rx_gain_dbi": 3, "noise_floor_dbm": -100,
            "required_snr_db": 10, "transition_width_db": 2,
            "metropolitan": "true", "large_city": "false", "wall_losses_db": "20|10",
        },
    ]
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    result = build_graph_from_rf_csv(path)
    assert result.graph.n == 3
    assert len(result.graph.edges) == 2
    assert result.measurements[1].wall_loss_db == pytest.approx(30.0)
    assert result.measurements[1].success_probability < result.measurements[0].success_probability


def test_rf_pipeline_rejects_duplicate_undirected_links(tmp_path):
    path = tmp_path / "duplicate.csv"
    path.write_text(
        "u,v,frequency_mhz,distance_km,base_station_height_m,mobile_height_m,tx_power_dbm\n"
        "0,1,1800,1,50,2,46\n"
        "1,0,1800,1,50,2,46\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="duplicate undirected edge"):
        build_graph_from_rf_csv(path)


def test_peer_consensus_lambda2_matches_dense_reference_on_cycle():
    graph = Graph(5, [
        (0, 1, 0.9), (1, 2, 0.8), (2, 3, 0.9),
        (3, 4, 0.8), (0, 4, 0.9), (0, 2, 0.7),
    ])
    reference = lambda2_reference(graph)
    estimate, iterations, consensus_rounds = lambda2_peer_consensus(
        graph, max_iter=5000, consensus_max_rounds=10000,
    )
    assert iterations > 0
    assert consensus_rounds > 0
    assert estimate == pytest.approx(reference, rel=1e-5, abs=1e-7)


def test_peer_consensus_lambda2_returns_zero_for_disconnected_graph():
    graph = Graph(3, [(0, 1, 0.8)])
    assert lambda2_peer_consensus(graph)[0] == 0.0
