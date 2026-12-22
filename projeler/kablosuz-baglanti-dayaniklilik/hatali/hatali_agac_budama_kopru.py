"""Hatalı sürüm 3: yalnız MKA ile budama (2-kenar-bağlı yedek olmadan tek arızada bölünür)."""

from __future__ import annotations

from typing import Any, Optional

from ortak.cizge import CizgeCSR, Sonuc
from algoritmalar.ogretim import kruskal_mka_ogretim


def hatali_agac_budama_kopru_coz(
    cizge: CizgeCSR,
    kaynak: Optional[int] = None,
    hedef: Optional[int] = None,
    **secenek: Any,
) -> Sonuc:
    """Tüm kenarları köprü olan ağaç topolojisini yedeksiz döndürür."""
    sonuc = kruskal_mka_ogretim(cizge, kaynak, hedef, **secenek)
    sonuc.algoritma = "hatali_agac_budama_kopru"
    sonuc.katman = "hatali"
    sonuc.ek["tek_ariza_bolunme_riski"] = 1.0 if sonuc.ek.get("mka_kenar", 0) > 0 else 0.0
    return sonuc
