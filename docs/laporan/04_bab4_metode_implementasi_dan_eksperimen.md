# Bab 4. Metode, Implementasi Kode, dan Rancangan Eksperimen

## 4.1 Justifikasi Pemilihan Metode

Permasalahan pencarian rute pada jaringan jalan nyata menuntut pemahaman mendalam mengenai *trade-off* antara **jaminan optimalitas solusi** (*optimality*) dan **efisiensi eksplorasi ruang keadaan** (*time and space efficiency*). Oleh karena itu, proyek ini membandingkan secara sistematis empat algoritme pencarian yang mewakili dua paradigma utama dalam kecerdasan buatan:

1. ***Uninformed Search* (*Blind Search*):**
   * ***Breadth-First Search* (BFS):** Dipilih sebagai *baseline* graf tak berbobot untuk menunjukkan bagaimana pencarian yang meminimalkan jumlah langkah (*hops*) berperilaku pada graf jalan berbobot nyata.
   * ***Uniform-Cost Search* (UCS):** Dipilih sebagai *baseline* optimal tanpa heuristik. Karena seluruh bobot jarak jalan bernilai positif ($w(u, v) > 0$), UCS secara teoritis dijamin menemukan lintasan dengan total jarak terpendek (optimal), sehingga menjadi acuan (*ground truth*) untuk menilai selisih biaya algoritme lain.

2. ***Informed Search* (*Heuristic Search*):**
   * ***Greedy Best-First Search* (GBFS):** Dipilih untuk menguji efek pemanfaatan informasi heuristik $h(n)$ secara murni tanpa mempertimbangkan biaya kumulatif $g(n)$. GBFS cenderung sangat cepat dan hemat memori, namun berisiko terjebak rute suboptimal.
   * **A\* (*A-Star Search*):** Dipilih sebagai pendekatan gabungan yang mengevaluasi $f(n) = g(n) + h(n)$. Dengan heuristik yang *admissible* dan *consistent*, A\* secara teoritis mempertahankan jaminan optimalitas UCS sekaligus memangkas ruang eksplorasi secara signifikan.

Perbandingan sifat teoritis keempat algoritme dirangkum pada **Tabel 4.1**.

**Tabel 4.1 Perbandingan Sifat Teoritis Keempat Algoritme Pencarian**

| Algoritme | Kategori | Struktur *Frontier* | Fungsi Prioritas | *Complete* | *Optimal* (Bobot $> 0$) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **BFS** | *Uninformed* | FIFO *Queue* (`deque`) | Kedalaman (*hops*) | Ya | Tidak (hanya optimal pada jumlah *hops*) |
| **UCS** | *Uninformed* | *Min-Heap* (`heapq`) | $g(n)$ | Ya | **Ya** |
| **GBFS** | *Informed* | *Min-Heap* (`heapq`) | $h(n)$ | Ya (pada *graph search* berhingga) | Tidak |
| **A\*** | *Informed* | *Min-Heap* (`heapq`) | $f(n) = g(n) + h(n)$ | Ya | **Ya** (jika $h(n)$ *admissible* & *consistent*) |

---

## 4.2 Pembangkitan dan Konversi Graf OpenStreetMap

### 4.2.1 Skrip Pembangkitan Graf (`dataset/fetch_osm_bogor.py`)

Pembangkitan graf jaringan jalan wilayah Dramaga dilakukan menggunakan `OSMnx` melalui skrip `dataset/fetch_osm_bogor.py`. Untuk mengantisipasi kendala *rate limit* atau kelebihan beban (*502 Bad Gateway*) pada server publik Overpass API, skrip dilengkapi mekanisme *fallback* otomatis ke beberapa *mirror* Overpass resmi. Setelah graf mentah diperoleh, skrip mengekstrak *largest strongly connected component*, menyimpannya secara lokal dalam format `.graphml`, lalu memetakan koordinat delapan *landmark* Dramaga ke simpul OSM terdekat menggunakan fungsi Haversine mandiri (tanpa bergantung pada `scikit-learn`).

