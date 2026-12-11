# Bab 1. Pendahuluan

## 1.1 Latar Belakang

Penentuan rute perjalanan yang optimal merupakan salah satu permasalahan fundamental dalam sistem transportasi, logistik, dan navigasi digital modern. Pada jaringan jalan raya dunia nyata, sebuah kawasan perkotaan maupun peri-urban memiliki ribuan persimpangan dan ruas jalan dengan panjang, tingkat konektivitas, serta aturan arah lalu lintas (*one-way*) yang beragam. Apabila pencarian rute dilakukan tanpa strategi yang tepat, sistem navigasi berisiko menghasilkan lintasan yang jauh lebih panjang dari jarak optimal atau memerlukan biaya komputasi yang besar akibat eksplorasi ruang pencarian yang tidak terarah.

Dalam bidang kecerdasan buatan (*artificial intelligence*), persoalan pencarian rute dapat dimodelkan secara formal sebagai masalah pencarian pada ruang keadaan (*state-space search*) di atas sebuah **graf berbobot berarah** (*directed weighted graph*). Pendekatan pencarian secara umum terbagi menjadi dua paradigma utama, yaitu pencarian tanpa informasi tambahan (*uninformed search*) dan pencarian berbasis heuristik (*informed search*). Algoritme *uninformed search* seperti *Breadth-First Search* (BFS) dan *Uniform-Cost Search* (UCS) hanya memanfaatkan struktur graf dan bobot sisi yang tersedia. Sebaliknya, algoritme *informed search* seperti *Greedy Best-First Search* (GBFS) dan A\* memanfaatkan fungsi heuristik untuk memperkirakan sisa biaya menuju tujuan, sehingga proses pencarian dapat diarahkan secara lebih selektif.

Wilayah **Dramaga, Kabupaten Bogor**—khususnya kawasan sekitar Kampus IPB Dramaga hingga koridor Jalan Raya Dramaga dan Terminal Laladon—merupakan studi kasus yang sangat relevan untuk menguji perbedaan perilaku keempat algoritme tersebut. Topologi jalan di wilayah ini memadukan jaringan jalan internal kampus yang terstruktur, jalan permukiman dan kolektor dengan banyak percabangan pendek (seperti Babakan Raya dan Cangkurawok), serta ruas arteri utama dengan segmen jalan yang lebih panjang. Variasi panjang ruas jalan dan percabangan ini memungkinkan pengamatan langsung terhadap fenomena kunci dalam teori pencarian, seperti perbedaan antara rute dengan jumlah persimpangan (*hops*) paling sedikit dan rute dengan total jarak tempuh (meter) paling pendek, serta *trade-off* antara efisiensi eksplorasi simpul dan jaminan optimalitas solusi.

## 1.2 Tujuan Proyek

Berdasarkan Rencana Pembelajaran Semester (RPS) Kecerdasan Buatan (KOM1327), proyek ini bertujuan untuk:
1. Memodelkan jaringan jalan nyata wilayah Dramaga, Kabupaten Bogor dari OpenStreetMap sebagai masalah pencarian pada graf berbobot berarah, serta merumuskan karakteristik agen cerdas menggunakan kerangka **PEAS** dan formulasi ruang keadaan formal.
2. Mengimplementasikan secara mandiri empat algoritme pencarian—yaitu **BFS**, **UCS**, **GBFS**, dan **A\***—beserta fungsi heuristik jarak garis lurus (*Haversine*) yang bersifat *admissible* dan *consistent* dalam bahasa Python tanpa menggunakan fungsi pencarian rute siap pakai dari pustaka eksternal.
3. Mengevaluasi dan membandingkan kualitas solusi (total jarak tempuh dan jumlah sisi) serta efisiensi komputasi (jumlah simpul yang diekspansi dan waktu eksekusi) keempat algoritme pada empat skenario pasangan titik asal–tujuan dengan karakteristik jalur berbeda.
4. Menganalisis faktor-faktor yang memengaruhi perbedaan performa antaralgoritme, mengidentifikasi keterbatasan model, serta menerapkan prinsip etika data dan penggunaan AI secara bertanggung jawab.

## 1.3 Ruang Lingkup dan Batasan Masalah

Agar eksperimen berjalan terukur, objektif, dan dapat direproduksi, ruang lingkup proyek dibatasi pada ketentuan berikut:
1. **Wilayah Studi:** Jaringan jalan kendaraan bermotor (`drive`) di wilayah Dramaga, Kabupaten Bogor dalam radius 3.000 meter dari titik pusat kawasan Kampus IPB Dramaga `(-6,5595; 106,7330)`.
2. **Kriteria Optimasi:** Bobot perpindahan antarsimpul didasarkan semata-mata pada **jarak fisik jalan dalam satuan meter** (`length`), bukan representasi kondisi lalu lintas aktual (seperti kemacetan, lampu lalu lintas, batas kecepatan, maupun waktu tempuh dinamis).
3. **Implementasi Mandiri:** Pustaka eksternal (`OSMnx`, `NetworkX`, `Matplotlib`, `Pandas`) hanya digunakan untuk pengambilan data, penyimpanan graf, dan visualisasi hasil. Seluruh mekanisme inti keempat algoritme pencarian dan perhitungan heuristik ditulis secara mandiri menggunakan struktur data standar Python.
4. **Skenario Pengujian:** Pengujian dilakukan pada empat pasangan titik asal–tujuan (S1 hingga S4) yang merepresentasikan variasi jarak pendek, menengah, hingga jauh di wilayah Dramaga.
