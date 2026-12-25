# BLM602 P13 — Wireless Network Connectivity Resilience

**COST231/NLOS RF Fault Injection, Sparse Topology Pruning, and Distributed Algebraic Connectivity (λ₂)**

- **Author:** Haluk Can Sarıöz (`255112046`) — Kocaeli University, Computer Engineering
- **Advisor:** Assoc. Prof. A. B. İNNER
- **Course:** BLM602 Graph Theory and Algorithms (`2026–2027 Fall`)
- **Core Algorithm Family:** Iterative Tarjan · Log-Dijkstra · Kruskal MST + 2-Edge-Connected Pruning · Distributed Fiedler (λ₂)

## Problem & Architecture

Autonomous robot swarms and industrial sensor networks must preserve uninterrupted communication despite concrete walls, non-line-of-sight (NLOS) attenuation, and regional RF jamming. This repository provides a 3-layer Python architecture (`teaching`, `CSR+Numba`, `NetworkX/SciPy`) plus two C++20 CSR engines (CSV parity engine and large-scale synthetic benchmark engine), RF fault injection pipelines, PRIMM notebooks (`N0–N5`), automated `pytest` parity checks, and measured JSON evidence.

### Repository Map (Turkish Course Layer vs. English Package Layer)

The repository maintains two complementary layers:

- **English installable package & CI parity layer (primary for `pip install -e .` and CMake):**
  - `src/wireless_resilience/` — Core library (`model.py`, `algorithms/` for Tarjan, Log-Dijkstra, MST pruning, peer-consensus `lambda2.py`, optional CuPy `lambda2_gpu.py`, and `rf/` for COST231/NLOS fault injection & pipeline).
  - `cpp/src/kablosuz_motor.cpp` — C++20 CSV reader and exact parity engine (validates simple undirected graphs and rejects duplicate/parallel edges; built via `cpp/CMakeLists.txt`).
  - `tests/` — `pytest` unit, RF pipeline, and C++20/Python parity tests.
  - `notebooks/` — English walkthrough notebooks (`N0_introduction.ipynb`–`N5_algebraic_connectivity.ipynb`).
  - `configs/`, `scripts/`, `results_csv/` — Sample CSVs, experiment/defense generators, and CSV exports.
- **Turkish course project layer (primary for BLM602 evaluation & PRIMM notebooks):**
  - `projeler/kablosuz-baglanti-dayaniklilik/algoritmalar/` — `ogretim.py`, `muhendislik_csr.py`, `kutuphane.py`.
  - `projeler/kablosuz-baglanti-dayaniklilik/cpp/src/kablosuz_motor.cpp` — Standalone C++20 synthetic benchmark engine (`<n> <avg_degree> <seed>`) used for B4 scaling measurements (`01_ROG_UBUNTU`, `15_EXA2`).
  - `projeler/kablosuz-baglanti-dayaniklilik/deneyler/` — `d01`–`d05` YAML experiment configs.
  - `projeler/kablosuz-baglanti-dayaniklilik/hatali/` — Intentionally broken variants for assumption-breaking tests.
  - `projeler/kablosuz-baglanti-dayaniklilik/notebooks/` — `N0`–`N5` PRIMM notebooks (`TAHMİN` → `ÇALIŞTIR`).
  - `projeler/kablosuz-baglanti-dayaniklilik/sonuclar/` — Verified JSON benchmark outputs (`d01`–`d06`, `b4`).
  - `projeler/kablosuz-baglanti-dayaniklilik/testler/` — 3-layer parity and broken-variant capture tests.
  - `projeler/kablosuz-baglanti-dayaniklilik/veri_ve_uretecler/` — COST231/NLOS channel, topology, and RF fault injectors.
- **Shared tooling & documentation:**
  - `araclar/terim_denetimi.py` — Turkish terminology checker against `docs/TERMINOLOJI_SOZLUGU.md` (run in CI).
  - `ortak/` — Shared graph, experiment, measurement, and prediction utilities.
  - `docs/` — Complexity/assumption docs, `figures/`, and `deliverables/` (PDF report, PPTX deck, DOCX speech script).
  - `CHANGELOG.md` & `docs/RELEASE_NOTES_v1.0.0.md` — Version history and `v1.0.0` release summary.

## Quick Start & Live Demo

### 1. Environment Setup & Verification (`pytest` + Terminology Check)

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

# Full test suite (English package + Turkish course layer)
pytest -q
pytest projeler/kablosuz-baglanti-dayaniklilik/testler -v

