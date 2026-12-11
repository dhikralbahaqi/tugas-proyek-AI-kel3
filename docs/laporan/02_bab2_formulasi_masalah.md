# Bab 2. Formulasi Masalah

## 2.1 Karakteristik Agen (PEAS)

Dalam kerangka kecerdasan buatan, sistem pencarian rute pada jaringan jalan dimodelkan sebagai **agen pencari rute berbasis tujuan dan utilitas** (*goal-based / utility-based search agent*). Agen bertugas menerima titik asal dan titik tujuan pada jaringan jalan Dramaga, kemudian menyusun urutan ruas jalan yang meminimalkan total jarak tempuh. Karakteristik lingkungan tugas agen dirumuskan menggunakan kerangka **PEAS** (*Performance measure, Environment, Actuators, Sensors*) pada **Tabel 2.1**.

**Tabel 2.1 Rumusan Karakteristik Agen Pencarian Rute (PEAS)**

| Komponen PEAS | Deskripsi pada Studi Kasus OSM Dramaga |
| :--- | :--- |
| **Performance Measure (P)** | Meminimalkan total biaya perjalanan berdasarkan jarak fisik (meter), menjamin ditemukannya rute yang valid sesuai arah lalu lintas, serta meminimalkan biaya komputasi (jumlah simpul yang diekspansi dan waktu eksekusi). |
| **Environment (E)** | Jaringan jalan kendaraan bermotor wilayah Dramaga, Kabupaten Bogor yang bersumber dari OpenStreetMap dan direpresentasikan sebagai graf berbobot berarah. Lingkungan bersifat ***fully observable*** (seluruh struktur graf dan koordinat diketahui), ***deterministic*** (setiap aksi berpindah ke simpul tujuan yang pasti), ***static*** (struktur dan bobot jalan tidak berubah selama pencarian berlangsung), ***discrete*** (jumlah simpul dan sisi berhingga), serta ***single-agent*** (tidak memodelkan interaksi agen kendaraan lain). |
| **Actuators (A)** | Pemilihan ruas jalan keluar (*outgoing directed edge*) berikutnya untuk berpindah dari simpul persimpangan saat ini menuju simpul tetangga hingga mencapai simpul tujuan, serta menghasilkan urutan simpul rute (*path*) sebagai keluaran. |
| **Sensors (S)** | Akses terhadap representasi graf jaringan jalan, mencakup identitas simpul saat ini, daftar sisi keluar yang terhubung beserta bobot panjangnya (`length` dalam meter), serta koordinat geografis lintang–bujur `(latitude, longitude)` setiap simpul. |

Sifat lingkungan yang *fully observable*, *deterministic*, dan *static* menjadikan pendekatan *offline graph search* (seperti BFS, UCS, GBFS, dan A\*) tepat digunakan karena seluruh urutan tindakan (*plan*) dapat dihitung sebelum perjalanan dieksekusi tanpa memerlukan pembaruan persepsi secara *real-time*.

---

## 2.2 Formulasi Ruang Keadaan (*Problem Formulation*)

Untuk dapat diselesaikan oleh algoritme pencarian secara sistematis, persoalan pencarian rute pada graf jaringan jalan $G = (V, E, w)$ diformulasikan ke dalam enam komponen formal berikut:

1. **Keadaan (*State*, $s \in V$):**  
   Setiap keadaan merepresentasikan posisi agen saat ini pada sebuah simpul persimpangan jalan tertentu yang diidentifikasi secara unik oleh `osm_node_id` di dalam himpunan simpul $V$ (berjumlah 3.610 simpul pada graf bersih Dramaga).

2. **Keadaan Awal (*Initial State*, $s_0 \in V$):**  
   Simpul asal (*origin node*) yang diperoleh dengan memetakan koordinat geografis lokasi keberangkatan (*landmark* awal) ke simpul OSM terdekat pada graf $G$ menggunakan jarak *Haversine*.

3. **Aksi (*Actions*, $A(s)$):**  
   Himpunan pilihan perpindahan yang legal dari simpul $s$ menuju simpul tetangga $s'$ melalui sisi berarah $(s, s') \in E$. Karena graf bersifat berarah, himpunan aksi mematuhi aturan jalan satu arah (*one-way*) yang tercatat pada data OpenStreetMap; suatu ruas jalan satu arah hanya memunculkan aksi pada arah yang diizinkan.

4. **Model Transisi (*Transition Model*, $T(s, a)$):**  
   Fungsi deterministik yang memetakan keadaan saat ini $s$ dan aksi perpindahan $a = (s \to s')$ ke keadaan berikutnya $s'$. Secara formal, $\text{Result}(s, s') = s'$ untuk setiap $(s, s') \in E$.

5. **Uji Tujuan (*Goal Test*):**  
   Fungsi boolean yang memeriksa apakah simpul yang sedang dievaluasi telah mencapai simpul tujuan (*destination node*) $s_{\text{goal}}$:
   $$\text{GoalTest}(s) = (s == s_{\text{goal}})$$

6. **Biaya Jalur (*Path Cost*, $g(n)$):**  
   Jumlah kumulatif bobot jarak fisik (dalam satuan **meter**) dari seluruh sisi berarah yang dilalui sepanjang lintasan $P = (v_0, v_1, \dots, v_k)$ dengan $v_0 = s_0$ dan $v_k = n$:
   $$g(P) = \sum_{i=0}^{k-1} w(v_i, v_{i+1}), \quad w(v_i, v_{i+1}) > 0$$
   Karena setiap ruas jalan memiliki panjang positif ($w(u, v) \ge 1{,}31\text{ m}$), tidak terdapat sisi berbobot negatif maupun siklus berbobot negatif, sehingga syarat optimalitas untuk algoritme **UCS** dan **A\*** terpenuhi sepenuhnya.

### Representasi Input–Output
* **Input:** Graf berbobot berarah $G = (V, E, w)$ dalam struktur *adjacency list* beserta kamus koordinat simpul `coords`, simpul awal $s_0$, dan simpul tujuan $s_{\text{goal}}$.
* **Output:** Urutan simpul rute optimal/solusi $P = [v_0, v_1, \dots, v_k]$, total biaya jarak tempuh $g(P)$ dalam meter, jumlah sisi yang dilalui (*hops*, $k$), jumlah simpul yang diekspansi (*expanded nodes*), serta waktu komputasi (*runtime*) dalam milidetik.
