"""Kütüphane eşlik katmanı: NetworkX ve SciPy.sparse doğrulaması."""

from __future__ import annotations

import math
from typing import Any, Optional

import networkx as nx
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh

from ortak.cizge import CizgeCSR, Sonuc


def _nx_yonsuz(cizge: CizgeCSR) -> nx.Graph:
    G = nx.Graph()
    G.add_nodes_from(range(cizge.dugum_sayisi))
    olcek = float(cizge.olcek_carpani)
    for u in range(cizge.dugum_sayisi):
        for idx in range(int(cizge.ofs[u]), int(cizge.ofs[u + 1])):
            v = int(cizge.hedef[idx])
            if u < v:
                G.add_edge(u, v, risk=float(cizge.maliyet[idx]) / olcek)
    return G


def tarjan_kopru_kesme_nx(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    G = _nx_yonsuz(cizge)
    kopruler = sorted((min(u, v), max(u, v)) for u, v in nx.bridges(G))
    kesme = sorted(nx.articulation_points(G))
    return Sonuc(
        algoritma="tarjan_kopru_kesme_nx",
        katman="kutuphane",
        toplam_akis=len(kopruler),
        toplam_maliyet=len(kesme),
        taktik_fayda=-float(len(kopruler)),
        ek={
            "kopru_sayisi": len(kopruler),
            "kopruler": [[a, b] for a, b in kopruler[:200]],
            "kesme_sayisi": len(kesme),
            "kesme_dugumleri": kesme[:200],
        },
    )


def dijkstra_guvenilir_nx(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    G = _nx_yonsuz(cizge)
    s = int(cizge.kaynak if kaynak is None else kaynak)
    t = int(cizge.batan if hedef is None else hedef)
    for u, v, data in G.edges(data=True):
        if data["risk"] < -1e-12:
            raise ValueError(f"Negatif risk kenarı ({u},{v})")
    try:
        yol = nx.shortest_path(G, source=s, target=t, weight="risk", method="dijkstra")
        risk = float(nx.shortest_path_length(G, source=s, target=t, weight="risk", method="dijkstra"))
        guv = math.exp(-risk)
        olcekli = int(round(risk * cizge.olcek_carpani))
        akis = 1
    except nx.NetworkXNoPath:
        yol, risk, guv, olcekli, akis = None, None, 0.0, -1, 0
    return Sonuc(
        algoritma="dijkstra_guvenilir_nx",
        katman="kutuphane",
        toplam_akis=akis,
        toplam_maliyet=olcekli,
        taktik_fayda=float(guv),
        yol=yol,
        ek={"yol_risk_maliyeti": risk, "carpimsal_guvenilirlik": float(guv)},
    )


def kruskal_mka_nx(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    G = _nx_yonsuz(cizge)
    T = nx.minimum_spanning_tree(G, weight="risk", algorithm="kruskal")
    toplam = float(sum(d["risk"] for _, _, d in T.edges(data=True)))
    return Sonuc(
        algoritma="kruskal_mka_nx",
        katman="kutuphane",
        toplam_akis=T.number_of_edges(),
        toplam_maliyet=int(round(toplam * cizge.olcek_carpani)),
        taktik_fayda=-toplam,
        ek={"mka_kenar": T.number_of_edges(), "toplam_risk": toplam},
    )


def merkezi_fiedler_scipy(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Merkezi ağırlıklı Laplasyen üzerinde Fiedler (lambda_2) referans hesabı."""
    n = cizge.dugum_sayisi
    sv = secenek.get("senaryo_verisi")
    sat, sut, ver = [], [], []
    if sv and "kenarlar" in sv:
        for u, v, w_bag, _ in sv["kenarlar"]:
            w = float(w_bag)
            sat.extend([int(u), int(v)])
            sut.extend([int(v), int(u)])
            ver.extend([w, w])
    else:
        olcek = float(cizge.olcek_carpani)
        for u in range(n):
            for idx in range(int(cizge.ofs[u]), int(cizge.ofs[u + 1])):
                v = int(cizge.hedef[idx])
                w = math.exp(-max(0.0, float(cizge.maliyet[idx]) / olcek))
                sat.append(u)
                sut.append(v)
                ver.append(w)

    W = csr_matrix((ver, (sat, sut)), shape=(n, n), dtype=np.float64)
    derece = np.asarray(W.sum(axis=1)).ravel()
    L = csr_matrix((derece, (np.arange(n), np.arange(n))), shape=(n, n)) - W
    if n <= 120:
        oz = np.linalg.eigvalsh(L.toarray())
        lambda2 = float(max(0.0, oz[1])) if len(oz) > 1 else 0.0
    else:
        oz = eigsh(L, k=2, which="SA", return_eigenvectors=False, tol=1e-5, maxiter=2000)
        oz.sort()
        lambda2 = float(max(0.0, oz[1]))
    return Sonuc(
        algoritma="merkezi_fiedler_scipy",
        katman="kutuphane",
        toplam_akis=1,
        toplam_maliyet=int(round(lambda2 * cizge.olcek_carpani)),
        taktik_fayda=lambda2,
        ek={"lambda2": lambda2},
    )