# Terminology consistency check (target: 0 findings)
python3 araclar/terim_denetimi.py docs/TERMINOLOJI_SOZLUGU.md \
  README.md OGRENCI_BASLANGIC.md \
  projeler/kablosuz-baglanti-dayaniklilik/PROJE_KARTI.md \
  projeler/kablosuz-baglanti-dayaniklilik/kartlar/*.md
```

### 2. Compile & Run the C++20 CSR Engines

**A. CSV Parity Engine (`cpp/src/kablosuz_motor.cpp`, built with CMake):**

```bash
cmake -S cpp -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
./build/kablosuz_motor configs/demo_links.csv 0
pytest -q tests/test_cpp_parity.py
```

**B. High-Scale Synthetic Benchmark Engine (`projeler/.../cpp/src/kablosuz_motor.cpp`):**

```bash
g++ -std=c++20 -O3 -o kablosuz_motor_bench \
  projeler/kablosuz-baglanti-dayaniklilik/cpp/src/kablosuz_motor.cpp
./kablosuz_motor_bench 100000 10 42
```

### 3. Project Deliverables

- **Report (2-page PDF):** `docs/deliverables/P13_Project_Report_EN.pdf`
- **Presentation (12-slide PPTX):** `docs/deliverables/P13_Project_Presentation_EN.pptx`
- **Speech Script (DOCX):** `docs/deliverables/P13_Speech_Script_EN.docx`

## Verified Benchmark Summary (`sonuclar/*.json`)

| Scale / Host | Vertices (n) | Edges (m) | Tarjan (ms) | Dijkstra (ms) | Memory / Note |
|---|---:|---:|---:|---:|---|
| B0 (Hand-trace · Python) | 10 | 28* | 0.024 | 0.026 | CSR 0.0006 MB |
| B2 (Campus · Python/CSR) | 500 | 10,896* | 5.874 | 3.711 | CSR 0.210 MB |
| B3 (Swarm · Python/CSR) | 2,500 | 21,054* | 13.010 | 1.724 | CSR 0.410 MB |
| B4 · `01_ROG_UBUNTU` (C++20) | 200,000 | 1,000,000 | 7.373 | 0.052 | Peak RSS 44.0 MB |
| B4 · `15_EXA2` (C++20 ARM64) | 2,000,000 | 10,000,000 | 77.092 | 4.039 | Peak RSS 407.1 MB (**116,788×** savings) |

*\*Edge-count convention: B0–B3 Python JSON logs (`d03_olcek_merdiveni.json`) report directed edge pairs (`2·|E|`), while B4 C++20 logs report undirected edges (`|E|`). The C++20 CSV parity engine now emits both `m_undirected` and `m_directed` alongside `edges` and `edge_convention` for unambiguous parsing.*

![B2 Campus Runtimes](docs/figures/chart_b2_runtimes_en.png)
![C++20 Scale & Peak RSS](docs/figures/chart_cpp_scale_en.png)

## Peer-Reviewed References (DOI)

1. M. Fiedler (1973), *Czech. Math. J.*, 23(2), 298–305. DOI: `10.21136/CMJ.1973.101168`
2. L. Sabattini, N. Chopra, C. Secchi (2013), *IJRR*, 32(12), 1411–1428. DOI: `10.1177/0278364913499085`
3. R. E. Tarjan (1972), *SIAM J. Comput.*, 1(2), 146–160. DOI: `10.1137/0201010`
4. R. E. Tarjan (1974), *Inf. Process. Lett.*, 2(6), 160–161. DOI: `10.1016/0020-0190(74)90003-9`
5. E. W. Dijkstra (1959), *Numer. Math.*, 1, 269–271. DOI: `10.1007/BF01386390`
6. J. B. Kruskal (1956), *Proc. AMS*, 7(1), 48–50. DOI: `10.1090/S0002-9939-1956-0078686-7`
7. N. Jadhav et al. (2026), *IEEE RA-L*. DOI: `10.1109/LRA.2026.3711857`

---

## Author & Contact
- **Haluk Can Sarıöz** — System & Test Engineer @ TÜBİTAK BİLGEM
- **Portfolio:** `https://halukcansarioz.github.io/`
- **LinkedIn:** `https://www.linkedin.com/in/halukcan-sar%C4%B1%C3%B6z/`
- **GitHub:** `https://github.com/halukcansarioz`
- **X:** `https://x.com/OzHalukcan`
- **Email:** `halukcansarioz19@gmail.com`
