"""Öğretim katmanı (saf Python, açık iz ve sayaçlı): Tarjan, Dijkstra, En Geniş Yol, MKA+2-bağlı, k-NN ve dağıtık Fiedler."""

from __future__ import annotations

import heapq
import math
from typing import Any, Dict, List, Optional, Set, Tuple

import numpy as np

from ortak.cizge import CizgeCSR, Sonuc


def _komsuluk_risk(cizge: CizgeCSR) -> List[List[Tuple[int, float]]]:
    n = cizge.dugum_sayisi
    adj: List[List[Tuple[int, float]]] = [[] for _ in range(n)]
    olcek = float(cizge.olcek_carpani)
    for u in range(n):
        bas, son = int(cizge.ofs[u]), int(cizge.ofs[u + 1])
        for idx in range(bas, son):
            v = int(cizge.hedef[idx])
            c = float(cizge.maliyet[idx]) / olcek
            adj[u].append((v, c))
    return adj


def _komsuluk_guvenilirlik(cizge: CizgeCSR, senaryo_verisi: Optional[Dict[str, Any]] = None) -> List[List[Tuple[int, float]]]:
    n = cizge.dugum_sayisi
    adj: List[List[Tuple[int, float]]] = [[] for _ in range(n)]
    if senaryo_verisi and "kenarlar" in senaryo_verisi:
        for u, v, w_bag, _ in senaryo_verisi["kenarlar"]:
            w = float(w_bag)
            adj[int(u)].append((int(v), w))
            if int(u) != int(v):
                adj[int(v)].append((int(u), w))
        for u in range(n):
            adj[u].sort(key=lambda x: x[0])
        return adj
    olcek = float(cizge.olcek_carpani)
    for u in range(n):
        bas, son = int(cizge.ofs[u]), int(cizge.ofs[u + 1])
        for idx in range(bas, son):
            v = int(cizge.hedef[idx])
            c = float(cizge.maliyet[idx]) / olcek
            adj[u].append((v, math.exp(-max(0.0, c))))
    return adj


