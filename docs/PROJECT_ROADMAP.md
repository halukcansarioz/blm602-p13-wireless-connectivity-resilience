# P13 implementation roadmap and deliverable status

## Included in this repository update

- [x] Python undirected probability-weighted graph model and CSV loader.
- [x] COST231-Hata outdoor path-loss function with range validation.
- [x] Explicit wall-penetration loss and logistic SNR-to-success scenario mapping.
- [x] NLOS loss injection helper.
- [x] Iterative Tarjan bridge detection.
- [x] Reliability-weighted Log-Dijkstra.
- [x] Kruskal MST, greedy bridge-cut augmentation, and 2-edge-connectivity-preserving sparse pruning baseline.
- [x] Dense λ₂ reference and neighbor-update iterative estimator.
- [x] C++20 CSR graph loader, Tarjan, and Log-Dijkstra.
- [x] Python unit tests, original N0–N5 notebooks, experiment runner, CI workflow.

## Still required from the official course package / student

- [ ] Add the instructor's 04b_pilot_ogrenci_paketi.zip or extracted official files. It was not available among the connected files at update time.
- [ ] Read and reconcile implementation details with 02_ogrenci_proje_yol_haritasi.md.
- [ ] Review M1A/M1B and S1–S3 material; add links or permitted copies where licensing allows.
- [ ] Implement/validate the exact RF propagation variant required by the instructor. Current code uses COST231-Hata plus explicit wall-loss penalties, not full COST231 Multi-Wall or Walfisch–Ikegami.
- [ ] Replace the synthetic demo topology with a documented scenario and calibrated radio parameters.
- [ ] Implement genuinely distributed consensus reductions for λ₂; current iteration simulates neighbor updates but uses in-process global reductions.
- [ ] Add C++20 parity tests against Python and extend C++ beyond Tarjan/Log-Dijkstra if required by the rubric.
- [ ] Run experiments on the target host; commit raw CSV/JSON outputs with platform/compiler metadata.
- [ ] Implement and benchmark GPU code only after a documented baseline exists.
- [ ] Update the report and defense presentation with verified source code, measured outputs, and limitations.

## Acceptance checks before defense

1. `pytest -q` passes.
2. CMake configures and builds in C++20 mode.
3. C++ and Python produce matching bridge sets and shortest-path reliability on shared fixtures.
4. Every claimed 2-edge-connected output has zero bridges after a fresh Tarjan run.
5. Iterative λ₂ is compared against the dense reference with stated tolerance.
6. Every benchmark can be regenerated from a documented command and fixed input/seed.
