# Proje Kartı — `kablosuz-baglanti-dayaniklilik` (`P13` · `255112046`)

> **İlke:** Kod bizden, karar ve kanıt öğrenciden. Bu karttaki tüm sayılar doğrudan `sonuclar/*.json` dosyalarından okunmuştur.

- **Öğrenci:** Haluk Can Sarıöz (`255112046`)
- **Çekirdek Algoritmalar:** Yinelemeli Tarjan Köprü/Kesme, Log-Olasılıklı Dijkstra vs En Geniş Yol, Kruskal-DSU MKA + 2-Kenar-Bağlı Seyrek Budama, Merkezi (`SciPy`) vs Sıcak Başlangıçlı Dağıtık Fiedler ($\hat{\lambda}_2$)
- **Uygulama Katmanları:** Öğretim (`saf Python`), Mühendislik (`CSR`), Kütüphane (`NetworkX`/`SciPy`) ve C++20 CSR (`01_ROG_UBUNTU` + `15_EXA2`)

## Öne Çıkan Doğrulanmış Ölçümler (`sonuclar/*.json`)

| Ölçüm | Kaynak JSON | Değer |
|---|---|---:|
| Kampüs (`B2`, `n=500`) MKA köprü sayısı | `d02_rakipler_rf_kanal.json` | `499` / `499` |
| Kampüs (`B2`, `n=500`) 2-bağlı budama kalan köprü | `d02_rakipler_rf_kanal.json` | `0` *(yedek kenar: `315`)* |
| Kampüs (`B2`) mesaj tasarruf oranı (2-bağlı vs yoğun) | `d02_rakipler_rf_kanal.json` | `6.58×` |
| Bina içi (`B1`, `n=60`) temiz vs RF karıştırma köprü | `d05_rf_ariza_enjeksiyonu.json` | `0` → `0` |
| Bina içi (`B1`, `n=60`) Fiedler $\lambda_2$ (Merkezi vs Dağıtık) | `d04_seyrek_budama_lambda2.json` | `0.1930` vs `0.2334` |
| C++20 `01_ROG_UBUNTU` (`n=200.000`, `m=1.000.000`) | `d06_cpp_rog.json` | Tarjan `7.37 ms`, Dijkstra `0.052 ms`, Peak RSS `44.0 MB` |
| C++20 `15_EXA2` (`B4`, `n=2.000.000`, `m=10.000.000`) | `b4_gercek_olcum_exa2.json` | Tarjan `77.09 ms`, Dijkstra `4.04 ms`, Peak RSS `407.1 MB` |

## Çalışma Sırası
1. `N0_ortam_ve_rf_veri_kesfi.ipynb` → ortam ve `COST231` topoloji keşfi.
2. `N1_model_ve_varsayim_kirma.ipynb` → negatif log-risk ve derin zincir yığıt kırılımı.
3. `N2_yapisal_dayaniklilik_tarjan.ipynb` → yinelemeli Tarjan ve elle iz eşliği.
4. `N3_seyrek_budama_ve_rakipler.ipynb` → MKA vs 2-bağlı budama ve dağıtık $\hat{\lambda}_2$.
5. `N4_rf_ariza_enjeksiyonu_ve_olcek.ipynb` → RF arıza enjeksiyonu, `ROG` ve `EXA2` `B4` ölçek duvarı.
6. `N5_tasarim_incelemesi_ve_savunma.ipynb` → iddia–hücre bağı tablosu ve savunma kontrolü.
