# BLM602 P13 — Wireless Network Connectivity Resilience

**COST231/NLOS RF Fault Injection, Sparse Topology Pruning, and Distributed Algebraic Connectivity (λ₂)**

- **Author:** Haluk Can Sarıöz (`255112046`) — Kocaeli University, Computer Engineering
- **Advisor:** Assoc. Prof. A. B. İNNER
- **Course:** BLM602 Graph Theory and Algorithms (`2026–2027 Fall`)
- **Core Algorithm Family:** Iterative Tarjan · Log-Dijkstra · Kruskal MST + 2-Edge-Connected Pruning · Distributed Fiedler (λ₂)

---

## Problem & Architecture

Autonomous robot swarms and industrial sensor networks must preserve uninterrupted communication despite concrete walls, non-line-of-sight (NLOS) attenuation, and regional RF jamming. This repository provides a 3-layer Python architecture (`teaching`, `CSR+Numba`, `NetworkX/SciPy`) plus a high-scale C++20 CSR engine, RF fault injection benchmarks, PRIMM notebooks (`N0–N5`), automated `pytest` parity checks, and measured JSON evidence.

### Repository Structure

```text
├── araclar/                  # Terminology checker
├── docs/
│   ├── figures/              # Performance charts generated from JSON logs
│   └── deliverables/         # 2-page PDF report, 12-slide PPTX deck, DOCX speech script
├── ortak/                    # Shared graph, experiment, measurement, and prediction utilities
├── projeler/kablosuz-baglanti-dayaniklilik/
│   ├── algoritmalar/         # ogretim.py, muhendislik_csr.py, kutuphane.py
│   ├── cpp/src/              # C++20 CSR engine (kablosuz_motor.cpp)
│   ├── deneyler/             # d01–d05 YAML experiment configs
│   ├── hatali/               # Intentionally broken variants for assumption-breaking tests
│   ├── notebooks/            # N0–N5 PRIMM notebooks
│   ├── sonuclar/             # Verified JSON benchmark outputs (d01–d06, b4)
│   ├── testler/              # pytest parity & broken-variant capture tests
│   └── veri_ve_uretecler/    # COST231/NLOS channel, topology, and RF fault injectors
└── pyproject.toml
```

---

## Quick Start & Live Demo

### 1. Environment Setup & Verification (`pytest`)

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install numpy scipy networkx numba pytest pyyaml matplotlib

pytest projeler/kablosuz-baglanti-dayaniklilik/testler -v
```

### 2. Compile & Run the C++20 High-Scale CSR Engine

```bash
g++ -std=c++20 -O3 -o kablosuz_motor   projeler/kablosuz-baglanti-dayaniklilik/cpp/src/kablosuz_motor.cpp
./kablosuz_motor
```

### 3. Project Deliverables

- **Report (2-page PDF):** `docs/deliverables/P13_Project_Report_EN.pdf`
- **Presentation (12-slide PPTX):** `docs/deliverables/P13_Project_Presentation_EN.pptx`
- **Speech Script (DOCX):** `docs/deliverables/P13_Speech_Script_EN.docx`

---

## Verified Benchmark Summary (`sonuclar/*.json`)

| Scale / Host | Vertices (n) | Edges (m) | Tarjan (ms) | Dijkstra (ms) | Memory / Note |
|---|---:|---:|---:|---:|---|
| B0 (Hand-trace · Python) | 10 | 28* | 0.024 | 0.026 | CSR 0.0006 MB |
| B2 (Campus · Python/CSR) | 500 | 10,896* | 5.874 | 3.711 | CSR 0.210 MB |
| B3 (Swarm · Python/CSR) | 2,500 | 21,054* | 13.010 | 1.724 | CSR 0.410 MB |
| B4 · `01_ROG_UBUNTU` (C++20) | 200,000 | 1,000,000 | 7.373 | 0.052 | Peak RSS 44.0 MB |
| B4 · `15_EXA2` (C++20 ARM64) | 2,000,000 | 10,000,000 | 77.092 | 4.039 | Peak RSS 407.1 MB (**116,788×** savings) |

*\*B0–B3 Python JSON logs report directed edge pairs (`2·|E|`); B4 C++20 logs report undirected edges (`|E|`).*

![B2 Campus Runtimes](docs/figures/chart_b2_runtimes_en.png)
![C++20 Scale & Peak RSS](docs/figures/chart_cpp_scale_en.png)

---

## Peer-Reviewed References (DOI)

1. M. Fiedler (1973), *Czech. Math. J.*, 23(2), 298–305. DOI: `10.21136/CMJ.1973.101168`
2. L. Sabattini, N. Chopra, C. Secchi (2013), *IJRR*, 32(12), 1411–1428. DOI: `10.1177/0278364913499085`
3. R. E. Tarjan (1972), *SIAM J. Comput.*, 1(2), 146–160. DOI: `10.1137/0201010`
4. R. E. Tarjan (1974), *Inf. Process. Lett.*, 2(6), 160–161. DOI: `10.1016/0020-0190(74)90003-9`
5. E. W. Dijkstra (1959), *Numer. Math.*, 1, 269–271. DOI: `10.1007/BF01386390`
6. J. B. Kruskal (1956), *Proc. AMS*, 7(1), 48–50. DOI: `10.1090/S0002-9939-1956-0078686-7`
7. N. Jadhav et al. (2026), *IEEE RA-L*. DOI: `10.1109/LRA.2026.3711857`