```python
CENTER_POINT = (-6.5595, 106.7330)  # Kawasan Kampus IPB Dramaga & Koridor Dramaga
DIST_METERS = 3000
NETWORK_TYPE = "drive"

OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api",
    "https://lz4.overpass-api.de/api",
    "https://overpass.private.coffee/api",
]

def download_graph_with_fallback() -> tuple[nx.MultiDiGraph, str]:
    """Unduh graf OSM dengan fallback ke beberapa mirror Overpass API resmi."""
    last_err = None
    for endpoint in OVERPASS_ENDPOINTS:
        try:
            ox.settings.overpass_url = endpoint
            ox.settings.overpass_rate_limit = False
            ox.settings.requests_timeout = 60
            G_raw = ox.graph_from_point(
                CENTER_POINT,
                dist=DIST_METERS,
                dist_type="bbox",
                network_type=NETWORK_TYPE,
                simplify=True,
            )
            return G_raw, endpoint
        except Exception as err:
            last_err = err
    raise RuntimeError(f"Semua endpoint Overpass gagal diakses: {last_err}")

def get_largest_strongly_connected(G: nx.MultiDiGraph) -> nx.MultiDiGraph:
    """Ambil komponen terhubung kuat terbesar agar setiap pasangan node terjangkau."""
    if hasattr(ox, "truncate") and hasattr(ox.truncate, "largest_component"):
        return ox.truncate.largest_component(G, strongly=True)
    largest_nodes = max(nx.strongly_connected_components(G), key=len)
    return G.subgraph(largest_nodes).copy()
```

Pemetaan *landmark* ke simpul OSM terdekat dilakukan dengan menelusuri seluruh simpul pada graf bersih $G$ dan memilih `osm_node_id` dengan jarak Haversine terkecil:

```python
def find_nearest_node(G: nx.MultiDiGraph, lat: float, lon: float) -> int:
    """Cari OSM node terdekat menggunakan jarak Haversine tanpa dependensi tambahan."""
    best_node = None
    best_dist = float("inf")
    for node_id, data in G.nodes(data=True):
        d = haversine_m(lat, lon, float(data["y"]), float(data["x"]))
        if d < best_dist:
            best_dist = d
            best_node = int(node_id)
    if best_node is None:
        raise ValueError("Graf kosong, tidak ada node ditemukan.")
    return best_node
```

Hasil pembangkitan graf ini disimpan ke `dataset/dramaga_bogor_drive.graphml` (3.610 simpul, 8.325 sisi berarah) bersama `dataset/metadata.json` sehingga seluruh eksekusi pada notebook dapat berjalan secara luring (*offline*) dan *reproducible*.

---

### 4.2.2 Konversi `MultiDiGraph` ke *Adjacency List* Berarah

Saat notebook `notebook/topik1_pencarian_rute_osm_dramaga.ipynb` dijalankan, berkas `.graphml` dimuat lalu dikonversi menjadi struktur data dasar Python melalui fungsi `build_graph_structures`. Tahap ini menjamin bahwa:
1. Arah lalu lintas (*directed edges*) tetap dipertahankan.
2. Seluruh *self-loop* ($u = v$) dihapus.
3. Apabila terdapat *parallel edges* antara pasangan simpul yang sama $(u \to v)$, hanya sisi dengan bobot `length` terkecil yang dipertahankan (mereduksi 8.325 sisi menjadi 8.227 sisi berarah unik).
4. Daftar tetangga diurutkan berdasarkan ID simpul sehingga urutan eksplorasi bersifat 100% deterministik pada setiap eksekusi.

