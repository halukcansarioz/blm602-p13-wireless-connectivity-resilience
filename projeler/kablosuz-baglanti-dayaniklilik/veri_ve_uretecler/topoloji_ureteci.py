"""Tohumlu deterministik RF topoloji üreteci (B0–B3 + B4 bellek duvarı)."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Tuple

import numpy as np

from ortak.cizge import agirlikli_csr_kur
from .kanal_cost231 import (
    VARSAYILAN_KANAL,
    bag_guvenilirligi,
    duvar_kesisim_sayisi,
    golge_ornekleri,
    log_risk_maliyeti,
    rssi_hesapla_dbm,
)
from .rf_ariza_enjeksiyonu import (
    bolgesel_karistirma_uygula,
    duvar_nlos_sicramasi_uygula,
    negatif_log_kalibrasyon_hatasi,
)


def _cok_odali_duvarlar(genislik: float, yukseklik: float) -> List[Tuple[float, float, float, float]]:
    """Çok odalı bina içi engel segmentleri (kapı açıklıklı)."""
    return [
        (genislik * 0.50, 0.0, genislik * 0.50, yukseklik * 0.38),
        (genislik * 0.50, yukseklik * 0.55, genislik * 0.50, yukseklik),
        (0.0, yukseklik * 0.50, genislik * 0.32, yukseklik * 0.50),
        (genislik * 0.68, yukseklik * 0.50, genislik, yukseklik * 0.50),
    ]


def _b0_el_izi() -> Dict[str, Any]:
    """B0: 10 düğümlü, 1 köprü ve 1 kesme düğümü içeren kontrollü topoloji."""
    konumlar = np.array(
        [
            [0.0, 2.0], [2.5, 0.5], [2.5, 3.5], [5.0, 2.0],  # Küme A (0-3)
            [8.5, 2.0],                                        # Köprü ucu (3-4)
            [11.0, 0.5], [11.0, 3.5], [13.5, 2.0],            # Küme B (4-7)
            [16.0, 0.8], [16.0, 3.2],                         # Küme C (7 kesme düğümü)
        ],
        dtype=np.float64,
    )
    # (u, v, w_bag)
    ham = [
        (0, 1, 0.92), (0, 2, 0.88), (1, 2, 0.85), (1, 3, 0.90), (2, 3, 0.86),
        (3, 4, 0.62),  # Köprü (bridge)
        (4, 5, 0.89), (4, 6, 0.87), (5, 6, 0.82), (5, 7, 0.91), (6, 7, 0.88),
        (7, 8, 0.84), (7, 9, 0.83), (8, 9, 0.80),
    ]
    kenarlar = [(u, v, w, log_risk_maliyeti(w)) for u, v, w in ham]
    cizge = agirlikli_csr_kur(
        dugum_sayisi=10,
        kenarlar=[(u, v, c) for u, v, _, c in kenarlar],
        yonlu=False,
        kaynak=0,
        batan=9,
        etiketler=[f"R{i}" for i in range(10)],
        meta={"olcek": "B0", "beklenen_kopru": [[3, 4]], "beklenen_kesme": [3, 4, 7]},
    )
    return {
        "cizge": cizge,
        "senaryo_verisi": {
            "dugum_sayisi": 10,
            "konumlar": konumlar,
            "kenarlar": kenarlar,
            "duvarlar": [],
            "olcek": "B0",
        },
        "meta": {"olcek": "B0", "aciklama": "10 düğümlü köprülü RF el izi çizgesi"},
    }


def _negatif_log_tuzak() -> Dict[str, Any]:
    """Dijkstra'yı sessizce bozan w_bag > 1 negatif log maliyet karşı-örneği."""
    # 0->1->3 gerçek en kısa: 0.5 + 0.5 = 1.0, ancak 0->2 (2.0) -> 3 (-1.5) = 0.5!
    ham_kenarlar = [
        (0, 1, math.exp(-0.5), 0.5),
        (1, 3, math.exp(-0.5), 0.5),
        (0, 2, math.exp(-2.0), 2.0),
    ]
    # 2->3 için hatalı w=exp(1.5) > 1 => c = -1.5 < 0
    bozuk = ham_kenarlar + [(2, 3, math.exp(1.5), -1.5)]
    cizge = agirlikli_csr_kur(
        dugum_sayisi=4,
        kenarlar=[(u, v, c) for u, v, _, c in bozuk],
        yonlu=False,
        kaynak=0,
        batan=3,
        etiketler=["R0", "R1", "R2", "R3"],
        meta={"olcek": "B0_negatif_log_tuzak"},
    )
    return {
        "cizge": cizge,
        "senaryo_verisi": {
            "dugum_sayisi": 4,
            "konumlar": np.array([[0, 0], [1, 1], [1, -1], [2, 0]], dtype=np.float64),
            "kenarlar": bozuk,
            "duvarlar": [],
            "olcek": "B0_negatif_log_tuzak",
            "kalibrasyon_hatali": True,
        },
        "meta": {"olcek": "B0_negatif_log_tuzak"},
    }


