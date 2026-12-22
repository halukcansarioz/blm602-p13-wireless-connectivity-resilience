"""Hatalı sürüm 2: özyinelemeli Tarjan DFS (derin zincirde çağrı yığıtı taşması!)."""

from __future__ import annotations

from typing import Any, List, Optional, Tuple

from ortak.cizge import CizgeCSR, Sonuc


def hatali_ozyinelemeli_tarjan_coz(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Açık yığıt kullanmadığı için n >= 1500 zincirinde RecursionError fırlatır."""
    n = cizge.dugum_sayisi
    disc = [-1] * n
    low = [0] * n
    kopruler: List[Tuple[int, int]] = []
    sayac = [0]

    def _dfs(u: int, p: int) -> None:
        disc[u] = low[u] = sayac[0]
        sayac[0] += 1
        for idx in range(int(cizge.ofs[u]), int(cizge.ofs[u + 1])):
            v = int(cizge.hedef[idx])
            if v == p:
                continue
            if disc[v] == -1:
                _dfs(v, u)
                if low[v] < low[u]:
                    low[u] = low[v]
                if low[v] > disc[u]:
                    kopruler.append((u, v) if u < v else (v, u))
            elif disc[v] < low[u]:
                low[u] = disc[v]

    for i in range(n):
        if disc[i] == -1:
            _dfs(i, -1)

    return Sonuc(
        algoritma="hatali_ozyinelemeli_tarjan",
        katman="hatali",
        toplam_akis=len(kopruler),
        toplam_maliyet=0,
        taktik_fayda=-float(len(kopruler)),
        ek={"kopru_sayisi": len(kopruler)},
    )