```python
def build_graph_structures(graph: nx.MultiDiGraph):
    """
    Mengonversi MultiDiGraph OSMnx menjadi:
    1. adjacency: dict[int, list[tuple[int, float]]] -> daftar (tetangga, jarak_meter)
    2. coords   : dict[int, tuple[float, float]]      -> (latitude, longitude) tiap node
    3. min_edges: dict[tuple[int, int], float]        -> peta bobot sisi unik (u, v)
    """
    coords = {
        int(node): (float(data["y"]), float(data["x"]))
        for node, data in graph.nodes(data=True)
    }

    min_edges = {}
    for u, v, data in graph.edges(data=True):
        u_id, v_id = int(u), int(v)
        if u_id == v_id:
            continue  # abaikan self-loop
        length = float(data.get("length", 0.0))
        if (u_id, v_id) not in min_edges or length < min_edges[(u_id, v_id)]:
            min_edges[(u_id, v_id)] = length

    adjacency = {int(node): [] for node in graph.nodes()}
    for (u_id, v_id), length in min_edges.items():
        adjacency[u_id].append((v_id, length))

    for u_id in adjacency:
        adjacency[u_id].sort(key=lambda item: item[0])

    return adjacency, coords, min_edges
```

---

## 4.3 Perancangan Heuristik (*Haversine*) dan Justifikasi *Admissibility*

Untuk algoritme *informed search* (**GBFS** dan **A\***), dibutuhkan fungsi heuristik $h(n)$ yang memperkirakan sisa biaya jarak dari simpul $n$ menuju simpul tujuan $g$. Karena setiap simpul OSM memiliki koordinat geografis lintang dan bujur $(\phi, \lambda)$, dirancang fungsi heuristik berbasis **jarak garis lurus (*Great-Circle Distance*)** menggunakan rumus **Haversine**:

$$
a = \sin^2\!\left(\frac{\phi_2 - \phi_1}{2}\right) + \cos(\phi_1)\cos(\phi_2)\sin^2\!\left(\frac{\lambda_2 - \lambda_1}{2}\right)
$$

$$
h(n) = 2 R \cdot \operatorname{atan2}\!\left(\sqrt{a},\, \sqrt{1 - a}\right), \quad R = 6{.}371{.}000\text{ meter}
$$

Implementasi fungsi `haversine_m` dalam Python ditulis sebagai berikut:

```python
EARTH_RADIUS_M = 6_371_000.0  # Radius rata-rata bumi dalam meter

def haversine_m(node_a: int, node_b: int, coords_map: dict) -> float:
    """Menghitung jarak garis lurus (Great-Circle / Haversine) antar dua node dalam meter."""
    lat1, lon1 = coords_map[node_a]
    lat2, lon2 = coords_map[node_b]

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(d_phi / 2.0) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2.0) ** 2
    )
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return EARTH_RADIUS_M * c
```

### Justifikasi Matematis *Admissibility* dan *Consistency*
1. **Kesetaraan Satuan:** Fungsi `haversine_m` mengembalikan estimasi dalam satuan **meter**, identik dengan satuan bobot sisi `length` pada $g(n)$.
2. **Sifat *Admissible* ($0 \le h(n) \le h^*(n)$):** Secara geometris, busur lingkaran besar (*great-circle arc*) merupakan lintasan terpendek yang mungkin ditempuh di atas permukaan bola bumi antara dua titik koordinat. Karena kendaraan bermotor harus mengikuti ruas jalan yang berkelok, berbelok di persimpangan, dan mematuhi arah lalu lintas, jarak aktual di jaringan jalan $h^*(n)$ pasti lebih besar atau sama dengan jarak garis lurus $h(n)$. Dengan demikian, $h(n)$ tidak pernah melebih-lebihkan (*never overestimates*) biaya sebenarnya.
3. **Sifat *Consistent* (Monotonik):** Jarak geodesik pada permukaan bola memenuhi ketaksamaan segitiga (*triangle inequality*), sehingga untuk setiap sisi $(u, v) \in E$ berlaku:
   $$h(u) \le d_{\text{garis lurus}}(u, v) + h(v) \le w(u, v) + h(v)$$
   Sifat *consistent* menjamin bahwa pada implementasi *graph search* dengan *closed set*, saat sebuah simpul dikeluarkan dari *priority queue* A\*, jalur optimal menuju simpul tersebut telah ditemukan dan tidak perlu diekspansi ulang.

