# Bab 3. Data dan *Preprocessing*

## 3.1 Sumber Data, Cakupan Wilayah, dan Ketentuan Pemanfaatan

Data jaringan jalan yang digunakan dalam proyek ini bersumber dari **OpenStreetMap (OSM)** (`https://www.openstreetmap.org`), yaitu basis data geospasial terbuka yang dikelola secara kolaboratif di bawah lisensi **Open Database License (ODbL)** (`https://www.openstreetmap.org/copyright`). Pemanfaatan data ini ditujukan sepenuhnya untuk kepentingan akademik dan pembelajaran pada mata kuliah Kecerdasan Buatan (KOM1327), dengan tetap mencantumkan atribusi kepada kontributor OpenStreetMap.

Pengambilan data dilakukan secara terprogram menggunakan pustaka Python **OSMnx versi 2.1.2** (`https://osmnx.readthedocs.io/en/stable/`) dan **NetworkX versi 3.6.1** pada tanggal 2 Desember 2026 (10:48 UTC) melalui skrip persiapan `dataset/fetch_osm_bogor.py`. Wilayah studi yang dipilih adalah kawasan **Dramaga, Kabupaten Bogor, Jawa Barat**, yang mencakup kompleks Kampus IPB Dramaga beserta jaringan jalan sekitarnya seperti Babakan Raya, Cangkurawok, Pasar Dramaga, RS Medika Dramaga, kawasan CIFOR/Situ Gede, hingga Terminal Laladon/Bubulak. Pemilihan wilayah Dramaga didasarkan pada keragaman karakteristik topologi jalannya, yang memadukan jaringan jalan internal kampus, jalan kolektor dan permukiman dengan banyak percabangan lokal, serta koridor utama Jalan Raya Dramaga.

Parameter pengambilan data ditetapkan menggunakan fungsi `ox.graph_from_point` dengan titik pusat koordinat `(-6,5595; 106,7330)`, radius *bounding box* sebesar **3.000 meter** (`dist_type="bbox"`), dan tipe jaringan **`drive`** (khusus ruas jalan yang dapat dilalui kendaraan bermotor). Untuk menjamin **reproduksibilitas** eksperimen—mengingat data OSM bersifat dinamis dan dapat berubah sewaktu-waktu—graf hasil pengunduhan disimpan secara lokal dalam format GraphML (`dataset/dramaga_bogor_drive.graphml`) beserta berkas metadata (`dataset/metadata.json`) yang mencatat versi pustaka, waktu pengambilan, statistik graf, dan koordinat titik uji.

---

## 3.2 Tahapan *Preprocessing* dan Transformasi Graf

Data jaringan jalan mentah yang diperoleh dari OpenStreetMap tidak dapat langsung digunakan oleh algoritme pencarian rute tanpa melalui proses pembersihan dan transformasi struktur. Hal ini disebabkan oleh keberadaan titik geometri non-persimpangan, kemungkinan adanya ruas jalan terisolasi pada batas wilayah (*bounding box*), serta struktur *multigraph* yang mengizinkan lebih dari satu sisi antar pasangan simpul yang sama. Oleh karena itu, diterapkan empat tahapan *preprocessing* secara berurutan sebagai berikut:

1. **Penyederhanaan Topologi (*Topology Simplification*):**  
   Pada tahap pengunduhan dengan parameter `simplify=True`, titik-titik pembentuk lengkungan jalan (*interstitial geometry nodes*) yang bukan merupakan persimpangan maupun ujung jalan digabungkan ke dalam satu ruas sisi (*edge*). Proses ini menyederhanakan jaringan jalan mentah menjadi **3.613 simpul** dan **8.329 sisi**, sehingga setiap simpul secara konsisten merepresentasikan titik persimpangan atau ujung ruas jalan.

2. **Ekstraksi *Largest Strongly Connected Component*:**  
   Karena jaringan jalan kendaraan (`drive`) dimodelkan sebagai **graf berarah** (*directed graph*) yang memperhatikan aturan jalan satu arah (*one-way*), pemotongan wilayah berbasis *bounding box* berpotensi menyisakan beberapa simpul di tepi area yang tidak memiliki jalur masuk atau jalur keluar. Untuk memastikan setiap pasangan simpul asal–tujuan memiliki rute yang valid dan dapat dijangkau, dilakukan ekstraksi komponen terhubung kuat terbesar (*largest strongly connected component* dengan `strongly=True`). Tahap ini mereduksi 3 simpul dan 4 sisi terisolasi sehingga menghasilkan graf bersih berukuran **3.610 simpul** dan **8.325 sisi berarah**.

