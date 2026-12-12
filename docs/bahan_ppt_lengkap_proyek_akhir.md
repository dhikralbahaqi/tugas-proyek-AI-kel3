# Bahan PPT Lengkap — Proyek Akhir Kecerdasan Buatan (KOM1327)
**Topik 1: Pencarian Rute Optimal Menggunakan Algoritme AI (OpenStreetMap – Dramaga, Bogor)**  
**Total:** 14 Slide (termasuk 3 Slide Demo: *Input → Proses Inti Algoritme → Output & Evaluasi*)

> **Cara Pakai File Ini:**
> * Setiap slide sudah berisi **teks ringkas siap salin**, **tabel**, **potongan kode + output aktual**, **gambar PNG yang sudah diekstrak** (tersimpan di folder `docs/laporan/images/`), serta **Catatan Presenter (*Speaker Notes*)**.
> * Tekan **`Ctrl + Shift + V`** di VS Code untuk melihat pratinjau lengkap beserta semua gambarnya.

---

## Slide 1: Halaman Judul (*Cover*)

### Teks pada Slide
* **Judul:** Pencarian Rute Optimal pada Jaringan Jalan Wilayah Dramaga, Bogor Menggunakan Algoritme *Uninformed* dan *Informed Search*
* **Subjudul:** Proyek Akhir Mata Kuliah Kecerdasan Buatan (KOM1327) — Topik 1 (OpenStreetMap)
* **Anggota Kelompok:**
  1. `[Nama Anggota A]` — `[NIM]`
  2. `[Nama Anggota B]` — `[NIM]`
  3. `[Nama Anggota C]` — `[NIM]`
  4. `[Nama Anggota D]` — `[NIM]`
* **Institusi:** Program Studi Ilmu Komputer, IPB University — Tahun Akademik 2026/2027

### Saran Visual
* Latar belakang gelap modern dengan siluet/potongan tipis peta jaringan jalan Dramaga (`laporan/images/gambar_3_1_peta_osm_dramaga.png`) beropasitas rendah (15–20%).

---

## Slide 2: Latar Belakang, Tujuan, & Batasan

### Teks pada Slide
* **Latar Belakang:**
  * Jaringan jalan nyata memiliki ribuan persimpangan, variasi panjang ruas jalan, serta aturan jalan satu arah (*one-way*).
  * Diperlukan pemilihan algoritme pencarian yang tepat untuk menyeimbangkan **optimalitas jarak** dan **efisiensi eksplorasi**.
  * Wilayah **Dramaga, Bogor** memadukan jalan internal Kampus IPB, jalan lokal/kolektor (Babakan Raya, Cangkurawok), dan koridor utama Jl. Raya Dramaga.
* **Tujuan Proyek:**
  1. Memodelkan jaringan jalan OSM Dramaga sebagai graf berbobot berarah & merumuskan agen (**PEAS**).
  2. Mengimplementasikan mandiri **BFS, UCS, GBFS, dan A\*** beserta heuristik **Haversine** (tanpa fungsi *routing* library).
  3. Membandingkan kualitas rute dan efisiensi komputasi pada **4 skenario asal–tujuan** berbeda.
* **Batasan Utama:** Pencarian rute berfokus pada **jarak fisik (meter)** pada graf statis, **bukan** kondisi lalu lintas aktual (kemacetan/lampu merah).

### Catatan Presenter (*Speaker Notes*)
> "Proyek kami mengangkat Topik 1 mengenai pencarian rute optimal pada jaringan jalan nyata wilayah Dramaga, Bogor dari OpenStreetMap. Tujuan utamanya adalah memodelkan jaringan jalan ke dalam graf berbobot berarah, mengimplementasikan keempat algoritme pencarian dari nol, lalu membandingkan optimalitas dan efisiensinya dengan batasan bobot berupa jarak fisik dalam meter."

---

## Slide 3: Formulasi Agen (PEAS) & Ruang Keadaan

