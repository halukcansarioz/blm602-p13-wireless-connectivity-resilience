"""Optional CuPy GPU implementation of weighted algebraic connectivity."""
from __future__ import annotations

from wireless_resilience.model import Graph


def lambda2_gpu(
    graph: Graph,
    *,
    max_iter: int = 20000,
    tolerance: float = 1e-8,
    seed: int = 7,
) -> tuple[float, int]:
    """Estimate lambda-2 on a CUDA GPU using CuPy sparse edge operations.

    Install a CuPy wheel matching the host CUDA runtime (for example,
    cupy-cuda12x). This function is optional and does not silently fall back
    to CPU. GPU timings must be measured on the target device.
    """
    try:
        import cupy as cp
    except ImportError as exc:
        raise RuntimeError(
            "CuPy is not installed; install the wheel matching your CUDA runtime"
        ) from exc

    try:
        if cp.cuda.runtime.getDeviceCount() < 1:
            raise RuntimeError("no CUDA-capable GPU is available")
    except Exception as exc:
        raise RuntimeError(f"CUDA device initialization failed: {exc}") from exc

    if graph.n < 2 or graph.number_of_components() != 1:
        return 0.0, 0
    if max_iter < 1 or tolerance <= 0:
        raise ValueError("max_iter and tolerance must be positive")

    n = graph.n
    source = cp.asarray([edge.u for edge in graph.edges], dtype=cp.int32)
    target = cp.asarray([edge.v for edge in graph.edges], dtype=cp.int32)
    weights = cp.asarray([edge.probability for edge in graph.edges], dtype=cp.float64)
    degree = cp.zeros(n, dtype=cp.float64)
    cp.add.at(degree, source, weights)
    cp.add.at(degree, target, weights)
    spectral_bound = max(2.0 * float(cp.max(degree).get()), 1e-12)

    random_state = cp.random.RandomState(seed)
    vector = random_state.standard_normal(n).astype(cp.float64)
    vector -= cp.mean(vector)
    norm = cp.linalg.norm(vector)
    if float(norm.get()) <= 1e-15:
        return 0.0, 0
    vector /= norm

    previous = -1.0
    estimate = 0.0
    for iteration in range(1, max_iter + 1):
        laplacian_vector = degree * vector
        cp.add.at(laplacian_vector, source, -weights * vector[target])
        cp.add.at(laplacian_vector, target, -weights * vector[source])
        updated = vector - laplacian_vector / spectral_bound
        updated -= cp.mean(updated)
        norm = cp.linalg.norm(updated)
        if float(norm.get()) <= 1e-15:
            return 0.0, iteration
        vector = updated / norm

        laplacian_vector = degree * vector
        cp.add.at(laplacian_vector, source, -weights * vector[target])
        cp.add.at(laplacian_vector, target, -weights * vector[source])
        estimate = max(
            0.0,
            float((cp.dot(vector, laplacian_vector) / cp.dot(vector, vector)).get()),
        )
        if previous >= 0 and abs(estimate - previous) <= tolerance * max(1.0, estimate):
            return estimate, iteration
        previous = estimate

    return estimate, max_iter
