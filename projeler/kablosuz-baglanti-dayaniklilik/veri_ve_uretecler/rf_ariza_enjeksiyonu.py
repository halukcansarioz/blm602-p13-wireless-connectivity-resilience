"""RF arıza enjeksiyonu: duvar NLOS sıçraması, bölgesel karıştırma ve kalibrasyon hatası."""

from __future__ import annotations

import math
from typing import Any, Dict, List, Tuple

import numpy as np


def duvar_nlos_sicramasi_uygula(
    kenarlar: List[Tuple[int, int, float, float]],
    konumlar: np.ndarray,
    kayip_carpan: float = 0.22,
    bant_x_oran: Tuple[float, float] = (0.45, 0.55),
) -> Tuple[List[Tuple[int, int, float, float]], int]:
    """Orta koridoru kesen kenarlara +20 dB eşdeğer ani NLOS zayıflaması uygular."""
    xmin, xmax = float(konumlar[:, 0].min()), float(konumlar[:, 0].max())
    gen = max(xmax - xmin, 1e-6)
    x_sol = xmin + bant_x_oran[0] * gen
    x_sag = xmin + bant_x_oran[1] * gen
    yeni: List[Tuple[int, int, float, float]] = []
    etkilenen = 0
    for u, v, w_bag, c_risk in kenarlar:
        xu, xv = float(konumlar[u, 0]), float(konumlar[v, 0])
        if (xu <= x_sag and xv >= x_sol) or (xv <= x_sag and xu >= x_sol):
            yeni_w = max(1e-4, w_bag * kayip_carpan)
            yeni.append((u, v, yeni_w, -math.log(yeni_w)))
            etkilenen += 1
        else:
            yeni.append((u, v, w_bag, c_risk))
    return yeni, etkilenen


def bolgesel_karistirma_uygula(
    dugum_sayisi: int,
    kenarlar: List[Tuple[int, int, float, float]],
    konumlar: np.ndarray,
    merkez: Tuple[float, float],
    yaricap: float,
) -> Tuple[List[Tuple[int, int, float, float]], List[int]]:
    """Karıştırma (jamming) dairesi içindeki bağlantıları düşürür."""
    mx, my = merkez
    r2 = yaricap * yaricap
    etkilenen_dugumler = [
        i
        for i in range(dugum_sayisi)
        if (float(konumlar[i, 0]) - mx) ** 2 + (float(konumlar[i, 1]) - my) ** 2 <= r2
    ]
    kume = set(etkilenen_dugumler)
    kalan = [(u, v, w, c) for (u, v, w, c) in kenarlar if u not in kume and v not in kume]
    return kalan, etkilenen_dugumler


def negatif_log_kalibrasyon_hatasi(
    kenarlar: List[Tuple[int, int, float, float]],
    bozuk_kenar_indisi: int = 0,
    hatali_w: float = 1.35,
) -> List[Tuple[int, int, float, float]]:
    """Kalibrasyon hatası simülasyonu: w > 1 => c = -ln(w) < 0 üretir."""
    yeni = list(kenarlar)
    if 0 <= bozuk_kenar_indisi < len(yeni):
        u, v, _, _ = yeni[bozuk_kenar_indisi]
        yeni[bozuk_kenar_indisi] = (u, v, hatali_w, -math.log(hatali_w))
    return yeni


def rastgele_kenar_ariza(
    kenarlar: List[Tuple[int, int, float, float]],
    oran: float,
    tohum: int = 42,
) -> Tuple[List[Tuple[int, int, float, float]], Dict[str, Any]]:
    """Belirtilen oranda kenarı rastgele düşürerek kopma direncini sınar."""
    rng = np.random.default_rng(tohum)
    m = len(kenarlar)
    if m == 0:
        return [], {"dusen": 0, "toplam": 0}
    maske = rng.random(m) >= max(0.0, min(1.0, oran))
    kalan = [e for e, ok in zip(kenarlar, maske) if ok]
    return kalan, {"dusen": m - len(kalan), "toplam": m}
