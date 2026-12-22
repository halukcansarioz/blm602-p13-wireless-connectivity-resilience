# BLM602 Çizge Teorisi ve Algoritmaları — Terminoloji Sözlüğü

Ders notları, sunumlar, sınavlar ve ödevler bu sözlükteki onaylı Türkçe karşılığı kullanır. Sözlüğün resmi kanonik dayanağı **Türkiye Bilimler Akademisi (TÜBA) Türkçe Bilim Terimleri Sözlüğü**'dür (`terim.tuba.gov.tr`, K-55). Diğer kurum ve akademik ekollerin (Türkiye Bilişim Derneği - TBD, Türk Dil Kurumu - TDK, CLRS / ODTÜ Çevirisi ve Yurdakul Ceyhun 1976 ODTÜ) karşılıkları karşılaştırma, uyumluluk ve atıf amacıyla tabloda belgelenmiştir. Değişiklikler `TERMINOLOJI_DEGISIKLIK_KAYDI.md` dosyasına yazılır.

| İngilizce | Onaylı Türkçe (TÜBA) | TBD | TDK | CLRS (ODTÜ) | Ceyhun (1976) | Eş anlamlı | Kullanılmaz | Kaynak |
|---|---|---|---|---|---|---|---|---|
| vertex (çoğul: vertices); node | düğüm | düğüm | düğüm | düğüm | düğüm | — | tepe; köşe | TÜBA, K-38, K-50 |
| edge | kenar | kenar | kenar | kenar | çizgi | hat (yalnız bir kez anılır) | ayrıt | TÜBA, K-38, K-50 |
| graph | çizge | çizge | çizge | çizge | çizge | graf (yalnız bir kez anılır) | — | TÜBA, K-38, K-55 |
| walk | yürüyüş | yürüyüş | yürüyüş | yürüyüş | yol | — | gezinti | TÜBA, K-38, K-50 |
| trail | iz | iz | iz | iz | — | — | — | TÜBA, K-38, K-55 |
| path | yol | yol | yol | yol | yol | — | patika | TÜBA, K-38, K-50 |
| cycle | döngü | çevrim / döngü | çevrim | döngü | çevre | — | çevre | TÜBA, K-38, K-50, K-55 |
| loop; self-loop | ilmek | döngü | ilmek / döngü | öz-döngü | özçevre / tekçevre | öz-döngü (yalnız bir kez anılır) | çevrim | TÜBA, K-38, K-50, K-55 |
| degree | derece | derece | derece | derece | kerte | — | — | TÜBA, K-38, İş 6 |
| in-degree | giriş derecesi | giriş derecesi | giriş derecesi | giriş derecesi | — | — | iç derece | TÜBA, K-38, İş 6 |
| out-degree | çıkış derecesi | çıkış derecesi | çıkış derecesi | çıkış derecesi | — | — | dış derece | TÜBA, K-38, İş 6 |
| degree sequence | derece dizisi | derece dizisi | derece dizisi | derece dizisi | — | — | derece dizilimi | TÜBA, K-25, İş 6 |
| graphical sequence | çizgesel dizi | çizgesel dizi | çizgesel dizi | çizgesel dizi | — | — | grafiksel dizi | TÜBA, K-25, İş 6 |
| adjacent | komşu | komşu / bitişik | komşu | komşu | komşu | — | — | TÜBA, K-38, İş 6 |
| connected | bağlı | bağlı | bağlantılı | bağlı | bağlı | — | — | TÜBA, K-38, İş 6 |
| circuit; closed trail | devre | devre | devre | devre | devre | kapalı iz | çevrim | TÜBA, K-38, İş 6 |
| directed acyclic graph (DAG) | yönlü döngüsüz çizge | yönlü döngüsüz çizge | yönlü çevrimsiz çizge | yönlü döngüsüz çizge | — | — | yönlü çevrimsiz graf | TÜBA, K-44, İş 6 |
| topological sort; topological ordering | topolojik sıralama | topolojik sıralama | topolojik sıralama | topolojik sıralama | — | — | topolojik dizilim | TÜBA, K-44, İş 6 |
| state space | durum uzayı | durum uzayı | durum uzayı | durum uzayı | — | — | hal uzayı | TÜBA, K-44, İş 6 |
| spanning tree | kapsayan ağaç | kapsayan ağaç | kapsayan ağaç | kapsayan ağaç | ağaç | — | geren ağaç; yayılan ağaç; tarayan ağaç | TÜBA, K-14, İş 6 |
| minimum spanning tree (MST) | minimum kapsayan ağaç | en küçük kapsayan ağaç | en küçük kapsayan ağaç | en küçük kapsayan ağaç | — | — | en küçük geren ağaç | TÜBA, K-14, İş 6 |
| cut vertex; articulation point | kesme düğümü | kesme düğümü | eklem noktası | eklem noktası | eklem düğümü | — | kesit köşe; eklem noktası; kesit tepe | TÜBA, K-38, İş 6 |
| bridge; cut-edge | köprü | köprü | köprü | köprü | köprü | kesme kenarı | kesit ayrıt | TÜBA, K-38, İş 6 |
| bipartite graph | iki parçalı çizge | iki parçalı çizge | iki parçalı çizge | iki parçalı çizge | iki parçalı çizge | — | iki bölmeli graf; bipartit graf | TÜBA, K-14, İş 6 |
| matching | eşleşme | eşleşme | eşleşme | eşleme / eşleşme | — | — | eşleme | TÜBA, K-14, İş 6 |
| vertex cover | düğüm örtüsü | düğüm örtüsü | düğüm kaplaması | düğüm örtüsü | — | düğüm kaplaması (yalnız bir kez anılır) | köşe kaplaması; tepe örtüsü | TÜBA, K-38, K-50, İş 6 |
| independent set; stable set | bağımsız küme | bağımsız küme | bağımsız küme | bağımsız küme | — | — | — | TÜBA, K-14, İş 6 |
| clique | klik | klik | klik | klik | — | — | öbek | TÜBA, K-14, İş 6 |
| chromatic number | kromatik sayı | kromatik sayı | kromatik sayı | kromatik sayı | — | boyama sayısı | — | TÜBA, K-14, İş 6 |
| edge relaxation | kenar gevşetme | kenar gevşetme | gevşetme | kenar gevşetme | — | — | rahatlatma | TÜBA, K-14, İş 6 |
| admissible heuristic | kabul edilebilir sezgisel | kabul edilebilir sezgisel | kabul edilebilir buluşsal | — | — | — | buluşsal | TÜBA, K-14, İş 6 |
| consistent heuristic; monotone heuristic | tutarlı sezgisel | tutarlı sezgisel | tutarlı buluşsal | — | — | — | — | TÜBA, K-14, İş 6 |
| simple graph | basit çizge | — | — | — | — | — | — | K-13, K-55 (H07 onayı 08.11.2026) |
| unordered pair | sırasız çift | — | — | — | — | — | — | K-13, K-55 (H07 onayı 08.11.2026) |
| quantifier | niceleyici | — | — | — | — | — | — | K-13, K-55 (H07 onayı 08.11.2026) |
| conditional statement | koşullu önerme | — | — | — | — | — | — | K-13, K-55 (H07 onayı 08.11.2026) |
| parallel edge | paralel kenar | — | — | — | — | — | — | K-13, K-55 (H07 onayı 08.11.2026) |
| contrapositive | karşıt ters | — | — | — | — | — | — | K-13, K-55 (H07 onayı 08.11.2026) |
| source | kaynak | kaynak | kaynak | kaynak | — | — | — | TÜBA, K-55, İş B (H08) |
| sink | batan | batan | batan | batan | — | — | kuyu | TÜBA, K-55, İş B (H08) |
| 2-switch | 2-anahtarlama | 2-anahtarlama | — | — | — | 2-takas (yalnız bir kez anılır) | — | TÜBA, K-55, İş B (H08) |
| implicit graph | örtük çizge | örtük çizge | — | — | — | — | — | TÜBA, K-55, İş B (H08) |
| realization | gerçekleme | gerçekleme | gerçekleştirme | gerçekleştirme | — | — | — | TÜBA, K-55, İş B (H08) |
| transitive tournament | geçişli turnuva | geçişli turnuva | — | — | — | — | — | TÜBA, K-55, İş B (H08) |
| linear extension | doğrusal genişleme | doğrusal genişleme | — | — | — | — | — | TÜBA, K-55, İş B (H08) |
| successor function | ardıl fonksiyonu | ardıl fonksiyonu | ardıl işlevi | ardıl fonksiyonu | — | — | — | TÜBA, K-55, İş B (H08) |
| branching factor | dallanma çarpanı | dallanma çarpanı | — | dallanma faktörü | — | — | — | TÜBA, K-55, İş B (H08) |
| incidence | ilişiklik | ilişiklik | ilişme / ilişiklik | ilişiklik | — | — | — | TÜBA, K-13, K-55, K-68 |
| degree-preserving rewiring | derece koruyucu dönüşüm | — | — | — | — | derece koruyan yeniden bağlama | — | K-13, K-55, K-68 |
| queue | kuyruk | kuyruk | kuyruk | kuyruk | — | — | sıra (veri yapısı anlamında) | TÜBA, K-13, K-55, K-68 |
| priority queue | öncelik kuyruğu | öncelik kuyruğu | öncelik kuyruğu | öncelik kuyruğu | — | — | — | TÜBA, K-13, K-55, K-68 |
| adjacency list | komşuluk listesi | komşuluk listesi | komşuluk listesi | komşuluk listesi | — | — | bitişiklik listesi | TÜBA, K-13, K-55, K-68 |
| adjacency matrix | komşuluk matrisi | komşuluk matrisi | komşuluk matrisi | komşuluk matrisi | komşuluk dizeyi | — | bitişiklik matrisi | TÜBA, K-13, K-55, K-68 |
| strongly connected component (SCC) | güçlü bağlantılı bileşen | güçlü bağlı bileşen | güçlü bağlantılı bileşen | kuvvetli bağlı bileşen | — | güçlü bağlı bileşen | — | TÜBA, K-13, K-55, K-68 |
| lexicographic order | sözlük sırası | sözlük sırası | sözlük sırası | — | — | sözlüksel sıralama | — | TÜBA, K-13, K-55, K-68 |
| minimal element | minimal eleman | minimal eleman | en küçük eleman | — | — | — | — | TÜBA, K-13, K-55, K-68 |
| loop invariant | döngü değişmezi | döngü değişmezi | — | döngü değişmezi | — | — | çevrim sabiti | TÜBA, K-13, K-55, K-68 |
| back edge | geri kenar | geri kenar | — | geri kenar | — | — | geri ayrıt | TÜBA, K-13, K-55, K-68 |
| isomorphism | eşbiçimlilik | — | — | — | — | izomorfizm (yalnız bir kez anılır) | — | TÜBA: eşbiçimlilik (müh.); izomorfi, eşyapı dönüşümü (doğa); çizge eşyapılılığı; TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| graph invariant | çizge değişimsizi | — | — | — | — | — | — | TÜBA: değişmez (doğa); değişimsiz (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| automorphism | otomorfi | — | — | — | — | — | — | TÜBA: otomorfi (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| incidence matrix | çakışım matrisi | — | — | — | — | — | — | TÜBA: çakışım matrisi (müh.); çizgenin üzerindelik matrisi (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| compressed sparse row (CSR) | sıkıştırılmış seyrek satır | — | — | — | — | — | — | TÜBA'da madde yok (yalnız seyrek matris); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| transitive closure | geçişli kapanış | — | — | — | — | — | — | TÜBA'da madde yok (kapanış, doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| shortest path tree | en kısa yol ağacı | — | — | — | — | — | — | TÜBA'da madde yok (en kısa yol problemi, müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| Eulerian circuit | Euler turu | — | — | — | — | — | — | TÜBA: Euler turu (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| Hamiltonian cycle | Hamilton döngüsü | — | — | — | — | — | — | TÜBA: Hamilton döngüsü; Hamilton turu (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| Chinese postman problem | Çinli postacı problemi | — | — | — | — | — | — | TÜBA'da madde yok; TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| planar graph | düzlemsel çizge | — | — | — | — | — | — | TÜBA: düzlemsel çizge (doğa, müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| face | yüz | — | — | — | — | — | — | TÜBA: çizge yüzü (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| dual graph | eşiz çizge | — | — | — | — | — | — | TÜBA: eşiz (müh.); kendi eşizi olan çizge (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| subdivision | altbölüm | — | — | — | — | — | — | TÜBA: ayrıt altbölümü (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| minor | minör | — | — | — | — | — | — | TÜBA: çizgenin minörü (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| network flow | ağ akışı | — | — | — | — | — | — | TÜBA'da madde yok (akış, doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| capacity | kapasite | — | — | — | — | — | — | TÜBA: kapasite (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| cut | kesi | — | — | — | — | — | — | TÜBA: kesi (müh.); kaynak-yutak kesisi; kesi kümesi; TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| augmenting path | artıran yol | — | — | — | — | — | — | TÜBA: artıran yol (müh.); artımlı patika (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| residual network | kapasite artışı ağı | — | — | — | — | — | — | TÜBA: kalıntı ağ (doğa); kapasite artışı ağı (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| vertex connectivity | düğüm bağlantılılığı | — | — | — | — | — | — | TÜBA: düğüm bağlantılılığı (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| edge connectivity | kenar bağlantılılığı | — | — | — | — | — | — | TÜBA: ayrıt bağlantılılığı (doğa); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| assignment problem | atama problemi | — | — | — | — | — | — | TÜBA: atama problemi (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| edge coloring | kenar renklendirme | — | — | — | — | — | — | TÜBA: ayrıt boyama (doğa); ayrıt renklendirme (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| chromatic index | kromatik indeks | — | — | — | — | — | — | TÜBA: ayrıt kromatik sayısı, ayrıt renk sayısı (doğa); kromatik indeks (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| approximation ratio | yaklaşım oranı | — | — | — | — | — | — | TÜBA'da madde yok; TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| set cover | küme kaplama | — | — | — | — | — | — | TÜBA: küme kaplama (müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| uniform-cost search | düzgün maliyetli arama | — | — | — | — | — | — | TÜBA'da madde yok; TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| iterative deepening | yinelemeli derinleşen arama | — | — | — | — | — | — | TÜBA'da madde yok; TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| bidirectional search | çift yönlü arama | — | — | — | — | — | — | TÜBA'da madde yok (çift yönlü, müh. elk.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| frontier | sınır | — | — | — | — | — | — | TÜBA'da madde yok (sınır noktası, doğa; etkililik sınırı, müh.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| Laplacian matrix | Laplace matrisi | — | — | — | — | — | — | TÜBA: Laplace matrisi (müh. elk.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| algebraic connectivity | cebirsel bağlantılılık | — | — | — | — | — | — | TÜBA'da madde yok; TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| random walk | rasgele yürüyüş | — | — | — | — | — | — | TÜBA: rasgele yürüyüş (müh. ist.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| stationary distribution | denge dağılımı | — | — | — | — | — | — | TÜBA: denge dağılımı (müh. ist.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| damping factor | sönüm oranı | — | — | — | — | — | — | TÜBA: sönüm oranı (müh. mak.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| message passing | mesaj geçişi | — | — | — | — | — | — | TÜBA: mesaj geçişi (müh. ist.); TBD/TDK/CLRS-TR erişilemedi [DOĞRULANMADI]; K-13 (19.11.2026 onayı) |
| absorbing state | yutucu durum | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| aggregate method | toplama yöntemi | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| amortized cost | amortize maliyet | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| antichain | karşıtzincir | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| antisymmetric | ters simetrik | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| asymptotic lower bound | asimptotik alt sınır | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| asymptotic upper bound | asimptotik üst sınır | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| average-case complexity | beklenen durum karmaşıklığı | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| basic operation | temel işlem | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| Bayes' rule | Bayes kuralı | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| best-case complexity | en iyi durum karmaşıklığı | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| big-O notation | büyük O gösterimi | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| bijection | birebir örten fonksiyon | — | — | — | — | — | — | K-13 (M02, M03, 27.11.2026 onayı) |
| binary relation | ikili bağıntı | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| binomial coefficient | binom katsayısı | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| binomial distribution | binom dağılımı | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| block | blok | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| blossom | çiçek | — | — | — | — | — | — | K-13 (2027-28, 27.11.2026 onayı) |
| breadth-first search | enlemesine arama | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| call stack | çağrı yığıtı | — | — | — | — | — | — | K-13 (H10/M04, 27.11.2026 onayı) |
| call tree | çağrı ağacı | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| cardinality | kardinalite | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| Cartesian product | kartezyen çarpım | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| ceiling function | tavan fonksiyonu | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| chain | zincir | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| characteristic equation | karakteristik denklem | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| characteristic polynomial | karakteristik polinom | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| characteristic root | karakteristik kök | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| chromatic polynomial | kromatik polinom | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| closed form | kapalı biçim | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| closed walk | kapalı yürüyüş | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| codomain | değer kümesi | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| cofactor | eş çarpan | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| combination | kombinasyon | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| comparable | karşılaştırılabilir | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| complement | tümleyen | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| complete graph | tam çizge | — | — | — | — | — | — | K-13 (M01, M03, 27.11.2026 onayı) |
| composition | bileşke | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| conditional probability | koşullu olasılık | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| connected component | bağlı bileşen | — | — | — | — | — | — | K-13 (M01, M02, M06, 27.11.2026 onayı) |
| connection relation | bağlantı bağıntısı | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| converse | karşıt | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| cost model | maliyet modeli | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| counterexample | karşı örnek | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| covariance | kovaryans | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| cover pair | örtme çifti | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| cross edge | çapraz kenar | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| dense graph | yoğun çizge | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| depth-first search | derinlemesine arama | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| depth-limited search | derinlik sınırlı arama | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| determinant | determinant | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| difference | fark | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| difference equation | fark denklemi | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| direct proof | doğrudan ispat | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| directed graph | yönlü çizge | — | — | — | — | — | — | K-13 (M02, M04, 27.11.2026 onayı) |
| discovery time | keşif zamanı | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| distance matrix | uzaklık matrisi | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| divide-and-conquer | böl-ve-fethet | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| divide-and-conquer recurrence | böl-ve-fethet bağıntısı | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| domain | tanım kümesi | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| dominant eigenvalue | baskın özdeğer | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| double counting | çift sayma | — | — | — | — | — | — | K-13 (M01, M03, 27.11.2026 onayı) |
| doubling ratio test | çifte oran testi | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| dynamic array | dinamik dizi | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| dynamic programming | dinamik programlama | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| eigenvalue | özdeğer | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| eigenvector | özvektör | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| eigenvector centrality | özvektör merkeziliği | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| element | eleman | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| equivalence class | denklik sınıfı | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| equivalence relation | denklik bağıntısı | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| event | olay | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| exhaustive search | tam arama | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| expected value | beklenen değer | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| experimental measurement protocol | deneysel ölçüm protokolü | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| extremal principle | ekstremal ilke | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| factorial | faktöriyel | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| finishing time | bitiş zamanı | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| forest | orman | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| forward edge | ileri kenar | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| full binary tree | tam ikili ağaç | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| function | fonksiyon | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| growth class | büyüme sınıfı | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| Hasse diagram | Hasse çizimi | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| identity matrix | birim matris | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| inclusion-exclusion principle | içerme-dışlama ilkesi | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| independent events | bağımsız olaylar | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| indicator variable | gösterge değişkeni | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| initial condition | başlangıç koşulu | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| injective | birebir | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| input size | girdi boyutu | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| intermediate vertex | ara düğüm | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| internal vertex | iç düğüm | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| intersection | kesişim | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| inverse | ters | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| inverse function | ters fonksiyon | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| inverse image | ters görüntü | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| irreflexive | yansımasız | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| isolated vertex | yalıtılmış düğüm | — | — | — | — | — | — | K-13 (M01, M03, M07, 27.11.2026 onayı) |
| isomorphic | eşbiçimli | — | — | — | — | — | — | K-13 (M01, M02, M03, M06, 27.11.2026 onayı) |
| labeled graph | etiketli çizge | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| law of total probability | toplam olasılık kuralı | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| leaf | yaprak | — | — | — | — | — | — | K-13 (M01, M03, 27.11.2026 onayı) |
| linear homogeneous recurrence relation with constant coefficients | sabit katsayılı doğrusal homojen bağıntı | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| linear nonhomogeneous recurrence relation | sabit katsayılı doğrusal homojen olmayan bağıntı | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| linearity of expectation | beklenen değerin doğrusallığı | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| little-o | küçük o | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| log-log slope | log-log eğim | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| logically equivalent | mantıksal eşdeğer | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| lowpoint | low değeri | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| Markov chain | Markov zinciri | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| Markov's inequality | Markov eşitsizliği | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| mathematical induction | matematiksel tümevarım | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| matrix | matris | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| matrix product | matris çarpımı | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| maximal clique | maksimal klik | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| maximal element | maksimal eleman | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| merge sort | birleştirmeli sıralama | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| monochromatic triangle | tek renkli üçgen | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| multiset | çoklu küme | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| negation | değilleme | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| negative cycle | negatif döngü | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| optimal substructure | en iyi alt yapı | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| ordered pair | sıralı ikili | — | — | — | — | — | — | K-13 (M02, M03, 27.11.2026 onayı) |
| orthogonal | dik | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| orthonormal | birimdik | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| overlapping subproblems | örtüşen alt problemler | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| partial order | kısmi sıralama | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| partially ordered set | kısmi sıralı küme | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| particular solution | özel çözüm | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| partition | bölüntü | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| Pascal's formula | Pascal formülü | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| path compression | yol sıkıştırma | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| permutation | permütasyon | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| pigeonhole principle | güvercin yuvası ilkesi | — | — | — | — | — | — | K-13 (M01, M03, 27.11.2026 onayı) |
| positive semidefinite | pozitif yarı tanımlı | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| potential method | potansiyel yöntemi | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| power method | kuvvet yöntemi | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| predicate | yüklem | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| probabilistic method | olasılıksal yöntem | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| probability space | olasılık uzayı | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| product rule | çarpma kuralı | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| proof by contradiction | çelişki ile ispat | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| proper coloring | uygun boyama | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| proposition | önerme | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| quadratic form | ikinci dereceden biçim | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| Ramsey number | Ramsey sayısı | — | — | — | — | — | — | K-13 (M03, M07, 27.11.2026 onayı) |
| random graph | rasgele çizge | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| random variable | rasgele değişken | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| Rayleigh quotient | Rayleigh bölümü | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| recurrence relation | özyineleme bağıntısı | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| recursion | özyineleme | — | — | — | — | — | — | K-13 (H10/M04, 27.11.2026 onayı) |
| recursion tree | özyineleme ağacı | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| reflexive | yansımalı | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| root of multiplicity two | çift katlı kök | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| sample space | örnek uzayı | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| set | küme | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| signless Laplacian | işaretsiz Laplace matrisi | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| sparse | seyrek | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| sparse graph | seyrek çizge | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| spectrum | spektrum | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| stack | yığıt | — | — | — | — | — | — | K-13 (H10/M04, 27.11.2026 onayı) |
| strong induction | güçlü tümevarım | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| structural induction | yapısal tümevarım | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| subset | alt küme | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| sum rule | toplama kuralı | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| surjective | örten | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| symmetric | simetrik | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| symmetric difference | simetrik fark | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| symmetric matrix | simetrik matris | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| system of linear difference equations | doğrusal fark denklemi sistemi | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| tail probability | kuyruk olasılığı | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| tight bound | sıkı sınır | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| total order | tam sıralama | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| total variation distance | toplam değişim uzaklığı | — | — | — | — | — | — | K-13 (M07, 27.11.2026 onayı) |
| transition matrix | geçiş matrisi | — | — | — | — | — | — | K-13 (M06, M07, 27.11.2026 onayı) |
| transitive | geçişli | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| transitive reduction | geçişli indirgeme | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| transpose | devrik | — | — | — | — | — | — | K-13 (M06, 27.11.2026 onayı) |
| traveling salesman problem | gezgin satıcı problemi | — | — | — | — | — | — | K-13 (M03, 27.11.2026 onayı) |
| tree | ağaç | — | — | — | — | — | — | K-13 (M01, M03, M06, 27.11.2026 onayı) |
| tree edge | ağaç kenarı | — | — | — | — | — | — | K-13 (H10, 27.11.2026 onayı) |
| truth table | doğruluk tablosu | — | — | — | — | — | — | K-13 (M01, 27.11.2026 onayı) |
| union | birleşim | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| union by size | boyuta göre birleşim | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| union-find | birleşim-bul | — | — | — | — | — | — | K-13 (M02, M05, 27.11.2026 onayı) |
| Warshall's algorithm | Warshall algoritması | — | — | — | — | — | — | K-13 (M02, 27.11.2026 onayı) |
| weighted directed graph | ağırlıklı yönlü çizge | — | — | — | — | — | — | K-13 (M04, 27.11.2026 onayı) |
| witness | tanık | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| worst-case complexity | en kötü durum karmaşıklığı | — | — | — | — | — | — | K-13 (M05, 27.11.2026 onayı) |
| heap | yığın | — | — | — | — | — | öbek | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı); stack = yığıt ile ayrım korunur |
| binary heap | ikili yığın | — | — | — | — | — | ikili öbek | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| settled vertex | kesinleşmiş düğüm | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| lazy deletion | tembel silme | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| stale entry | bayat kayıt | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| early stopping; early termination | erken durma | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| condensation (graph) | yoğunlaştırma | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| weakly connected | zayıf bağlantılı | — | — | — | — | — | zayıf bağlı | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı); güçlü bağlantılı bileşen ile tutarlılık |
| slack; float | bolluk | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| critical path | kritik yol | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| level (in BFS) | seviye | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| parent | ebeveyn | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| greedy best-first search | açgözlü en iyi-ilk arama | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| weighted A* | ağırlıklı A* | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| widest path; bottleneck path | en geniş yol | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| potential (Johnson) | potansiyel | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| reweighting | yeniden ağırlıklandırma | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| principle of optimality | optimallik ilkesi | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| cost-to-go (h*) | kalan maliyet | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| scalability | ölçeklenebilirlik | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| memory footprint | bellek ayak izi | — | — | — | — | — | — | K-13 (Bölüm 1–3 devamı, 03.12.2026 onayı) |
| cache | önbellek | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| cache line | önbellek satırı | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| cache miss | önbellek ıskası | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| cache locality | önbellek yerelliği | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| spatial locality | uzamsal yerellik | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| temporal locality | zamansal yerellik | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| prefetching | önceden getirme | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| branch prediction | dal tahmini | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| array of structures (AoS) | yapıların dizisi | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| structure of arrays (SoA) | dizilerin yapısı | — | — | — | — | — | dizi yapılarının yapısı | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| vectorization (SIMD) | vektörleştirme | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| memory bandwidth | bellek bant genişliği | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| pointer chasing | işaretçi kovalama | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| loop tiling; loop blocking | döngü döşeme | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| vertex reordering | yeniden numaralandırma | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| profiling | profil çıkarma | — | — | — | — | — | — | K-13 (7.7–7.8 donanım terimleri, 03.12.2026 onayı) |
| multigraph | çoklu çizge | — | — | — | — | — | multigraf | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| pseudograph | sözde çizge | — | — | — | — | — | pseudograf; ilmekli çoklu çizge | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı); önerilen "ilmekli çoklu çizge" yerine |
| handshake lemma | el sıkışma lemması | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| Eulerian trail; Eulerian path | Euler izi | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı); trail = iz ile tutarlı |
| arc (directed edge) | ok | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| weighted graph | ağırlıklı çizge | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| cache hit | önbellek isabeti | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı); cache miss = önbellek ıskası ile çift |
| latency | gecikme | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| register | yazmaç | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| main memory | ana bellek | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| Prüfer code; Prüfer sequence | Prüfer kodu | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| matrix-tree theorem | matris-ağaç teoremi | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı); Kirchhoff |
| 2-coloring | 2-boyama | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı); uygun boyama ile tutarlı |
| vertex-centric model | düğüm merkezli hesaplama | — | — | — | — | — | — | K-13 (Bölüm 1 terimleri, 09.12.2026 onayı) |
| parenthesis theorem | parantez teoremi | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| white-path theorem | beyaz yol teoremi | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| ancestor | ata | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| descendant | torun | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| white vertex | beyaz düğüm | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı); üç renkli işaretleme |
| gray vertex | gri düğüm | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı); üç renkli işaretleme |
| black vertex | siyah düğüm | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı); üç renkli işaretleme |
| deadlock | kilitlenme | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı); ek dersin bekleyen listesindeki madde de bununla karşılandı |
| wait-for graph | bekleme çizgesi | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| backtracking | geri izleme | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| call graph | çağrı çizgesi | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| stack overflow | yığıt taşması | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| earliest start (ES) | en erken başlama | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| earliest finish (EF) | en erken bitiş | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| latest start (LS) | en geç başlama | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| latest finish (LF) | en geç bitiş | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| critical path method (CPM) | kritik yol yöntemi | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| reverse graph; transpose graph | ters çizge | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı); matrisin devriği (transpose = devrik) ile karıştırılmaz |
| bow-tie structure | papyon yapısı | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı); web çizgesi |
| 2-SAT; 2-satisfiability | 2-doyurulabilirlik (2-SAT) | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| implication graph | gerektirme çizgesi | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| orientation | yönlendirme | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı) |
| strong orientation | güçlü yönlendirme | — | — | — | — | — | — | K-13 (Bölüm 2 Ders 7–9, 10.12.2026 onayı); strongly orientable = güçlü yönlendirilebilir |