def tarjan_kopru_kesme_ogretim(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Açık yığıtlı (stack) yinelemeli Tarjan köprü ve kesme düğümü analizi."""
    n = cizge.dugum_sayisi
    adj = _komsuluk_risk(cizge)
    disc = [-1] * n
    low = [0] * n
    ebeveyn = [-1] * n
    cocuk_sayisi = [0] * n
    kesme_bayrak = [False] * n
    kopruler: List[Tuple[int, int]] = []
    iz: List[Dict[str, Any]] = []
    sayac = 0
    yigin_ekleme = 0
    acilan = 0
    iz_sinir = int(secenek.get("iz_sinir", 40))

    for bas_dugum in range(n):
        if disc[bas_dugum] != -1:
            continue
        disc[bas_dugum] = low[bas_dugum] = sayac
        sayac += 1
        yigit: List[Tuple[int, int]] = [(bas_dugum, 0)]
        yigin_ekleme += 1
        acilan += 1
        while yigit:
            u, idx = yigit[-1]
            if idx < len(adj[u]):
                yigit[-1] = (u, idx + 1)
                v = adj[u][idx][0]
                if v == ebeveyn[u]:
                    continue
                if disc[v] == -1:
                    ebeveyn[v] = u
                    cocuk_sayisi[u] += 1
                    disc[v] = low[v] = sayac
                    sayac += 1
                    yigit.append((v, 0))
                    yigin_ekleme += 1
                    acilan += 1
                else:
                    if disc[v] < low[u]:
                        low[u] = disc[v]
            else:
                yigit.pop()
                p = ebeveyn[u]
                if p != -1:
                    if low[u] < low[p]:
                        low[p] = low[u]
                    if low[u] > disc[p]:
                        a, b = (p, u) if p < u else (u, p)
                        kopruler.append((a, b))
                        if len(iz) < iz_sinir:
                            iz.append({"olay": "kopru", "u": a, "v": b})
                    if ebeveyn[p] != -1 and low[u] >= disc[p]:
                        kesme_bayrak[p] = True
        if cocuk_sayisi[bas_dugum] > 1:
            kesme_bayrak[bas_dugum] = True

    kopruler.sort()
    kesme_dugumleri = [i for i, f in enumerate(kesme_bayrak) if f]
    return Sonuc(
        algoritma="tarjan_kopru_kesme",
        katman="ogretim",
        toplam_akis=len(kopruler),
        toplam_maliyet=len(kesme_dugumleri),
        taktik_fayda=-float(len(kopruler)),
        iz=iz,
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
            "kesme_sayisi": len(kesme_dugumleri),
            "kesme_dugumleri": kesme_dugumleri[:200],
        },
    )


def dijkstra_guvenilir_ogretim(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Negatif olmayan log-risk maliyeti c(e) = -ln(w_e) üzerinde en güvenilir yol (Dijkstra)."""
    n = cizge.dugum_sayisi
    s = int(cizge.kaynak if kaynak is None else kaynak)
    t = int(cizge.batan if hedef is None else hedef)
    adj = _komsuluk_risk(cizge)

    # Negatif kenar güvenlik kontrolü
    for u in range(n):
        for v, c in adj[u]:
            if c < -1e-12:
                raise ValueError(
                    f"Negatif log-risk kenarı ({u}, {v}, c={c:.6f}) saptandı! Dijkstra çalıştırılamaz."
                )

    uzaklik = [math.inf] * n
    onceki = [-1] * n
    uzaklik[s] = 0.0
    pq: List[Tuple[float, int]] = [(0.0, s)]
    yigin_ekleme = 1
    bayat = 0
    gevsetme = 0
    acilan = 0
    iz: List[Dict[str, Any]] = []
    iz_sinir = int(secenek.get("iz_sinir", 30))

    while pq:
        d, u = heapq.heappop(pq)
        if d > uzaklik[u] + 1e-12:
            bayat += 1
            continue
        acilan += 1
        if len(iz) < iz_sinir:
            iz.append({"olay": "ac", "dugum": u, "mesafe": round(d, 6)})
        if u == t:
            break
        for v, c in adj[u]:
            yeni_d = d + c
            if yeni_d + 1e-12 < uzaklik[v]:
                uzaklik[v] = yeni_d
                onceki[v] = u
                heapq.heappush(pq, (yeni_d, v))
                yigin_ekleme += 1
                gevsetme += 1

    yol: List[int] = []
    if math.isfinite(uzaklik[t]):
        cur = t
        while cur != -1:
            yol.append(cur)
            cur = onceki[cur]
        yol.reverse()

    guvenilirlik = math.exp(-uzaklik[t]) if math.isfinite(uzaklik[t]) else 0.0
    olcekli = int(round(uzaklik[t] * cizge.olcek_carpani)) if math.isfinite(uzaklik[t]) else -1
    return Sonuc(
        algoritma="dijkstra_guvenilir",
        katman="ogretim",
        toplam_akis=1 if yol else 0,
        toplam_maliyet=olcekli,
        taktik_fayda=float(guvenilirlik),
        yol=yol if yol else None,
        iz=iz,
        sayaclar={
            "kenar_gevsetme": gevsetme,
            "yigina_ekleme": yigin_ekleme,
            "bayat_kayit": bayat,
            "acilan_dugum": acilan,
            "artirici_yol_sayisi": 0,
        },
        ek={"yol_risk_maliyeti": float(uzaklik[t]) if math.isfinite(uzaklik[t]) else None, "carpimsal_guvenilirlik": float(guvenilirlik)},
    )


def en_genis_yol_ogretim(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Darboğaz bağ güvenilirliğini enbüyükleyen En Geniş Yol (Widest-Path)."""
    n = cizge.dugum_sayisi
    s = int(cizge.kaynak if kaynak is None else kaynak)
    t = int(cizge.batan if hedef is None else hedef)
    adj = _komsuluk_guvenilirlik(cizge, secenek.get("senaryo_verisi"))

    en_iyi = [0.0] * n
    onceki = [-1] * n
    en_iyi[s] = 1.0
    pq: List[Tuple[float, int]] = [(-1.0, s)]
    yigin_ekleme = 1
    bayat = 0
    gevsetme = 0
    acilan = 0

    while pq:
        neg_b, u = heapq.heappop(pq)
        b = -neg_b
        if b + 1e-12 < en_iyi[u]:
            bayat += 1
            continue
        acilan += 1
        if u == t:
            break
        for v, w in adj[u]:
            yeni_b = min(b, w)
            if yeni_b > en_iyi[v] + 1e-12:
                en_iyi[v] = yeni_b
                onceki[v] = u
                heapq.heappush(pq, (-yeni_b, v))
                yigin_ekleme += 1
                gevsetme += 1

    yol: List[int] = []
    if en_iyi[t] > 0.0:
        cur = t
        while cur != -1:
            yol.append(cur)
            cur = onceki[cur]
        yol.reverse()

    # Ayrıca bu yolun çarpımsal güvenilirliğini de hesapla (Dijkstra ile karşılaştırma için)
    carpim = 0.0
    if yol:
        kenar_w = {(u, v): w for u in range(n) for v, w in adj[u]}
        carpim = 1.0
        for i in range(len(yol) - 1):
            carpim *= kenar_w.get((yol[i], yol[i + 1]), 0.0)

    return Sonuc(
        algoritma="en_genis_yol",
        katman="ogretim",
        toplam_akis=1 if yol else 0,
        toplam_maliyet=int(round(-math.log(max(en_iyi[t], 1e-6)) * cizge.olcek_carpani)) if yol else -1,
        taktik_fayda=float(en_iyi[t]),
        yol=yol if yol else None,
        sayaclar={
            "kenar_gevsetme": gevsetme,
            "yigina_ekleme": yigin_ekleme,
            "bayat_kayit": bayat,
            "acilan_dugum": acilan,
            "artirici_yol_sayisi": 0,
        },
        ek={"darbogaz_guvenilirlik": float(en_iyi[t]), "carpimsal_guvenilirlik": float(carpim)},
    )


def _kruskal_mka(n: int, kenarlar: List[Tuple[int, int, float]]) -> List[Tuple[int, int, float]]:
    """Yol sıkıştırmalı + rütbe birleşimli DSU ile en düşük riskli (en güvenilir) MKA."""
    sirali = sorted(kenarlar, key=lambda e: (e[2], e[0], e[1]))
    ebeveyn = list(range(n))
    rutbe = [0] * n

    def _bul(x: int) -> int:
        while ebeveyn[x] != x:
            ebeveyn[x] = ebeveyn[ebeveyn[x]]
            x = ebeveyn[x]
        return x

    secilen: List[Tuple[int, int, float]] = []
    for u, v, c in sirali:
        ru, rv = _bul(u), _bul(v)
        if ru != rv:
            if rutbe[ru] < rutbe[rv]:
                ru, rv = rv, ru
            ebeveyn[rv] = ru
            if rutbe[ru] == rutbe[rv]:
                rutbe[ru] += 1
            secilen.append((u, v, c))
            if len(secilen) == n - 1:
                break
    return secilen


def _yonsuz_kenar_risk(cizge: CizgeCSR) -> List[Tuple[int, int, float]]:
    olcek = float(cizge.olcek_carpani)
    sonuc: List[Tuple[int, int, float]] = []
    for u in range(cizge.dugum_sayisi):
        for idx in range(int(cizge.ofs[u]), int(cizge.ofs[u + 1])):
            v = int(cizge.hedef[idx])
            if u < v:
                sonuc.append((u, v, float(cizge.maliyet[idx]) / olcek))
    return sonuc


def mka_iki_bagli_budama_ogretim(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """MKA (Kruskal-DSU) + köprü kapatan en düşük riskli yedek kenarlarla seyrek 2-bağlı budama."""
    n = cizge.dugum_sayisi
    kenarlar = _yonsuz_kenar_risk(cizge)
    mka = _kruskal_mka(n, kenarlar)
    mka_kume = {(min(u, v), max(u, v)) for u, v, _ in mka}
    kalan = [e for e in kenarlar if (min(e[0], e[1]), max(e[0], e[1])) not in mka_kume]

    secilen = list(mka)
    secilen_kume = set(mka_kume)

    # Köprüleri kapatmak için kalan kenarları en düşük riskten başlayarak ekle:
    # MKA ağacındaki (u, v) temel yolunu örten her yeni kenar o yoldaki kenarları 2-bağlı yapar.
    adj_mka: List[List[int]] = [[] for _ in range(n)]
    for u, v, _ in mka:
        adj_mka[u].append(v)
        adj_mka[v].append(u)

    ebeveyn = [-1] * n
    derinlik = [0] * n
    # Çoklu bileşen için DFS/BFS ağacı
    for kok in range(n):
        if ebeveyn[kok] != -1 or (derinlik[kok] != 0):
            continue
        ebeveyn[kok] = kok
        yigit = [kok]
        while yigit:
            u = yigit.pop()
            for v in adj_mka[u]:
                if ebeveyn[v] == -1:
                    ebeveyn[v] = u
                    derinlik[v] = derinlik[u] + 1
                    yigit.append(v)

    kapali_kopru: Set[Tuple[int, int]] = set()
    toplam_mka_kenar = len(mka)
    yedek_sayisi = 0
    for u, v, c in sorted(kalan, key=lambda e: (e[2], e[0], e[1])):
        if len(kapali_kopru) >= toplam_mka_kenar:
            break
        a, b = u, v
        yeni_kapanan: List[Tuple[int, int]] = []
        # LCA boyunca yukarı tırman (yalnız henüz kapanmamış kenar varsa ekle)
        while a != b and ebeveyn[a] != a or (a != b and ebeveyn[b] != b):
            if derinlik[a] >= derinlik[b]:
                if ebeveyn[a] == a:
                    break
                e_key = (min(a, ebeveyn[a]), max(a, ebeveyn[a]))
                if e_key not in kapali_kopru:
                    yeni_kapanan.append(e_key)
                a = ebeveyn[a]
            else:
                if ebeveyn[b] == b:
                    break
                e_key = (min(b, ebeveyn[b]), max(b, ebeveyn[b]))
                if e_key not in kapali_kopru:
                    yeni_kapanan.append(e_key)
                b = ebeveyn[b]
        if yeni_kapanan and (min(u, v), max(u, v)) not in secilen_kume:
            secilen.append((u, v, c))
            secilen_kume.add((min(u, v), max(u, v)))
            kapali_kopru.update(yeni_kapanan)
            yedek_sayisi += 1

    toplam_risk = sum(c for _, _, c in secilen)
    orijinal_m = len(kenarlar)
    return Sonuc(
        algoritma="mka_iki_bagli_budama",
        katman="ogretim",
        toplam_akis=len(secilen),
        toplam_maliyet=int(round(toplam_risk * cizge.olcek_carpani)),
        taktik_fayda=-float(toplam_risk),
        sayaclar={
            "kenar_gevsetme": yedek_sayisi,
            "yigina_ekleme": len(kenarlar),
            "bayat_kayit": 0,
            "acilan_dugum": n,
            "artirici_yol_sayisi": yedek_sayisi,
        },
        ek={
            "mka_kenar": len(mka),
            "yedek_kenar": yedek_sayisi,
            "budanmis_kenar": len(secilen),
            "orijinal_kenar": orijinal_m,
            "kalan_kopru_tahmini": max(0, len(mka) - len(kapali_kopru)),
            "mesaj_tasarruf_orani": float(orijinal_m / max(len(secilen), 1)),
            "toplam_risk": float(toplam_risk),
        },
    )


def kruskal_mka_ogretim(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Saf Kruskal (DSU) en küçük kapsayan ağaç — köprü oranı %100."""
    n = cizge.dugum_sayisi
    kenarlar = _yonsuz_kenar_risk(cizge)
    mka = _kruskal_mka(n, kenarlar)
    toplam = sum(c for _, _, c in mka)
    return Sonuc(
        algoritma="kruskal_mka",
        katman="ogretim",
        toplam_akis=len(mka),
        toplam_maliyet=int(round(toplam * cizge.olcek_carpani)),
        taktik_fayda=-float(toplam),
        sayaclar={
            "kenar_gevsetme": 0,
            "yigina_ekleme": len(kenarlar),
            "bayat_kayit": 0,
            "acilan_dugum": n,
            "artirici_yol_sayisi": 0,
        },
        ek={
            "mka_kenar": len(mka),
            "kalan_kopru_tahmini": len(mka),
            "orijinal_kenar": len(kenarlar),
            "mesaj_tasarruf_orani": float(len(kenarlar) / max(len(mka), 1)),
            "toplam_risk": float(toplam),
        },
    )


def dagitik_fiedler_ogretim(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Sıcak başlangıçlı (tohumlu) 1-atlamalı komşu mesajlaşmalı Fiedler (lambda_2) kestirimi."""
    n = cizge.dugum_sayisi
    adj = _komsuluk_guvenilirlik(cizge, secenek.get("senaryo_verisi"))
    tohum = int(secenek.get("tohum", 7))
    maks_iter = int(secenek.get("maks_iter", 250))

    if n <= 1:
        return Sonuc("dagitik_fiedler", "ogretim", 0, 0, 0.0, ek={"lambda2": 0.0, "mesaj_sayisi": 0})

    # Derece toplamı ve maksimum derece (Laplasyen L = D - W -> ters iterasyon yerine T = alpha*I - L)
    deg = np.array([sum(w for _, w in adj[u]) for u in range(n)], dtype=np.float64)
    d_max = float(deg.max()) if n > 0 else 0.0
    if d_max <= 1e-12:
        return Sonuc("dagitik_fiedler", "ogretim", 0, 0, 0.0, ek={"lambda2": 0.0, "mesaj_sayisi": 0})
    alpha = 2.0 * d_max + 1e-6

    rng = np.random.default_rng(tohum)
    x = rng.normal(size=n)
    x -= x.mean()
    norm = float(np.linalg.norm(x))
    if norm < 1e-12:
        x = np.arange(n, dtype=np.float64)
        x -= x.mean()
        norm = float(np.linalg.norm(x))
    x /= norm

    yonlu_kenar = sum(len(adj[u]) for u in range(n))
    mesaj = 0
    onceki_l2 = math.inf
    lambda2 = 0.0
    iterasyon = 0
    for it in range(1, maks_iter + 1):
        iterasyon = it
        y = np.zeros(n, dtype=np.float64)
        for u in range(n):
            lx = deg[u] * x[u] - sum(w * x[v] for v, w in adj[u])
            y[u] = alpha * x[u] - lx
        mesaj += yonlu_kenar
        y -= y.mean()
        ny = float(np.linalg.norm(y))
        if ny < 1e-12:
            lambda2 = 0.0
            break
        x = y / ny
        # Rayleigh bölümü: x^T L x
        rq = 0.0
        for u in range(n):
            lx = deg[u] * x[u] - sum(w * x[v] for v, w in adj[u])
            rq += x[u] * lx
        lambda2 = max(0.0, float(rq))
        if abs(lambda2 - onceki_l2) < 1e-6 and it >= 10:
            break
        onceki_l2 = lambda2

    return Sonuc(
        algoritma="dagitik_fiedler",
        katman="ogretim",
        toplam_akis=iterasyon,
        toplam_maliyet=int(round(lambda2 * cizge.olcek_carpani)),
        taktik_fayda=float(lambda2),
        sayaclar={
            "kenar_gevsetme": 0,
            "yigina_ekleme": 0,
            "bayat_kayit": 0,
            "acilan_dugum": n * iterasyon,
            "artirici_yol_sayisi": mesaj,
        },
        ek={"lambda2": float(lambda2), "iterasyon": iterasyon, "mesaj_sayisi": mesaj},
    )
