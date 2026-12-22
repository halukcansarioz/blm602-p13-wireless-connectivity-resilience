"""Hatalı sürümlerin en küçük karşı-örnekle bozulduğunu kanıtlayan testler."""

from __future__ import annotations

import sys
import pytest
from pathlib import Path

PROJE_KOK = Path(__file__).resolve().parents[1]
REPO_KOK = PROJE_KOK.parents[1]
for p in (REPO_KOK, PROJE_KOK):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from algoritmalar.ortak_arayuz import coz
from hatali.hatali_agac_budama_kopru import hatali_agac_budama_kopru_coz
from hatali.hatali_negatif_log_dijkstra import hatali_negatif_log_dijkstra_coz
from hatali.hatali_ozyinelemeli_tarjan import hatali_ozyinelemeli_tarjan_coz
from veri_ve_uretecler.topoloji_ureteci import senaryo_uret


def test_negatif_log_dijkstra_bozulur_ve_dogru_surum_yakalar():
    paket = senaryo_uret({"tur": "negatif_log_tuzak"})
    g = paket["cizge"]
    h = hatali_negatif_log_dijkstra_coz(g, 0, 3)
    # Gerçek en kısa yol 0->2->3 = 0.5; hatalı Dijkstra 0->1->3 = 1.0 döndürür
    assert h.ek["yol_risk_maliyeti"] > 0.9
    with pytest.raises(ValueError):
        coz(g, 0, 3, cozucu="dijkstra_guvenilir")


def test_ozyinelemeli_tarjan_yigit_tasar_yinelemeli_calisir():
    paket = senaryo_uret({"tur": "derin_zincir", "dugum_sayisi": 2500})
    g = paket["cizge"]
    with pytest.raises(RecursionError):
        hatali_ozyinelemeli_tarjan_coz(g)
    ok = coz(g, cozucu="tarjan_kopru_kesme_csr")
    assert ok.ek["kopru_sayisi"] == 2499
    assert ok.ek["kesme_sayisi"] == 2498


def test_yalniz_mka_budama_tum_kenarlar_kopru():
    paket = senaryo_uret({"tur": "b1", "dugum_sayisi": 60, "tohum": 42})
    g = paket["cizge"]
    h = hatali_agac_budama_kopru_coz(g)
    assert h.ek["kalan_kopru_tahmini"] == h.ek["mka_kenar"]
    assert h.ek["tek_ariza_bolunme_riski"] == 1.0
