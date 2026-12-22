"""Faz 2 C++20/CUDA ikililerini ortak CSR/JSON sözleşmesiyle bağlayan adaptör."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List, Optional, Sequence, Union

from .cizge import CizgeCSR, Sonuc


class HariciYurutucuYokHatasi(FileNotFoundError):
    """Belirtilen C++20/CUDA yürütülebilir dosyası henüz derlenmemiş/mevcut değil."""


def csr_sozluge(cizge: CizgeCSR) -> dict:
    """CizgeCSR nesnesini dil-bağımsız JSON sözleşmesine dönüştürür."""
    return {
        "dugum_sayisi": cizge.dugum_sayisi,
        "kaynak": cizge.kaynak,
        "batan": cizge.batan,
        "olcek_carpani": cizge.olcek_carpani,
        "ofs": cizge.ofs.tolist(),
        "hedef": cizge.hedef.tolist(),
        "kapasite": cizge.kapasite.tolist(),
        "maliyet": cizge.maliyet.tolist(),
    }


def harici_coz(
    cizge: CizgeCSR,
    ikili_yolu: Union[str, Path],
    algoritma_adi: str = "harici_cpp_cuda",
    ek_argumanlar: Optional[Sequence[str]] = None,
    zaman_asimi_sn: float = 60.0,
) -> Sonuc:
    """Harici C++20/CUDA ikilisini '--girdi <json> --cikti <json>' sözleşmesiyle çağırır."""
    yol = Path(ikili_yolu)
    if not yol.exists():
        raise HariciYurutucuYokHatasi(
            f"Harici çözücü ikilisi bulunamadı: {yol}. "
            "Faz 2 C++20/CUDA çekirdeğini derleyip bu yolu verin "
            "(beklenen CLI: <ikili> --girdi <girdi.json> --cikti <cikti.json>)."
        )

    with tempfile.TemporaryDirectory() as gecici:
        girdi_dosyasi = Path(gecici) / "girdi.json"
        cikti_dosyasi = Path(gecici) / "cikti.json"
        girdi_dosyasi.write_text(
            json.dumps(csr_sozluge(cizge), ensure_ascii=False),
            encoding="utf-8",
        )

        komut: List[str]
        if yol.suffix.lower() == ".py":
            komut = [sys.executable, str(yol)]
        else:
            komut = [str(yol)]
        komut.extend(["--girdi", str(girdi_dosyasi), "--cikti", str(cikti_dosyasi)])
        if ek_argumanlar:
            komut.extend(str(a) for a in ek_argumanlar)

        tamam = subprocess.run(
            komut,
            capture_output=True,
            text=True,
            timeout=zaman_asimi_sn,
            check=False,
        )
        if tamam.returncode != 0:
            raise RuntimeError(
                f"Harici çözücü hata koduyla çıktı ({tamam.returncode}): {tamam.stderr.strip()}"
            )
        if not cikti_dosyasi.exists():
            raise RuntimeError("Harici çözücü çıktı JSON dosyasını üretmedi.")

        ham = json.loads(cikti_dosyasi.read_text(encoding="utf-8"))
        return Sonuc(
            algoritma=str(ham.get("algoritma", algoritma_adi)),
            katman=str(ham.get("katman", "harici_cpp_cuda")),
            toplam_akis=int(ham["toplam_akis"]),
            toplam_maliyet=int(ham["toplam_maliyet"]),
            taktik_fayda=float(ham["taktik_fayda"]),
            atamalar={str(k): int(v) for k, v in ham.get("atamalar", {}).items()},
            yol=ham.get("yol"),
            iz=list(ham.get("iz", [])),
            sayaclar={str(k): int(v) for k, v in ham.get("sayaclar", {}).items()},
            ek=dict(ham.get("ek", {})),
        )
