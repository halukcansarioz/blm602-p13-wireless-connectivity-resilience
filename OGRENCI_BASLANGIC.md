# BLM602 Dönem Projesi Öğrenci Paketi — `kablosuz-baglanti-dayaniklilik`

Bu paket deney tasarımını, varsayım kırmayı ve ölçek analizini doğrudan kendi ölçümünüzle yürütmeniz için hazırlanmıştır.

## Kurulum

```powershell
uv sync
.\.venv\Scripts\python.exe -m pytest projeler\kablosuz-baglanti-dayaniklilik\testler -v
```

## Çalışma sırası

1. `projeler/kablosuz-baglanti-dayaniklilik/PROJE_KARTI.md` ve `kartlar/*.md` dosyalarını okuyun.
2. Notebook dosyalarını sırayla açın; her bölümde **TAHMİN** hücresini doldurmadan **ÇALIŞTIR** hücresi çalışmaz:
   - `projeler/kablosuz-baglanti-dayaniklilik/notebooks/N0_ortam_ve_rf_veri_kesfi.ipynb`
   - `projeler/kablosuz-baglanti-dayaniklilik/notebooks/N1_model_ve_varsayim_kirma.ipynb`
   - `projeler/kablosuz-baglanti-dayaniklilik/notebooks/N2_yapisal_dayaniklilik_tarjan.ipynb`
   - `projeler/kablosuz-baglanti-dayaniklilik/notebooks/N3_seyrek_budama_ve_rakipler.ipynb`
   - `projeler/kablosuz-baglanti-dayaniklilik/notebooks/N4_rf_ariza_enjeksiyonu_ve_olcek.ipynb`
   - `projeler/kablosuz-baglanti-dayaniklilik/notebooks/N5_tasarim_incelemesi_ve_savunma.ipynb`
3. Tüm grafik ve sayılar `sonuclar/*.json` çıktısından okunur; sunumda her şeklin altında notebook adı ve hücre numarasını belirtin.
4. Terminoloji denetimini çalıştırıp **0 bulgu** alın:

```powershell
$dosyalar = (Get-ChildItem projeler\kablosuz-baglanti-dayaniklilik\kartlar\*.md).FullName
.\.venv\Scripts\python.exe araclar\terim_denetimi.py docs\TERMINOLOJI_SOZLUGU.md $dosyalar
```
