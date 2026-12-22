"""Önce tahmin, sonra ölçüm kilidi (zaman damgalı tahmin günlüğü)."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional, Union


class TahminEksikHatasi(RuntimeError):
    """Tahmin hücresi boş veya yetersizken deney koşulduğunda fırlatılır."""


def _yukle(yol: Path) -> Dict[str, Any]:
    if not yol.exists():
        return {}
    return json.loads(yol.read_text(encoding="utf-8"))


def kaydet(
    deney_adi: str,
    tahmin_degeri: Any,
    gerekce: str,
    kayit_dosyasi: Union[str, Path],
) -> Dict[str, Any]:
    """Tahmini ve gerekçesini UTC zaman damgasıyla JSON dosyasına kaydeder."""
    if tahmin_degeri is None or str(tahmin_degeri).strip() == "":
        raise TahminEksikHatasi(
            f"'{deney_adi}' deneyi için TAHMIN boş bırakılamaz. "
            "Deneyi çalıştırmadan önce sayısal veya sözel bir tahmin yazın."
        )
    temiz_gerekce = str(gerekce).strip()
    if len(temiz_gerekce) < 10:
        raise TahminEksikHatasi(
            f"'{deney_adi}' deneyi için GEREKCE en az 10 karakterlik bir açıklama olmalıdır."
        )

    yol = Path(kayit_dosyasi)
    yol.parent.mkdir(parents=True, exist_ok=True)
    veri = _yukle(yol)
    kayit = {
        "deney_adi": deney_adi,
        "tahmin": tahmin_degeri,
        "gerekce": temiz_gerekce,
        "zaman_damgasi_utc": datetime.now(timezone.utc).isoformat(),
    }
    veri[deney_adi] = kayit
    yol.write_text(json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8")
    return kayit


def dogrula(deney_adi: str, kayit_dosyasi: Union[str, Path]) -> Dict[str, Any]:
    """Deney başlamadan önce zaman damgalı tahmin kaydının varlığını doğrular."""
    yol = Path(kayit_dosyasi)
    if not yol.exists():
        raise TahminEksikHatasi(
            f"'{deney_adi}' deneyi durduruldu: tahmin dosyası bulunamadı ({yol}). "
            "Önce TAHMİN hücresinde ortak.tahmin.kaydet(...) çağırın."
        )
    veri = _yukle(yol)
    if deney_adi not in veri:
        raise TahminEksikHatasi(
            f"'{deney_adi}' deneyi durduruldu: bu deney için kayıtlı tahmin yok. "
            "Önce TAHMİN hücresini doldurup çalıştırın."
        )
    kayit = veri[deney_adi]
    if kayit.get("tahmin") is None or not str(kayit.get("gerekce", "")).strip():
        raise TahminEksikHatasi(
            f"'{deney_adi}' deneyi durduruldu: tahmin kaydı eksik veya boş."
        )
    return kayit


def oku(deney_adi: str, kayit_dosyasi: Union[str, Path]) -> Optional[Dict[str, Any]]:
    yol = Path(kayit_dosyasi)
    if not yol.exists():
        return None
    return _yukle(yol).get(deney_adi)
