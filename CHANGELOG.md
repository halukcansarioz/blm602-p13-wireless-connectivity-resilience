# Changelog

All notable changes to `blm602-p13-wireless-connectivity-resilience` are documented in this file.

## [1.1.0] - 2026-12-23

### Added
- Iterative articulation-point detection (`articulation_point_count`, `articulation_points`) and DSU-based Kruskal MST (`mst_connected`, `mst_edge_count`, `mst_total_cost`, `mst_edges`) in `cpp/src/kablosuz_motor.cpp` (`a77a8f3`).
- Python/C++20 parity assertions for articulation-point count and Kruskal MST metrics in `tests/test_cpp_parity.py` (`cfe6991`).

## [1.0.3] - 2026-12-23

### Changed
- Reused the adjacency list across bridge-cut BFS calls in `augment_to_two_edge_connected` and removed the redundant connectivity BFS check in `prune_preserving_two_edge_connectivity` (`src/wireless_resilience/algorithms/resilience.py`, `0f7edf4`).

### Fixed
- Fixed double-escaped `\\n` sequences in `notebooks/N4_mst_resilience.ipynb` (`12d8803`) so all 6/6 English walkthrough notebooks (`N0–N5`) execute cleanly.

## [1.0.2] - 2026-12-23

### Changed
- Replaced `std::set` edge deduplication in `cpp/src/kablosuz_motor.cpp` (`99bfe6f`) with contiguous `std::vector` + `std::sort` + `std::adjacent_find` to lower heap overhead on large CSV inputs.

### Tests
- Asserted `m_undirected`, `m_directed`, and `edge_convention == "undirected"` in `tests/test_cpp_parity.py` (`34e5b74`).

## [1.0.1] - 2026-12-23

### Fixed
- Added per-edge `edge_id` tracking and `parent_edge` check in `projeler/kablosuz-baglanti-dayaniklilik/cpp/src/kablosuz_motor.cpp` (`2184172`) to prevent false bridge counts when synthetic shortcut generation draws parallel edges.

### Changed
- Removed redundant Rayleigh denominator consensus pass from `src/wireless_resilience/algorithms/lambda2.py` (`e44d074`), cutting simulated message rounds per power iteration.

## [1.0.0] - 2026-12-23

### Added
- `CHANGELOG.md` and `docs/RELEASE_NOTES_v1.0.0.md` for academic citation and submission tagging.
- Standardized edge-count schema fields (`m_undirected`, `m_directed`, `edge_convention: "undirected"`) in `cpp/src/kablosuz_motor.cpp` JSON output alongside the existing `edges` field.
- Automated terminology consistency check (`araclar/terim_denetimi.py`) in `.github/workflows/ci.yml`.
- Clear Turkish/English dual-layer repository map and dual C++20 engine documentation in `README.md`.

### Existing Verified Capabilities (Baseline)
- Iterative Tarjan bridge/articulation-point detection, Log-Dijkstra reliability routing, Kruskal MST + 2-edge-connected sparse pruning, and distributed peer-consensus Fiedler ($\lambda_2$) estimation (with optional CuPy GPU backend).
- COST231/NLOS RF fault injection pipeline (`src/wireless_resilience/rf/` and `projeler/kablosuz-baglanti-dayaniklilik/veri_ve_uretecler/`).
- Verified benchmark evidence across B0–B3 Python/CSR and B4 C++20 (`01_ROG_UBUNTU`: 200k nodes / 1M edges; `15_EXA2` ARM64: 2M nodes / 10M edges).
- Automated GitHub Actions defense deliverable PDF generation (`build-defense-deliverables.yml`).
