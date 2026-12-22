"""Hatalı sürüm 1: negatif log-risk kenarını denetlemeden çalışan Dijkstra."""

from __future__ import annotations

import heapq
import math
from typing import Any, List, Optional, Tuple

from ortak.cizge import CizgeCSR, Sonuc


def hatali_negatif_log_dijkstra_coz(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """w_bag > 1 nedeniyle negatif c=-ln(w) geldiğinde yanlış düğümü erkenden kesinleştirir."""
    n = cizge.dugum_sayisi
    s = int(cizge.kaynak if kaynak is None else kaynak)
    t = int(cizge.batan if hedef is None else hedef)
    olcek = float(cizge.olcek_carpani)
    uzaklik = [math.inf] * n
    kesin = [False] * n
    onceki = [-1] * n
    uzaklik[s] = 0.0
    pq: List[Tuple[float, int]] = [(0.0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if kesin[u]:
            continue
        kesin[u] = True
        for idx in range(int(cizge.ofs[u]), int(cizge.ofs[u + 1])):
            v = int(cizge.hedef[idx])
            c = float(cizge.maliyet[idx]) / olcek
            if not kesin[v] and d + c < uzaklik[v]:
                uzaklik[v] = d + c
                onceki[v] = u
                heapq.heappush(pq, (uzaklik[v], v))
    yol = []
    if math.isfinite(uzaklik[t]):
        cur = t
        while cur != -1:
            yol.append(cur)
            cur = onceki[cur]
        yol.reverse()
    return Sonuc(
        algoritma="hatali_negatif_log_dijkstra",
        katman="hatali",
        toplam_akis=1 if yol else 0,
        toplam_maliyet=int(round(uzaklik[t] * olcek)) if math.isfinite(uzaklik[t]) else -1,
        taktik_fayda=math.exp(-max(-20.0, min(20.0, uzaklik[t]))) if math.isfinite(uzaklik[t]) else 0.0,
        yol=yol if yol else None,
        ek={"yol_risk_maliyeti": float(uzaklik[t]) if math.isfinite(uzaklik[t]) else None},
    )
