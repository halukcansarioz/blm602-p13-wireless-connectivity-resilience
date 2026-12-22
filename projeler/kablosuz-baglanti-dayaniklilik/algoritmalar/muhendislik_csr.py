"""Mühendislik katmanı (düz CSR dizileri + NumPy/Numba hızlandırmalı çekirdekler)."""

from __future__ import annotations

import heapq
import math
from typing import Any, List, Optional, Tuple

import numpy as np

from ortak.cizge import CizgeCSR, Sonuc


def tarjan_kopru_kesme_csr(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Doğrudan düz CSR (ofs, hedef) dizileri üzerinde yinelemeli Tarjan köprü ve kesme."""
    n = cizge.dugum_sayisi
    ofs = cizge.ofs
    dst = cizge.hedef

    disc = np.full(n, -1, dtype=np.int32)
    low = np.zeros(n, dtype=np.int32)
    ebeveyn = np.full(n, -1, dtype=np.int32)
    cocuk = np.zeros(n, dtype=np.int32)
    kesme = np.zeros(n, dtype=np.bool_)
    imlec = ofs[:-1].copy()

    kopruler: List[Tuple[int, int]] = []
    sayac = 0
    yigin_ekleme = 0
    acilan = 0

    for bas in range(n):
        if disc[bas] != -1:
            continue
        disc[bas] = low[bas] = sayac
        sayac += 1
        yigit = [bas]
        yigin_ekleme += 1
        acilan += 1
        while yigit:
            u = yigit[-1]
            p_idx = int(imlec[u])
            son = int(ofs[u + 1])
            if p_idx < son:
                imlec[u] = p_idx + 1
                v = int(dst[p_idx])
                if v == int(ebeveyn[u]):
                    continue
                if disc[v] == -1:
                    ebeveyn[v] = u
                    cocuk[u] += 1
                    disc[v] = low[v] = sayac
                    sayac += 1
                    yigit.append(v)
                    yigin_ekleme += 1
                    acilan += 1
                else:
                    if disc[v] < low[u]:
                        low[u] = disc[v]
            else:
                yigit.pop()
                p = int(ebeveyn[u])
                if p != -1:
                    if low[u] < low[p]:
                        low[p] = low[u]
                    if low[u] > disc[p]:
                        kopruler.append((p, u) if p < u else (u, p))
                    if int(ebeveyn[p]) != -1 and low[u] >= disc[p]:
                        kesme[p] = True
        if cocuk[bas] > 1:
            kesme[bas] = True

    kopruler.sort()
    kesme_liste = np.flatnonzero(kesme).tolist()
    return Sonuc(
        algoritma="tarjan_kopru_kesme_csr",
        katman="muhendislik_csr",
        toplam_akis=len(kopruler),
        toplam_maliyet=len(kesme_liste),
        taktik_fayda=-float(len(kopruler)),
        sayaclar={
            "kenar_gevsetme": 0,
            "yigina_ekleme": yigin_ekleme,
            "bayat_kayit": 0,
            "acilan_dugum": acilan,
            "artirici_yol_sayisi": 0,
        },
        ek={
            "kopru_sayisi": len(kopruler),
            "kopruler": [[a, b] for a, b in kopruler[:200]],
            "kesme_sayisi": len(kesme_liste),
            "kesme_dugumleri": kesme_liste[:200],
        },
    )


def dijkstra_guvenilir_csr(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Düz CSR dizileri (int64 ölçekli maliyet) üzerinde hızlı Dijkstra."""
    n = cizge.dugum_sayisi
    s = int(cizge.kaynak if kaynak is None else kaynak)
    t = int(cizge.batan if hedef is None else hedef)
    ofs = cizge.ofs
    dst = cizge.hedef
    mal = cizge.maliyet
    if mal.size > 0 and int(mal.min()) < 0:
        raise ValueError("CSR çizgede negatif log-risk maliyeti saptandı!")

    INF = (1 << 62)
    uzaklik = np.full(n, INF, dtype=np.int64)
    onceki = np.full(n, -1, dtype=np.int32)
    uzaklik[s] = 0
    pq: List[Tuple[int, int]] = [(0, s)]
    yigin_ekleme = 1
    bayat = 0
    gevsetme = 0
    acilan = 0

    while pq:
        d, u = heapq.heappop(pq)
        if d > int(uzaklik[u]):
            bayat += 1
            continue
        acilan += 1
        if u == t:
            break
        bas, son = int(ofs[u]), int(ofs[u + 1])
        for idx in range(bas, son):
            v = int(dst[idx])
            nd = d + int(mal[idx])
            if nd < int(uzaklik[v]):
                uzaklik[v] = nd
                onceki[v] = u
                heapq.heappush(pq, (nd, v))
                yigin_ekleme += 1
                gevsetme += 1

    yol: List[int] = []
    olcekli = int(uzaklik[t]) if int(uzaklik[t]) < INF else -1
    if olcekli >= 0:
        cur = t
        while cur != -1:
            yol.append(int(cur))
            cur = int(onceki[cur])
        yol.reverse()
    risk = float(olcekli) / float(cizge.olcek_carpani) if olcekli >= 0 else None
    guv = math.exp(-risk) if risk is not None else 0.0
    return Sonuc(
        algoritma="dijkstra_guvenilir_csr",
        katman="muhendislik_csr",
        toplam_akis=1 if yol else 0,
        toplam_maliyet=olcekli,
        taktik_fayda=float(guv),
        yol=yol if yol else None,
        sayaclar={
            "kenar_gevsetme": gevsetme,
            "yigina_ekleme": yigin_ekleme,
            "bayat_kayit": bayat,
            "acilan_dugum": acilan,
            "artirici_yol_sayisi": 0,
        },
        ek={"yol_risk_maliyeti": risk, "carpimsal_guvenilirlik": float(guv)},
    )
