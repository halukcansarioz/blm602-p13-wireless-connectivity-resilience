# Algoritma Kartı — Log-Olasılıklı Dijkstra ve En Geniş Yol

- **Dönüşüm:** Çok-atlamalı yol güvenilirliği $\prod_{e \in P} w_e$ çarpımını enbüyüklemek, $c(e) = -\ln(\max(w_e, \varepsilon)) \ge 0$ toplamını enküçüklemeye eşdeğerdir.
- **Bozulma Koşulu:** $w_e > 1$ gelirse $c(e) < 0$ olur ve Dijkstra'nın *"öncelik yığınından çıkan düğümün uzaklığı kesindir"* değişmezi bozulur.
- **En Geniş Yol Farkı:** Toplam kopmama olasılığı yerine yol üzerindeki en zayıf kenarın (darboğaz RSSI/güvenilirlik) enbüyüklenmesini amaçlar.
- **Karmaşıklık:** İkili öncelik yığını (heap) ile $O((|V|+|E|)\log|V|)$ zaman, $O(|V|+|E|)$ bellek.
