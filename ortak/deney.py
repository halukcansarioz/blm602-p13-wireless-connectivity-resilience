"""Deney koşucu: YAML yapılandırması -> tahmin denetimi -> koşum -> JSON sonuç."""

from __future__ import annotations

import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, Optional, Union

import yaml

from . import tahmin as tahmin_mod
from .cizge import bellek_bayt_hesapla
from .olcum import sure_ve_bellek_olc


def _ortam_bilgisi() -> Dict[str, str]:
    surumler: Dict[str, str] = {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
    }
    for paket in ("numpy", "scipy", "networkx", "numba"):
        try:
            mod = __import__(paket)
            surumler[paket] = str(getattr(mod, "__version__", "?"))
        except Exception:
            surumler[paket] = "kurulu_degil"
    return surumler


def kos(
    yaml_yolu: Union[str, Path],
    senaryo_uretici: Callable[[Dict[str, Any]], Any],
    cozucu_kayit: Dict[str, Callable[..., Any]],
    tahmin_dosyasi: Optional[Union[str, Path]] = None,
    tahmin_zorunlu: bool = True,
    cikti_dizini: Optional[Union[str, Path]] = None,
) -> Dict[str, Any]:
    """YAML deney tanımını çalıştırıp sonuç JSON dosyasını üretir."""
    yol = Path(yaml_yolu)
    ayar = yaml.safe_load(yol.read_text(encoding="utf-8"))
    deney_adi = str(ayar["deney_adi"])

    tahmin_kaydi = None
    if tahmin_zorunlu:
        if tahmin_dosyasi is None:
            tahmin_dosyasi = yol.parent.parent / "sonuclar" / "tahmin_gunlugu.json"
        tahmin_kaydi = tahmin_mod.dogrula(deney_adi, tahmin_dosyasi)
    elif tahmin_dosyasi is not None:
        tahmin_kaydi = tahmin_mod.oku(deney_adi, tahmin_dosyasi)

    tekrar = int(ayar.get("tekrar", 3))
    isinma = int(ayar.get("isinma", 1))
    algoritmalar = list(ayar.get("algoritmalar", []))
    senaryolar = list(ayar.get("senaryolar", []))

    satirlar = []
    for sen in senaryolar:
        sen_ad = str(sen["ad"])
        paket = senaryo_uretici(sen)
        cizge = paket["cizge"]
        bellek = bellek_bayt_hesapla(cizge)
        ek_meta = paket.get("meta", {})

        for alg in algoritmalar:
            if alg not in cozucu_kayit:
                raise KeyError(f"Tanımsız çözücü: '{alg}' (kayıtlı: {sorted(cozucu_kayit)})")
            coz_fn = cozucu_kayit[alg]
            secenek = dict(ayar.get("cozucu_secenekleri", {}).get(alg, {}))
            secenek.update(sen.get("cozucu_secenekleri", {}).get(alg, {}))
            if "wta_verisi" in paket and alg in ("acgozlu", "kesin_nl_wta"):
                secenek.setdefault("wta_verisi", paket["wta_verisi"])
            if "senaryo_verisi" in paket:
                secenek.setdefault("senaryo_verisi", paket["senaryo_verisi"])

            def _calistir():
                return coz_fn(cizge, cizge.kaynak, cizge.batan, **secenek)

            durum = "tamam"
            hata_mesaji = None
            olcum: Dict[str, Any] = {}
            sonuc_sozluk: Dict[str, Any] = {}
            try:
                sonuc, olcum = sure_ve_bellek_olc(_calistir, tekrar=tekrar, isinma=isinma)
                sonuc_sozluk = sonuc.sozluge()
                if "wta_verisi" in paket and "gercek_j_nl" not in sonuc_sozluk.get("ek", {}):
                    hesap = paket.get("j_nl_hesapla")
                    if callable(hesap):
                        sonuc_sozluk.setdefault("ek", {})["gercek_j_nl"] = float(
                            hesap(sonuc_sozluk.get("atamalar", {}))
                        )
            except Exception as exc:
                durum = "hata"
                hata_mesaji = f"{type(exc).__name__}: {exc}"

            satirlar.append(
                {
                    "senaryo": sen_ad,
                    "dugum_sayisi": cizge.dugum_sayisi,
                    "kenar_sayisi": cizge.kenar_sayisi,
                    "algoritma": alg,
                    "durum": durum,
                    "hata": hata_mesaji,
                    "olcum": olcum,
                    "bellek_hesabi": bellek,
                    "sonuc": sonuc_sozluk,
                    "senaryo_meta": ek_meta,
                }
            )

    cikti = {
        "deney_adi": deney_adi,
        "aciklama": ayar.get("aciklama", ""),
        "yaml_dosyasi": yol.name,
        "zaman_damgasi_utc": datetime.now(timezone.utc).isoformat(),
        "ortam": _ortam_bilgisi(),
        "tahmin": tahmin_kaydi,
        "satirlar": satirlar,
    }

    hedef_dizin = Path(cikti_dizini) if cikti_dizini is not None else yol.parent.parent / "sonuclar"
    hedef_dizin.mkdir(parents=True, exist_ok=True)
    hedef_dosya = hedef_dizin / f"{deney_adi}.json"
    hedef_dosya.write_text(json.dumps(cikti, ensure_ascii=False, indent=2), encoding="utf-8")
    cikti["_dosya"] = str(hedef_dosya)
    return cikti
