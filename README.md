# BLM602 P13 — Wireless Network Connectivity Resilience

**COST231-Hata / NLOS link-loss modeling, RF-to-graph integration, bridge detection, reliability routing, sparse resilience, and algebraic connectivity (λ₂).**

This repository is a reproducible implementation baseline for the P13 wireless-network resilience topic. It records what is implemented, what is simulated, and what still needs real hardware or official course-material verification.

## Implementation status

- **Python:** undirected probability-weighted graph, RF link-budget pipeline, COST231-Hata outdoor path loss, explicit wall-loss scenarios, iterative Tarjan, reliability-weighted Log-Dijkstra, Kruskal MST, greedy bridge-cut augmentation, 2-edge-connectivity-preserving pruning, dense λ₂ reference, Metropolis neighbour-consensus λ₂ simulator, and optional CuPy/CUDA λ₂.
- **C++20:** CSR graph loader, iterative Tarjan bridge detection, and Log-Dijkstra CLI. CI compares bridge sets and route reliability with Python on a shared CSV fixture.
- **Tests / CI:** Python algorithm and RF integration tests, C++20 build, Python/C++ parity test, and an end-to-end RF demo.
- **Notebooks:** N0–N5 original learning notebooks. They are not the instructor's original course notebooks.
- **Experiments:** synthetic example inputs and scripts that generate local CSV/JSON evidence. The repository does not claim measurements from a real RF site or a GPU benchmark.

The instructor's original `04b_pilot_ogrenci_paketi.zip`, official N0–N5 notebooks, `02_ogrenci_proje_yol_haritasi.md`, M1A/M1B and S1–S3 materials were not available in the connected files during this work. See [the requirements audit](docs/REQUIREMENTS_AUDIT.md).

## Quick start

Python 3.10+, NumPy, pytest, a C++20 compiler, and CMake are required.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
```

Build and run the C++ engine:

```bash
cmake -S cpp -B build
cmake --build build --config Release
./build/kablosuz_motor configs/demo_links.csv 0
```

## End-to-end RF → graph → resilience run

The RF runner reads physical link fields rather than a precomputed probability column:

```bash
python scripts/run_rf_pipeline.py --input configs/rf_links_example.csv --output-dir results/rf_demo
```

Required CSV columns:

`u,v,frequency_mhz,distance_km,base_station_height_m,mobile_height_m,tx_power_dbm`

Optional columns include antenna gains, noise floor, required SNR, transition width, city flags, and `wall_losses_db`. Multiple wall losses are pipe-separated, for example `6|8`.

The command generates:
- `rf_link_measurements.csv`: path loss, wall loss, total loss, RSSI, SNR, probability, and retained/dropped status for every candidate link.
- `summary.json`: graph metrics, bridges, Log-Dijkstra route, augmentation and pruning results, dense and consensus λ₂ estimates, iteration counts, and timings.

The included RF graph is synthetic. The logistic SNR-to-success curve is a simulation assumption and must be calibrated with radio measurements or a documented modem curve before field-performance claims.

## Algorithms and limitations

- **Tarjan bridges:** O(V + E).
- **Log-Dijkstra:** uses (w(e)=-\ln(p_e)), so minimizing additive costs maximizes the product of independent edge-success probabilities. Binary-heap complexity is O((V + E) log V).
- **Kruskal MST:** O(E log E). An MST is only a connected starting backbone; every tree edge is a bridge.
- **Resilience augmentation / pruning:** a transparent greedy heuristic. It can find a feasible 2-edge-connected subgraph when candidate links permit, but it is not a globally optimal minimum-cost solver.
- **λ₂:** dense eigenvalue reference plus a Metropolis neighbour-consensus power-iteration simulator. Mean and normalization values are propagated through neighbour-message rounds; this is still a synchronous single-process simulator, not a multi-host deployment.
- **GPU λ₂:** optional CuPy/CUDA implementation. Install the CuPy wheel matching the host CUDA version. No speedup claim is made until it is run and measured on identified GPU hardware.

A connected undirected graph has λ₂ > 0, but this does **not** prove it has no bridges. Tarjan bridge checks and λ₂ measure different properties.

## Reproducible experiments

```bash
python scripts/run_experiments.py --input configs/demo_links.csv --output-dir results/generated --runs 10 --seed 42
```

Record the machine, CPU, RAM, OS, compiler flags, Python/NumPy versions, graph generator, seed, node/edge counts, repetitions, and dispersion. Python `tracemalloc` is not process peak RSS. Do not present the synthetic demo as a field survey.

See [the experiment protocol](docs/EXPERIMENT_PROTOCOL.md).

## Defense materials

The editable PowerPoint, editable Word speech script, and their PDF exports are generated from [scripts/create_defense_materials.py](scripts/create_defense_materials.py). GitHub Actions commits the generated files to `docs/deliverables/`.

- [Defense presentation PDF](docs/deliverables/BLM602_P13_Savunma_Sunumu.pdf)
- [Speech script PDF](docs/deliverables/BLM602_P13_Konusma_Metni.pdf)
- [Defense materials build guide](docs/DELIVERABLES.md)

## Course requirements and roadmap

- [Requirement-by-requirement audit](docs/REQUIREMENTS_AUDIT.md)
- [Implementation roadmap](docs/PROJECT_ROADMAP.md)
- [Model assumptions](docs/MODEL_ASSUMPTIONS.md)
- [Algorithm complexity](docs/ALGORITHM_COMPLEXITY.md)

## License

MIT. See [LICENSE](LICENSE).
