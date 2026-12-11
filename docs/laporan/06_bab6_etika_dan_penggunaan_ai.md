# Bab 6. Etika dan Penggunaan AI secara Bertanggung Jawab

## 6.1 Etika Data, Atribusi, dan Keselamatan Penggunaan

Pengembangan dan evaluasi sistem pencarian rute berbasis data geospasial terbuka memerlukan kepatuhan terhadap prinsip etika akademik dan lisensi data berikut:

1. **Atribusi dan Kepatuhan Lisensi OpenStreetMap (ODbL):**  
   Seluruh data jaringan jalan wilayah Dramaga yang digunakan dalam proyek ini bersumber dari **OpenStreetMap** dan dilindungi oleh lisensi *Open Database License* (ODbL). Penggunaan data dilakukan semata-mata untuk kepentingan pembelajaran dan penelitian akademik pada mata kuliah KOM1327 dengan mencantumkan atribusi resmi (`© OpenStreetMap contributors`).
2. **Transparansi Batasan Sistem (Bukan Sistem Navigasi *Real-Time*):**  
   Hasil pencarian rute yang dihasilkan oleh proyek ini **tidak dimaksudkan** untuk digunakan secara langsung sebagai panduan navigasi berkendara di lapangan tanpa pertimbangan pengguna. Mengingat model hanya memperhitungkan jarak fisik statis dan mengabaikan kondisi lalu lintas aktual, lebar jalan, aksesibilitas kendaraan besar, maupun rekayasa lalu lintas sementara, klaim kegunaan dibatasi secara ketat pada evaluasi algoritme pencarian berbasis jarak.
3. **Kejujuran Ilmiah dan Reproduksibilitas:**  
   Seluruh angka kinerja yang dilaporkan berasal langsung dari eksekusi aktual notebook pada graf lokal yang tersimpan (`dataset/dramaga_bogor_drive.graphml`) tanpa manipulasi hasil. Tidak ada klaim kinerja di luar empat skenario yang telah diuji.

---

## 6.2 Pengungkapan Penggunaan AI Generatif (*AI Disclosure*)

Sesuai dengan ketentuan umum proyek akhir KOM1327 mengenai penggunaan AI generatif secara bertanggung jawab, kelompok ini mengungkapkan secara transparan pemanfaatan alat bantu AI generatif selama pengerjaan proyek:

* **Ruang Lingkup Penggunaan:** Alat bantu AI generatif digunakan sebagai asisten produktivitas untuk membantu perancangan struktur awal skrip pengambilan data OSM (`fetch_osm_bogor.py`), penataan struktur notebook eksperimen, penyempurnaan tata bahasa ilmiah laporan, serta penelusuran kendala teknis (*debugging*) seperti penanganan *timeout* server Overpass API dan konfigurasi lingkungan virtual Python (`.venv`).
* **Verifikasi dan Tanggung Jawab Akademik:** Seluruh formulasi PEAS, logika implementasi mandiri keempat algoritme pencarian (BFS, UCS, GBFS, dan A\*), perhitungan heuristik Haversine, validasi jalur, eksekusi eksperimen, serta interpretasi hasil telah diperiksa, dijalankan ulang, dan diverifikasi secara langsung oleh anggota kelompok. Setiap anggota kelompok bertanggung jawab penuh atas seluruh isi kode, perhitungan, dan analisis yang disajikan, serta siap menjelaskannya pada sesi presentasi dan demonstrasi.

> *(Catatan untuk kelompok: sesuaikan rincian pada subbab 6.2 di atas dengan alat AI generatif spesifik yang benar-benar digunakan kelompok Anda.)*
