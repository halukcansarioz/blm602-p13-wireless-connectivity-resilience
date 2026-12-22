"""End-to-end RF link-budget conversion into a probability-weighted graph."""
from __future__ import annotations

import csv
import math
from dataclasses import dataclass
from pathlib import Path

from wireless_resilience.model import Edge, Graph
from .cost231 import cost231_hata_path_loss_db, link_success_probability, path_loss_with_walls_db


@dataclass(frozen=True, slots=True)
class RFLinkMeasurement:
    u: int
    v: int
    path_loss_db: float
    wall_loss_db: float
    total_loss_db: float
    rssi_dbm: float
    snr_db: float
    success_probability: float
    retained: bool


@dataclass(frozen=True, slots=True)
class RFGraphBuildResult:
    graph: Graph
    measurements: tuple[RFLinkMeasurement, ...]
    removed_edges: tuple[tuple[int, int], ...]


def _as_bool(value: str | None, default: bool) -> bool:
    if value is None or not value.strip():
        return default
    normalized = value.strip().lower()
    if normalized in {"1", "true", "yes", "y"}:
        return True
    if normalized in {"0", "false", "no", "n"}:
        return False
    raise ValueError(f"invalid boolean value: {value!r}")


def _wall_losses(value: str | None) -> list[float]:
    if value is None or not value.strip():
        return []
    # Use | as the list separator because comma is the CSV field separator.
    return [float(part.strip()) for part in value.split("|") if part.strip()]


def build_graph_from_rf_csv(
    path: str | Path,
    *,
    min_success_probability: float = 1e-6,
) -> RFGraphBuildResult:
    """Build a graph from physical RF parameters in a CSV file.

    Required columns:
      u,v,frequency_mhz,distance_km,base_station_height_m,mobile_height_m,
      tx_power_dbm

    Optional columns:
      tx_gain_dbi,rx_gain_dbi,noise_floor_dbm,required_snr_db,
      transition_width_db,metropolitan,large_city,wall_losses_db

    Wall losses are separated by '|', for example "6|8". The success
    probability uses the project's logistic scenario curve; it is not a
    calibrated modem packet-error model.
    """
    if not math.isfinite(min_success_probability) or not (0.0 <= min_success_probability < 1.0):
        raise ValueError("min_success_probability must be in [0, 1)")

    input_path = Path(path)
    measurements: list[RFLinkMeasurement] = []
    edges: list[Edge] = []
    removed: list[tuple[int, int]] = []
    max_node = -1
    required = {
        "u", "v", "frequency_mhz", "distance_km",
        "base_station_height_m", "mobile_height_m", "tx_power_dbm",
    }

    with input_path.open("r", newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            missing = sorted(required - set(reader.fieldnames or []))
            raise ValueError(f"RF CSV missing required columns: {missing}")

        seen: set[tuple[int, int]] = set()
        for line_number, row in enumerate(reader, start=2):
            try:
                u, v = int(row["u"]), int(row["v"])
                if u == v or min(u, v) < 0:
                    raise ValueError("edge endpoints must be distinct non-negative integers")
                pair = tuple(sorted((u, v)))
                if pair in seen:
                    raise ValueError(f"duplicate undirected edge {pair}")
                seen.add(pair)
                max_node = max(max_node, u, v)

                frequency = float(row["frequency_mhz"])
                distance = float(row["distance_km"])
                hb = float(row["base_station_height_m"])
                hm = float(row["mobile_height_m"])
                tx_power = float(row["tx_power_dbm"])
                tx_gain = float(row.get("tx_gain_dbi") or 0.0)
                rx_gain = float(row.get("rx_gain_dbi") or 0.0)
                noise = float(row.get("noise_floor_dbm") or -100.0)
                required_snr = float(row.get("required_snr_db") or 10.0)
                width = float(row.get("transition_width_db") or 2.0)
                metropolitan = _as_bool(row.get("metropolitan"), True)
                large_city = _as_bool(row.get("large_city"), False)
                walls = _wall_losses(row.get("wall_losses_db"))

                path_loss = cost231_hata_path_loss_db(
                    frequency, distance, hb, hm,
                    metropolitan=metropolitan, large_city=large_city,
                )
                wall_loss = sum(walls)
                total_loss = path_loss_with_walls_db(path_loss, walls)
                rssi = tx_power + tx_gain + rx_gain - total_loss
                snr = rssi - noise
                probability = link_success_probability(
                    tx_power_dbm=tx_power,
                    path_loss_db=path_loss,
                    wall_loss_db=wall_loss,
                    tx_gain_dbi=tx_gain,
                    rx_gain_dbi=rx_gain,
                    noise_floor_dbm=noise,
                    required_snr_db=required_snr,
                    transition_width_db=width,
                )
                if not math.isfinite(probability) or not (0.0 < probability <= 1.0):
                    raise ValueError("computed probability is outside (0, 1]")

                retained = probability >= min_success_probability
                measurements.append(RFLinkMeasurement(
                    u=u, v=v, path_loss_db=path_loss, wall_loss_db=wall_loss,
                    total_loss_db=total_loss, rssi_dbm=rssi, snr_db=snr,
                    success_probability=probability, retained=retained,
                ))
                if retained:
                    edges.append(Edge(u, v, probability))
                else:
                    removed.append(pair)
            except (TypeError, ValueError, OverflowError) as exc:
                raise ValueError(f"invalid RF CSV row {line_number}: {exc}") from exc

    if max_node < 0:
        raise ValueError("RF CSV contains no link rows")

    return RFGraphBuildResult(
        graph=Graph(max_node + 1, edges),
        measurements=tuple(measurements),
        removed_edges=tuple(sorted(removed)),
    )
