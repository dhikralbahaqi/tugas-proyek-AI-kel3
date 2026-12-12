# Log Kontribusi & Partisipasi Anggota Kelompok

**Mata Kuliah:** Kecerdasan Buatan (KOM1327) — Tahun Akademik 2026/2027  
**Topik:** Topik 1 — Pencarian Rute Optimal Menggunakan Algoritme AI (OpenStreetMap – Dramaga, Bogor)  
**Program Studi:** Ilmu Komputer, IPB University  

---

## 1. Ringkasan Pembagian Peran & Proporsi Kontribusi

Seluruh anggota kelompok berkontribusi secara **setara (25% per anggota)** serta bersama-sama terlibat dalam peninjauan kode, verifikasi eksperimen, penyusunan laporan, dan persiapan presentasi sehingga setiap anggota memahami keseluruhan solusi.

| No | Nama Lengkap | NIM | Peran Utama | Proporsi |
| :---: | :--- | :---: | :--- | :---: |
| 1 | **Dhikral Baihaqi** | `M0403241168` | Pengolahan Data, *Preprocessing*, dan Pemodelan Graf | **25%** |
| 2 | **M. Hikmal Fadhil Agis** | `M0403241014` | Formulasi Masalah, Tinjauan Metode, dan Perancangan Eksperimen | **25%** |
| 3 | **Dzaky Abyan** | `M0403241023` | Implementasi Algoritme Pencarian, Validasi, dan Reproduksibilitas | **25%** |
| 4 | **Najma Lathifah Tsaqib** | `M0403241024` | Evaluasi, Visualisasi, Analisis Hasil, dan Integrasi Dokumentasi | **25%** |
| | **Total** | | | **100%** |

---

## 2. Rincian Tugas dan Bukti Pekerjaan per Anggota

### 1. Dhikral Baihaqi (`M0403241168`) — Pengolahan Data, *Preprocessing*, dan Pemodelan Graf (25%)
* **Rincian Tugas:**
  * Menentukan wilayah studi (Dramaga, Kabupaten Bogor — radius 3.000 m di sekitar Kampus IPB Dramaga) dan menyusun skrip pengambilan data OSM (`dataset/fetch_osm_bogor.py`) lengkap dengan mekanisme *fallback* server Overpass API.
  * Melakukan *preprocessing* jaringan jalan: penyederhanaan topologi (`simplify=True`), ekstraksi *largest strongly connected component* (`strongly=True`), penghapusan *self-loop*, pemilihan bobot jarak (`length`) minimum pada *parallel edges*, serta penyimpanan graf lokal agar *reproducible*.
  * Memodelkan representasi graf berbobot berarah $G = (V, E, w)$ ke struktur *adjacency list* (`build_graph_structures`) dan memetakan delapan titik *landmark* Dramaga ke simpul OSM terdekat menggunakan jarak Haversine.
  * Menyusun dokumentasi bagian Data dan *Preprocessing* untuk laporan akhir dan slide presentasi, serta mengelola struktur repositori Git.
* **Bukti Pekerjaan:**
  * `dataset/fetch_osm_bogor.py`
  * `dataset/dramaga_bogor_drive.graphml` & `dataset/metadata.json`
  * Sel pemuatan data, *preprocessing*, dan pemodelan graf pada `notebook/topik1_pencarian_rute_osm_dramaga.ipynb`
  * Laporan Bab 3 (Data & *Preprocessing*) serta Slide Data & *Preprocessing*

### 2. M. Hikmal Fadhil Agis (`M0403241014`) — Formulasi Masalah, Tinjauan Metode, dan Perancangan Eksperimen (25%)
* **Rincian Tugas:**
  * Merumuskan latar belakang, tujuan proyek, ruang lingkup, serta batasan studi kasus pencarian rute berbasis jarak fisik (non-lalu-lintas aktual).
  * Menyusun karakteristik agen pencarian rute menggunakan kerangka **PEAS** (*Performance measure, Environment, Actuators, Sensors*) dan enam komponen formulasi ruang keadaan (*state, initial state, actions, transition model, goal test, path cost*).
  * Menyusun tinjauan teoretis perbandingan sifat *uninformed search* (BFS, UCS) dan *informed search* (GBFS, A\*) serta merancang empat skenario uji (S1–S4) dengan variasi jarak dan topologi jalur.
  * Menyusun dokumentasi Bab 1 (Pendahuluan), Bab 2 (Formulasi Masalah), bagian rancangan eksperimen Bab 4, dan slide bagian pendahuluan–formulasi.
* **Bukti Pekerjaan:**
  * Sel markdown formulasi PEAS dan ruang keadaan pada `notebook/topik1_pencarian_rute_osm_dramaga.ipynb`
  * Rancangan 4 skenario uji (S1–S4) dan metrik evaluasi
  * Laporan Bab 1, Bab 2, dan Subbab 4.1 & 4.5 serta Slide Pendahuluan–Formulasi

