"""Pipeline model tiket (disalin dari notebook saya_akan_lawan, sel app.py).

Membaca ketujuh CSV kompetisi + file .pkl, lalu menghasilkan prakiraan tiket hari 4-10
untuk setiap film x bioskop. Tidak mengubah logika model.
"""
import glob
import os

import joblib
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.model_selection import GroupKFold

KEY = ["movie_title", "cinema_ids"]
PK = ["split"] + KEY
PRIOR = 5.0
REQUIRED = ["train.csv", "test.csv", "test_history.csv", "holidays.csv",
            "ticket_prices.csv", "movies.csv", "sample_submission.csv"]

st.set_page_config(page_title="Prediksi Tiket Bioskop D4-D10", layout="wide")


@st.cache_resource
def load_model(path):
    return joblib.load(path)


def encode_survival(fit, app):
    app = app.copy()
    rata = fit.exists.mean()
    rata_k = fit.groupby("k").exists.mean()
    for kunci, nama in [("cinema_ids", "cin"), ("city_name", "city")]:
        per_k = fit.groupby([kunci, "k"]).exists.agg(["sum", "count"]).reset_index()
        m = app[[kunci, "k"]].merge(per_k, on=[kunci, "k"], how="left")
        app[f"{nama}_surv_k"] = (m["sum"].fillna(0).values + PRIOR * app.k.map(rata_k).values) / (m["count"].fillna(0).values + PRIOR)
        semua = fit.groupby(kunci).exists.agg(["sum", "count"]).reset_index()
        m = app[[kunci]].merge(semua, on=kunci, how="left")
        app[f"{nama}_surv"] = (m["sum"].fillna(0).values + PRIOR * rata) / (m["count"].fillna(0).values + PRIOR)
    return app


def encode_oof(df):
    bagian = [encode_survival(df.iloc[a], df.iloc[b])
              for a, b in GroupKFold(n_splits=5).split(df, groups=df.movie_title)]
    return pd.concat(bagian).loc[df.index]


