# ortak/ — bütün projelerin paylaştığı altyapı

Bu klasör ilk proje paketiyle birlikte doldurulur (`/proje-paketi`, adım 3.1). Beklenen modüller:

- `cizge.py` — kenar listesinden ve dosyadan CSR kurma, ters çizge, dilimleme
- `deney.py` — `deneyler/*.yaml` → koşum → `sonuclar/*.json`
- `olcum.py` — süre (en iyi k tekrar) ve en yüksek bellek ölçümü
- `grafik.py` — ölçek merdiveni, rakip karşılaştırma, ablasyon için standart grafikler
- `tahmin.py` — tahmin kaydı; tahmin yoksa deneyi durduran denetim