---

## 4.4 Implementasi Mandiri Empat Algoritme Pencarian

Sesuai ketentuan proyek, seluruh algoritme pencarian diimplementasikan **dari nol** tanpa memanggil fungsi *shortest path* bawaan `NetworkX` atau pustaka lain. Keempat algoritme berbagi dua fungsi bantu berikut untuk rekonstruksi jalur dan perhitungan biaya aktual:

```python
def reconstruct_path(parent: dict, start: int, goal: int) -> list[int]:
    """Merekonstruksi jalur dari dictionary parent mulai dari start hingga goal."""
    path = []
    curr = goal
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path if path and path[0] == start else []

def compute_path_cost(path: list[int], weight_map: dict) -> float:
    """Menghitung total biaya jarak (meter) dari suatu urutan node path."""
    if len(path) < 2:
        return 0.0
    return sum(weight_map[(path[i], path[i + 1])] for i in range(len(path) - 1))
```

### 4.4.1 *Breadth-First Search* (BFS)
**Mekanisme:** BFS menggunakan antrean FIFO (`collections.deque`) untuk mengeksplorasi graf lapis demi lapis berdasarkan kedalaman (*hops*). Himpunan `visited` mencatat simpul yang telah dimasukkan ke antrean guna mencegah siklus. BFS mengabaikan bobot `length`, sehingga menjamin jumlah sisi paling sedikit tetapi tidak menjamin jarak tempuh terpendek.

```python
def bfs_search(adj: dict, weight_map: dict, start: int, goal: int) -> dict:
    """Implementasi mandiri Breadth-First Search (FIFO Queue)."""
    t0 = time.perf_counter()
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    expanded_nodes = 0

    while queue:
        current = queue.popleft()
        expanded_nodes += 1

        if current == goal:
            runtime_ms = (time.perf_counter() - t0) * 1000.0
            path = reconstruct_path(parent, start, goal)
            return {
                "found": True,
                "path": path,
                "total_cost_m": compute_path_cost(path, weight_map),
                "num_hops": len(path) - 1,
                "expanded_nodes": expanded_nodes,
                "runtime_ms": runtime_ms,
            }

        for neighbor, _ in adj[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return {"found": False, "path": [], "total_cost_m": float("inf"),
            "num_hops": 0, "expanded_nodes": expanded_nodes,
            "runtime_ms": (time.perf_counter() - t0) * 1000.0}
```

### 4.4.2 *Uniform-Cost Search* (UCS)
**Mekanisme:** UCS menggunakan *min-heap* (`heapq`) yang mengurutkan simpul pada *frontier* berdasarkan biaya kumulatif terkecil $g(n)$. Kamus `best_g` menyimpan biaya terbaik sementara untuk setiap simpul, sedangkan `closed` mencegah ekspansi ulang simpul yang sudah optimal (*lazy deletion* pada entri lama di *heap*). Uji tujuan dilakukan **saat simpul dikeluarkan dari *heap*** (bukan saat dimasukkan) agar optimalitas terjamin.

```python
def ucs_search(adj: dict, start: int, goal: int) -> dict:
    """Implementasi mandiri Uniform-Cost Search (Priority Queue berdasarkan g(n))."""
    t0 = time.perf_counter()
    frontier = [(0.0, start)]  # (g_cost, node_id)
    best_g = {start: 0.0}
    parent = {start: None}
    closed = set()
    expanded_nodes = 0

    while frontier:
        g_curr, current = heapq.heappop(frontier)
        if current in closed:
            continue
        closed.add(current)
        expanded_nodes += 1

        if current == goal:
            runtime_ms = (time.perf_counter() - t0) * 1000.0
            path = reconstruct_path(parent, start, goal)
            return {
                "found": True,
                "path": path,
                "total_cost_m": g_curr,
                "num_hops": len(path) - 1,
                "expanded_nodes": expanded_nodes,
                "runtime_ms": runtime_ms,
            }

        for neighbor, weight in adj[current]:
            if neighbor in closed:
                continue
            tentative_g = g_curr + weight
            if tentative_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = tentative_g
                parent[neighbor] = current
                heapq.heappush(frontier, (tentative_g, neighbor))

    return {"found": False, "path": [], "total_cost_m": float("inf"),
            "num_hops": 0, "expanded_nodes": expanded_nodes,
            "runtime_ms": (time.perf_counter() - t0) * 1000.0}
```

