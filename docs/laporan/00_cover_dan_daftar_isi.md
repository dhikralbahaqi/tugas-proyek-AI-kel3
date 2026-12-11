# LAPORAN PROYEK AKHIR
## PENCARIAN RUTE OPTIMAL PADA JARINGAN JALAN WILAYAH DRAMAGA, BOGOR MENGGUNAKAN ALGORITME *UNINFORMED* DAN *INFORMED SEARCH*

**Mata Kuliah:** Kecerdasan Buatan (KOM1327)  
**Topik:** Topik 1 — Pencarian Rute Optimal Menggunakan Algoritme AI (OpenStreetMap – Bogor)  
**Program Studi:** Ilmu Komputer, Sekolah Sains Data, Matematika, dan Informatika  
**Institusi:** IPB University  
**Tahun Akademik:** 2026/2027  

---

### Anggota Kelompok *(Isi Nama & NIM)*
1. **[Nama Anggota A]** — `[NIM]` *(Formulasi Masalah, Tinjauan Metode, Perancangan Eksperimen)*
2. **[Nama Anggota B]** — `[NIM]` *(Pengumpulan & Preprocessing Data OSM, Representasi Input)*
3. **[Nama Anggota C]** — `[NIM]` *(Implementasi Mandiri Algoritme, Pengujian, Reproduksibilitas)*
4. **[Nama Anggota D]** — `[NIM]` *(Evaluasi, Visualisasi, Analisis Hasil, Integrasi Dokumentasi)*

---

## Ringkasan (*Abstrak*)

Pencarian rute optimal pada jaringan jalan nyata merupakan persoalan klasik dalam kecerdasan buatan yang menuntut keseimbangan antara jaminan optimalitas solusi dan efisiensi komputasi. Proyek ini memodelkan jaringan jalan kendaraan bermotor wilayah Dramaga, Kabupaten Bogor (radius 3.000 meter di sekitar Kampus IPB Dramaga) dari OpenStreetMap sebagai graf berbobot berarah yang terdiri atas 3.610 simpul dan 8.227 sisi berarah unik dengan total panjang jalan 545,51 km. Empat algoritme pencarian—yaitu *Breadth-First Search* (BFS), *Uniform-Cost Search* (UCS), *Greedy Best-First Search* (GBFS), dan A\*—diimplementasikan secara mandiri dalam Python tanpa menggunakan fungsi pencarian rute siap pakai dari pustaka eksternal. Untuk algoritme *informed search*, dirancang fungsi heuristik jarak garis lurus berbasis rumus *Haversine* dalam satuan meter yang bersifat *admissible* dan *consistent*. Pengujian dilakukan pada empat skenario pasangan asal–tujuan dengan karakteristik jalur yang berbeda, mulai dari rute pendek internal kampus (S1) hingga rute panjang lintas kawasan (S4). Hasil eksperimen menunjukkan bahwa BFS tidak menjamin optimalitas jarak tempuh (lebih panjang 19,24% hingga 38,15% pada S2–S4 meskipun memiliki jumlah sisi paling sedikit), sedangkan GBFS mengeksplorasi simpul paling sedikit namun rentan menghasilkan rute suboptimal hingga +56,32% pada S3. Sementara itu, A\* secara konsisten menghasilkan rute optimal yang identik dengan UCS pada seluruh skenario, sekaligus mereduksi jumlah simpul yang diekspansi sebesar 49,3% hingga 88,7% dibandingkan UCS.

**Kata kunci:** pencarian rute optimal, graf berbobot berarah, OpenStreetMap, Dramaga, BFS, UCS, Greedy Best-First Search, A\*, heuristik Haversine.

---

## Daftar Isi

1. **Bab 1. Pendahuluan** (`01_bab1_pendahuluan.md`)
   * 1.1 Latar Belakang
   * 1.2 Tujuan Proyek
   * 1.3 Ruang Lingkup dan Batasan Masalah
2. **Bab 2. Formulasi Masalah** (`02_bab2_formulasi_masalah.md`)
   * 2.1 Karakteristik Agen (PEAS)
   * 2.2 Formulasi Ruang Keadaan (*Problem Formulation*)
3. **Bab 3. Data dan *Preprocessing*** (`03_bab3_data_dan_preprocessing.md`)
   * 3.1 Sumber Data, Cakupan Wilayah, dan Ketentuan Pemanfaatan
   * 3.2 Tahapan *Preprocessing* dan Transformasi Graf
   * 3.3 Representasi Input untuk Algoritme Pencarian
   * 3.4 Pemetaan Titik *Landmark* dan Penetapan Pasangan Asal–Tujuan
   * 3.5 Batasan Data
4. **Bab 4. Metode, Implementasi Kode, dan Rancangan Eksperimen** (`04_bab4_metode_implementasi_dan_eksperimen.md`)
   * 4.1 Justifikasi Pemilihan Metode
   * 4.2 Pembangkitan dan Konversi Graf OpenStreetMap
   * 4.3 Perancangan Heuristik (*Haversine*) dan Justifikasi *Admissibility*
   * 4.4 Implementasi Mandiri Empat Algoritme Pencarian
   * 4.5 Validasi Jalur dan Rancangan Eksperimen
5. **Bab 5. Hasil dan Pembahasan** (`05_bab5_hasil_dan_pembahasan.md`)
   * 5.1 Tabel Perbandingan Hasil Eksperimen
   * 5.2 Visualisasi Grafik Perbandingan Metrik dan Peta Rute
   * 5.3 Analisis Perbandingan Antaralgoritme
   * 5.4 Analisis Kesalahan dan Keterbatasan
6. **Bab 6. Etika dan Penggunaan AI secara Bertanggung Jawab** (`06_bab6_etika_dan_penggunaan_ai.md`)
   * 6.1 Etika dan Atribusi Data
   * 6.2 Pengungkapan Penggunaan AI Generatif (*AI Disclosure*)
7. **Bab 7. Kesimpulan, Referensi, dan Lampiran** (`07_bab7_kesimpulan_dan_referensi.md`)
   * 7.1 Kesimpulan
   * 7.2 Saran Pengembangan
   * Daftar Pustaka
   * Lampiran A: Log Kontribusi Anggota Kelompok
   * Lampiran B: Panduan Reproduksibilitas
