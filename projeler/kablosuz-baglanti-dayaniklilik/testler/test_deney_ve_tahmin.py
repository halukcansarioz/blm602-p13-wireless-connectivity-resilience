"""Deney koşucu, tahmin kilidi, B4 bellek hesabı ve RF kanal testleri."""

from __future__ import annotations

import json
import sys
from pathlib import Path
import pytest

PROJE_KOK = Path(__file__).resolve().parents[1]
REPO_KOK = PROJE_KOK.parents[1]
for p in (REPO_KOK, PROJE_KOK):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from algoritmalar.ortak_arayuz import COZUCU_KAYIT
from hatali.hatali_negatif_log_dijkstra import hatali_negatif_log_dijkstra_coz
from hatali.hatali_ozyinelemeli_tarjan import hatali_ozyinelemeli_tarjan_coz
from ortak.deney import kos
from ortak.tahmin import TahminEksikHatasi, kaydet
from veri_ve_uretecler.kanal_cost231 import log_risk_maliyeti, rssi_hesapla_dbm
from veri_ve_uretecler.topoloji_ureteci import b4_bellek_butcesi_hesapla, senaryo_uret

TUM = {
    **COZUCU_KAYIT,
    "hatali_negatif_log_dijkstra": hatali_negatif_log_dijkstra_coz,
    "hatali_ozyinelemeli_tarjan": hatali_ozyinelemeli_tarjan_coz,
}


def test_deney_tahmin_yokken_durur(tmp_path: Path):
    with pytest.raises(TahminEksikHatasi):
        kos(
            PROJE_KOK / "deneyler" / "d01_varsayim_kirma.yaml",
            senaryo_uret,
            TUM,
            tahmin_dosyasi=tmp_path / "yok.json",
            tahmin_zorunlu=True,
            cikti_dizini=tmp_path,
        )


def test_deney_tahmin_varken_json_uretir(tmp_path: Path):
    tfile = tmp_path / "tahmin.json"
    kaydet("d05_rf_ariza_enjeksiyonu", "jamming kopru arttirir", "Karıştırma bölgesinde yedek kenarlar kaybolur.", tfile)
    sonuc = kos(
        PROJE_KOK / "deneyler" / "d05_rf_ariza_enjeksiyonu.yaml",
        senaryo_uret,
        TUM,
        tahmin_dosyasi=tfile,
        tahmin_zorunlu=True,
        cikti_dizini=tmp_path,
    )
    okunan = json.loads(Path(sonuc["_dosya"]).read_text(encoding="utf-8"))
    assert len(okunan["satirlar"]) == 16


def test_kanal_ve_b4_hesabi():
    assert rssi_hesapla_dbm(10.0, 2, 0.5) < rssi_hesapla_dbm(10.0, 0, 0.0)
    with pytest.raises(ValueError):
        log_risk_maliyeti(1.2)
    b4 = b4_bellek_butcesi_hesapla(1_000_000, 10)
    assert b4["tasarruf_kati"] > 1000.0
