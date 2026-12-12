# Bab 5. Hasil dan Pembahasan

## 5.1 Hasil Perbandingan Keempat Algoritme

Seluruh skenario pengujian (S1 hingga S4) telah dijalankan terhadap empat algoritme pencarian mandiri (**BFS**, **UCS**, **GBFS**, dan **A\***) pada graf jaringan jalan OpenStreetMap wilayah Dramaga, Kabupaten Bogor (3.610 simpul, 8.227 sisi berarah unik). Seluruh uji validitas topologi (`validate_path`) dan konsistensi optimalitas (`UCS == A*`) lulus pada keempat skenario. Hasil lengkap eksperimen disajikan pada **Tabel 5.1**, sedangkan ringkasan efisiensi reduksi ekspansi simpul A\* dibandingkan UCS dirangkum pada **Tabel 5.2**.

**Tabel 5.1 Perbandingan Performa BFS, UCS, GBFS, dan A\* pada Empat Skenario Wilayah Dramaga**

| Skenario | Rute (Garis Lurus) | Algoritme | Jarak Tempuh (m) | Selisih vs Optimal (%) | Jumlah Sisi (*Hops*) | Simpul Diekspansi | Waktu (ms) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **S1** | Gerbang Utama IPB → Rektorat/GWW IPB *(353,6 m)* | BFS | 385,56 | 0,00% | 7 | 75 | 0,161 |
| | | UCS | 385,56 | 0,00% | 7 | 34 | 0,057 |
| | | GBFS | 385,56 | 0,00% | 7 | 13 | 0,063 |
| | | **A\*** | **385,56** | **0,00%** | **7** | **8** | **0,034** |
| **S2** | LSI/FMIPA IPB → Pasar Dramaga *(2.012,4 m)* | BFS | 3.457,26 | +19,24% | **24** | 444 | 0,486 |
| | | UCS | 2.899,50 | 0,00% | 28 | 532 | 0,626 |
| | | GBFS | 3.994,83 | +37,78% | 45 | 112 | 0,302 |
| | | **A\*** | **2.899,50** | **0,00%** | **28** | **60** | **0,360** |
| **S3** | Cangkurawok → RS Medika Dramaga *(3.110,8 m)* | BFS | 6.937,54 | +38,15% | **54** | 1.835 | 1,776 |
| | | UCS | 5.021,64 | 0,00% | 63 | 1.213 | 1,481 |
| | | GBFS | 7.849,65 | +56,32% | 85 | 296 | 0,781 |
| | | **A\*** | **5.021,64** | **0,00%** | **63** | **615** | **1,879** |
| **S4** | Cangkurawok → Terminal Laladon *(4.123,7 m)* | BFS | 7.004,70 | +28,45% | **57** | 2.083 | 3,744 |
| | | UCS | 5.453,11 | 0,00% | 68 | 1.567 | 2,847 |
| | | GBFS | 5.610,68 | +2,89% | 70 | 97 | 0,441 |
| | | **A\*** | **5.453,11** | **0,00%** | **68** | **465** | **1,603** |

**Tabel 5.2 Ringkasan Efisiensi Eksplorasi Simpul A\* Dibandingkan UCS**

| Skenario | Rasio Detour ($d_{\text{opt}} / h_{\text{awal}}$) | Simpul Diekspansi UCS | Simpul Diekspansi A\* | Reduksi Eksplorasi A\* vs UCS |
| :---: | :---: | :---: | :---: | :---: |
| **S1** | 1,09 | 34 | 8 | **76,47%** |
| **S2** | 1,44 | 532 | 60 | **88,72%** |
| **S3** | 1,61 | 1.213 | 615 | **49,30%** |
| **S4** | 1,32 | 1.567 | 465 | **70,33%** |

---

## 5.2 Visualisasi Grafik Perbandingan dan Peta Rute

Untuk melengkapi evaluasi kuantitatif pada **Tabel 5.1**, berikut disajikan tiga kelompok visualisasi yang dihasilkan langsung dari eksekusi `notebook/topik1_pencarian_rute_osm_dramaga.ipynb`:

![Gambar 5.1 Grafik Batang Perbandingan Jarak Tempuh, Jumlah Simpul Diekspansi, dan Waktu Eksekusi pada S1–S4](images/gambar_5_1_grafik_perbandingan_metrik.png)

**Gambar 5.1** *Grafik batang perbandingan jarak tempuh (meter), jumlah simpul yang diekspansi, dan waktu eksekusi (ms) keempat algoritme pada skenario S1–S4.*

