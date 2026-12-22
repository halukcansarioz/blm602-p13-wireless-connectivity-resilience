import math
import pytest
from wireless_resilience.model import Graph
from wireless_resilience.algorithms.tarjan import find_bridges
from wireless_resilience.algorithms.log_dijkstra import log_dijkstra
from wireless_resilience.algorithms.resilience import augment_to_two_edge_connected, kruskal_mst
from wireless_resilience.algorithms.lambda2 import lambda2_neighbor_iteration, lambda2_reference
from wireless_resilience.rf.cost231 import cost231_hata_path_loss_db, link_success_probability, path_loss_with_walls_db
from wireless_resilience.rf.fault_injection import inject_nlos_faults

def test_tarjan_path_has_every_edge_as_bridge():
    graph = Graph(4, [(0,1,.9), (1,2,.9), (2,3,.9)])
    assert find_bridges(graph) == [(0,1), (1,2), (2,3)]

def test_tarjan_cycle_has_no_bridges():
    graph = Graph(3, [(0,1,.9), (1,2,.9), (0,2,.9)])
    assert find_bridges(graph) == []

def test_log_dijkstra_maximizes_product_reliability():
    graph = Graph(3, [(0,1,.9), (1,2,.9), (0,2,.7)])
    cost, path, probability = log_dijkstra(graph, 0, 2)
    assert path == [0,1,2]
    assert cost == pytest.approx(-math.log(.81))
    assert probability == pytest.approx(.81)

def test_log_dijkstra_unreachable_target():
    graph = Graph(3, [(0,1,.9)])
    cost, path, probability = log_dijkstra(graph, 0, 2)
    assert math.isinf(cost) and path == [] and probability == 0

def test_mst_is_tree_and_augmentation_removes_bridges():
    graph = Graph(3, [(0,1,.99), (1,2,.99), (0,2,.8)])
    mst = kruskal_mst(graph)
    assert len(mst.edges) == 2
    assert len(find_bridges(mst)) == 2
    augmented, success, added = augment_to_two_edge_connected(graph)
    assert success and len(added) == 1
    assert find_bridges(augmented) == []

def test_augmentation_fails_without_backup_candidates():
    graph = Graph(3, [(0,1,.8), (1,2,.8)])
    augmented, success, _ = augment_to_two_edge_connected(graph)
    assert not success and len(find_bridges(augmented)) > 0

def test_lambda2_reference_and_neighbor_iteration():
    path = Graph(3, [(0,1,1.0), (1,2,1.0)])
    cycle = Graph(3, [(0,1,1.0), (1,2,1.0), (0,2,1.0)])
    path_value = lambda2_reference(path)
    cycle_value = lambda2_reference(cycle)
    estimate, _ = lambda2_neighbor_iteration(cycle, max_iter=10000)
    assert path_value > 0 and cycle_value > path_value
    assert estimate == pytest.approx(cycle_value, rel=1e-5, abs=1e-6)

def test_disconnected_lambda2_is_zero():
    graph = Graph(3, [(0,1,.8)])
    assert lambda2_reference(graph) == 0
    assert lambda2_neighbor_iteration(graph)[0] == 0

def test_cost231_domain_and_wall_loss():
    value = cost231_hata_path_loss_db(1800, 2, 50, 2, metropolitan=True)
    assert value > 0
    assert path_loss_with_walls_db(value, [8, 12]) == pytest.approx(value + 20)
    with pytest.raises(ValueError):
        cost231_hata_path_loss_db(900, 2, 50, 2)

def test_link_budget_and_nlos_fault_decrease_probability():
    probability = link_success_probability(tx_power_dbm=30, path_loss_db=120)
    assert 0 < probability < 1
    graph = Graph(2, [(0,1,.95)])
    weakened, removed = inject_nlos_faults(graph, {(0,1):10})
    assert not removed
    assert weakened.edges[0].probability < .95


def test_pruning_removes_redundant_edge_but_keeps_2_edge_connectivity():
    graph = Graph(4, [
        (0,1,.95), (1,2,.95), (2,3,.95), (0,3,.95), (0,2,.50)
    ])
    from wireless_resilience.algorithms.resilience import prune_preserving_two_edge_connectivity
    pruned, removed = prune_preserving_two_edge_connectivity(graph)
    assert (0,2) in removed
    assert len(pruned.edges) == 4
    assert find_bridges(pruned) == []
    assert pruned.number_of_components() == 1
