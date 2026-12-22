# Reproducible experiment protocol

## End-to-end RF run

The new RF scenario runner derives an edge probability from physical link fields rather than requiring a precomputed probability column:

```bash
python scripts/run_rf_pipeline.py --input configs/rf_links_example.csv --output-dir results/rf_demo
```

Required input columns are `u,v,frequency_mhz,distance_km,base_station_height_m,mobile_height_m,tx_power_dbm`. Optional columns include antenna gains, receiver noise floor, required SNR, logistic transition width, city flags, and `wall_losses_db`. Multiple wall losses for one link are pipe-separated (for example `6|8`).

The command writes:
- `rf_link_measurements.csv`: per-link path loss, wall loss, total loss, RSSI, SNR, probability, and threshold-retention flag.
- `summary.json`: graph size, components, bridges, route reliability, augmentation/pruning result, dense lambda-2 reference, consensus lambda-2 estimate, iteration/message-round counts, and optional GPU status.

## Optional GPU run

Install a CuPy wheel that matches the installed CUDA runtime, then run:

```bash
python scripts/run_rf_pipeline.py --input configs/rf_links_example.csv --output-dir results/rf_gpu_demo --gpu
```

The GPU function is optional and deliberately fails with a clear message when CuPy or a CUDA device is unavailable. No GPU performance claim should be made until the command has been executed on named GPU hardware and the raw output has been committed.

## Existing synthetic graph benchmark

```bash
python -m pip install -e ".[dev]"
pytest -q
python scripts/run_experiments.py --input configs/demo_links.csv --output-dir results/generated --runs 10 --seed 42
```

Each run writes a CSV row with seed, software/platform identifiers, graph order and size, bridge and component counts, dense/iterative lambda-2 values, algorithm timings, and tracemalloc peak bytes.

## Required reporting practice

For a course report, replace the synthetic demo topology with a documented scenario. Record CPU model, RAM, OS, compiler flags, Python and NumPy versions, graph generator/seed, n, m, and whether timings include graph construction or only the algorithm. Report all repetitions and use median, mean, and dispersion; do not report one best run as representative.

Python tracemalloc measures traced Python allocations, not process peak RSS. For C++ process memory, use a separately documented OS tool (for example `/usr/bin/time -v` on Linux) and keep that measurement separate.

The original `scripts/run_experiments.py` measures the Python implementation on the precomputed-probability graph. The RF runner produces an integrated RF-to-graph run. The C++ executable is a separate runner; Python/C++ parity is checked in CI on the shared precomputed-probability fixture.
