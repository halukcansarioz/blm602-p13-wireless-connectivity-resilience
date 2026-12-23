# Release Notes — v1.0.0 (BLM602 P13 Final Submission)

**Date:** 2026-12-23  
**Repository:** `halukcansarioz/blm602-p13-wireless-connectivity-resilience`  
**Course:** BLM602 Graph Theory and Algorithms (2026–2027 Fall), Kocaeli University

## Highlights

- **3-Layer Python + Dual C++20 Architecture:** Teaching, CSR+Numba, and NetworkX/SciPy Python implementations paired with a C++20 CSV parity engine (`cpp/src/kablosuz_motor.cpp`) and a high-scale synthetic CSR benchmark engine (`projeler/kablosuz-baglanti-dayaniklilik/cpp/src/kablosuz_motor.cpp`).
- **RF Resilience & Spectral Connectivity:** COST231/NLOS RF fault injection (`fault_injection.py` logit-shift model), 2-edge-connected sparse pruning (`6.58×` message reduction on B2 campus), and synchronous Metropolis peer-consensus Fiedler ($\lambda_2$) estimation with optional CuPy GPU acceleration.
- **Automated Quality Gates:** `pytest` parity tests between Python and C++20 (including simple-graph duplicate/parallel edge rejection), PRIMM notebooks (`N0–N5`), automated terminology check (`araclar/terim_denetimi.py`, 0 findings) in CI, and automated defense PDF exports.
- **Standardized Edge-Count Schema:** `cpp/src/kablosuz_motor.cpp` now emits `m_undirected`, `m_directed`, and `edge_convention: "undirected"` in addition to `edges`, removing ambiguity when comparing Python (`2·|E|`) and C++20 (`|E|`) JSON logs.

## Verified Benchmarks

| Scale / Host | Vertices (`n`) | Edges (`m`) | Tarjan (ms) | Dijkstra (ms) | Memory / Note |
| :--- | ---: | ---: | ---: | ---: | :--- |
| B0 (Python) | 10 | 28 (`2·|E|`) | 0.024 | 0.026 | CSR 0.0006 MB |
| B2 (Campus · Python/CSR) | 500 | 10,896 (`2·|E|`) | 5.874 | 3.711 | CSR 0.210 MB |
| B3 (Swarm · Python/CSR) | 2,500 | 21,054 (`2·|E|`) | 13.010 | 1.724 | CSR 0.410 MB |
| B4 · `01_ROG_UBUNTU` (C++20) | 200,000 | 1,000,000 (`|E|`) | 7.373 | 0.052 | Peak RSS 44.0 MB |
| B4 · `15_EXA2` (C++20 ARM64) | 2,000,000 | 10,000,000 (`|E|`) | 77.092 | 4.039 | Peak RSS 407.1 MB (116,788× savings) |

## Known Caveats & Next Improvements

- `projeler/kablosuz-baglanti-dayaniklilik/cpp/src/kablosuz_motor.cpp` uses `if (v == parent[u]) continue;` inside `tarjan_iter_csr` without deduplicating random shortcut edges; switching to `parent_edge` ID tracking (as in `cpp/src/kablosuz_motor.cpp`) or deduplicating generated edges will prevent false bridge counts on synthetic graphs that happen to draw parallel edges.
- In `src/wireless_resilience/algorithms/lambda2.py`, `lambda2_peer_consensus` runs a consensus round for the Rayleigh denominator even though the vector is already unit-mean-square normalized right before it; caching/skipping that redundant round can cut simulated consensus message rounds by roughly 25%.
- Replace `std::set` edge deduplication in `cpp/src/kablosuz_motor.cpp` with `std::sort` + adjacent check if scaling the CSV loader past millions of edges.

## Tagging Command

```bash
git tag -a v1.0.0 -F docs/RELEASE_NOTES_v1.0.0.md
git push origin v1.0.0
```
