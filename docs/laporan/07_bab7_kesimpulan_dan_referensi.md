# Bab 7. Kesimpulan, Daftar Pustaka, dan Lampiran

## 7.1 Kesimpulan

Berdasarkan pemodelan, implementasi mandiri, dan evaluasi eksperimental keempat algoritme pencarian rute pada jaringan jalan OpenStreetMap wilayah Dramaga, Kabupaten Bogor (3.610 simpul, 8.227 sisi berarah unik), dapat disimpulkan bahwa:

1. **Formulasi Masalah dan Representasi Graf:** Jaringan jalan kendaraan bermotor wilayah Dramaga berhasil dimodelkan sebagai masalah pencarian pada graf berbobot berarah yang bersifat *fully observable*, *deterministic*, dan *static* dengan bobot jarak fisik (meter). Tahapan *preprocessing* (*topology simplification*, ekstraksi *largest strongly connected component*, dan konversi ke *adjacency list* berarah unik) memastikan seluruh pasangan simpul saling terjangkau dan menghasilkan eksperimen yang deterministik serta *reproducible*.
2. **Optimalitas vs Jumlah Sisi (*Hops*):** Hasil pengujian pada skenario S2, S3, dan S4 membuktikan bahwa rute dengan jumlah sisi paling sedikit yang dihasilkan **BFS** tidak menjamin total jarak tempuh terpendek. Akibat variasi panjang ruas jalan Dramaga (`1,31 m` hingga `765,26 m`), BFS menghasilkan lintasan yang lebih jauh **+19,24% hingga +38,15%** dibandingkan solusi optimal meskipun memiliki jumlah *hops* paling kecil.
3. **Peran Heuristik Haversine pada Efisiensi dan Optimalitas:**
   * **UCS** selalu menjamin rute optimal, namun mengeksplorasi ruang pencarian secara luas hingga **1.567 simpul** pada S4.
   * **GBFS** mengeksplorasi simpul paling sedikit (`13`–`296` simpul), tetapi ketiadaan komponen biaya aktual $g(n)$ membuatnya rentan menghasilkan rute suboptimal yang ekstrem hingga **+37,78% (S2)** dan **+56,32% (S3)**.
   * **A\*** dengan heuristik jarak garis lurus *Haversine* (yang terbukti *admissible* dan *consistent*) memberikan keseimbangan terbaik: **selalu menemukan rute optimal identik dengan UCS** pada seluruh skenario sekaligus mereduksi jumlah simpul yang diekspansi sebesar **49,30% hingga 88,72%**.
4. **Pengaruh Topologi Wilayah:** Efektivitas algoritme *informed search* dipengaruhi oleh rasio *detour* jaringan jalan. Pada rute dengan rasio *detour* tinggi (seperti S3, rasio `1,61`), batas bawah heuristik menjadi lebih longgar sehingga penghematan ekspansi A\* berkurang dan penalti suboptimal GBFS meningkat.

## 7.2 Saran Pengembangan

Untuk pengembangan lanjutan di luar ruang lingkup studi kasus statis ini, beberapa arah perbaikan yang dapat dipertimbangkan meliputi:
1. Menggunakan bobot berbasis **estimasi waktu tempuh** dengan memanfaatkan atribut kecepatan maksimum (`maxspeed`) atau klasifikasi jenis jalan (`highway`) dari OpenStreetMap, serta membandingkan *trade-off* rute terpendek vs tercepat.
2. Menguji metode heuristik atau percepatan pencarian graf berskala besar seperti **Bidirectional A\*** atau *Contraction Hierarchies* untuk meminimalkan *overhead* komputasi pada graf berukuran lebih luas (misalnya seluruh Kabupaten dan Kota Bogor).
3. Melakukan pengulangan pengukuran waktu eksekusi (misalnya rata-rata dari 100 kali eksekusi) guna memperoleh profil *runtime* yang lebih tahan terhadap fluktuasi sistem operasi.

---

## Daftar Pustaka

