# Algoritma Kartı — Merkezi Laplasyen ($\lambda_2$) ve Dağıtık Güç İterasyonu

- **Tanım:** Ağırlıklı Laplasyen $L = D - W$'nin ikinci en küçük özdeğeri $\lambda_2$ (Fiedler değeri), $\lambda_2 > 0 \iff G$ bağlantılıdır; ancak $\lambda_2 > 0$ tek başına 2-kenar-bağlılık **kanıtlamaz**.
- **Dağıtık Kestirim:** $T = \alpha I - L$ operatörüyle 1-atlamalı komşu mesajlaşması yapılır; her adımda ortogonalizasyon (`y -= mean(y)`) uygulanır.
- **Başlangıç Anomalisi:** Deterministik vektör Fiedler özvektörüne dik düşerse yakınsama çöker; tohumlu/sıcak başlangıçlı vektör sapmayı önler.
- **Karmaşıklık:** Yoğun merkezi `eigvalsh` $O(|V|^3)$, seyrek dağıtık adım $O(K \cdot |E_{\text{seyrek}}|)$.
