"""3 katmanlı (öğretim, CSR, kütüphane) sayısal eşlik testleri."""

from __future__ import annotations

import sys
from pathlib import Path

PROJE_KOK = Path(__file__).resolve().parents[1]
REPO_KOK = PROJE_KOK.parents[1]
for p in (REPO_KOK, PROJE_KOK):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from algoritmalar.ortak_arayuz import coz
from veri_ve_uretecler.topoloji_ureteci import senaryo_uret


def test_b0_tarjan_uc_katman_eslik():
    paket = senaryo_uret({"tur": "b0"})
    g = paket["cizge"]
    s1 = coz(g, cozucu="tarjan_kopru_kesme")
    s2 = coz(g, cozucu="tarjan_kopru_kesme_csr")
    s3 = coz(g, cozucu="tarjan_kopru_kesme_nx")
    assert s1.ek["kopruler"] == [[3, 4]]
    assert s1.ek["kopruler"] == s2.ek["kopruler"] == s3.ek["kopruler"]
    assert s1.ek["kesme_dugumleri"] == [3, 4, 7]
    assert s1.ek["kesme_dugumleri"] == s2.ek["kesme_dugumleri"] == s3.ek["kesme_dugumleri"]


def test_b1_dijkstra_uc_katman_eslik():
    paket = senaryo_uret({"tur": "b1", "dugum_sayisi": 60, "tohum": 42})
    g = paket["cizge"]
    s1 = coz(g, 0, 59, cozucu="dijkstra_guvenilir")
    s2 = coz(g, 0, 59, cozucu="dijkstra_guvenilir_csr")
    s3 = coz(g, 0, 59, cozucu="dijkstra_guvenilir_nx")
    assert s1.toplam_maliyet == s2.toplam_maliyet == s3.toplam_maliyet
    assert s1.yol == s2.yol == s3.yol


def test_b1_kruskal_mka_eslik_ve_2bagli():
    paket = senaryo_uret({"tur": "b1", "dugum_sayisi": 60, "tohum": 42})
    g = paket["cizge"]
    s1 = coz(g, cozucu="kruskal_mka")
    s2 = coz(g, cozucu="kruskal_mka_nx")
    assert abs(s1.ek["toplam_risk"] - s2.ek["toplam_risk"]) < 1e-4
    s3 = coz(g, cozucu="mka_iki_bagli_budama")
    assert s3.ek["budanmis_kenar"] >= s1.ek["mka_kenar"]
    assert s3.ek["kalan_kopru_tahmini"] <= s1.ek["kalan_kopru_tahmini"]


def test_fiedler_merkezi_ve_dagitik_uyum():
    paket = senaryo_uret({"tur": "b0"})
    g = paket["cizge"]
    ref = coz(g, cozucu="merkezi_fiedler_scipy", senaryo_verisi=paket["senaryo_verisi"])
    dag = coz(g, cozucu="dagitik_fiedler", senaryo_verisi=paket["senaryo_verisi"], maks_iter=400)
    assert ref.ek["lambda2"] > 0.0
    assert abs(ref.ek["lambda2"] - dag.ek["lambda2"]) < 0.05
