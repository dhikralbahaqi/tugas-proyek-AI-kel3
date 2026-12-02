"""
Skrip Pengambilan dan Penyimpanan Dataset Jaringan Jalan OpenStreetMap (OSM) - Dramaga, Bogor
Mata Kuliah: Kecerdasan Buatan (KOM1327) - Topik 1 (Pencarian Rute Optimal)

Sumber data: OpenStreetMap (https://www.openstreetmap.org) via library OSMnx.
Area studi: Wilayah Dramaga, Kabupaten Bogor (radius 3.000 meter mencakup
Kampus IPB Dramaga, Babakan Raya, Cangkurawok, Pasar Dramaga, RS Medika Dramaga,
Situ Gede/CIFOR, hingga Terminal Laladon/Bubulak).

Skrip ini menyimpan graf ke file lokal (.graphml) dan metadata (.json) agar
eksperimen bersifat reproducible.
"""

from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

import networkx as nx
import osmnx as ox


OUTPUT_DIR = Path(__file__).resolve().parent
GRAPH_PATH = OUTPUT_DIR / "dramaga_bogor_drive.graphml"
METADATA_PATH = OUTPUT_DIR / "metadata.json"

# Pusat area studi: Kawasan Kampus IPB Dramaga & Koridor Dramaga, Bogor
CENTER_POINT = (-6.5595, 106.7330)  # (latitude, longitude)
DIST_METERS = 3000
NETWORK_TYPE = "drive"

# Daftar titik landmark di Dramaga, Bogor untuk skenario Origin-Destination (lat, lon)
LANDMARKS = {
    "gerbang_utama_ipb": {
        "nama": "Gerbang Utama IPB (Bara)",
        "lat": -6.5608,
        "lon": 106.7318,
    },
    "rektorat_gww_ipb": {
        "nama": "Rektorat / GWW IPB Dramaga",
        "lat": -6.5593,
        "lon": 106.7261,
    },
    "lsi_fmipa_ipb": {
        "nama": "Perpustakaan LSI / FMIPA IPB",
        "lat": -6.5562,
        "lon": 106.7248,
    },
    "gerbang_belakang_ipb": {
        "nama": "Gerbang Belakang IPB (Cangkurawok)",
        "lat": -6.5508,
        "lon": 106.7224,
    },
    "pasar_dramaga": {
        "nama": "Pasar / Pertigaan Dramaga",
        "lat": -6.5718,
        "lon": 106.7355,
    },
    "rs_medika_dramaga": {
        "nama": "RS Medika Dramaga",
        "lat": -6.5685,
        "lon": 106.7435,
    },
    "situ_gede_cifor": {
        "nama": "Kawasan CIFOR / Situ Gede",
        "lat": -6.5515,
        "lon": 106.7465,
    },
    "terminal_laladon": {
        "nama": "Terminal Laladon / Bubulak",
        "lat": -6.5724,
        "lon": 106.7525,
    },
}

# 4 skenario pasangan asal-tujuan dengan karakteristik jalur berbeda di Dramaga
SCENARIOS = [
    {
        "id": "S1",
        "nama": "Jarak Dekat Internal Kampus (Gerbang Utama IPB -> Rektorat/GWW IPB)",
        "origin": "gerbang_utama_ipb",
        "destination": "rektorat_gww_ipb",
        "karakteristik": "Jarak pendek di dalam kompleks Kampus IPB Dramaga dengan jalur relatif langsung.",
    },
    {
        "id": "S2",
        "nama": "Jarak Menengah Kampus–Koridor Utama (LSI/FMIPA IPB -> Pasar Dramaga)",
        "origin": "lsi_fmipa_ipb",
        "destination": "pasar_dramaga",
        "karakteristik": "Keluar dari jaringan jalan dalam kampus menuju koridor utama Jalan Raya Dramaga.",
    },
    {
        "id": "S3",
        "nama": "Jarak Menengah–Jauh Lintas Kawasan (Cangkurawok -> RS Medika Dramaga)",
        "origin": "gerbang_belakang_ipb",
        "destination": "rs_medika_dramaga",
        "karakteristik": "Melintasi sisi utara-selatan kampus dan jalan penghubung dengan banyak percabangan lokal.",
    },
    {
        "id": "S4",
        "nama": "Jarak Jauh & Kompleks (Cangkurawok -> Terminal Laladon)",
        "origin": "gerbang_belakang_ipb",
        "destination": "terminal_laladon",
        "karakteristik": "Rute panjang barat–timur dengan kontras kuat antara jumlah sisi (hops) dan jarak tempuh (meter).",
    },
]


OVERPASS_ENDPOINTS = [
    "https://overpass-api.de/api",
    "https://lz4.overpass-api.de/api",
    "https://overpass.private.coffee/api",
]