Grafik pada **Gambar 5.1** memperlihatkan secara kontras bahwa batang **UCS** dan **A\*** selalu sejajar pada nilai jarak tempuh minimum, namun batang jumlah simpul yang diekspansi **A\*** jauh lebih rendah dibandingkan **UCS** maupun **BFS** pada seluruh skenario.

![Gambar 5.2 Visualisasi Peta Perbandingan Rute Keempat Algoritme pada Skenario S4](images/gambar_5_2_peta_rute_s4.png)

**Gambar 5.2** *Visualisasi perbandingan rute keempat algoritme pada skenario S4 (Gerbang Belakang IPB / Cangkurawok → Terminal Laladon).*

Pada **Gambar 5.2** terlihat bahwa UCS dan A\* memilih koridor yang sama persis (`5.453,11 m`), sedangkan BFS menyimpang ke ruas jalan dengan jumlah segmen lebih sedikit (`57 hops`) tetapi memutar hingga `7.004,70 m`.

![Gambar 5.3 Visualisasi Peta Perbandingan Rute Keempat Algoritme pada Skenario S3](images/gambar_5_3_peta_rute_s3.png)

**Gambar 5.3** *Visualisasi perbandingan rute keempat algoritme pada skenario S3 (Gerbang Belakang IPB / Cangkurawok → RS Medika Dramaga).*

Pada **Gambar 5.3** terlihat jelas bagaimana GBFS tertarik ke arah garis lurus menuju RS Medika Dramaga, masuk ke kawasan jalan lokal/berbelok yang tidak langsung terhubung ke koridor utama, lalu terpaksa memutar panjang hingga `7.849,65 m` (`85 hops`).

---

## 5.3 Analisis Perbandingan Antaralgoritme

### 5.3.1 Mengapa Rute Terpendek Berdasarkan Jumlah Sisi (BFS) Tidak Selalu Paling Murah Berdasarkan Jarak Tempuh

Hasil pada skenario **S2**, **S3**, dan **S4** memberikan bukti empiris yang kuat bahwa meminimalkan jumlah sisi (*hops*) tidak ekuivalen dengan meminimalkan total jarak tempuh pada graf berbobot nyata:
* Pada **S2 (LSI/FMIPA IPB → Pasar Dramaga)**, BFS hanya melalui **24 sisi** (lebih sedikit 4 sisi dibandingkan rute optimal UCS/A\* yang memerlukan **28 sisi**), namun total jarak tempuhnya **3.457,26 m**—lebih panjang **557,76 m (+19,24%)** dari solusi optimal (`2.899,50 m`).
* Pola serupa bahkan lebih mencolok pada **S3** (**54 sisi** berbanding **63 sisi**, tetapi jarak BFS lebih jauh **+38,15%** atau hampir 1,92 km lebih panjang) dan **S4** (**57 sisi** berbanding **68 sisi**, jarak BFS lebih jauh **+28,45%**).

Penyebab utamanya adalah **heterogenitas panjang ruas jalan** pada jaringan jalan Dramaga, yang berkisar dari **1,31 m** hingga **765,26 m** (rata-rata **65,53 m**). Karena BFS memperlakukan setiap sisi seolah-olah berbobot seragam ($w = 1$), BFS cenderung memilih jalur yang melewati sedikit persimpangan tetapi terdiri atas segmen-segmen jalan yang sangat panjang. Sebaliknya, rute optimal UCS dan A\* melewati lebih banyak persimpangan pendek di dalam/sekitar kawasan yang secara kumulatif menghasilkan jarak fisik lebih pendek.

### 5.3.2 Hubungan Heuristik, Biaya Solusi, dan Eksplorasi Simpul

Perbandingan antara **UCS**, **GBFS**, dan **A\*** memperlihatkan peran fundamental keseimbangan antara biaya aktual $g(n)$ dan estimasi heuristik $h(n)$:

