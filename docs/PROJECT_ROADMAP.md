# P13 implementation roadmap and deliverable status

## Implemented in the current repository

- [x] Undirected probability-weighted graph model and CSV input.
- [x] COST231-Hata outdoor path-loss function with nominal-domain validation.
- [x] Separate wall-penetration losses and logistic SNR-to-success scenario mapping.
- [x] End-to-end RF CSV pipeline: path loss, total loss, RSSI, SNR, probability, threshold filtering, and graph creation.
- [x] NLOS fault injection and per-link RF measurement CSV export.
- [x] Iterative Tarjan bridge detection in Python and C++20.
- [x] Reliability-weighted Log-Dijkstra in Python and C++20.
- [x] Kruskal MST, greedy bridge-cut augmentation, and 2-edge-connectivity-preserving pruning.
- [x] Dense λ₂ reference and Metropolis neighbour-consensus iteration simulator.
- [x] Optional CuPy/CUDA λ₂ implementation (GPU execution and benchmarking remain).
- [x] C++20 CSR loader, iterative Tarjan (bridges + articulation points), DSU-based Kruskal MST, and Log-Dijkstra; CI compares bridge sets, articulation-point count, MST metrics, shortest-route reliability, and standardized edge-count schema against Python.
- [x] Python unit tests, original N0–N5 learning notebooks, RF demo runner, and experiment protocol.
- [x] Automated Turkish terminology check (`araclar/terim_denetimi.py`) in GitHub Actions CI and versioned releases (`v1.0.0`–`v1.1.0`).
- [x] GitHub Actions: Python tests, end-to-end RF demo, C++20 build, and cross-language parity.
- [x] Reproducible defense-material generator; GitHub Actions exports editable PPTX/DOCX and PDF files to `docs/deliverables/`.

## Remaining / conditional requirements

- [ ] Add the instructor's official `04b_pilot_ogrenci_paketi.zip` and extracted files.
- [ ] Compare against `02_ogrenci_proje_yol_haritasi.md` and the exact numbered rubric.
- [ ] Review official N0–N5, M1A/M1B, and S1–S3 material; replace original learning examples if required.
- [ ] Confirm the exact RF propagation variant required by the instructor.
- [ ] Calibrate the success-probability curve with radio measurements or a documented modem packet-error curve.
- [ ] Validate on a documented, non-synthetic wireless scenario.
- [ ] Deploy consensus λ₂ over multiple actual processes/devices if required by the course.
- [ ] Extend C++ coverage if the rubric requires every algorithm in both languages.
- [ ] Run the optional GPU implementation on the target CUDA hardware and commit measured results.
- [ ] Run repeated small/medium/large graph experiments; commit raw CSV/JSON plus hardware, OS, compiler, and library metadata.
- [ ] Update the technical report with verified data and a final rubric crosswalk.

## Acceptance checklist

1. `pytest -q` passes.
2. CMake configures and builds in C++20 mode.
3. C++ and Python produce matching bridge sets and shortest-path reliability on the shared fixture.
4. Every claimed 2-edge-connected output has zero bridges after a fresh Tarjan run.
5. Consensus λ₂ matches the dense reference within the documented test tolerance.
6. RF CSV generates a probability-weighted graph and per-link measurement CSV/JSON summary.
7. Every benchmark is regenerable from a fixed input/seed and command.
8. GPU claims require actual execution logs and hardware identification.
9. The course's exact numbered rubric has been reconciled.
