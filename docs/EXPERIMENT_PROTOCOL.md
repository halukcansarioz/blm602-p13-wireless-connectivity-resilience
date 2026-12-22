# Reproducible experiment protocol

## Run

```bash
python -m pip install -e ".[dev]"
pytest -q
python scripts/run_experiments.py --input configs/demo_links.csv --output-dir results/generated --runs 10 --seed 42
```

## Recorded fields

Each run writes a CSV row with seed, software/platform identifiers, graph order and size, bridge and component counts, dense/iterative λ₂ values, algorithm timings, and tracemalloc peak bytes. A companion JSON file stores the input path and run summary.

## Required reporting practice

For a course report, replace the synthetic demo topology with a documented scenario. Record CPU model, RAM, OS, compiler flags, Python and NumPy versions, graph generator/seed, n, m, and whether timings include graph construction or only the algorithm. Report all repetitions and use median, mean, and dispersion; do not report one best run as representative.

Python tracemalloc measures traced Python allocations, not process peak RSS. For C++ process memory, use a separately documented OS tool (for example /usr/bin/time -v on Linux) and keep that measurement separate.

The experiment script measures the Python implementation. The C++ executable is a separate runner; use a controlled wrapper and the same edge-list input for a fair comparison.