1. **UCS ($f(n) = g(n)$):** Tanpa panduan arah menuju tujuan, UCS memperluas pencarian secara konsentris ke segala arah berdasarkan jarak dari titik awal. Akibatnya, UCS selalu menjamin optimalitas, tetapi mengekspansi simpul dalam jumlah sangat besar (misalnya **1.567 simpul** atau sekitar 43% dari seluruh simpul graf Dramaga pada S4).
2. **GBFS ($f(n) = h(n)$):** Dengan hanya mengikuti penurunan jarak garis lurus, GBFS mengekspansi simpul jauh lebih sedikit dibandingkan UCS (hanya **97 simpul** pada S4 dan **112 simpul** pada S2) serta mencatat waktu eksekusi tercepat pada S2–S4. Namun, pengabaian biaya aktual $g(n)$ membuat GBFS bersifat *myopic* (berpandangan sempit): begitu jalur lokal yang tampak paling dekat secara garis lurus menemui belokan memutar atau jalan satu arah, GBFS tidak mengoreksi pilihan awalnya secara optimal. Hal ini menyebabkan lonjakan biaya sebesar **+37,78%** pada S2 dan **+56,32%** pada S3.
3. **A\* ($f(n) = g(n) + h(n)$):** Dengan heuristik Haversine yang *admissible* dan *consistent*, A\* **selalu mencapai biaya optimal yang identik dengan UCS** pada keempat skenario, sekaligus memangkas jumlah simpul yang diekspansi sebesar **49,30% hingga 88,72%** (**Tabel 5.2**).
4. **Catatan Kritis tentang Waktu Eksekusi (*Runtime Overhead*):** Hal menarik terlihat pada **S3**, di mana A\* mengekspansi simpul hampir setengah dari UCS (**615** vs **1.213 simpul**), namun waktu eksekusinya sedikit lebih lama (**1,879 ms** vs **1,481 ms**). Fenomena ini terjadi karena setiap kali A\* mengevaluasi tetangga, A\* harus menjalankan fungsi trigonometri Haversine (`math.sin`, `math.cos`, `math.atan2`), sedangkan UCS hanya melakukan operasi penjumlahan *floating-point* sederhana (`g_curr + weight`). Pada graf berukuran menengah (~3.600 simpul) dengan rasio *detour* tinggi seperti S3 ($d_{\text{opt}}/h_{\text{awal}} = 1{,}61$), *overhead* perhitungan heuristik per simpul dapat menyaingi penghematan jumlah ekspansi simpul.

### 5.3.3 Pengaruh Topologi Jalan dan Variasi Skenario

Performa relatif keempat algoritme sangat dipengaruhi oleh topologi lokal dan jarak skenario:
* Pada **S1 (jarak pendek, rasio *detour* 1,09)**, rute internal kampus relatif lurus sehingga keempat algoritme menghasilkan jalur yang identik (`385,56 m`, 7 *hops*). Jika kesimpulan hanya diambil dari S1, maka kelemahan BFS dan GBFS tidak akan terlihat sama sekali.
* Sebaliknya, pada **S3 (rasio *detour* 1,61)**, jarak tempuh jalan raya jauh lebih panjang dibandingkan jarak garis lurus akibat hambatan topografi/kompleks kampus dan jalur penghubung. Semakin besar rasio *detour*, semakin longgar batas bawah heuristik Haversine ($h(n) \ll h^*(n)$), sehingga penghematan ekspansi A\* terhadap UCS menyusut dari **88,72% (S2)** menjadi **49,30% (S3)** dan penalti suboptimal GBFS melonjak hingga **+56,32%**.

Temuan ini menegaskan pentingnya pengujian pada berbagai karakteristik rute dan **menghindari klaim generalisasi berdasarkan satu percobaan tunggal**.

---

## 5.4 Analisis Kesalahan dan Keterbatasan

1. **Suboptimalitas pada GBFS dan BFS:**  
   Penyimpangan biaya terbesar terjadi pada **GBFS di S3 (+56,32%)** dan **S2 (+37,78%)** serta **BFS di S3 (+38,15%)**. Kedua hal ini bukan merupakan galat implementasi (*bug*), melainkan konsekuensi teoretis yang terkonfirmasi secara empiris: GBFS tidak mempertimbangkan $g(n)$ dan BFS tidak mempertimbangkan bobot jarak `length`.
2. **Keterbatasan Model Statis Berbasis Jarak:**  
   Rute terpendek secara meter belum tentu merupakan rute tercepat di lapangan. Di wilayah Dramaga—khususnya koridor Jalan Raya Dramaga menuju Pasar Dramaga dan Terminal Laladon—kemacetan, lebar jalan, jalan berlubang, dan lampu lalu lintas sangat memengaruhi waktu tempuh aktual. Rute optimal berbasis jarak terkadang melintasi jalan permukiman sempit yang kurang nyaman bagi kendaraan roda empat.
3. **Variabilitas Pengukuran Waktu Eksekusi:**  
   Waktu eksekusi berada pada orde sub-milidetik hingga beberapa milidetik (`0,03–3,74 ms`), sehingga sensitif terhadap fluktuasi beban CPU sesaat (*background processes*). Oleh karena itu, **jumlah simpul yang diekspansi (*expanded nodes*)** merupakan indikator efisiensi algoritmik yang lebih stabil dan objektif dibandingkan waktu eksekusi mentah semata.
4. **Ketepatan Pemetaan Titik Awal–Tujuan:**  
   Penggunaan simpul persimpangan terdekat (*nearest node*) menyebabkan adanya selisih posisi minor antara koordinat persis *landmark* dan simpul awal/akhir pada graf.
