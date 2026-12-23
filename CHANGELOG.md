# Changelog

All notable changes to `blm602-p13-wireless-connectivity-resilience` are documented in this file.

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