def build_features(d):
    tr = pd.read_csv(f"{d}/train.csv", parse_dates=["date_show"])
    te = pd.read_csv(f"{d}/test.csv", parse_dates=["date_show"])
    th = pd.read_csv(f"{d}/test_history.csv", parse_dates=["date_show"])
    ho = pd.read_csv(f"{d}/holidays.csv", parse_dates=["date"])
    tp = pd.read_csv(f"{d}/ticket_prices.csv")
    mv = pd.read_csv(f"{d}/movies.csv")

    # simulasi D1-D3 -> D4-D10 dari train
    d1 = tr.groupby("movie_title").date_show.min()
    ok = d1[(d1 > "2025-04-03") & (d1 + pd.Timedelta(days=9) <= tr.date_show.max())]
    tr2 = tr[tr.movie_title.isin(ok.index)].copy()
    tr2["d1"] = tr2.movie_title.map(ok)
    tr2["dn"] = (tr2.date_show - tr2.d1).dt.days + 1
    hist_tr = tr2[tr2.dn <= 3]
    targ_obs = tr2[(tr2.dn >= 4) & (tr2.dn <= 10)][KEY + ["date_show", "total_ticket"]]
    pairs_tr = tr2[tr2.dn == 3][KEY].drop_duplicates().reset_index(drop=True)
    pairs_tr = pairs_tr.merge(tr2[["movie_title", "d1"]].drop_duplicates(), on="movie_title")
    city = tr.drop_duplicates("cinema_ids")[["cinema_ids", "city_name"]]
    grid = pairs_tr.merge(pd.DataFrame({"dk": range(3, 10)}), how="cross")
    grid["date_show"] = grid.d1 + pd.to_timedelta(grid.dk, unit="D")
    grid = grid.merge(city, on="cinema_ids", how="left")
    targ_tr = grid.merge(targ_obs, on=KEY + ["date_show"], how="left")
    targ_tr["exists"] = targ_tr.total_ticket.notna().astype(int)
    targ_tr["total_ticket"] = targ_tr.total_ticket.fillna(0)
    targ_tr = targ_tr[KEY + ["city_name", "date_show", "total_ticket", "exists"]]
    pairs_tr = pairs_tr[KEY]

    # data uji
    d1t = th.groupby("movie_title").date_show.min()
    th2 = th.copy()
    th2["dn"] = (th2.date_show - th2.movie_title.map(d1t)).dt.days + 1
    th2 = th2[th2.dn <= 3]
    pairs_te = te[KEY].drop_duplicates()

    COLS = ["dn", "total_ticket", "total_show", "occupation_rate"]
    hist_all = pd.concat([hist_tr[KEY + COLS].assign(split="train"), th2[KEY + COLS].assign(split="test")], ignore_index=True)
    pairs_all = pd.concat([pairs_tr.assign(split="train"), pairs_te.assign(split="test")], ignore_index=True)
    targets_all = pd.concat([targ_tr.assign(split="train"),
                             te[KEY + ["city_name", "date_show", "id"]].assign(split="test")], ignore_index=True)
    d1_all = pd.concat([ok.rename("m_d1").reset_index().assign(split="train"),
                        d1t.rename("m_d1").reset_index().assign(split="test")], ignore_index=True)

    # fitur riwayat D1-D3
    wide = []
    for col, nm in [("total_ticket", "t"), ("total_show", "s"), ("occupation_rate", "o")]:
        p = hist_all.pivot_table(index=PK, columns="dn", values=col, aggfunc="sum").reindex(columns=[1, 2, 3])
        p.columns = [f"{nm}{c}" for c in p.columns]
        wide.append(p)
    w = pd.concat(wide, axis=1).reset_index()
    fe = pairs_all.merge(w, on=PK, how="left")
    for c in ["t1", "t2", "t3", "s1", "s2", "s3"]:
        fe[c] = fe[c].fillna(0)
    fe["scale"] = ((fe.t1 + fe.t2 + fe.t3) / 3).clip(lower=1)
    fe["tsum"] = fe.t1 + fe.t2 + fe.t3
    fe["ssum"] = fe.s1 + fe.s2 + fe.s3
    fe["n_hist"] = (fe[["t1", "t2", "t3"]] > 0).sum(axis=1)
    fe["r1"], fe["r2"], fe["r3"] = fe.t1 / fe.scale, fe.t2 / fe.scale, fe.t3 / fe.scale
    fe["tix_show"] = fe.tsum / fe.ssum.replace(0, np.nan)
    fe["occ_mean"] = fe[["o1", "o2", "o3"]].mean(axis=1)
    fe["slope"] = (fe.t3 - fe.t1) / fe.scale
    fe["last_over_prev"] = (fe.t3 + 1) / (fe.t2 + 1)
    fe["show3_over_show1"] = (fe.s3 + 1) / (fe.s1 + 1)
    fe = fe.merge(targets_all[PK + ["city_name"]].drop_duplicates(), on=PK)
    fe_a = fe.copy()

    # profil bioskop
    g_c = tr.groupby("cinema_ids").agg(c_tix=("total_ticket", "sum"), c_rows=("total_ticket", "size"),
                                       c_show=("total_show", "sum"), c_occ=("occupation_rate", "sum"))
    gm_c = tr.groupby(["cinema_ids", "movie_title"]).agg(m_tix=("total_ticket", "sum"), m_rows=("total_ticket", "size"),
                                                         m_show=("total_show", "sum"), m_occ=("occupation_rate", "sum")).reset_index()
    fe = fe_a.join(g_c, on="cinema_ids").merge(gm_c, on=["cinema_ids", "movie_title"], how="left")
    for a, b in [("c_tix", "m_tix"), ("c_rows", "m_rows"), ("c_show", "m_show"), ("c_occ", "m_occ")]:
        fe[a] = fe[a] - fe[b].fillna(0)
    fe["cin_tix_day"] = fe.c_tix / fe.c_rows.replace(0, np.nan)
    fe["cin_show_day"] = fe.c_show / fe.c_rows.replace(0, np.nan)
    fe["cin_occ"] = fe.c_occ / fe.c_rows.replace(0, np.nan)
    fe["cin_tix_show"] = fe.c_tix / fe.c_show.replace(0, np.nan)
    fe = fe.drop(columns=["c_tix", "c_rows", "c_show", "c_occ", "m_tix", "m_rows", "m_show", "m_occ"])
    fe_b = fe.copy()

    # profil film
    gmv = hist_all.groupby(["split", "movie_title"])
    mf = pd.DataFrame({"m_ncin": gmv.cinema_ids.nunique(), "m_tsum": gmv.total_ticket.sum(), "m_ssum": gmv.total_show.sum()})
    by_d = hist_all.pivot_table(index=["split", "movie_title"], columns="dn", values="total_ticket", aggfunc="sum").reindex(columns=[1, 2, 3]).fillna(0)
    by_d.columns = [f"m_t{c}" for c in by_d.columns]
    mf = mf.join(by_d)
    mf["m_tix_per_cin"] = mf.m_tsum / mf.m_ncin
    mf["m_tix_per_show"] = mf.m_tsum / mf.m_ssum
    mf["m_slope"] = (mf.m_t3 - mf.m_t1) / (mf.m_tsum / 3).clip(lower=1)
    mf["m_r1"] = mf.m_t1 / (mf.m_tsum / 3).clip(lower=1)
    mf["m_r3"] = mf.m_t3 / (mf.m_tsum / 3).clip(lower=1)
    mf = mf.reset_index().merge(d1_all, on=["split", "movie_title"], how="left")
    mf["m_d1_dow"] = mf.m_d1.dt.dayofweek

    meta = mv.rename(columns={"original_title": "movie_title"}).drop_duplicates("movie_title")
    genre = meta.genre.fillna("").str.get_dummies(sep=", ").add_prefix("g_")
    top = ["g_Drama", "g_Horror", "g_Action", "g_Thriller", "g_Comedy", "g_Romance", "g_Animation", "g_Family", "g_Fantasy", "g_Adventure"]
    genre = genre.reindex(columns=top, fill_value=0)
    meta = pd.concat([meta[["movie_title", "age_rating"]], genre], axis=1)
    meta["age_code"] = meta.age_rating.map({"Semua Umur": 0, "Remaja": 1, "Dewasa": 2, "Dewasa 21": 3})
    meta = meta.drop(columns="age_rating")
    mf = mf.merge(meta, on="movie_title", how="left")

    fe = fe_b.merge(mf, on=["split", "movie_title"], how="left")
    fe["rel_to_cin"] = fe.scale / fe.cin_tix_day
    fe["share_of_movie"] = fe.tsum / fe.m_tsum.clip(lower=1)
    fe["rel_to_movie"] = fe.scale / (fe.m_tsum / 3 / fe.m_ncin).clip(lower=1)

    #  D4-D10 + kalender + harga
    rows = fe.merge(targets_all.drop(columns=["city_name"]), on=PK, how="inner")
    rows["k"] = (rows.date_show - rows.m_d1).dt.days + 1
    rows["dow"] = rows.date_show.dt.dayofweek
    hol = ho.rename(columns={"date": "date_show"})
    rows = rows.merge(hol[["date_show", "day_tipe", "holiday_tipe"]], on="date_show", how="left")
    rows["is_hol"] = (rows.holiday_tipe == "holiday").astype(int)
    rows["day_code"] = rows.day_tipe.map({"weekday": 0, "friday": 1, "weekend": 2})
    rows["price_day"] = rows.day_tipe.map({"weekday": "Weekday", "friday": "Friday", "weekend": "Weekend"})
    rows = rows.merge(tp.rename(columns={"ceil": "price"}), on=["city_name", "price_day"], how="left")
    rows["is_we"] = (rows.dow >= 5).astype(int)

    train_rows = rows[rows.split == "train"].reset_index(drop=True)
    test_rows = rows[rows.split == "test"].reset_index(drop=True)
    train_rows["exists"] = train_rows.exists.astype(int)
    train_rows["y"] = train_rows.total_ticket
    train_rows["target"] = train_rows.y / train_rows.scale
    return train_rows, test_rows


