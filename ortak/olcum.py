"""Süre ve en yüksek bellek ölçümü yardımcıları."""

from __future__ import annotations

import statistics
import time
import tracemalloc
from typing import Any, Callable, Dict, Tuple


def sure_ve_bellek_olc(
    fn: Callable[[], Any],
    tekrar: int = 3,
    isinma: int = 1,
) -> Tuple[Any, Dict[str, float]]:
    """Verilen fonksiyonu ısıtma sonrası tekrarlar; süre (ms) ve tepe bellek (bayt) döndürür."""
    if tekrar < 1:
        raise ValueError("tekrar en az 1 olmalıdır")
    for _ in range(max(0, isinma)):
        fn()

    tracemalloc.start()
    sonuc = fn()
    _, tepe_bayt = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    sureler_ms = []
    for _ in range(tekrar):
        t0 = time.perf_counter()
        sonuc = fn()
        t1 = time.perf_counter()
        sureler_ms.append((t1 - t0) * 1000.0)

    olcum = {
        "en_iyi_ms": float(min(sureler_ms)),
        "medyan_ms": float(statistics.median(sureler_ms)),
        "maks_ms": float(max(sureler_ms)),
        "tekrar": int(tekrar),
        "tepe_bellek_bayt": int(tepe_bayt),
        "tepe_bellek_mb": float(tepe_bayt / (1024.0 * 1024.0)),
    }
    return sonuc, olcum