* Boeing, G. (2025). Modeling and analyzing urban networks and amenities with OSMnx. *Geographical Analysis*, 57(4), 567–577. https://doi.org/10.1111/gean.70009
* Hagberg, A. A., Schult, D. A., & Swart, P. J. (2008). Exploring network structure, dynamics, and function using NetworkX. *Proceedings of the 7th Python in Science Conference (SciPy 2008)*, 11–15.
* Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions on Systems Science and Cybernetics*, 4(2), 100–107. https://doi.org/10.1109/TSSC.1968.300136
* OpenStreetMap contributors. (2026). *OpenStreetMap Road Network Data — Dramaga, Kabupaten Bogor*. Tersedia pada https://www.openstreetmap.org (Diakses 2 Desember 2026; Lisensi ODbL: https://www.openstreetmap.org/copyright).
* Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.

---

## Lampiran A: Log Kontribusi Anggota Kelompok

> *(Isi nama, NIM, dan centang/sesuaikan bukti pekerjaan masing-masing anggota sesuai realisasi pengerjaan kelompok.)*

| No | Nama & NIM | Peran Utama | Rincian Tugas yang Dikerjakan | Bukti Pekerjaan |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **[Nama Anggota A]** `[NIM]` | Formulasi Masalah & Rancangan Eksperimen | Menyusun kerangka PEAS, formulasi 6 komponen ruang keadaan, tinjauan teoretis 4 algoritme, dan merancang 4 skenario uji S1–S4. | Bab 1, Bab 2, Subbab 4.1 & 4.5, Slide Pendahuluan & Formulasi |
| 2 | **[Nama Anggota B]** `[NIM]` | Data, *Preprocessing*, & Representasi Input | Menyiapkan skrip `dataset/fetch_osm_bogor.py`, mengunduh & menyimpan graf lokal OSM Dramaga (`.graphml` & `metadata.json`), pemetaan 8 landmark, dan dokumentasi preprocessing. | `dataset/fetch_osm_bogor.py`, `dataset/dramaga_bogor_drive.graphml`, Bab 3, Slide Data & Preprocessing |
| 3 | **[Nama Anggota C]** `[NIM]` | Implementasi Algoritme & Reproduksibilitas | Mengimplementasikan mandiri `haversine_m`, `bfs_search`, `ucs_search`, `gbfs_search`, `astar_search`, fungsi validasi jalur, dan pengujian *run-all* notebook. | `notebook/topik1_pencarian_rute_osm_dramaga.ipynb`, `requirements.txt`, Bab 4 |
| 4 | **[Nama Anggota D]** `[NIM]` | Evaluasi, Visualisasi, & Integrasi Dokumentasi | Membuat grafik perbandingan metrik & peta rute 4 algoritme, analisis mendalam hasil/keterbatasan/etika, penyusunan akhir laporan & slide demo. | `dataset/hasil_eksperimen_topik1.csv`, Bab 5, Bab 6, Bab 7, Finalisasi Laporan & Slide |

---

## Lampiran B: Panduan Reproduksibilitas Eksperimen

Untuk menjalankan ulang seluruh eksperimen dari awal hingga akhir secara lokal:

1. **Siapkan lingkungan virtual Python (Python 3.11+):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\pip install -r requirements.txt
   ```
2. **Dataset lokal (siap pakai):**  
   Berkas graf bersih dan metadata telah tersedia pada `dataset/dramaga_bogor_drive.graphml` dan `dataset/metadata.json`. Apabila ingin mengunduh ulang dari OpenStreetMap Overpass API, jalankan:
   ```powershell
   .\.venv\Scripts\python dataset\fetch_osm_bogor.py --force
   ```
3. **Eksekusi Notebook:**  
   Buka `notebook/topik1_pencarian_rute_osm_dramaga.ipynb` menggunakan kernel `.venv`, lalu pilih **Run All**. Seluruh sel kode, uji validitas (`assert`), tabel perbandingan (`dataset/hasil_eksperimen_topik1.csv`), grafik batang, dan visualisasi peta rute akan tereksekusi secara deterministik (`RANDOM_SEED = 42`).
