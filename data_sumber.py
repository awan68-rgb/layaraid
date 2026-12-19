"""Sumber data Layara.

Jika ketujuh CSV kompetisi dan file .pkl model ditemukan, angka berasal dari prediksi model
(model_tiket.py). Jika tidak, dipakai data contoh (data_contoh.py) seperti di desain.
Semua halaman membaca data lewat modul ini.
"""
from __future__ import annotations
import os
import re
from datetime import date, timedelta

import numpy as np
import streamlit as st

import data_contoh as C

angka = C.angka
BULAN = C.BULAN
SARAN_INTRO = C.SARAN_INTRO
KEMUNGKINAN = C.KEMUNGKINAN
KOTA_TANPA_DATA: list[str] = []

# ambang saran: peluang film masih terjual di hari 4-10, dirata-ratakan dengan bobot jumlah tiket
AMBANG_TINGGI, AMBANG_SEDANG = 0.90, 0.75
_ALASAN = {
    "Pertahankan": "Film ini diperkirakan masih banyak ditonton hingga hari ke-10, jadi pertahankan jumlah layar.",
    "Pantau": "Peluang film masih diputar mulai menurun, pantau beberapa hari lagi sebelum menentukan layar.",
    "Kurangi": "Peluang film masih diputar rendah, pertimbangkan mengurangi jumlah layar.",
}
_TETAP = {"IMAX", "3D", "4DX", "II", "III", "IV", "VR", "DC", "TV", "USA", "UK", "XXI", "OST", "KKN", "RI"}

TIM = ""
FILMS: dict = {}
URUTAN: list[str] = []
KOTA: list[str] = []
BIOSKOP: list[tuple[str, str]] = []
SUMBER = "contoh"
GALAT = ""
_RENTANG = ""
_STEMPEL = ""


def _judul(t: str) -> str:
    def kata(w):
        if w.upper() in _TETAP or any(ch.isdigit() for ch in w):
            return w.upper() if w.upper() in _TETAP else w
        return w[:1].upper() + w[1:].lower()
    return re.sub(r"[A-Za-z0-9']+", lambda m: kata(m.group(0)), t)


def _saran(p: float):
    if p >= AMBANG_TINGGI:
        return "Pertahankan", "Tinggi"
    if p >= AMBANG_SEDANG:
        return "Pantau", "Sedang"
    return "Kurangi", "Rendah"


def _meta(data_dir):
    import pandas as pd
    try:
        m = pd.read_csv(os.path.join(data_dir, "movies.csv")).drop_duplicates("original_title")
    except Exception:
        return {}
    umur = {"Semua Umur": "SU", "Remaja": "13+", "Dewasa": "17+", "Dewasa 21": "21+"}
    out = {}
    for _, r in m.iterrows():
        cast = [c.strip() for c in str(r.get("casts", "")).split(",") if c.strip() and c.strip() != "nan"][:3]
        out[str(r.original_title).upper()] = {
            "genre": [g.strip() for g in str(r.get("genre", "")).split(",") if g.strip() and g.strip() != "nan"][:3],
            "umur": umur.get(r.get("age_rating"), ""),
            "sutradara": "" if str(r.get("director", "nan")) == "nan" else str(r.director).split(",")[0].strip(),
            "pemeran": cast,
        }
    return out


