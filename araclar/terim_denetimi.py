#!/usr/bin/env python3
"""Terim denetim betiği.

Kullanım:  python3 terim_denetimi.py SOZLUK.md dosya1.qmd [dosya2.qmd ...]

1. Sözlükteki "Kullanılmaz" sütununu okur ve bu karşılıkları arar.
2. DEVAM_NOTU 3. bölümdeki eski (yanlış) karşılıkları arar.
3. "(yalnız bir kez anılır)" eş anlamlılarının belgede en fazla bir kez
   geçtiğini denetler.
Her bulguyu dosya:satır biçiminde yazar; bulgu varsa çıkış kodu 1'dir.

Bir satırın sonuna `<!-- terim-ok -->` veya `# terim-ok` yazılırsa o satır
bilinçli istisna sayılır (ör. fiziksel bir köşe).
"""
import re
import sys
import unicodedata

# Türkçe harfleri de kelime karakteri sayan sınırlar
H = "A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛ0-9_"
def kelime(pat: str) -> str:
    return rf"(?<![{H}]){pat}"

# Eski (yanlış) karşılıklar: (desen, açıklama). Desenler küçük harf metinde aranır.
ESKI = [
    (kelime(r"graf(?!ik|iğ)[a-zçğıöşü]*"), "graph → çizge"),
    (kelime(r"multigraf\w*"), "multigraph → çoklu çizge"),
    (kelime(r"pseudograf\w*"), "pseudograph → sözde çizge"),
    (kelime(r"köşe(?!gen)[a-zçğıöşü]*"), "vertex → düğüm (köşegen hariç)"),
    (kelime(r"kose(?!gen)\w*"), "kod adı kose → dugum"),
    (kelime(r"çevrim(?!içi)\w*"), "cycle → döngü / loop → ilmek"),
    (kelime(r"cevrim\w*"), "kod adı cevrim → dongu"),
    (r"yayılan ağaç", "spanning tree → kapsayan ağaç"),
    (r"yayilan_agac", "kod adı → kapsayan_agac"),
    (r"genişlik öncelikli", "BFS → enlemesine arama"),
    (r"derinlik öncelikli", "DFS → derinlemesine arama"),
    (kelime(r"insidans\w*"), "incidence → ilişiklik"),
    (kelime(r"kuyu\w*"), "sink → batan"),
    (r"güçlü bağlı(?!ntı)", "SCC → güçlü bağlantılı bileşen"),
    (r"zayıf bağlı(?!ntı)", "weakly connected → zayıf bağlantılı"),
    (r"ara durak", "intermediate vertex → ara düğüm"),
    (r"kesim noktası", "cut vertex → kesme düğümü"),
    (kelime(r"eşleme\w*"), "matching → eşleşme"),
    (r"low numarası|low-link", "lowpoint → low değeri"),
    (r"ziyaret sırası|bitiş sırası", "keşif zamanı / bitiş zamanı"),
    (r"uniform cost|bidirectional bfs|iddfs|union-find", "sözlükteki Türkçe karşılığı kullan"),
    (r"uzaklık tablosu", "distance matrix → uzaklık matrisi"),
    (r"topolojik sıra(?!la)", "topological ordering → topolojik sıralama"),
    (r"yönlü çevrimsiz", "DAG → yönlü döngüsüz çizge"),
    (r"euler devresi", "Eulerian circuit → Euler turu"),
    (r"hamilton çevrimi", "Hamiltonian cycle → Hamilton döngüsü"),
    (r"dizi yapılarının yapısı", "SoA → dizilerin yapısı"),
    (kelime(r"yığın(?!ı)") + r"(?=.*\b(stack|lifo|push|pop)\b)", "stack bağlamında yığın → yığıt"),
    (r"çağrı yığın", "call stack → çağrı yığıtı"),
    (kelime(r"tsp\b"), "ilk geçişte 'gezgin satıcı problemi (TSP)'"),
]


ELLE = []

def sozluk_oku(yol):
    yasak, bir_kez = [], []
    for satir in open(yol, encoding="utf-8"):
        if not satir.startswith("|") or satir.startswith("|---") or "İngilizce" in satir:
            continue
        hucre = [h.strip() for h in satir.strip().strip("|").split("|")]
        if len(hucre) < 9:
            continue
        ing, onay, esanl, kullanilmaz = hucre[0], hucre[1], hucre[6], hucre[7]
        if kullanilmaz not in ("—", ""):
            for k in kullanilmaz.split(";"):
                if "(" in k:          # bağlama bağlı yasak (ör. "sıra (veri yapısı anlamında)"): elle denetlenir
                    ELLE.append(k.strip()); continue
                k = k.strip()
                if k and k != onay:
                    yasak.append((k.lower(), f"{ing}: kullanılmaz → {onay}"))
        m = re.match(r"(.+?)\s*\(yalnız bir kez anılır\)", esanl)
        if m:
            bir_kez.append((m.group(1).strip().lower(), onay))
    return yasak, bir_kez


def denetle(sozluk, dosyalar):
    yasak, bir_kez = sozluk_oku(sozluk)
    # "graf" bir kez anılır: "(graf)" parantezli kullanımı say, diğerlerini eski terim kuralı yakalar
    bulgu = 0
    for d in dosyalar:
        satirlar = open(d, encoding="utf-8").read().splitlines()
        sayac = {k: [] for k, _ in bir_kez}
        for no, s in enumerate(satirlar, 1):
            if "terim-ok" in s:
                continue
            low = s.lower()
            low = unicodedata.normalize("NFC", low).replace("i̇", "i")
            # bir kez anılan eş anlamlılar
            for k, onay in bir_kez:
                for m in re.finditer(rf"\({re.escape(k)}\)", low):
                    sayac[k].append(no)
            temiz = re.sub(r"\((graf|hat|izomorfizm|öz-döngü|2-takas|düğüm kaplaması)\)", "", low)
            for pat, aciklama in ESKI:
                for m in re.finditer(pat, temiz):
                    print(f"{d}:{no}: '{m.group(0)}'  [{aciklama}]")
                    bulgu += 1
            for k, aciklama in yasak:
                if re.search(kelime(re.escape(k)) + rf"(?![{H}])", temiz):
                    # aynı bulguyu ESKI zaten yakaladıysa tekrar sayma
                    if any(re.search(p, temiz) for p, _ in ESKI if k in p):
                        continue
                    print(f"{d}:{no}: '{k}'  [{aciklama}]")
                    bulgu += 1
        for k, nolar in sayac.items():
            if len(nolar) > 1:
                print(f"{d}: '({k})' {len(nolar)} kez geçiyor (satırlar {nolar}); yalnız bir kez anılır")
                bulgu += 1
    if ELLE:
        print("Elle denetlenecek bağlama bağlı yasaklar:", "; ".join(sorted(set(ELLE))))
    print(f"Toplam bulgu: {bulgu}")
    return bulgu


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if denetle(sys.argv[1], sys.argv[2:]) else 0)
