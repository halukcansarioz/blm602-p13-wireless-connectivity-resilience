"""P13 kablosuz-baglanti-dayaniklilik kanonik çözücü kaydı."""

from __future__ import annotations

from typing import Any, Callable, Dict, Optional

from ortak.cizge import CizgeCSR, Sonuc
from ortak.harici_yurutucu import harici_coz
from .kutuphane import (
    dijkstra_guvenilir_nx,
    kruskal_mka_nx,
    merkezi_fiedler_scipy,
    tarjan_kopru_kesme_nx,
)
from .muhendislik_csr import dijkstra_guvenilir_csr, tarjan_kopru_kesme_csr
from .ogretim import (
    dagitik_fiedler_ogretim,
    dijkstra_guvenilir_ogretim,
    en_genis_yol_ogretim,
    kruskal_mka_ogretim,
    mka_iki_bagli_budama_ogretim,
    tarjan_kopru_kesme_ogretim,
)

COZUCU_KAYIT: Dict[str, Callable[..., Sonuc]] = {
    "tarjan_kopru_kesme": tarjan_kopru_kesme_ogretim,
    "tarjan_kopru_kesme_csr": tarjan_kopru_kesme_csr,
    "tarjan_kopru_kesme_nx": tarjan_kopru_kesme_nx,
    "dijkstra_guvenilir": dijkstra_guvenilir_ogretim,
    "dijkstra_guvenilir_csr": dijkstra_guvenilir_csr,
    "dijkstra_guvenilir_nx": dijkstra_guvenilir_nx,
    "en_genis_yol": en_genis_yol_ogretim,
    "kruskal_mka": kruskal_mka_ogretim,
    "kruskal_mka_nx": kruskal_mka_nx,
    "mka_iki_bagli_budama": mka_iki_bagli_budama_ogretim,
    "dagitik_fiedler": dagitik_fiedler_ogretim,
    "merkezi_fiedler_scipy": merkezi_fiedler_scipy,
}


def coz(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    cozucu: str = "tarjan_kopru_kesme",
    **secenek: Any,
) -> Sonuc:
    if cozucu == "harici_cpp":
        ikili = secenek.pop("ikili_yolu")
        return harici_coz(cizge, ikili, **secenek)
    if cozucu not in COZUCU_KAYIT:
        raise KeyError(f"Tanımsız çözücü: '{cozucu}' (kayıtlı: {sorted(COZUCU_KAYIT)})")
    return COZUCU_KAYIT[cozucu](cizge, kaynak, hedef, **secenek)
