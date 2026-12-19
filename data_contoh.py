"""Data contoh Layara.

Semua angka di aplikasi berasal dari modul ini. Untuk memakai prakiraan model
sungguhan, ganti isi FILM / BIOSKOP / deret harian di sini dengan hasil
prediksi (format: tiket per hari untuk tiap pasangan film-bioskop, hari 1-3
sudah terjual, hari 4-10 prakiraan). Halaman-halaman di app.py tidak perlu diubah.
"""
from __future__ import annotations
from datetime import date

BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]

BIOSKOP = [  # (nama, kota)
    ("Bioskop Cakrawala", "Jakarta"),
    ("Bioskop Purnama", "Bandung"),
    ("Bioskop Taman Sari", "Surabaya"),
    ("Bioskop Lentera", "Yogyakarta"),
]
KOTA = ["Jakarta", "Bandung", "Surabaya", "Yogyakarta"]
KOTA_TANPA_DATA = ["Malang"]

# judul, total prakiraan hari 4-10, laju turun harian, bentuk hari 1-3 (relatif ke hari 3),
# bagian per bioskop, bioskop utama, saran, kemungkinan masih tayang
_R1 = "Tiket masih diperkirakan laku hingga hari ke-10, jadi pertahankan jumlah layar."
_R2 = "Minat penonton masih kuat, jadi pertahankan jumlah layar."
_R3 = "Penjualan diperkirakan tetap stabil, jadi pertahankan jumlah layar."
_NAIK = (0.68, 0.84, 1.0)
_TURUN = (1.28, 1.12, 1.0)
_FILMS_RAW = [
    ("Langit Terakhir",      14280, 0.905, _NAIK, [5426, 3856, 2856, 2142], 0, "Pertahankan", "Tinggi", _R1, 0.205),
    ("Jejak di Ujung Kota",   9960, 0.900, _NAIK, [2100, 3700, 2260, 1900], 1, "Pertahankan", "Tinggi", _R2, 0.200),
    ("Rumah Kecil Kita",      7540, 0.930, _NAIK, [1700, 1500, 2840, 1500], 2, "Pertahankan", "Tinggi", _R3, 0.195),
    ("Senja di Selatan",      5830, 0.900, _NAIK, [1100, 1230, 1200, 2300], 3, "Pertahankan", "Tinggi", _R1, 0.200),
    ("Satu Hari Lagi",        4740, 0.910, _NAIK, [2200, 900, 700, 940],   0, "Pertahankan", "Tinggi", _R2, 0.195),
    ("Hujan Bulan Juni",      3960, 0.935, _NAIK, [800, 1560, 800, 800],   1, "Pertahankan", "Tinggi", _R3, 0.195),
    ("Kopi Sebelum Pagi",     3250, 0.900, _NAIK, [600, 700, 1350, 600],   2, "Pertahankan", "Tinggi", _R1, 0.200),
    ("Kereta Tengah Malam",   2640, 0.860, (1.05, 1.0, 1.0), [500, 500, 600, 1040], 3, "Pantau", "Sedang",
     "Penjualan mulai melambat, pantau beberapa hari lagi sebelum menentukan jumlah layar.", 0.185),
    ("Pulang Lewat Utara",    1680, 0.830, _TURUN, [800, 300, 280, 300],   0, "Pantau", "Sedang",
     "Tiket diperkirakan turun bertahap, pantau dulu sebelum mengubah layar.", 0.200),
    ("Surat untuk Esok",      1320, 0.780, _TURUN, [300, 500, 320, 200],   1, "Kurangi", "Rendah",
     "Tiket diperkirakan turun tajam, pertimbangkan mengurangi jumlah layar.", 0.230),
]
KEMUNGKINAN = {"Pertahankan": "Tinggi", "Pantau": "Sedang", "Kurangi": "Rendah"}
SARAN_INTRO = {
    "Pertahankan": "Pertahankan jumlah layar untuk film yang masih banyak diminati.",
    "Pantau": "Pantau penjualan beberapa hari lagi sebelum menentukan jumlah layar.",
    "Kurangi": "Pertimbangkan mengurangi layar untuk film yang penjualannya menurun.",
}


def _seri(total: float, r: float, d3: float, bentuk):
    """Hari 1-3 (sudah terjual) dan hari 4-10 (prakiraan) untuk satu kombinasi."""
    w = [r ** k for k in range(1, 8)]
    s = sum(w)
    prak = [total * x / s for x in w]
    lalu = [d3 * b for b in bentuk]
    return lalu, prak


def _bangun():
    films = {}
    for judul, total, r, bentuk, bagian, utama, saran, kem, alasan, frac in _FILMS_RAW:
        assert sum(bagian) == total, (judul, sum(bagian), total)
        per_bioskop = {}
        for (nama, kota), tot in zip(BIOSKOP, bagian):
            lalu, prak = _seri(tot, r, tot * frac, bentuk)
            per_bioskop[nama] = {"kota": kota, "total": tot, "lalu": lalu, "prak": prak}
        films[judul] = {
            "judul": judul, "total": total, "bioskop": per_bioskop,
            "utama": BIOSKOP[utama], "saran": saran, "kemungkinan": kem, "alasan": alasan,
            "genre": [], "umur": "", "sutradara": "", "pemeran": [],
        }
    return films


FILMS = _bangun()
URUTAN = [f[0] for f in _FILMS_RAW]  # sudah terurut dari tiket terbanyak


def pilih(judul, kota=None, bioskop=None):
    """Kumpulan bioskop untuk satu film sesuai filter. Kosong = belum ada data."""
    out = {}
    for nama, d in FILMS[judul]["bioskop"].items():
        if kota and d["kota"] != kota:
            continue
        if bioskop and nama != bioskop:
            continue
        out[nama] = d
    return out


def seri_film(judul, kota=None, bioskop=None):
    sel = pilih(judul, kota, bioskop)
    if not sel:
        return None
    lalu = [sum(d["lalu"][i] for d in sel.values()) for i in range(3)]
    prak = [sum(d["prak"][i] for d in sel.values()) for i in range(7)]
    return {"lalu": lalu, "prak": prak, "total": sum(d["total"] for d in sel.values())}


def seri_gabungan():
    lalu = [sum(f["bioskop"][b]["lalu"][i] for f in FILMS.values() for b in f["bioskop"]) for i in range(3)]
    prak = [sum(f["bioskop"][b]["prak"][i] for f in FILMS.values() for b in f["bioskop"]) for i in range(7)]
    return {"lalu": lalu, "prak": prak, "total": sum(f["total"] for f in FILMS.values())}


def hitung_saran():
    c = {"Pertahankan": 0, "Pantau": 0, "Kurangi": 0}
    for f in FILMS.values():
        c[f["saran"]] += 1
    return c


def rentang_minggu(today: date | None = None):
    t = today or date.today()
    from datetime import timedelta
    e = t + timedelta(days=6)
    if t.month == e.month:
        return f"{t.day}–{e.day} {BULAN[e.month-1]} {e.year}"
    return f"{t.day} {BULAN[t.month-1]}–{e.day} {BULAN[e.month-1]} {e.year}"


def stempel(today: date | None = None):
    t = today or date.today()
    return f"{t.day} {BULAN[t.month-1]} {t.year}, 08.00 WIB"


def angka(n: float) -> str:
    return f"{int(round(n)):,}".replace(",", ".")