# P13 implementation roadmap and deliverable status

## Implemented baseline in the repository

- [x] Python undirected probability-weighted graph model and CSV loader.
- [x] COST231-Hata outdoor path-loss function with nominal-domain validation.
- [x] Explicit wall-penetration loss and logistic SNR-to-success scenario mapping.
- [x] End-to-end RF CSV ingestion that computes path loss, RSSI, SNR, link probability, and graph edges.
- [x] NLOS wall-loss scenario inputs and minimum-probability edge filtering.
- [x] Iterative Tarjan bridge detection in Python and C++20.
- [x] Reliability-weighted Log-Dijkstra in Python and C++20.
- [x] Kruskal MST, greedy bridge-cut augmentation, and 2-edge-connectivity-preserving sparse pruning.
- [x] Dense lambda-2 reference and neighbour-only Metropolis average-consensus estimator.
- [x] Optional CuPy/CUDA lambda-2 implementation (hardware benchmark still required).
- [x] C++20 CSR graph loader, Tarjan and Log-Dijkstra; CI checks Python/C++ parity on a common fixture.
- [x] Python unit tests, original N0-N5 notebooks, RF pipeline runner, experiment protocol, CI workflow.

## Still required from the official course package / student

- [ ] Add the instructor's original 04b_pilot_ogrenci_paketi.zip or extracted official files.
- [ ] Read and reconcile implementation details with 02_ogrenci_proje_yol_haritasi.md.
- [ ] Review M1A/M1B and S1-S3 material; add links or permitted copies where licensing allows.
- [ ] Confirm whether the required propagation model is COST231-Hata, COST231 Multi-Wall, Walfisch-Ikegami, or another exact model; implement that exact variant if different.
- [ ] Calibrate the logistic success mapping with radio measurements or replace it with a documented modem packet-error curve.
- [ ] Replace the synthetic demo topology with a documented field scenario and calibrated radio parameters.
- [ ] Deploy the consensus estimator across real processes/devices if the rubric requires distributed execution rather than a synchronous protocol simulator.
- [ ] Extend C++ coverage beyond Tarjan/Log-Dijkstra if the rubric requires all algorithms in both languages.
- [ ] Run experiments on the target host; commit raw CSV/JSON outputs with platform/compiler metadata.
- [ ] Run and report the optional GPU implementation on the target CUDA hardware if GPU execution is mandatory.
- [ ] Update the final report and defense presentation with verified outputs and measured limitations.

## Acceptance checks before defense

1. `pytest -q` passes.
2. CMake configures and builds in C++20 mode.
3. C++ and Python produce matching bridge sets and shortest-path reliability on shared fixtures.
4. Every claimed 2-edge-connected output has zero bridges after a fresh Tarjan run.
5. Consensus lambda-2 is compared against the dense reference within a stated tolerance.
6. RF CSV input generates a graph and per-link RF measurement CSV/JSON summary.
7. Every benchmark can be regenerated from a documented command and fixed input/seed.
8. GPU claims are supported by execution logs and hardware identification rather than inferred from the presence of code.