### Tabel PEAS (Kiri Slide)
| Komponen | Deskripsi |
| :--- | :--- |
| **Performance (P)** | Meminimalkan jarak tempuh (meter), rute valid sesuai arah jalan, meminimalkan simpul diekspansi & waktu proses |
| **Environment (E)** | Graf jalan OSM Dramaga (*fully observable, deterministic, static, discrete, single-agent*) |
| **Actuators (A)** | Memilih ruas jalan keluar (*directed edge*) menuju simpul tetangga hingga mencapai tujuan |
| **Sensors (S)** | Akses struktur graf: ID simpul, daftar sisi keluar + bobot `length` (m), dan koordinat `(lat, lon)` |

### 6 Komponen Masalah Pencarian (Kanan Slide)
1. **State ($s$):** Posisi agen pada sebuah simpul persimpangan (`osm_node_id`).
2. **Initial State ($s_0$):** Simpul OSM terdekat dari lokasi *landmark* asal.
3. **Actions ($A(s)$):** Berpindah melalui sisi keluar legal $(s \to s')$ sesuai arah jalan (*one-way*).
4. **Transition Model:** $\text{Result}(s, s') = s'$.
5. **Goal Test:** $s == s_{\text{goal}}$.
6. **Path Cost ($g(n)$):** Total jarak fisik (meter) seluruh sisi yang dilalui ($w(u,v) > 0$).

---

## Slide 4: Sumber Data & Cakupan Wilayah (OSM Dramaga)

### Teks pada Slide (Kiri)
* **Sumber Data:** OpenStreetMap (`openstreetmap.org`) — lisensi **ODbL** (penggunaan akademik).
* **Pustaka & Versi:** `OSMnx v2.1.2`, `NetworkX v3.6.1`, disimpan lokal ke `dataset/dramaga_bogor_drive.graphml` & `metadata.json` agar **reproducible**.
* **Area Studi:** Dramaga, Kabupaten Bogor — pusat `(-6,5595; 106,7330)`, radius **3.000 m** (`bbox`), tipe jaringan **`drive`**.
* **Cakupan *Landmark*:** Kampus IPB Dramaga (Gerbang Utama, Rektorat/GWW, LSI/FMIPA, Cangkurawok), Pasar Dramaga, RS Medika Dramaga, CIFOR/Situ Gede, dan Terminal Laladon.

### Foto yang Dimasukkan (Kanan Slide)
> **File:** `docs/laporan/images/gambar_3_1_peta_osm_dramaga.png`

![Peta Jaringan Jalan OSM Dramaga dan 8 Landmark](laporan/images/gambar_3_1_peta_osm_dramaga.png)

---

## Slide 5: Tahapan *Preprocessing* & Representasi Graf

### Diagram Alur 4 Tahap (Atas Slide)
1. **Topology Simplification (`simplify=True`)** → Menghilangkan titik lengkungan non-persimpangan (`3.613` simpul, `8.329` sisi).
2. **Largest Strongly Connected Component (`strongly=True`)** → Membuang 3 simpul & 4 sisi terisolasi di tepi area agar semua pasangan saling terjangkau (`3.610` simpul, `8.325` sisi).
3. **Konversi `MultiDiGraph` → *Adjacency List* Berarah** → Menghapus *self-loop*, memilih bobot `length` **terkecil** pada *parallel edges* (`8.227` sisi berarah unik), dan mengurutkan tetangga agar **deterministik**.
4. **Ekstraksi Atribut** → Bobot `length` (meter) untuk $g(n)$ & koordinat `(lat, lon)` untuk heuristik $h(n)$.

### Tabel Statistik Graf Akhir (Bawah Slide)
| Simpul (*Nodes*) | Sisi Berarah Unik | Total Panjang Jalan | Panjang Sisi (Min / Rata-rata / Maks) |
| :---: | :---: | :---: | :---: |
| **3.610** | **8.227** | **545,51 km** | **1,31 m / 65,53 m / 765,26 m** |

---

## Slide 6: Metode Pencarian & Heuristik *Haversine*

### Tabel Perbandingan 4 Algoritme (Atas Slide)
| Algoritme | Kategori | Struktur Data | Prioritas | Jaminan Optimal (Jarak) |
| :--- | :--- | :--- | :---: | :---: |
| **BFS** | *Uninformed* | FIFO Queue (`deque`) | Kedalaman (*hops*) | Tidak (hanya min *hops*) |
| **UCS** | *Uninformed* | *Min-Heap* (`heapq`) | $g(n)$ | **Ya** |
| **GBFS** | *Informed* | *Min-Heap* (`heapq`) | $h(n)$ | Tidak |
| **A\*** | *Informed* | *Min-Heap* (`heapq`) | $f(n) = g(n) + h(n)$ | **Ya** (jika $h$ *admissible*) |

### Heuristik Jarak Garis Lurus — *Haversine* (Bawah Slide)
$$a = \sin^2\!\left(\frac{\Delta\phi}{2}\right) + \cos(\phi_1)\cos(\phi_2)\sin^2\!\left(\frac{\Delta\lambda}{2}\right), \quad h(n) = 2R\operatorname{atan2}\!\left(\sqrt{a},\,\sqrt{1-a}\right)$$
* **$R = 6{.}371{.}000\text{ m}$** → satuan **meter** (konsisten dengan bobot `length`).
* ***Admissible* ($h(n) \le h^*(n)$):** Jarak garis lurus di permukaan bumi selalu $\le$ jarak mengikuti jaringan jalan nyata (tidak pernah *overestimate*).
* ***Consistent*:** Memenuhi ketaksamaan segitiga $h(u) \le w(u,v) + h(v)$ → menjamin **A\*** optimal pada *graph search*.

---

## Slide 7: Rancangan 4 Skenario Uji (S1–S4)

### Tabel Skenario Pengujian
| Kode | Asal → Tujuan | Garis Lurus | Karakteristik Jalur |
| :---: | :--- | :---: | :--- |
| **S1** | Gerbang Utama IPB (Bara) → Rektorat / GWW IPB | 353,6 m | Jarak dekat internal kampus, jalur relatif langsung |
| **S2** | LSI / FMIPA IPB → Pasar Dramaga | 2.012,4 m | Menengah, keluar kampus ke koridor Jl. Raya Dramaga |
| **S3** | Cangkurawok → RS Medika Dramaga | 3.110,8 m | Menengah–jauh lintas kawasan, banyak percabangan lokal |
| **S4** | Cangkurawok → Terminal Laladon | 4.123,7 m | Jarak jauh barat–timur, kontras kuat *hops* vs jarak |

### Metrik & Reproduksibilitas
* **Metrik Dicatat:** Jalur (*path*), total jarak (m), selisih vs optimal (%), jumlah sisi (*hops*), simpul diekspansi (*expanded nodes*), dan waktu eksekusi (`ms`).
* **Reproduksibilitas:** `RANDOM_SEED = 42`, graf lokal `.graphml`, Python 3.11.9.

---

## Slide 8: [DEMO 1] Input Data & Konversi Graf ke *Adjacency List*

> *Slide ini memperlihatkan tahap **Input** pada demo: memuat graf OSM lokal dan membentuk struktur `adjacency` serta `coords` mandiri.*

### Potongan Kode (Kiri Slide — dari Cell 4 & Cell 6 Notebook)
```python
# 1. Muat graf lokal OSM Dramaga (offline & reproducible)
G = ox.load_graphml(DATASET_DIR / "dramaga_bogor_drive.graphml")
metadata = json.loads((DATASET_DIR / "metadata.json").read_text(encoding="utf-8"))

# 2. Konversi MultiDiGraph -> adjacency list berarah unik
def build_graph_structures(graph):
    coords = {int(n): (float(d["y"]), float(d["x"])) for n, d in graph.nodes(data=True)}
    min_edges = {}
    for u, v, d in graph.edges(data=True):
        u_id, v_id = int(u), int(v)
        if u_id == v_id: continue
        length = float(d.get("length", 0.0))
        if (u_id, v_id) not in min_edges or length < min_edges[(u_id, v_id)]:
            min_edges[(u_id, v_id)] = length

    adjacency = {int(n): [] for n in graph.nodes()}
    for (u_id, v_id), length in min_edges.items():
        adjacency[u_id].append((v_id, length))
    for u_id in adjacency:
        adjacency[u_id].sort(key=lambda x: x[0])
    return adjacency, coords, min_edges
```

### Output Aktual Eksekusi (Kanan Slide)
```text
=== Ringkasan Dataset OSM Dramaga, Bogor ===
Area studi        : Dramaga, Kabupaten Bogor (Kampus IPB Dramaga & sekitarnya)
Tipe jaringan     : drive
Jumlah simpul     : 3,610
Jumlah sisi       : 8,325
Total panjang jln : 545.51 km
Rata-rata sisi    : 65.53 m

Total node pada adjacency list : 3,610
Total directed edges unik      : 8,227
```

---

## Slide 9: [DEMO 2] Proses Inti Algoritme Mandiri & Validasi

> *Slide ini memperlihatkan **Proses Inti Algoritme** pada demo: implementasi dari nol (tanpa `nx.shortest_path`) dan bukti perbedaan fungsi prioritas.*

### Potongan Kode Inti A\* & Heuristik *Haversine* (Kiri Slide — dari Cell 9 & Cell 11)
```python
def haversine_m(node_a, node_b, coords_map):
    lat1, lon1 = coords_map[node_a]
    lat2, lon2 = coords_map[node_b]
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    a = (math.sin(math.radians(lat2 - lat1) / 2) ** 2
         + math.cos(phi1) * math.cos(phi2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2)
    return 6_371_000.0 * 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))

def astar_search(adj, coords_map, start, goal):
    frontier = [(haversine_m(start, goal, coords_map), 0.0, start)]  # (f, g, node)
    best_g, parent, closed, expanded = {start: 0.0}, {start: None}, set(), 0
    while frontier:
        f_curr, g_curr, current = heapq.heappop(frontier)
        if current in closed: continue
        closed.add(current); expanded += 1
        if current == goal:
            return reconstruct_path(parent, start, goal), g_curr, expanded
        for nb, w in adj[current]:
            if nb in closed: continue
            tent_g = g_curr + w
            if tent_g < best_g.get(nb, float("inf")):
                best_g[nb], parent[nb] = tent_g, current
                heapq.heappush(frontier, (tent_g + haversine_m(nb, goal, coords_map), tent_g, nb))
```

### Perbedaan Inti *Frontier* & Uji Validasi Otomatis (Kanan Slide)
* **BFS:** `queue.popleft()` *(FIFO, tanpa bobot)*
* **UCS:** `heapq.heappush(frontier, (tent_g, nb))` *(hanya $g$)*
* **GBFS:** `heapq.heappush(frontier, (h_val, nb))` *(hanya $h$)*
* **A\*:** `heapq.heappush(frontier, (tent_g + h_val, tent_g, nb))` *($g + h$)*

```python
# Validasi otomatis pada seluruh skenario S1-S4
assert validate_path(res["path"], start_node, goal_node, edge_weight_map)
assert math.isclose(algo_results["A*"]["total_cost_m"], opt_cost, rel_tol=1e-6)
```
```text
Output:
Semua verifikasi validitas & optimalitas (UCS == A*) LULUS!
Hasil disimpan ke: ..\dataset\hasil_eksperimen_topik1.csv
```

---

## Slide 10: [DEMO 3] Output Tabel & Evaluasi Kuantitatif (S1–S4)

> *Slide ini memperlihatkan **Output & Evaluasi** hasil eksperimen aktual keempat algoritme.*

### Tabel Ringkas Hasil Eksperimen (Atas Slide)
| Skenario | Algo | Jarak (m) | Gap vs Opt | Hops | Expanded | Waktu (ms) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **S1** *(353,6 m)* | BFS / UCS / GBFS / **A\*** | 385,56 | 0,00% | 7 | 75 / 34 / 13 / **8** | 0,034–0,161 |
| **S2** *(2.012 m)* | BFS / UCS / GBFS / **A\*** | 3.457 / **2.900** / 3.995 / **2.900** | +19,2% / 0% / +37,8% / **0%** | **24** / 28 / 45 / 28 | 444 / 532 / 112 / **60** | 0,49 / 0,63 / 0,30 / **0,36** |
| **S3** *(3.111 m)* | BFS / UCS / GBFS / **A\*** | 6.938 / **5.022** / 7.850 / **5.022** | +38,2% / 0% / +56,3% / **0%** | **54** / 63 / 85 / 63 | 1.835 / 1.213 / 296 / **615** | 1,78 / 1,48 / 0,78 / 1,88 |
| **S4** *(4.124 m)* | BFS / UCS / GBFS / **A\*** | 7.005 / **5.453** / 5.611 / **5.453** | +28,5% / 0% / +2,9% / **0%** | **57** / 68 / 70 / 68 | 2.083 / 1.567 / 97 / **465** | 3,74 / 2,85 / 0,44 / **1,60** |

### Foto yang Dimasukkan (Bawah Slide)
> **File:** `docs/laporan/images/gambar_5_1_grafik_perbandingan_metrik.png`

![Grafik Perbandingan 3 Metrik Utama](laporan/images/gambar_5_1_grafik_perbandingan_metrik.png)

---

## Slide 11: Visualisasi Peta Perbandingan Rute (S4 & S3)

### Foto 1 — Skenario S4: Cangkurawok → Terminal Laladon (Kiri Slide)
> **File:** `docs/laporan/images/gambar_5_2_peta_rute_s4.png`

![Peta Perbandingan Rute S4](laporan/images/gambar_5_2_peta_rute_s4.png)

* **Sorotan S4:** UCS & A\* identik (`5.453,1 m`), namun A\* memangkas ekspansi **70,3%** (`465` vs `1.567` simpul). BFS hanya `57 hops` tetapi memutar `+28,45%`.

### Foto 2 — Skenario S3: Cangkurawok → RS Medika Dramaga (Kanan Slide)
> **File:** `docs/laporan/images/gambar_5_3_peta_rute_s3.png`

![Peta Perbandingan Rute S3](laporan/images/gambar_5_3_peta_rute_s3.png)

* **Sorotan S3:** GBFS tertarik garis lurus ke jalan lokal buntu/berbelok sehingga memutar sampai `7.849,7 m` (`+56,32%`, `85 hops`).

---

## Slide 12: Analisis Mendalam Hasil Eksperimen

### 3 Poin Analisis Utama
1. **Mengapa Jumlah Sisi Terkecil (BFS) $\neq$ Jarak Terpendek (UCS/A\*)?**
   * Panjang ruas jalan di Dramaga sangat heterogen (**1,31 m – 765,26 m**).
   * Pada S2–S4, BFS selalu memiliki *hops* paling sedikit (`24`, `54`, `57`), namun total jaraknya lebih jauh **+19,24% hingga +38,15%** karena memilih ruas panjang dengan sedikit persimpangan.
2. **Hubungan Heuristik, Biaya, dan Eksplorasi Simpul:**
   * **UCS:** Optimal, tetapi menyebar konsentris ke segala arah (hingga `1.567` simpul di S4).
   * **GBFS:** Sangat hemat ekspansi (`97`–`296` simpul), tetapi *myopic* karena mengabaikan $g(n)$ → suboptimal ekstrem hingga **+56,32%** (S3).
   * **A\*:** Selalu **optimal** dan memangkas ekspansi simpul **49,3% – 88,7%** dibanding UCS.
   * **Temuan Menarik (S3):** Waktu A\* (`1,879 ms`) sedikit di atas UCS (`1,481 ms`) meski simpul A\* separuhnya (`615` vs `1.213`), akibat *overhead* komputasi trigonometri Haversine per tetangga.
3. **Pengaruh Topologi & Rasio *Detour*:**
   * Rasio *detour* ($d_{\text{opt}}/h_{\text{awal}}$) tertinggi di S3 (`1,61`) membuat batas bawah heuristik lebih longgar. Performa tidak boleh digeneralisasi dari satu percobaan (seperti S1 yang semua algoritmenya identik).

---

## Slide 13: Analisis Kesalahan, Keterbatasan, & Etika

### Kesalahan / Suboptimalitas & Keterbatasan (Kiri Slide)
* **Penyimpangan Biaya:** Suboptimalitas GBFS (+56,32% di S3; +37,78% di S2) dan BFS (+38,15% di S3) merupakan konsekuensi teoretis, bukan *bug* kode.
* **Keterbatasan Model:**
  * Hanya menggunakan jarak statis (`length`), belum memodelkan kemacetan Jl. Raya Dramaga, lampu lalu lintas, atau lebar jalan.
  * Pemetaan titik uji ke simpul persimpangan terdekat (*nearest node*).
  * Pengukuran waktu dalam milidetik sensitif beban CPU → *expanded nodes* adalah metrik efisiensi yang lebih stabil.

### Etika Data & *AI Disclosure* (Kanan Slide)
* **Etika & Atribusi Data:** Data OpenStreetMap digunakan khusus untuk kepentingan akademik dengan atribusi resmi (`© OpenStreetMap contributors`, lisensi ODbL). Tidak diklaim sebagai navigasi *real-time*.
* **Pengungkapan AI Generatif:** Alat bantu AI generatif digunakan untuk membantu penyusunan skrip unduh data, struktur notebook, *debugging*, dan penyuntingan tata bahasa laporan. Seluruh algoritme, verifikasi, dan analisis telah diuji dan dipahami oleh seluruh anggota kelompok.

---

## Slide 14: Kesimpulan, Kontribusi Kelompok, & Penutup

### Kesimpulan Utama (Atas Slide)
1. Jaringan jalan OSM Dramaga (`3.610` simpul, `8.227` sisi berarah unik) berhasil dimodelkan dan diuji secara *reproducible*.
2. **BFS** tidak cocok untuk rute terpendek berbasis jarak (+19% s.d. +38% lebih jauh), sedangkan **GBFS** cepat namun tidak menjamin optimalitas (hingga +56,3% lebih jauh).
3. **A\* dengan heuristik Haversine** memberikan performa terbaik secara keseluruhan: **100% optimal** seperti UCS dengan penghematan ekspansi simpul **49,3% – 88,7%**.

### Pembagian Peran Kelompok (Bawah Slide)
| Anggota | Peran Utama |
| :--- | :--- |
| **[Nama A]** | Formulasi PEAS, ruang keadaan, tinjauan metode, desain skenario S1–S4 |
| **[Nama B]** | Akuisisi & *preprocessing* data OSM Dramaga, representasi graf, metadata |
| **[Nama C]** | Implementasi mandiri BFS, UCS, GBFS, A\*, Haversine, validasi & reproduksibilitas |
| **[Nama D]** | Evaluasi metrik, visualisasi peta/grafik, analisis hasil, etika, integrasi dokumen |

> **Penutup:** Terima kasih. Seluruh kode, dataset lokal, dan notebook dapat direproduksi melalui repositori proyek (`notebook/topik1_pencarian_rute_osm_dramaga.ipynb`).
