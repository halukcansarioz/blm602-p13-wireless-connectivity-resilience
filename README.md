# BLM602 P13 — Wireless Network Connectivity Resilience

**COST231-Hata / NLOS Link-Loss Modeling, RF Fault Injection, Sparse Resilience Augmentation, and Algebraic Connectivity (λ₂)**

This repository contains a reproducible implementation baseline for the assigned P13 topic. It distinguishes implemented code, generated experiment outputs, and course-supplied material that has not been provided to this workspace.

## Status and scope

- Python: graph model, COST231-Hata outdoor path-loss calculation, explicit wall-loss extension, NLOS fault injection, iterative Tarjan bridge detection, reliability-weighted Log-Dijkstra, Kruskal MST, greedy augmentation toward 2-edge connectivity, and λ₂ estimation.
- C++20: CSR graph loader, iterative Tarjan bridge detection, and reliability-weighted Dijkstra command-line engine.
- Tests: deterministic unit tests for the Python algorithms and RF model.
- Notebooks: N0–N5 original learning sequence.
- Experiments: deterministic toy input graph and a script that writes local CSV/JSON measurements when run.
- **Not included:** the instructor's original 04b_pilot_ogrenci_paketi.zip, official N0–N5 notebooks, GPU pilot infrastructure, M1A/M1B material, S1–S3 slides, and official project roadmap. These files were not available among the connected files. The notebooks here are original teaching notebooks, not copies of the course pack.

The previous README contained performance numbers that could not be independently reproduced from repository files. Those unverified figures are removed. No benchmark result is claimed until the experiment script is run on a named machine and its output is committed.

## Repository layout

```text
.
├── P13_Project_Report_EN.pdf
├── README.md
├── pyproject.toml
├── configs/demo_links.csv
├── cpp/
├── docs/
├── notebooks/N0...N5
├── results/templates/measurements.csv
├── scripts/run_experiments.py
├── src/wireless_resilience/
└── tests/
```

## Requirements and quick start

Python 3.10+, NumPy, pytest, C++20 compiler, and CMake.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
python scripts/run_experiments.py --input configs/demo_links.csv --output-dir results/generated --runs 5
```

Build the C++20 engine:

```bash
cmake -S cpp -B build
cmake --build build --config Release
./build/kablosuz_motor configs/demo_links.csv 0
```

Input CSV format: `u,v,success_probability`. Vertices are numbered from zero; each row represents one undirected edge; probability must satisfy 0 < p ≤ 1.

## Mathematical model

For independent edge success probabilities p, use additive reliability cost w(e) = -ln(p). Minimizing the sum of these costs maximizes the product of link success probabilities along a path.

The graph is undirected. COST231-Hata estimates outdoor macro-cell path loss only within its nominal parameter range. Additional wall penetration losses are added as a separately declared scenario model; this is not presented as a full COST231 Multi-Wall or Walfisch–Ikegami implementation. See [MODEL_ASSUMPTIONS.md](docs/MODEL_ASSUMPTIONS.md).

## Algorithms

- Tarjan iterative DFS: O(V + E).
- Log-Dijkstra with binary heap: O((V + E) log V).
- Kruskal MST: O(E log E).
- Resilience augmentation: starts with an MST and adds the cheapest available non-tree edge that crosses a currently bridged cut. This transparent greedy heuristic is not a globally minimum-cost augmentation solver.
- λ₂: dense eigenvalue reference plus sparse neighbor-update power iteration. The latter uses global mean/norm reductions in a single-process simulator; a fully peer-to-peer consensus implementation remains future work.

A connected undirected graph is 2-edge-connected exactly when it has no bridge. **Positive λ₂ alone does not prove 2-edge connectivity.** These are separate checks.

## Reproducibility

The experiment script records run count, seed, graph size, bridge/component counts, λ₂ estimates, algorithm timings, Python/platform information, and input path. It generates host-specific files only when run. The included graph is synthetic and is for teaching, not a real wireless site survey.

## Course deliverables and implementation audit

The technical audit records the current implementation status, known gaps, and a recommended completion order: [REQUIREMENTS_AUDIT.md](docs/REQUIREMENTS_AUDIT.md). It should be checked against the official instructor package and numbered rubric before claiming full compliance.

The existing PDF report in the repository root is retained. The official course package and P13-specific course templates were not available in the connected files, so they have not been fabricated. Add instructor-provided material when available.

## License

MIT. See [LICENSE](LICENSE).