def get_largest_strongly_connected(G: nx.MultiDiGraph) -> nx.MultiDiGraph:
    """Ambil komponen terhubung kuat terbesar agar setiap pasangan node memiliki rute valid."""
    if hasattr(ox, "truncate") and hasattr(ox.truncate, "largest_component"):
        return ox.truncate.largest_component(G, strongly=True)
    largest_nodes = max(nx.strongly_connected_components(G), key=len)
    return G.subgraph(largest_nodes).copy()


def download_graph_with_fallback() -> tuple[nx.MultiDiGraph, str]:
    """Unduh graf OSM dengan fallback ke beberapa mirror Overpass API resmi."""
    last_err = None
    for endpoint in OVERPASS_ENDPOINTS:
        try:
            print(f"Mencoba endpoint Overpass: {endpoint} ...", flush=True)
            ox.settings.log_console = True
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
            print(f"Gagal dari {endpoint}: {err}", flush=True)
            last_err = err
    raise RuntimeError(f"Semua endpoint Overpass gagal diakses. Error terakhir: {last_err}")


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Menghitung jarak garis lurus (Haversine) dalam meter."""
    r = 6_371_000.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lam = math.radians(lon2 - lon1)
    a = math.sin(d_phi / 2.0) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lam / 2.0) ** 2
    return 2.0 * r * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))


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


def main() -> None:
    force_download = "--force" in sys.argv
    if GRAPH_PATH.exists() and not force_download:
        print(f"Memuat graf lokal yang sudah tersimpan: {GRAPH_PATH}", flush=True)
        G = ox.load_graphml(GRAPH_PATH)
        raw_nodes = G.number_of_nodes()
        raw_edges = G.number_of_edges()
    else:
        print(f"Mengunduh jaringan jalan OSM ({NETWORK_TYPE}) Dramaga, Bogor di sekitar {CENTER_POINT} radius {DIST_METERS}m...", flush=True)
        G_raw, used_endpoint = download_graph_with_fallback()
        print(f"Berhasil mengunduh dari {used_endpoint}", flush=True)
        raw_nodes = G_raw.number_of_nodes()
        raw_edges = G_raw.number_of_edges()
        print(f"Graf mentah: {raw_nodes} nodes, {raw_edges} edges", flush=True)

        G = get_largest_strongly_connected(G_raw)
        print(f"Largest strongly connected component: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges", flush=True)

        ox.save_graphml(G, filepath=GRAPH_PATH)
        print(f"Graf berhasil disimpan ke: {GRAPH_PATH}", flush=True)

    # Petakan landmark ke node OSM terdekat
    mapped_landmarks = {}
    for key, info in LANDMARKS.items():
        node_id = find_nearest_node(G, lat=info["lat"], lon=info["lon"])
        node_data = G.nodes[node_id]
        mapped_landmarks[key] = {
            "nama": info["nama"],
            "query_lat": info["lat"],
            "query_lon": info["lon"],
            "osm_node_id": node_id,
            "node_lat": float(node_data["y"]),
            "node_lon": float(node_data["x"]),
        }

    # Hitung statistik panjang sisi
    edge_lengths = [float(data.get("length", 0.0)) for _, _, data in G.edges(data=True)]
    metadata = {
        "source": "OpenStreetMap (https://www.openstreetmap.org)",
        "license": "ODbL (Open Database License) - https://www.openstreetmap.org/copyright",
        "osmnx_version": ox.__version__,
        "networkx_version": nx.__version__,
        "downloaded_at_utc": datetime.now(timezone.utc).isoformat(),
        "study_area": "Dramaga, Kabupaten Bogor (Kampus IPB Dramaga & sekitarnya), Jawa Barat, Indonesia",
        "center_point_lat_lon": list(CENTER_POINT),
        "dist_meters": DIST_METERS,
        "network_type": NETWORK_TYPE,
        "preprocessing": [
            "simplify=True (OSMnx topology simplification)",
            "Largest strongly connected component (strongly=True) agar seluruh pasangan node saling terjangkau pada graf berarah",
        ],
        "graph_file": GRAPH_PATH.name,
        "stats": {
            "raw_nodes": raw_nodes,
            "raw_edges": raw_edges,
            "clean_nodes": G.number_of_nodes(),
            "clean_edges": G.number_of_edges(),
            "min_edge_length_m": round(min(edge_lengths), 2) if edge_lengths else 0.0,
            "max_edge_length_m": round(max(edge_lengths), 2) if edge_lengths else 0.0,
            "mean_edge_length_m": round(sum(edge_lengths) / len(edge_lengths), 2) if edge_lengths else 0.0,
            "total_road_length_km": round(sum(edge_lengths) / 1000.0, 2),
        },
        "landmarks": mapped_landmarks,
        "scenarios": SCENARIOS,
    }

    METADATA_PATH.write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Metadata berhasil disimpan ke: {METADATA_PATH}", flush=True)


if __name__ == "__main__":
    main()
