# P13 Requirements and Implementation Audit

**Audit date:** 2026-12-24 (updated for v1.1.0)  
**Audited branch:** `main`  
**Scope:** source, tests, demo workflows, notebooks, and project documents in this repository.

## Scope and qualification

The instructor's original `04b_pilot_ogrenci_paketi.zip`, `02_ogrenci_proje_yol_haritasi.md`, official N0–N5 notebooks, M1A/M1B material, and S1–S3 slides were not available in the connected project files during this work. This is therefore a technical audit of the repository, **not a definitive certification against the full instructor rubric**. The official numbered criteria must still be checked when those materials are available.

Status definitions:
- **Implemented:** source code exists and automated tests / reproducible commands cover the behavior.
- **Partial:** a functioning baseline exists but calibration, deployment, language parity, scale evidence, or rubric confirmation remains.
- **Not evidenced:** no verifiable implementation or measured result is present.

## Requirement status

| Area | Status | Current evidence and remaining work |
|---|---|---|
| Undirected probability-weighted graph and CSV loader | Implemented | `src/wireless_resilience/model.py`; simple undirected graph only, without self-loops or parallel links. |
| COST231-Hata path loss | Partial | Nominal-domain checked outdoor macro-cell model exists. Confirm that this is the exact propagation variant requested by the course. |
| Wall / NLOS propagation | Partial | Separate wall-loss terms and NLOS fault injection are implemented. This is not full COST231 Multi-Wall or Walfisch–Ikegami. |
| RF input to graph integration | Implemented as a scenario pipeline | `rf/pipeline.py` computes path loss, total loss, RSSI, SNR, logistic link-success probability, and graph edges from RF CSV. Example data are synthetic. |
| Link-success calibration | Partial | Logistic SNR-to-probability mapping is coded and tested for expected monotonic response, but has not been calibrated to a real modem packet-error curve or site survey. |
| Tarjan bridge detection | Implemented | Iterative implementations in Python and C++20 (including articulation points in `cpp/src/kablosuz_motor.cpp` and `parent_edge` tracking in the synthetic benchmark motor). |
| Reliability-aware shortest path | Implemented | Python and C++20 Log-Dijkstra use `-ln(p)`; the independence assumption is documented. CI tests cross-language output parity. |
| Kruskal MST | Implemented | Python Kruskal and C++20 DSU-based Kruskal MST (`kruskal_mst()` in `cpp/src/kablosuz_motor.cpp`); CI parity checks verify connectivity, edge count, and total cost. Documentation correctly identifies an MST as a starting backbone, not a one-edge-failure-resilient final graph. |
| Redundant-link augmentation and sparse pruning | Partial | Greedy bridge-cut augmentation and bridge-preserving edge removal exist and are tested on small graphs. They are heuristics, not globally optimal solvers; larger/adversarial validation remains. |
| Algebraic connectivity λ₂ | Partial / advanced baseline | Dense reference and Metropolis neighbour-consensus estimator exist. The latter uses synchronous neighbour-message rounds in a single-process simulator; it has not been deployed across separate machines or radios. |
| C++20 / CSR | Partial | CSR, iterative Tarjan (bridges + articulation points), Log-Dijkstra, DSU-based Kruskal MST, contiguous sort+adjacent_find edge deduplication, and standardized JSON CLI output (`m_undirected`, `m_directed`, `edge_convention`). Remaining Python RF, augmentation/pruning, and λ₂ routines are not ported to C++. |
| GPU implementation | Partial | Optional CuPy/CUDA λ₂ implementation exists. No target-GPU execution log, hardware details, or comparative benchmark is committed. |
| Reproducible experiment tools | Partial | Existing runner records host-specific timing and memory-tracing information; RF runner creates per-link measurements and an aggregate JSON summary. Current example data are synthetic; no real site data or large-scale campaign output is committed. |
| Unit tests and continuous integration | Implemented for the current baseline | Python tests, end-to-end RF demo, terminology check (`araclar/terim_denetimi.py`), C++20 build, and Python/C++ parity (bridges, articulation-point count, MST, Log-Dijkstra, edge-count schema) run in GitHub Actions. |
| Official course notebooks / teaching materials | Not evidenced | N0–N5 are original learning notebooks, not official instructor files. The source course package is still needed. |
| Report, presentation, speech script, PDF exports | Implemented as repository deliverables | Generator source and GitHub Actions workflow create editable PPTX/DOCX and PDF exports. The technical claims remain bounded by the limitations above. |

## What can be claimed

The project now contains an integrated synthetic RF-to-graph pipeline, tested core graph algorithms, reliability-weighted routing, a greedy redundancy baseline, a neighbour-consensus λ₂ simulator, an optional GPU implementation, a limited C++20 CSR engine, reproducible experiment commands, cross-language parity checks for shared C++ algorithms, CI, and defense documents.

Do **not** claim that the project is fully validated on real wireless hardware, that the λ₂ simulator is already deployed on multiple hosts, that the GPU version is benchmarked, or that the greedy augmentation is a globally optimal solver.

## Remaining work in priority order

1. Obtain the official instructor package and reconcile every numbered rubric item.
2. Confirm and, if needed, replace the RF propagation variant with the exact one required by the instructor.
3. Calibrate link-success probability against real modem/site measurements or a cited packet-error curve.
4. Run the neighbour-consensus λ₂ protocol across actual processes/devices if the rubric requires deployed distributed execution.
5. Port additional algorithms to C++20 if the course requires full language parity.
6. Benchmark the CuPy implementation on identified CUDA hardware and commit raw outputs.
7. Collect documented scenarios and repeated multi-scale results; record hardware/software metadata and commit CSV/JSON output.
8. Refresh the final report and defense claims from those measured results.

## Final assessment

**The repository does not yet demonstrate complete compliance with every possible course requirement.** Its code baseline and CI are materially stronger, but real RF calibration, multi-host distributed deployment, GPU measurements, broader C++ coverage, real experiment evidence, and the official course rubric remain unresolved. This is a repository assessment, not a grade prediction.
