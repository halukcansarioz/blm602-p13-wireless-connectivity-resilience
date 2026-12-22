# Algoritma Kartı — MKA (Kruskal-DSU) ve 2-Kenar-Bağlı Seyrek Budama

- **Problem:** Yoğun kablosuz ağlarda dağıtık spektral haberleşme $O(K\cdot|E|)$ mesaj patlamasına yol açar.
- **Tuzak (Yalnız MKA):** Kruskal (yol sıkıştırmalı + rütbe birleşimli birleşim-bul) $n-1$ kenarlı bir ağaç üretir; kalan her kenar köprüdür (%100 tek-nokta arıza riski).
- **Çözüm:** En düşük riskli yedek kenarlar, temel ağaç yolundaki açık köprüleri örtecek biçimde eklenerek seyrek 2-kenar-bağlı alt çizge elde edilir.
- **Karmaşıklık:** Kruskal $O(|E|\log|E|)$, CSR bellek $O(|V|+|E|)$.