### 3. Dzaky Abyan (`M0403241023`) — Implementasi Algoritme Pencarian, Validasi, dan Reproduksibilitas (25%)
* **Rincian Tugas:**
  * Mengimplementasikan secara mandiri (dari nol, tanpa fungsi *routing* bawaan pustaka) keempat algoritme pencarian: `bfs_search` (`deque`), `ucs_search` (`heapq`), `gbfs_search` (`heapq`), dan `astar_search` (`heapq`).
  * Mengimplementasikan fungsi heuristik jarak garis lurus (`haversine_m`) beserta justifikasi matematis sifat *admissible* dan *consistent*.
  * Membangun mekanisme pengujian validitas lintasan berarah (`validate_path`) dan verifikasi konsistensi optimalitas (`UCS == A*`), serta memastikan reproduksibilitas penuh (`RANDOM_SEED = 42`, `requirements.txt`, pengujian *run-all* notebook).
  * Menyusun penjelasan mekanisme kode dan kompleksitas pada Bab 4 serta materi demo kode pada slide presentasi.
* **Bukti Pekerjaan:**
  * Sel implementasi `haversine_m`, `reconstruct_path`, `bfs_search`, `ucs_search`, `gbfs_search`, `astar_search`, dan `validate_path` pada `notebook/topik1_pencarian_rute_osm_dramaga.ipynb`
  * `requirements.txt` dan verifikasi eksekusi *end-to-end* notebook
  * Laporan Bab 4 (Metode & Implementasi Kode) serta Slide Demo Kode

### 4. Najma Lathifah Tsaqib (`M0403241024`) — Evaluasi, Visualisasi, Analisis Hasil, dan Integrasi Dokumentasi (25%)
* **Rincian Tugas:**
  * Mengompilasi hasil eksperimen seluruh skenario (S1–S4) ke dalam tabel perbandingan metrik (`dataset/hasil_eksperimen_topik1.csv`) dan menghitung persentase reduksi ekspansi simpul A\* terhadap UCS.
  * Menghasilkan visualisasi grafik batang perbandingan tiga metrik (jarak tempuh, simpul diekspansi, waktu eksekusi) serta peta rute perbandingan keempat algoritme pada skenario S3 dan S4.
  * Menyusun analisis hasil (*hops* minimum BFS vs jarak optimal, pengaruh heuristik & *runtime overhead* trigonometri, rasio *detour* Dramaga), analisis kesalahan/keterbatasan, serta aspek etika dan atribusi data OpenStreetMap (ODbL).
  * Mengintegrasikan seluruh bab laporan akhir (Bab 5, Bab 6, Bab 7, Daftar Pustaka) dan menyelaraskan tampilan akhir slide presentasi.
* **Bukti Pekerjaan:**
  * `dataset/hasil_eksperimen_topik1.csv`
  * Sel visualisasi grafik batang dan peta rute pada `notebook/topik1_pencarian_rute_osm_dramaga.ipynb`
  * Laporan Bab 5, Bab 6, Bab 7, Daftar Pustaka, serta integrasi akhir dokumen & slide presentasi

---

## 3. Rekapitulasi Aktivitas Bersama per Pekan

| Tahap | Periode | Aktivitas Kolaboratif Seluruh Anggota |
| :--- | :---: | :--- |
| **Pekan 1: Desain** | 26–30 Nov 2026 | Diskusi pemilihan Topik 1 (OSM Dramaga), pembagian peran, penyusunan *problem statement* & PEAS, eksplorasi awal graf OSM, dan rencana 4 skenario uji. |
| **Pekan 2: Implementasi** | 1–6 Des 2026 | Pengunduhan & penyimpanan graf lokal Dramaga, implementasi mandiri BFS/UCS/GBFS/A\* & Haversine, validasi jalur, dan eksekusi eksperimen pertama. |
| **Pekan 3: Evaluasi & Finalisasi** | 7–12 Des 2026 | Analisis perbandingan metrik, pembuatan visualisasi peta & grafik, peninjauan bersama (*peer review*) kode & laporan akhir, penyusunan slide presentasi, serta persiapan demo. |

---

## 4. Pengungkapan Penggunaan AI Generatif (*AI Disclosure*)

Sesuai ketentuan akademik mata kuliah KOM1327, kelompok ini menyatakan secara transparan bahwa alat bantu AI generatif digunakan secara terbatas sebagai asisten produktivitas untuk membantu perancangan kerangka skrip pengambilan data OSM (`fetch_osm_bogor.py`), penataan struktur notebook, *debugging* kendala teknis (seperti penanganan *timeout* Overpass API dan konfigurasi *virtual environment* `.venv`), serta penyuntingan tata bahasa ilmiah pada dokumentasi. Seluruh formulasi masalah, logika algoritme pencarian, perhitungan heuristik, validasi eksperimen, dan analisis hasil telah diperiksa, dijalankan ulang, diverifikasi, dan dipahami secara penuh oleh keempat anggota kelompok.