@st.cache_data(show_spinner=False)
def run_prediction(data_dir, model_path):
    b = load_model(model_path)
    feats_h, gamma = b["features_hurdle"], b["gamma"]
    train_rows, test_rows = build_features(data_dir)
    test_h = encode_survival(train_rows, test_rows)
    p_hidup = np.mean([m.predict_proba(test_h[feats_h])[:, 1] for m in b["clf"]], axis=0)
    p_tiket = np.clip(np.mean([m.predict(test_h[feats_h]) for m in b["reg"]], axis=0), 0, None) * test_h.scale.values
    out = test_h[["id", "movie_title", "cinema_ids", "city_name", "date_show", "k", "t1", "t2", "t3"]].copy()
    out["id"] = out.id.astype(int)
    out["peluang_terjual"] = p_hidup
    out["total_ticket"] = p_tiket * p_hidup ** gamma
    return out.sort_values("id").reset_index(drop=True)


def cari_data():
    """Cari folder yang berisi ketujuh file data kompetisi."""
    kandidat = [".", "dataset_kaggle", "data", "/content", "/content/dataset_kaggle"]
    for pola in ["./**/train.csv", "/content/**/train.csv", "/kaggle/input/**/train.csv"]:
        kandidat += [os.path.dirname(p) or "." for p in glob.glob(pola, recursive=True)]
    for d in kandidat:
        if all(os.path.exists(os.path.join(d, f)) for f in REQUIRED):
            return d
    return None


def cari_model():
    """Cari file .pkl model."""
    ada = glob.glob("./*.pkl") + glob.glob("./**/*.pkl", recursive=True) + glob.glob("/content/**/*.pkl", recursive=True)
    ada = sorted(set(ada), key=lambda p: ("saya_akan_lawan" not in p.lower(), len(p)))
    return ada[0] if ada else None