def _uzamsal_rf_topoloji(
    dugum_sayisi: int,
    tohum: int = 42,
    olcek_adi: str = "B1",
    ariza: str = "yok",
    hedef_yaricap: float = 14.0,
) -> Dict[str, Any]:
    rng = np.random.default_rng(tohum)
    if olcek_adi == "B1":
        alan_g, alan_y = 44.0, 56.0
        duvarlar = _cok_odali_duvarlar(alan_g, alan_y)
        r_max = 15.0
    elif olcek_adi == "B2":
        alan_g, alan_y = 140.0, 140.0
        duvarlar = _cok_odali_duvarlar(alan_g, alan_y)
        r_max = 17.5
    else:
        # B3 yoğun sürü / kampüs: ölçeklenmiş ızgara hücreli hızlı eşleştirme
        alan_g = alan_y = math.sqrt(dugum_sayisi) * 7.2
        duvarlar = []
        r_max = hedef_yaricap

    konumlar = np.column_stack(
        [rng.uniform(0.0, alan_g, size=dugum_sayisi), rng.uniform(0.0, alan_y, size=dugum_sayisi)]
    )

    # Uzamsal ızgara (O(n) ortalama komşuluk bulma — B3'te hızlı)
    hucre = max(r_max, 1.0)
    kovalar: Dict[Tuple[int, int], List[int]] = {}
    for i in range(dugum_sayisi):
        gx, gy = int(konumlar[i, 0] // hucre), int(konumlar[i, 1] // hucre)
        kovalar.setdefault((gx, gy), []).append(i)

    kenarlar: List[Tuple[int, int, float, float]] = []
    gorulen = set()
    r2_max = r_max * r_max
    for (gx, gy), liste in kovalar.items():
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                komsu = kovalar.get((gx + dx, gy + dy))
                if not komsu:
                    continue
                for u in liste:
                    xu, yu = float(konumlar[u, 0]), float(konumlar[u, 1])
                    for v in komsu:
                        if v <= u:
                            continue
                        d2 = (float(konumlar[v, 0]) - xu) ** 2 + (float(konumlar[v, 1]) - yu) ** 2
                        if d2 > r2_max:
                            continue
                        if (u, v) in gorulen:
                            continue
                        gorulen.add((u, v))
                        d = math.sqrt(d2)
                        duvar = (
                            duvar_kesisim_sayisi((xu, yu), (float(konumlar[v, 0]), float(konumlar[v, 1])), duvarlar)
                            if duvarlar
                            else 0
                        )
                        golge = golge_ornekleri(rng, duvar) if olcek_adi in ("B1", "B2") else 0.0
                        rssi = rssi_hesapla_dbm(d, duvar, duvar * 0.25, golge)
                        if rssi >= VARSAYILAN_KANAL["rssi_min_dbm"] - 6.0 or olcek_adi == "B3":
                            w = bag_guvenilirligi(rssi, d, duvar)
                            kenarlar.append((u, v, w, log_risk_maliyeti(w)))

    # Bağlantılılığı garanti etmek için hafif köprü bağlantıları ekle
    ebeveyn = list(range(dugum_sayisi))

    def _bul(x: int) -> int:
        while ebeveyn[x] != x:
            ebeveyn[x] = ebeveyn[ebeveyn[x]]
            x = ebeveyn[x]
        return x

    for u, v, _, _ in kenarlar:
        ru, rv = _bul(u), _bul(v)
        if ru != rv:
            ebeveyn[ru] = rv

    temsilciler: Dict[int, int] = {}
    for i in range(dugum_sayisi):
        temsilciler.setdefault(_bul(i), i)
    rep_list = list(temsilciler.values())
    if len(rep_list) > 1:
        # En yakın temsilci çiftine zayıf röle bağı
        for idx in range(len(rep_list) - 1):
            u, v = rep_list[idx], rep_list[idx + 1]
            d = float(np.linalg.norm(konumlar[u] - konumlar[v]))
            w = max(0.05, min(0.75, math.exp(-d / (r_max * 2.5))))
            kenarlar.append((min(u, v), max(u, v), w, log_risk_maliyeti(w)))

    ariza_meta: Dict[str, Any] = {"ariza": ariza}
    if ariza == "duvar_nlos":
        kenarlar, etkilenen = duvar_nlos_sicramasi_uygula(kenarlar, konumlar)
        ariza_meta["etkilenen_kenar"] = etkilenen
    elif ariza == "jamming":
        kenarlar, dusen = bolgesel_karistirma_uygula(
            dugum_sayisi, kenarlar, konumlar, (alan_g * 0.5, alan_y * 0.5), alan_g * 0.14
        )
        ariza_meta["etkilenen_dugum"] = len(dusen)
    elif ariza == "negatif_log":
        kenarlar = negatif_log_kalibrasyon_hatasi(kenarlar, 0, 1.35)
        ariza_meta["kalibrasyon_hatali"] = True

    cizge = agirlikli_csr_kur(
        dugum_sayisi=dugum_sayisi,
        kenarlar=[(u, v, c) for u, v, _, c in kenarlar],
        yonlu=False,
        kaynak=0,
        batan=dugum_sayisi - 1,
        meta={"olcek": olcek_adi, **ariza_meta},
    )
    return {
        "cizge": cizge,
        "senaryo_verisi": {
            "dugum_sayisi": dugum_sayisi,
            "konumlar": konumlar,
            "kenarlar": kenarlar,
            "duvarlar": duvarlar,
            "olcek": olcek_adi,
            "ariza_meta": ariza_meta,
        },
        "meta": {"olcek": olcek_adi, "tohum": tohum, **ariza_meta},
    }


def _derin_zincir_ureti(n: int = 2500) -> Dict[str, Any]:
    """Özyinelemeli Tarjan DFS'yi taşıracak derin koridor/zincir çizgesi."""
    kenarlar = [(i, i + 1, 0.85, log_risk_maliyeti(0.85)) for i in range(n - 1)]
    konumlar = np.column_stack([np.arange(n, dtype=np.float64), np.zeros(n, dtype=np.float64)])
    cizge = agirlikli_csr_kur(
        dugum_sayisi=n,
        kenarlar=[(u, v, c) for u, v, _, c in kenarlar],
        yonlu=False,
        kaynak=0,
        batan=n - 1,
        meta={"olcek": f"zincir_{n}"},
    )
    return {
        "cizge": cizge,
        "senaryo_verisi": {
            "dugum_sayisi": n,
            "konumlar": konumlar,
            "kenarlar": kenarlar,
            "duvarlar": [],
            "olcek": f"zincir_{n}",
        },
        "meta": {"olcek": f"zincir_{n}", "derinlik": n - 1},
    }


def senaryo_uret(senaryo: Dict[str, Any]) -> Dict[str, Any]:
    """YAML senaryo tanımını deterministik topoloji paketine çevirir."""
    tur = str(senaryo.get("tur", "b0"))
    tohum = int(senaryo.get("tohum", 42))
    ariza = str(senaryo.get("ariza", "yok"))
    if tur == "b0":
        return _b0_el_izi()
    if tur == "negatif_log_tuzak":
        return _negatif_log_tuzak()
    if tur == "derin_zincir":
        return _derin_zincir_ureti(int(senaryo.get("dugum_sayisi", 2500)))
    if tur == "b1":
        return _uzamsal_rf_topoloji(int(senaryo.get("dugum_sayisi", 60)), tohum, "B1", ariza)
    if tur == "b2":
        return _uzamsal_rf_topoloji(int(senaryo.get("dugum_sayisi", 500)), tohum, "B2", ariza)
    if tur == "b3":
        return _uzamsal_rf_topoloji(
            int(senaryo.get("dugum_sayisi", 2500)), tohum, "B3", ariza, hedef_yaricap=12.0
        )
    if tur == "uc_dugum_spektral":
        kenarlar = [(0, 1, 0.90, log_risk_maliyeti(0.90)), (1, 2, 0.45, log_risk_maliyeti(0.45))]
        cizge = agirlikli_csr_kur(
            dugum_sayisi=3,
            kenarlar=[(u, v, c) for u, v, _, c in kenarlar],
            yonlu=False,
            kaynak=0,
            batan=2,
            meta={"olcek": "N3_spektral"},
        )
        return {
            "cizge": cizge,
            "senaryo_verisi": {
                "dugum_sayisi": 3,
                "konumlar": np.array([[0, 0], [2, 0], [4, 0]], dtype=np.float64),
                "kenarlar": kenarlar,
                "duvarlar": [],
                "olcek": "N3_spektral",
            },
            "meta": {"olcek": "N3_spektral"},
        }
    raise ValueError(f"Bilinmeyen senaryo türü: {tur}")


def b4_bellek_butcesi_hesapla(dugum_sayisi: int = 1_000_000, ort_derece: int = 10) -> Dict[str, Any]:
    """B4 ölçeği için teorik CSR bellek duvarı hesabı [bayt / GiB]."""
    m = dugum_sayisi * ort_derece // 2
    indptr = 4 * (dugum_sayisi + 1)
    indices = 4 * (2 * m)
    weights = 8 * (2 * m)
    tarjan_aux = dugum_sayisi * (4 + 4 + 4 + 1)  # disc, low, parent, visited
    yogun_matris = dugum_sayisi * dugum_sayisi * 8
    toplam = indptr + indices + weights + tarjan_aux
    return {
        "dugum_sayisi": dugum_sayisi,
        "kenar_sayisi": m,
        "csr_indptr_bayt": indptr,
        "csr_indices_bayt": indices,
        "csr_weights_bayt": weights,
        "tarjan_yardimci_bayt": tarjan_aux,
        "toplam_csr_gb": toplam / (1024**3),
        "yogun_matris_gb": yogun_matris / (1024**3),
        "tasarruf_kati": yogun_matris / max(toplam, 1),
    }
