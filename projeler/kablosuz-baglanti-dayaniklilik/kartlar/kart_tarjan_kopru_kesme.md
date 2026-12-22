# Algoritma Kartı — Yinelemeli Tarjan Köprü ve Kesme Düğümü

- **Sınıf:** Yapısal dayanıklılık / derinlemesine arama (DFS).
- **Karmaşıklık:** Zaman $O(|V| + |E|)$, Bellek $O(|V| + |E|)$ (CSR düz dizileri).
- **Değişmez:** `low[v]` değeri, `v` alt ağacından en fazla bir geri kenarla ulaşılabilen en küçük keşif zamanıdır (`disc`).
  - **Köprü koşulu:** `(u, v)` ağaç kenarı köprüdür $\iff$ `low[v] > disc[u]`.
  - **Kesme düğümü koşulu:** Kök için `çocuk_sayısı > 1`; diğer düğümler için en az bir çocukta `low[v] >= disc[u]`.
- **Neden Yinelemeli?** Uzun koridor/tünel çizgelerinde ($|V| \ge 2.500$) özyineleme çağrı yığıtını (call stack) taşırır (`RecursionError` / `SIGSEGV`). Açık `std::vector` veya liste yığıtı bu riski ortadan kaldırır.
- **Karşı-Örnek:** `derin_zincir_2500` üzerinde `hatali_ozyinelemeli_tarjan` çöker; yinelemeli sürüm `2499` köprü ve `2498` kesme düğümü bulur.