def _dari_prediksi(pred, meta=None):
    p = pred.copy()
    p["kota"] = p.city_name.fillna("Tidak diketahui").str.title()
    cin = p.drop_duplicates("cinema_ids")[["cinema_ids", "kota"]].sort_values(["kota", "cinema_ids"]).copy()
    cin["label"] = "Bioskop " + cin.kota + " " + (cin.groupby("kota").cumcount() + 1).astype(str)
    lab = dict(zip(cin.cinema_ids, cin.label))
    kota_dari = dict(zip(cin.label, cin.kota))
    p["bio"] = p.cinema_ids.map(lab)
    p["judul"] = p.movie_title.map({t: _judul(t) for t in p.movie_title.unique()})
    asli = {_judul(t): t for t in p.movie_title.unique()}
    prak = (p.pivot_table(index=["judul", "bio"], columns="k", values="total_ticket", aggfunc="sum")
            .reindex(columns=range(4, 11)).fillna(0))
    lalu = p.groupby(["judul", "bio"])[["t1", "t2", "t3"]].first()
    pm = p.groupby("judul").apply(lambda d: float(np.average(d.peluang_terjual, weights=d.total_ticket + 1e-9)))
    films: dict = {}
    for (judul, bio), r in prak.iterrows():
        f = films.setdefault(judul, {"judul": judul, "total": 0.0, "bioskop": {}})
        tot = float(r.sum())
        f["bioskop"][bio] = {"kota": kota_dari[bio], "total": tot, "lalu": [float(x) for x in lalu.loc[(judul, bio)]],
                             "prak": [float(x) for x in r.values]}
        f["total"] += tot
    for judul, f in films.items():
        f["total"] = float(f["total"])
        utama = max(f["bioskop"].items(), key=lambda kv: kv[1]["total"])
        f["utama"] = (utama[0], utama[1]["kota"])
        f["peluang"] = float(pm[judul])
        f["saran"], f["kemungkinan"] = _saran(f["peluang"])
        f["alasan"] = _ALASAN[f["saran"]]
        f.update((meta or {}).get(asli[judul].upper(), {"genre": [], "umur": "", "sutradara": "", "pemeran": []}))
    urut = sorted(films, key=lambda t: -films[t]["total"])
    kota = p.groupby("kota").total_ticket.sum().sort_values(ascending=False).index.tolist()
    bios = list(zip(cin.label, cin.kota))
    t0, t1 = p.date_show.min(), p.date_show.max()
    return films, urut, kota, bios, t0, t1


@st.cache_resource(show_spinner=False)
def _muat(data_dir, model_path):
    import model_tiket as M
    pred = M.run_prediction(data_dir, model_path)
    return _dari_prediksi(pred, _meta(data_dir))


def siapkan():
    """Pilih sumber data. Aman dipanggil di setiap rerun."""
    global FILMS, URUTAN, KOTA, BIOSKOP, SUMBER, GALAT, _RENTANG, _STEMPEL, TIM
    d = m = None
    try:
        import model_tiket as M
        d, m = M.cari_data(), M.cari_model()
    except Exception as e:  # paket model belum terpasang
        GALAT = f"Paket model belum lengkap: {e}"
    if d and m:
        try:
            with st.spinner("Menyiapkan prakiraan dari model, sekitar 1 menit untuk pertama kali…"):
                films, urut, kota, bios, t0, t1 = _muat(d, m)
            FILMS, URUTAN, KOTA, BIOSKOP, SUMBER, GALAT = films, urut, kota, bios, "model", ""
            TIM = os.path.splitext(os.path.basename(m))[0].replace("_", " ").title()
            _RENTANG = "Hari 4–10"
            _STEMPEL = f"dibuat {date.today().day} {BULAN[date.today().month-1]} {date.today().year}"
            return
        except Exception as e:
            GALAT = f"Model gagal dijalankan: {type(e).__name__}: {e}"
    FILMS, URUTAN, KOTA = C.FILMS, C.URUTAN, C.KOTA
    BIOSKOP = C.BIOSKOP
    SUMBER = "contoh"
    _RENTANG = C.rentang_minggu()
    _STEMPEL = f"Diperbarui {C.stempel()}"


# ------------------------------------------------------------ pertanyaan ke data
def label_data() -> str:
    return "Prakiraan model" if SUMBER == "model" else "Data contoh"


def sub_sidebar() -> str:
    return "Dari model tim" if SUMBER == "model" else "Untuk mencoba Layara"


def chip() -> str:
    return _RENTANG


def catatan_waktu() -> str:
    return _STEMPEL


def n_bioskop() -> int:
    return len(BIOSKOP)


def kota_bioskop(nama: str):
    return dict(BIOSKOP).get(nama)


def bioskop_di(kota=None, judul=None):
    ada = set(FILMS[judul]["bioskop"]) if judul else None
    return [(n, k) for n, k in BIOSKOP if (not kota or k == kota) and (ada is None or n in ada)]


def pilih(judul, kota=None, bioskop=None):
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


@st.cache_data(show_spinner=False)
def _gabungan(sumber: str):
    lalu = [0.0] * 3
    prak = [0.0] * 7
    for f in FILMS.values():
        for d in f["bioskop"].values():
            for i in range(3):
                lalu[i] += d["lalu"][i]
            for i in range(7):
                prak[i] += d["prak"][i]
    return {"lalu": lalu, "prak": prak, "total": sum(f["total"] for f in FILMS.values())}


def seri_gabungan():
    return _gabungan(SUMBER)


def hitung_saran():
    c = {"Pertahankan": 0, "Pantau": 0, "Kurangi": 0}
    for f in FILMS.values():
        c[f["saran"]] += 1
    return c