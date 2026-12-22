"""COST231 çok-duvarlı yayılım ve Log-Normal Gölgeleme (LNSM) kablosuz kanal modeli."""

from __future__ import annotations

import math
from typing import Dict, List, Tuple

import numpy as np

# MSI research_2026 (00c_msi_gulsum_taban_ozeti.json) varsayılan parametreleri
VARSAYILAN_KANAL: Dict[str, float] = {
    "tx_power_dbm": -59.0,
    "d_ref": 1.0,
    "n_los": 2.0,
    "n_nlos": 3.3,
    "shadowing_std_los": 3.0,
    "shadowing_std_nlos": 5.0,
    "rssi_min_dbm": -100.0,
    "wall_loss_per_meter_db": 6.5,
    "wall_entry_loss_db": 3.5,
    "sigmoid_wall_midpoint": 0.75,
    "sigmoid_slope": 3.0,
    "d_full_m": 5.0,
    "d_max_m": 15.0,
    "nlos_penalty": 0.55,
    "rssi_esik_dbm": -95.0,
}


def rssi_hesapla_dbm(
    mesafe_m: float,
    duvar_sayisi: int,
    duvar_kalinlik_m: float,
    golge_db: float = 0.0,
    param: Dict[str, float] = VARSAYILAN_KANAL,
) -> float:
    """COST231 çok-duvarlı RSSI değerini [dBm] cinsinden döndürür."""
    d = max(float(mesafe_m), float(param["d_ref"]))
    n_yol = param["n_nlos"] if duvar_sayisi > 0 else param["n_los"]
    yol_kaybi = 10.0 * n_yol * math.log10(d / param["d_ref"])
    duvar_kaybi = (
        duvar_sayisi * param["wall_entry_loss_db"]
        + duvar_kalinlik_m * param["wall_loss_per_meter_db"]
    )
    return float(param["tx_power_dbm"] - yol_kaybi - duvar_kaybi + golge_db)


def bag_guvenilirligi(
    rssi_dbm: float,
    mesafe_m: float,
    duvar_sayisi: int,
    param: Dict[str, float] = VARSAYILAN_KANAL,
) -> float:
    """Sürekli sigmoid + NLOS ceza ağırlığı ile w_bag in (0, 1] üretir."""
    d_full = param["d_full_m"]
    d_max = param["d_max_m"]
    if mesafe_m <= d_full:
        mesafe_skoru = 1.0
    elif mesafe_m >= d_max:
        mesafe_skoru = 0.05
    else:
        oran = (mesafe_m - d_full) / max(d_max - d_full, 1e-9)
        mesafe_skoru = 1.0 - 0.90 * oran

    # RSSI tabanlı sürekli sigmoid geçiş
    x = (rssi_dbm - param["rssi_esik_dbm"]) / 4.5
    x = max(-30.0, min(30.0, x))
    sig = 1.0 / (1.0 + math.exp(-x))

    # NLOS duvar sönümlemesi (yumuşak ceza)
    if duvar_sayisi > 0:
        wall_sig = 1.0 / (
            1.0
            + math.exp(
                param["sigmoid_slope"]
                * (duvar_sayisi - param["sigmoid_wall_midpoint"])
            )
        )
        nlos_carpan = param["nlos_penalty"] + (1.0 - param["nlos_penalty"]) * wall_sig
    else:
        nlos_carpan = 1.0

    w = sig * mesafe_skoru * nlos_carpan
    return float(max(1e-4, min(1.0, w)))


def log_risk_maliyeti(w_bag: float, eps: float = 1e-6) -> float:
    """Çarpımsal güvenilirlik -> negatif olmayan toplamsal log maliyet."""
    if w_bag > 1.0 + 1e-12:
        raise ValueError(
            f"Geçersiz bağ güvenilirliği w_bag={w_bag:.6f} > 1.0 (negatif log maliyet üretir)."
        )
    return float(-math.log(max(float(w_bag), eps)))


def duvar_kesisim_sayisi(
    p1: Tuple[float, float],
    p2: Tuple[float, float],
    duvarlar: List[Tuple[float, float, float, float]],
) -> int:
    """İki nokta arasındaki doğru parçasının kaç duvar segmentini kestiğini hesaplar."""
    x1, y1 = p1
    x2, y2 = p2

    def _yon(ax: float, ay: float, bx: float, by: float, cx: float, cy: float) -> float:
        return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)

    sayac = 0
    for wx1, wy1, wx2, wy2 in duvarlar:
        o1 = _yon(x1, y1, x2, y2, wx1, wy1)
        o2 = _yon(x1, y1, x2, y2, wx2, wy2)
        o3 = _yon(wx1, wy1, wx2, wy2, x1, y1)
        o4 = _yon(wx1, wy1, wx2, wy2, x2, y2)
        if (o1 * o2 < 0.0) and (o3 * o4 < 0.0):
            sayac += 1
    return sayac


def golge_ornekleri(
    rng: np.random.Generator,
    duvar_sayisi: int,
    param: Dict[str, float] = VARSAYILAN_KANAL,
) -> float:
    sigma = param["shadowing_std_nlos"] if duvar_sayisi > 0 else param["shadowing_std_los"]
    return float(rng.normal(0.0, sigma))