### 4.4.3 *Greedy Best-First Search* (GBFS)
**Mekanisme:** GBFS menggunakan *min-heap* (`heapq`) dengan prioritas semata-mata berdasarkan estimasi jarak garis lurus $h(n) = \text{haversine\_m}(n, \text{goal})$. Strategi ini mendorong pencarian bergerak agresif ke arah geografis tujuan, tetapi mengabaikan biaya jalan yang sudah ditempuh $g(n)$ sehingga rentan memilih jalan memutar apabila terhalang jalan satu arah atau percabangan lokal.

```python
def gbfs_search(adj: dict, weight_map: dict, coords_map: dict, start: int, goal: int) -> dict:
    """Implementasi mandiri Greedy Best-First Search (Priority Queue berdasarkan h(n))."""
    t0 = time.perf_counter()
    frontier = [(haversine_m(start, goal, coords_map), start)]  # (h_cost, node_id)
    visited = {start}
    parent = {start: None}
    expanded_nodes = 0

    while frontier:
        _, current = heapq.heappop(frontier)
        expanded_nodes += 1

        if current == goal:
            runtime_ms = (time.perf_counter() - t0) * 1000.0
            path = reconstruct_path(parent, start, goal)
            return {
                "found": True,
                "path": path,
                "total_cost_m": compute_path_cost(path, weight_map),
                "num_hops": len(path) - 1,
                "expanded_nodes": expanded_nodes,
                "runtime_ms": runtime_ms,
            }

        for neighbor, _ in adj[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                h_val = haversine_m(neighbor, goal, coords_map)
                heapq.heappush(frontier, (h_val, neighbor))

    return {"found": False, "path": [], "total_cost_m": float("inf"),
            "num_hops": 0, "expanded_nodes": expanded_nodes,
            "runtime_ms": (time.perf_counter() - t0) * 1000.0}
```

### 4.4.4 A\* (*A-Star Search*)
**Mekanisme:** A\* menggabungkan biaya aktual $g(n)$ dari UCS dan estimasi heuristik $h(n)$ dari GBFS ke dalam fungsi evaluasi $f(n) = g(n) + h(n)$. Elemen pada *min-heap* disimpan sebagai tupel `(f_cost, g_cost, node_id)`. Karena heuristik Haversine bersifat *admissible* dan *consistent*, A\* memfokuskan eksplorasi menuju arah tujuan sekaligus tetap menjamin ditemukannya rute dengan total jarak paling optimal.

```python
def astar_search(adj: dict, coords_map: dict, start: int, goal: int) -> dict:
    """Implementasi mandiri A* Search (Priority Queue berdasarkan f(n) = g(n) + h(n))."""
    t0 = time.perf_counter()
    h0 = haversine_m(start, goal, coords_map)
    frontier = [(h0, 0.0, start)]  # (f_cost, g_cost, node_id)
    best_g = {start: 0.0}
    parent = {start: None}
    closed = set()
    expanded_nodes = 0

    while frontier:
        f_curr, g_curr, current = heapq.heappop(frontier)
        if current in closed:
            continue
        closed.add(current)
        expanded_nodes += 1

        if current == goal:
            runtime_ms = (time.perf_counter() - t0) * 1000.0
            path = reconstruct_path(parent, start, goal)
            return {
                "found": True,
                "path": path,
                "total_cost_m": g_curr,
                "num_hops": len(path) - 1,
                "expanded_nodes": expanded_nodes,
                "runtime_ms": runtime_ms,
            }

        for neighbor, weight in adj[current]:
            if neighbor in closed:
                continue
            tentative_g = g_curr + weight
            if tentative_g < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = tentative_g
                parent[neighbor] = current
                f_val = tentative_g + haversine_m(neighbor, goal, coords_map)
                heapq.heappush(frontier, (f_val, tentative_g, neighbor))

    return {"found": False, "path": [], "total_cost_m": float("inf"),
            "num_hops": 0, "expanded_nodes": expanded_nodes,
            "runtime_ms": (time.perf_counter() - t0) * 1000.0}
```

