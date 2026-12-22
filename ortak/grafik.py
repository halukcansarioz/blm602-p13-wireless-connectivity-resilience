"""Deney JSON sonuçlarından alt yazılı standart grafik üretimi."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Union

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def _json_oku(veri_veya_yol: Union[Dict[str, Any], str, Path]) -> Dict[str, Any]:
    if isinstance(veri_veya_yol, dict):
        return veri_veya_yol
    return json.loads(Path(veri_veya_yol).read_text(encoding="utf-8"))


def _alt_yazi_ekle(fig: plt.Figure, alt_yazi: str) -> None:
    fig.text(
        0.5,
        0.01,
        alt_yazi,
        ha="center",
        va="bottom",
        fontsize=8,
        color="#444444",
    )


def olcek_merdiveni_ciz(
    sonuc_json: Union[Dict[str, Any], str, Path],
    cikti_png: Union[str, Path],
    alt_yazi: str,
) -> Path:
    """Log-log ölçek merdiveni (kenar sayısı -> medyan süre ve bellek) grafiği."""
    veri = _json_oku(sonuc_json)
    gruplar: Dict[str, list] = {}
    for s in veri["satirlar"]:
        if s["durum"] != "tamam":
            continue
        gruplar.setdefault(s["algoritma"], []).append(
            (s["kenar_sayisi"], s["olcum"]["medyan_ms"], s["bellek_hesabi"]["toplam_muhendislik_bayt"] / (1024 * 1024))
        )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.4))
    for alg, noktalar in sorted(gruplar.items()):
        noktalar.sort(key=lambda x: x[0])
        xs = [p[0] for p in noktalar]
        ys_ms = [max(p[1], 1e-4) for p in noktalar]
        ys_mb = [max(p[2], 1e-4) for p in noktalar]
        ax1.plot(xs, ys_ms, marker="o", label=alg)
        ax2.plot(xs, ys_mb, marker="s", label=alg)

    ax1.set_xscale("log")
    ax1.set_yscale("log")
    ax1.set_xlabel("Kenar sayısı (m)")
    ax1.set_ylabel("Medyan süre (ms)")
    ax1.set_title("Ölçek merdiveni — süre")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend(fontsize=8)

    ax2.set_xscale("log")
    ax2.set_yscale("log")
    ax2.set_xlabel("Kenar sayısı (m)")
    ax2.set_ylabel("CSR + yardımcı bellek (MB)")
    ax2.set_title("Ölçek merdiveni — bellek bütçesi")
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend(fontsize=8)

    fig.tight_layout(rect=(0, 0.05, 1, 1))
    _alt_yazi_ekle(fig, alt_yazi)
    hedef = Path(cikti_png)
    hedef.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(hedef, dpi=150)
    plt.close(fig)
    return hedef


def rakip_karsilastir_ciz(
    sonuc_json: Union[Dict[str, Any], str, Path],
    cikti_png: Union[str, Path],
    alt_yazi: str,
) -> Path:
    """Tek senaryoda veya ortalamada rakip algoritmaların süre ve fayda kıyası."""
    veri = _json_oku(sonuc_json)
    tamamlar = [s for s in veri["satirlar"] if s["durum"] == "tamam"]
    senaryo_ad = tamamlar[0]["senaryo"] if tamamlar else ""
    secili = [s for s in tamamlar if s["senaryo"] == senaryo_ad]

    adlar = [s["algoritma"] for s in secili]
    sureler = [s["olcum"]["medyan_ms"] for s in secili]
    faydalar = [s["sonuc"].get("ek", {}).get("gercek_j_nl", s["sonuc"]["taktik_fayda"]) for s in secili]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))
    ax1.bar(adlar, sureler, color="#2E6F95")
    ax1.set_ylabel("Medyan süre (ms)")
    ax1.set_title(f"Süre kıyası ({senaryo_ad})")
    ax1.tick_params(axis="x", rotation=20)
    ax1.grid(axis="y", alpha=0.3)

    ax2.bar(adlar, faydalar, color="#3A7D44")
    ax2.set_ylabel("Gerçek / vekil taktik fayda")
    ax2.set_title(f"Kalite kıyası ({senaryo_ad})")
    ax2.tick_params(axis="x", rotation=20)
    ax2.grid(axis="y", alpha=0.3)

    fig.tight_layout(rect=(0, 0.05, 1, 1))
    _alt_yazi_ekle(fig, alt_yazi)
    hedef = Path(cikti_png)
    hedef.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(hedef, dpi=150)
    plt.close(fig)
    return hedef


def ablasyon_ciz(
    sonuc_json: Union[Dict[str, Any], str, Path],
    cikti_png: Union[str, Path],
    alt_yazi: str,
) -> Path:
    """Varsayım kırma / sapma deneyinde algoritmaların ürettiği maliyet veya hata durumu."""
    veri = _json_oku(sonuc_json)
    etiketler = []
    degerler = []
    renkler = []
    for s in veri["satirlar"]:
        etiketler.append(f"{s['senaryo']}\n{s['algoritma']}")
        if s["durum"] == "tamam":
            degerler.append(s["sonuc"].get("sayaclar", {}).get("kenar_gevsetme", 0))
            renkler.append("#2E6F95")
        else:
            degerler.append(0)
            renkler.append("#B23A48")

    fig, ax = plt.subplots(figsize=(10.5, 4.4))
    ax.bar(etiketler, degerler, color=renkler)
    ax.set_ylabel("Kenar gevşetme sayısı (kırmızı = hata yakalandı)")
    ax.set_title(f"Varsayım kırma ve hata gözlemi — {veri['deney_adi']}")
    ax.tick_params(axis="x", rotation=25, labelsize=8)
    ax.grid(axis="y", alpha=0.3)

    fig.tight_layout(rect=(0, 0.05, 1, 1))
    _alt_yazi_ekle(fig, alt_yazi)
    hedef = Path(cikti_png)
    hedef.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(hedef, dpi=150)
    plt.close(fig)
    return hedef
