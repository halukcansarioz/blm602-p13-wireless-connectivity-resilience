"""COST231-Hata outdoor path loss plus an explicitly separate wall-loss term."""
from __future__ import annotations
import math
from collections.abc import Iterable

def cost231_hata_path_loss_db(
    frequency_mhz: float, distance_km: float, base_station_height_m: float,
    mobile_height_m: float, *, metropolitan: bool = True, large_city: bool = False
) -> float:
    """Median urban path loss in dB; nominal range f=1500..2000 MHz,
    d=1..20 km, hb=30..200 m, hm=1..10 m.
    """
    f, d, hb, hm = map(float, (
        frequency_mhz, distance_km, base_station_height_m, mobile_height_m
    ))
    if not (1500 <= f <= 2000):
        raise ValueError("COST231-Hata frequency must be in [1500, 2000] MHz")
    if not (1 <= d <= 20):
        raise ValueError("COST231-Hata distance must be in [1, 20] km")
    if not (30 <= hb <= 200):
        raise ValueError("base-station height must be in [30, 200] m")
    if not (1 <= hm <= 10):
        raise ValueError("mobile height must be in [1, 10] m")
    log_f, log_hb = math.log10(f), math.log10(hb)
    if large_city:
        a_hm = 3.2 * (math.log10(11.75 * hm) ** 2) - 4.97
    else:
        a_hm = (1.1 * log_f - 0.7) * hm - (1.56 * log_f - 0.8)
    c_m = 3.0 if metropolitan else 0.0
    return (46.3 + 33.9 * log_f - 13.82 * log_hb - a_hm
            + (44.9 - 6.55 * log_hb) * math.log10(d) + c_m)

def path_loss_with_walls_db(outdoor_path_loss_db: float,
                            wall_losses_db: Iterable[float]) -> float:
    """Add user-supplied wall penetration losses to an outdoor estimate."""
    losses = [float(value) for value in wall_losses_db]
    if any(not math.isfinite(x) or x < 0 for x in losses):
        raise ValueError("wall losses must be finite and non-negative")
    return float(outdoor_path_loss_db) + sum(losses)

def link_success_probability(
    *, tx_power_dbm: float, path_loss_db: float, wall_loss_db: float = 0.0,
    tx_gain_dbi: float = 0.0, rx_gain_dbi: float = 0.0,
    noise_floor_dbm: float = -100.0, required_snr_db: float = 10.0,
    transition_width_db: float = 2.0
) -> float:
    """Logistic SNR-to-success mapping; calibrate with radio measurements."""
    if transition_width_db <= 0:
        raise ValueError("transition_width_db must be positive")
    rssi = tx_power_dbm + tx_gain_dbi + rx_gain_dbi - path_loss_db - wall_loss_db
    snr = rssi - noise_floor_dbm
    z = max(-60.0, min(60.0, (snr - required_snr_db) / transition_width_db))
    return 1.0 / (1.0 + math.exp(-z))