3. **Konversi `MultiDiGraph` ke *Adjacency List* Berarah:**  
   Struktur bawaan OSMnx berupa `MultiDiGraph` mengizinkan keberadaan sisi paralel (*parallel edges*) yang menghubungkan dua simpul yang sama $(u \to v)$ maupun *self-loop* $(u \to u)$. Pada tahap konversi ke struktur *adjacency list* mandiri untuk keempat algoritme pencarian, seluruh *self-loop* diabaikan dan untuk setiap pasangan simpul dengan sisi paralel dipilih satu sisi dengan bobot panjang (`length`) terkecil. Pemilihan bobot minimum ini didasarkan pada fungsi objektif pencarian rute untuk meminimalkan total jarak tempuh, sehingga sisi paralel yang lebih panjang tidak akan pernah menjadi bagian dari solusi optimal. Tahap ini mereduksi 98 sisi paralel/*self-loop*, menghasilkan **8.227 sisi berarah unik**. Selain itu, daftar tetangga pada setiap simpul diurutkan berdasarkan ID simpul agar urutan ekspansi pencarian bersifat deterministik.

4. **Ekstraksi Atribut Spasial dan Bobot:**  
   Dari graf bersih, diekstrak dua atribut utama yang dibutuhkan oleh algoritme pencarian: (a) atribut panjang ruas jalan (`length` dalam satuan **meter**) sebagai bobot biaya perpindahan antarsimpul $c(u, v)$, dan (b) atribut koordinat geografis lintang–bujur (`y` sebagai *latitude*, `x` sebagai *longitude*) pada setiap simpul untuk perhitungan fungsi heuristik jarak garis lurus (*Haversine*).

Ringkasan perubahan dimensi graf pada setiap tahapan *preprocessing* disajikan pada **Tabel 3.1**, sedangkan karakteristik statistik jaringan jalan Dramaga disajikan pada **Tabel 3.2**.

**Tabel 3.1 Ringkasan Perubahan Dimensi Graf pada Tahapan *Preprocessing***

| Tahap *Preprocessing* | Jumlah Simpul (*Nodes*) | Jumlah Sisi (*Edges*) | Keterangan |
| :--- | :---: | :---: | :--- |
| Graf hasil *topology simplification* (`simplify=True`) | 3.613 | 8.329 | Simpul non-persimpangan telah disederhanakan |
| *Largest strongly connected component* (`strongly=True`) | 3.610 | 8.325 | 3 simpul & 4 sisi terisolasi di tepi wilayah dihapus |
| Konversi ke *adjacency list* berarah unik | 3.610 | 8.227 | *Self-loop* dihapus; *parallel edges* diambil bobot terkecil |

**Tabel 3.2 Statistik Deskriptif Graf Jaringan Jalan OSM Wilayah Dramaga, Bogor**

| Parameter Statistik | Nilai |
| :--- | :--- |
| Area studi | Dramaga, Kabupaten Bogor (radius 3.000 m) |
| Tipe jaringan | Kendaraan bermotor (`drive`, graf berarah) |
| Jumlah simpul (*nodes*) | 3.610 simpul |
| Jumlah sisi berarah (*MultiDiGraph* / unik) | 8.325 sisi / 8.227 sisi unik |
| Total panjang jaringan jalan | 545,51 km |
| Panjang sisi minimum | 1,31 m |
| Panjang sisi rata-rata | 65,53 m |
| Panjang sisi maksimum | 765,26 m |

*(Sisipkan **Gambar 3.1: Visualisasi Jaringan Jalan OpenStreetMap Wilayah Dramaga, Kabupaten Bogor beserta Titik Landmark Pengujian** — ambil dari output Cell 7 pada `notebook/topik1_pencarian_rute_osm_dramaga.ipynb`.)*

---

## 3.3 Representasi Input untuk Algoritme Pencarian

Hasil akhir tahap *preprocessing* direpresentasikan secara formal sebagai graf berbobot berarah $G = (V, E, w)$, dengan:
* $V$ adalah himpunan 3.610 simpul persimpangan jalan, masing-masing memiliki identitas unik berupa `osm_node_id` serta pasangan koordinat geografis $(\phi_v, \lambda_v)$.
* $E \subseteq V \times V$ adalah himpunan 8.227 sisi berarah unik $(u, v)$ yang merepresentasikan konektivitas jalan legal sesuai arah lalu lintas.
* $w: E \to \mathbb{R}^+$ adalah fungsi bobot non-negatif yang memetakan setiap sisi $(u, v)$ ke panjang fisik ruas jalan dalam satuan meter (`length`).

Dalam implementasi Python, struktur ini disimpan dalam dua kamus (*dictionary*) standar, yaitu `adjacency[u]` yang memuat daftar pasangan `(v, length)` terurut, serta `coords[u]` yang memuat pasangan `(latitude, longitude)`. Pemisahan representasi ini memastikan seluruh algoritme pencarian (BFS, UCS, GBFS, dan A\*) dapat diimplementasikan secara mandiri tanpa bergantung pada fungsi pencarian rute bawaan pustaka eksternal.

---

## 3.4 Pemetaan Titik *Landmark* dan Penetapan Pasangan Asal–Tujuan

Untuk menguji performa keempat algoritme secara objektif dan bervariasi, dipilih delapan lokasi *landmark* nyata di wilayah Dramaga sebagai kandidat titik uji. Koordinat geografis setiap *landmark* dipetakan ke simpul OSM terdekat pada graf $G$ menggunakan perhitungan jarak *Great-Circle* (**Haversine**). Hasil pemetaan simpul disajikan pada **Tabel 3.3**.

**Tabel 3.3 Pemetaan Titik *Landmark* Wilayah Dramaga ke Simpul OSM Terdekat**

| Nama *Landmark* | Koordinat Kueri (*Lat, Lon*) | ID Simpul OSM Terdekat | Koordinat Simpul (*Lat, Lon*) |
| :--- | :---: | :---: | :---: |
| Gerbang Utama IPB (Bara) | -6,5608; 106,7318 | `2640807208` | -6,5615; 106,7308 |
| Rektorat / GWW IPB Dramaga | -6,5593; 106,7261 | `563688775` | -6,5628; 106,7279 |
| Perpustakaan LSI / FMIPA IPB | -6,5562; 106,7248 | `8549784610` | -6,5546; 106,7288 |
| Gerbang Belakang IPB (Cangkurawok) | -6,5508; 106,7224 | `2002078056` | -6,5485; 106,7236 |
| Pasar / Pertigaan Dramaga | -6,5718; 106,7355 | `8536034017` | -6,5713; 106,7359 |
| RS Medika Dramaga | -6,5685; 106,7435 | `1727054799` | -6,5679; 106,7440 |
| Kawasan CIFOR / Situ Gede | -6,5515; 106,7465 | `1737512408` | -6,5521; 106,7454 |
| Terminal Laladon / Bubulak | -6,5724; 106,7525 | `1710365112` | -6,5722; 106,7524 |

---

## 3.5 Batasan Data

Terdapat tiga batasan utama terkait data yang perlu diperhatikan dalam interpretasi hasil eksperimen:
1. **Model Jarak Statis (Non-Lalu-Lintas):** Bobot sisi pada graf hanya merepresentasikan panjang fisik jalan dalam meter, bukan waktu tempuh aktual. Faktor dinamis seperti kepadatan lalu lintas, kemacetan, lampu lalu lintas, batas kecepatan, maupun kondisi permukaan jalan tidak dimodelkan.
2. **Pemetaan ke Simpul Persimpangan Terdekat:** Titik asal dan tujuan dipetakan ke simpul persimpangan terdekat pada graf, sehingga jarak tambahan (*offset*) antara koordinat persis bangunan dan simpul jalan terdekat tidak dihitung dalam biaya rute.
3. **Pemotongan Wilayah Studi:** Pengambilan subgraf pada radius 3.000 meter dan penyaringan *largest strongly connected component* membatasi ruang pencarian hanya pada koridor wilayah Dramaga yang saling terhubung kuat.
