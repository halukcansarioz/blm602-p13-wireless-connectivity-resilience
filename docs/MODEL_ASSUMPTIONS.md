# Model assumptions and limitations

## Graph abstraction

- The graph is undirected and simple (no self-loops or parallel edges).
- Each edge stores a per-link success probability p in (0, 1].
- Reliability cost is w(e) = -ln(p). Under independent link successes, minimizing the sum maximizes the product reliability of a path.
- Correlated fading, interference, and shared power failures are not currently represented.

## RF propagation

The implementation uses COST231-Hata for outdoor macro-cell median path loss and enforces its nominal domain: 1500–2000 MHz, 1–20 km distance, 30–200 m base-station height, and 1–10 m mobile height.

Concrete-wall losses are then added as explicit user-supplied dB penalties. This is a transparent NLOS scenario extension, not a claim that the code implements full COST231 Multi-Wall or COST231 Walfisch–Ikegami. Those are separate formulations and should be implemented as separate selectable models if specifically required.

The dB-to-probability mapping is a logistic simulation curve. It is not a calibrated packet-error-rate model for a particular radio. A report must list radio parameters and calibrate this mapping with measurements or a cited radio curve before making deployment claims.

## Resilience

- A bridge is an edge whose removal increases the connected-component count.
- A connected undirected graph with no bridges is 2-edge-connected.
- An MST is a tree and, for n > 1, all its edges are bridges. It cannot alone provide 2-edge connectivity.
- The augmentation routine adds available non-tree edges crossing bridged cuts. It is a greedy feasibility heuristic, not an optimal minimum-cost 2-edge-connected spanning-subgraph solver.

## Algebraic connectivity

The Laplacian is L = D - W, with edge success probability used as conductance. The second-smallest eigenvalue λ₂ is positive exactly when the undirected graph is connected. Positive λ₂ does not imply no bridges.

The iterative implementation performs neighbor-based Laplacian-vector updates but normalizes and removes the mean using global reductions inside a single-process simulator. A deployed distributed version must implement those reductions through consensus or an explicitly stated coordinator protocol.

## Evidence boundary

The included topology is synthetic. No RF site survey, real access-point measurement, GPU implementation, or large-scale benchmark is bundled here. The experiment runner generates host-specific values only when run.
