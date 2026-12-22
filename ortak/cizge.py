"""Sıkıştırılmış seyrek satır (CSR) çizge gösterimi ve ortak sonuç sözleşmesi."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np


OLCEK_VARSAYILAN = 1_000_000


@dataclass
class CizgeCSR:
    """Yönlü, kapasiteli ve tamsayı-ölçekli maliyetli CSR çizge."""

    dugum_sayisi: int
    ofs: np.ndarray           # int32, uzunluk = dugum_sayisi + 1
    hedef: np.ndarray         # int32, uzunluk = kenar_sayisi
    kapasite: np.ndarray      # int64, uzunluk = kenar_sayisi
    maliyet: np.ndarray       # int64, uzunluk = kenar_sayisi (olcek_carpani ile ölçekli)
    kaynak: int = 0
    batan: int = 1
    etiketler: Optional[List[str]] = None
    olcek_carpani: int = OLCEK_VARSAYILAN
    meta: Dict[str, Any] = field(default_factory=dict)

    @property
    def kenar_sayisi(self) -> int:
        return int(self.hedef.shape[0])

    def kenar_listesi(self) -> List[Tuple[int, int, int, int]]:
        """Deterministik (u, v, kapasite, maliyet) kenar listesi döndürür."""
        sonuc: List[Tuple[int, int, int, int]] = []
        for u in range(self.dugum_sayisi):
            bas = int(self.ofs[u])
            son = int(self.ofs[u + 1])
            for idx in range(bas, son):
                sonuc.append(
                    (
                        u,
                        int(self.hedef[idx]),
                        int(self.kapasite[idx]),
                        int(self.maliyet[idx]),
                    )
                )
        return sonuc


@dataclass
class ArtikAgCSR:
    """İleri/ters kenar eşlemeli düzleştirilmiş CSR artık akış ağı."""

    dugum_sayisi: int
    ofs: np.ndarray           # int32, uzunluk = dugum_sayisi + 1
    hedef: np.ndarray         # int32, uzunluk = 2 * kenar_sayisi
    kapasite: np.ndarray      # int64, artık kapasite
    maliyet: np.ndarray       # int64, kenar maliyeti (ters kenar negatif)
    ters_indeks: np.ndarray   # int32, ters kenarın CSR içindeki indisi
    ileri_bayrak: np.ndarray  # int8, 1=asıl kenar, 0=ters artık kenar
    ilk_kapasite: np.ndarray  # int64, asıl kapasite (akış hesabı için)
    kaynak: int = 0
    batan: int = 1
    olcek_carpani: int = OLCEK_VARSAYILAN


@dataclass
class Sonuc:
    """Tüm rakip çözücülerin ortak dönüş sözleşmesi."""

    algoritma: str
    katman: str
    toplam_akis: int
    toplam_maliyet: int       # ölçekli tamsayı maliyet (gerçek = / olcek_carpani)
    taktik_fayda: float       # -toplam_maliyet / olcek_carpani (veya doğrudan J_NL)
    atamalar: Dict[str, int] = field(default_factory=dict)
    yol: Optional[List[int]] = None
    iz: List[Dict[str, Any]] = field(default_factory=list)
    sayaclar: Dict[str, int] = field(
        default_factory=lambda: {
            "kenar_gevsetme": 0,
            "yigina_ekleme": 0,
            "bayat_kayit": 0,
            "acilan_dugum": 0,
            "artirici_yol_sayisi": 0,
        }
    )
    ek: Dict[str, Any] = field(default_factory=dict)

    def sozluge(self) -> Dict[str, Any]:
        return {
            "algoritma": self.algoritma,
            "katman": self.katman,
            "toplam_akis": int(self.toplam_akis),
            "toplam_maliyet": int(self.toplam_maliyet),
            "taktik_fayda": float(self.taktik_fayda),
            "atamalar": dict(self.atamalar),
            "yol": list(self.yol) if self.yol is not None else None,
            "iz_uzunlugu": len(self.iz),
            "sayaclar": dict(self.sayaclar),
            "ek": dict(self.ek),
        }


def kenar_listesinden_csr(
    dugum_sayisi: int,
    kenarlar: Sequence[Tuple[int, int, int, int]],
    kaynak: int = 0,
    batan: int = 1,
    etiketler: Optional[List[str]] = None,
    olcek_carpani: int = OLCEK_VARSAYILAN,
    meta: Optional[Dict[str, Any]] = None,
) -> CizgeCSR:
    """Deterministik kenar listesinden CSR çizge kurar."""
    derece = np.zeros(dugum_sayisi, dtype=np.int32)
    for u, v, _, _ in kenarlar:
        if not (0 <= u < dugum_sayisi and 0 <= v < dugum_sayisi):
            raise ValueError(f"Geçersiz düğüm indisi: ({u}, {v}) / n={dugum_sayisi}")
        derece[u] += 1

    ofs = np.zeros(dugum_sayisi + 1, dtype=np.int32)
    np.cumsum(derece, out=ofs[1:])
    toplam = int(ofs[-1])

    hedef = np.empty(toplam, dtype=np.int32)
    kapasite = np.empty(toplam, dtype=np.int64)
    maliyet = np.empty(toplam, dtype=np.int64)
    imlec = ofs[:-1].copy()

    # Sabit sıralama: deterministik iz garantisi
    for u, v, kap, mal in kenarlar:
        pos = int(imlec[u])
        hedef[pos] = int(v)
        kapasite[pos] = int(kap)
        maliyet[pos] = int(mal)
        imlec[u] += 1

    return CizgeCSR(
        dugum_sayisi=dugum_sayisi,
        ofs=ofs,
        hedef=hedef,
        kapasite=kapasite,
        maliyet=maliyet,
        kaynak=kaynak,
        batan=batan,
        etiketler=list(etiketler) if etiketler is not None else None,
        olcek_carpani=olcek_carpani,
        meta=dict(meta) if meta is not None else {},
    )


def artik_ag_csr(cizge: CizgeCSR) -> ArtikAgCSR:
    """Verilen CSR çizgeden ileri/ters eşlemeli CSR artık ağı üretir."""
    n = cizge.dugum_sayisi
    derece = np.zeros(n, dtype=np.int32)
    kenarlar = cizge.kenar_listesi()
    for u, v, _, _ in kenarlar:
        derece[u] += 1
        derece[v] += 1

    ofs = np.zeros(n + 1, dtype=np.int32)
    np.cumsum(derece, out=ofs[1:])
    toplam = int(ofs[-1])

    hedef = np.empty(toplam, dtype=np.int32)
    kapasite = np.empty(toplam, dtype=np.int64)
    ilk_kapasite = np.empty(toplam, dtype=np.int64)
    maliyet = np.empty(toplam, dtype=np.int64)
    ters_indeks = np.empty(toplam, dtype=np.int32)
    ileri_bayrak = np.empty(toplam, dtype=np.int8)

    imlec = ofs[:-1].copy()
    for u, v, kap, mal in kenarlar:
        pi = int(imlec[u])
        imlec[u] += 1
        pt = int(imlec[v])
        imlec[v] += 1

        hedef[pi] = v
        kapasite[pi] = kap
        ilk_kapasite[pi] = kap
        maliyet[pi] = mal
        ters_indeks[pi] = pt
        ileri_bayrak[pi] = 1

        hedef[pt] = u
        kapasite[pt] = 0
        ilk_kapasite[pt] = 0
        maliyet[pt] = -mal
        ters_indeks[pt] = pi
        ileri_bayrak[pt] = 0

    return ArtikAgCSR(
        dugum_sayisi=n,
        ofs=ofs,
        hedef=hedef,
        kapasite=kapasite,
        maliyet=maliyet,
        ters_indeks=ters_indeks,
        ileri_bayrak=ileri_bayrak,
        ilk_kapasite=ilk_kapasite,
        kaynak=cizge.kaynak,
        batan=cizge.batan,
        olcek_carpani=cizge.olcek_carpani,
    )


def bellek_bayt_hesapla(cizge: CizgeCSR) -> Dict[str, int]:
    """CSR çizge ve eşdeğer artık ağ için kesin dizi bayt bütçesi."""
    csr_girdi = int(
        cizge.ofs.nbytes
        + cizge.hedef.nbytes
        + cizge.kapasite.nbytes
        + cizge.maliyet.nbytes
    )
    m = cizge.kenar_sayisi
    n = cizge.dugum_sayisi
    # Artık ağda her kenar ileri + ters olarak 2 kez tutulur
    artik_csr = 4 * (n + 1) + 2 * m * (4 + 8 + 8 + 4 + 1 + 8)
    yardimci_dizi = n * (8 + 8 + 4 + 4 + 1)
    return {
        "csr_girdi_bayt": csr_girdi,
        "artik_ag_csr_bayt": artik_csr,
        "yardimci_dizi_bayt": yardimci_dizi,
        "toplam_muhendislik_bayt": artik_csr + yardimci_dizi,
    }


def dilimle(cizge: CizgeCSR, alt_dugumler: Sequence[int]) -> CizgeCSR:
    """Seçilen düğüm alt kümesiyle indüklenen alt çizgeyi döndürür."""
    secilen = list(dict.fromkeys(int(x) for x in alt_dugumler))
    esleme = {eski: yeni for yeni, eski in enumerate(secilen)}
    yeni_kenarlar: List[Tuple[int, int, int, int]] = []
    for u, v, kap, mal in cizge.kenar_listesi():
        if u in esleme and v in esleme:
            yeni_kenarlar.append((esleme[u], esleme[v], kap, mal))
    etiketler = None
    if cizge.etiketler is not None:
        etiketler = [cizge.etiketler[u] for u in secilen]
    return kenar_listesinden_csr(
        dugum_sayisi=len(secilen),
        kenarlar=yeni_kenarlar,
        kaynak=esleme.get(cizge.kaynak, 0),
        batan=esleme.get(cizge.batan, max(0, len(secilen) - 1)),
        etiketler=etiketler,
        olcek_carpani=cizge.olcek_carpani,
        meta={"dilim_kaynak_n": cizge.dugum_sayisi},
    )


def agirlikli_csr_kur(
    dugum_sayisi: int,
    kenarlar: Sequence[Tuple[int, int, float]],
    yonlu: bool = False,
    kaynak: int = 0,
    batan: int = 1,
    etiketler: Optional[List[str]] = None,
    olcek_carpani: int = OLCEK_VARSAYILAN,
    meta: Optional[Dict[str, Any]] = None,
) -> CizgeCSR:
    """Genel yönlü/yönsüz ağırlıklı kenar listesinden CSR çizge kurar.

    Her kenar (u, v, agirlik) biçimindedir; ağırlık olcek_carpani ile ölçeklenerek
    tamsayı maliyet sütununda saklanır, kapasite varsayılan olarak 1 tutulur.
    """
    genis: List[Tuple[int, int, int, int]] = []
    for u, v, ag in kenarlar:
        ui, vi = int(u), int(v)
        if not (0 <= ui < dugum_sayisi and 0 <= vi < dugum_sayisi):
            raise ValueError(f"Geçersiz düğüm indisi: ({ui}, {vi}) / n={dugum_sayisi}")
        mal = int(round(float(ag) * olcek_carpani))
        genis.append((ui, vi, 1, mal))
        if not yonlu and ui != vi:
            genis.append((vi, ui, 1, mal))
    # Deterministik CSR sırası
    genis.sort(key=lambda e: (e[0], e[1], e[3]))
    ek_meta = dict(meta) if meta is not None else {}
    ek_meta.setdefault("yonlu", bool(yonlu))
    ek_meta.setdefault("temel_kenar_sayisi", len(kenarlar))
    return kenar_listesinden_csr(
        dugum_sayisi=dugum_sayisi,
        kenarlar=genis,
        kaynak=kaynak,
        batan=batan,
        etiketler=etiketler,
        olcek_carpani=olcek_carpani,
        meta=ek_meta,
    )