---

## 4.5 Validasi Jalur dan Rancangan Eksperimen

### 4.5.1 Verifikasi Fungsional dan Konsistensi
Setiap rute yang dihasilkan oleh keempat algoritme divalidasi secara otomatis menggunakan dua pengujian:
1. **Validitas Topologi Berarah (`validate_path`):** Memastikan lintasan dimulai tepat di `start_node`, berakhir di `goal_node`, dan setiap pasangan berurutan `(path[i], path[i + 1])` merupakan sisi berarah yang legal dalam `edge_weight_map`.
2. **Konsistensi Optimalitas:** Memastikan total jarak tempuh A\* identik dengan UCS (`math.isclose(astar_cost, ucs_cost, rel_tol=1e-6)`) pada seluruh skenario sebagai bukti empiris bahwa heuristik Haversine yang diimplementasikan bersifat *admissible*.

### 4.5.2 Skenario Pengujian dan Metrik Evaluasi
Eksperimen dijalankan pada **empat skenario pasangan asal–tujuan** di wilayah Dramaga (**Tabel 4.2**) untuk menghindari generalisasi dari satu kasus tunggal.

**Tabel 4.2 Rancangan Empat Skenario Eksperimen pada Graf OSM Dramaga**

| Kode | Asal → Tujuan | Jarak Garis Lurus | Karakteristik Jalur |
| :---: | :--- | :---: | :--- |
| **S1** | Gerbang Utama IPB (Bara) → Rektorat / GWW IPB | 353,6 m | Jarak dekat internal kampus dengan rute relatif langsung |
| **S2** | Perpustakaan LSI / FMIPA IPB → Pasar Dramaga | 2.012,4 m | Jarak menengah dari jalan dalam kampus menuju koridor utama Jl. Raya Dramaga |
| **S3** | Gerbang Belakang IPB (Cangkurawok) → RS Medika Dramaga | 3.110,8 m | Jarak menengah–jauh lintas kawasan dengan banyak percabangan lokal |
| **S4** | Gerbang Belakang IPB (Cangkurawok) → Terminal Laladon | 4.123,7 m | Jarak jauh barat–timur dengan kontras kuat antara jumlah *hops* dan jarak tempuh |

Pada setiap skenario dan algoritme, dicatat lima metrik evaluasi utama:
1. **Jalur (*Path*):** Urutan simpul OSM dari asal ke tujuan (divisualisasikan pada peta jaringan jalan).
2. **Total Biaya / Jarak Tempuh (meter):** Jumlah panjang fisik seluruh sisi pada jalur solusi.
3. **Selisih terhadap Solusi Optimal (%):** $\frac{\text{Jarak Algoritme} - \text{Jarak Optimal}}{\text{Jarak Optimal}} \times 100\%$.
4. **Jumlah Sisi (*Hops*):** Banyaknya ruas jalan yang dilalui ($\text{len}(\text{path}) - 1$).
5. **Efisiensi Komputasi:** Jumlah simpul yang diekspansi (*expanded nodes*) dan waktu eksekusi (`time.perf_counter()` dalam milidetik).

Seluruh eksperimen dijalankan pada lingkungan Python 3.11.9 (`OSMnx 2.1.2`, `NetworkX 3.6.1`, `Pandas 3.1.2`) dengan penetapan `RANDOM_SEED = 42` serta daftar ketetanggaan terurut agar hasil bersifat deterministik dan sepenuhnya dapat direproduksi.
