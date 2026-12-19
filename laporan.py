"""Pembuat berkas laporan (Excel, CSV, PDF)."""
from __future__ import annotations
import io
import zipfile
from datetime import date

import pandas as pd
import streamlit as st

import data_sumber as D

RENTANG = {"Hari 4–10": (4, 10), "Hari 4–7": (4, 7), "Hari 8–10": (8, 10)}
BAGIAN = {
    "prakiraan": "Prakiraan tiket",
    "saran": "Saran pembagian layar",
    "terjual": "Tiket yang sudah terjual",
}


def tabel_prakiraan(a: int, b: int) -> pd.DataFrame:
    baris = []
    for judul in D.URUTAN:
        for nama, d in D.FILMS[judul]["bioskop"].items():
            for k in range(a, b + 1):
                baris.append({"Film": judul, "Kota": d["kota"], "Bioskop": nama,
                              "Hari": k, "Prakiraan tiket": round(d["prak"][k - 4])})
    return pd.DataFrame(baris)


def tabel_saran(selesai: set[str]) -> pd.DataFrame:
    baris = []
    for judul in D.URUTAN:
        f = D.FILMS[judul]
        nama, kota = f["utama"]
        baris.append({"Film": judul, "Kota": kota, "Bioskop": nama, "Saran": f["saran"],
                      "Kemungkinan masih tayang": f["kemungkinan"], "Alasan": f["alasan"],
                      "Sudah ditindaklanjuti": "Ya" if judul in selesai else "Belum"})
    return pd.DataFrame(baris)


def tabel_terjual() -> pd.DataFrame:
    baris = []
    for judul in D.URUTAN:
        for nama, d in D.FILMS[judul]["bioskop"].items():
            r = {"Film": judul, "Kota": d["kota"], "Bioskop": nama}
            for i in range(3):
                r[f"Hari {i+1}"] = round(d["lalu"][i])
            baris.append(r)
    return pd.DataFrame(baris)


def kumpulkan(bagian: list[str], rentang: str, selesai: set[str]) -> dict[str, pd.DataFrame]:
    a, b = RENTANG[rentang]
    out = {}
    if "prakiraan" in bagian:
        out["Prakiraan tiket"] = tabel_prakiraan(a, b)
    if "saran" in bagian:
        out["Saran pembagian layar"] = tabel_saran(selesai)
    if "terjual" in bagian:
        out["Tiket yang sudah terjual"] = tabel_terjual()
    return out


def _nama(ext: str) -> str:
    return f"layara_laporan_{date.today().isoformat()}.{ext}"


def ke_excel(tabel: dict[str, pd.DataFrame]):
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="xlsxwriter") as w:
        wb = w.book
        head = wb.add_format({"bold": True, "bg_color": "#2D2344", "font_color": "#FFFFFF",
                              "border": 1, "border_color": "#2D2344", "valign": "vcenter"})
        for nama, df in tabel.items():
            df.to_excel(w, sheet_name=nama[:31], index=False)
            ws = w.sheets[nama[:31]]
            for j, c in enumerate(df.columns):
                ws.write(0, j, c, head)
                lebar = max(len(str(c)), *(len(str(v)) for v in df[c])) + 2
                ws.set_column(j, j, min(lebar, 60))
            ws.freeze_panes(1, 0)
            ws.autofilter(0, 0, len(df), len(df.columns) - 1)
    return buf.getvalue(), _nama("xlsx"), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


def ke_csv(tabel: dict[str, pd.DataFrame]):
    if len(tabel) == 1:
        df = next(iter(tabel.values()))
        return df.to_csv(index=False).encode("utf-8-sig"), _nama("csv"), "text/csv"
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for nama, df in tabel.items():
            z.writestr(nama.lower().replace(" ", "_") + ".csv", df.to_csv(index=False).encode("utf-8-sig"))
    return buf.getvalue(), _nama("zip"), "application/zip"


def _ascii(s) -> str:
    return str(s).replace("–", "-").replace("—", "-").encode("latin-1", "replace").decode("latin-1")


def ke_pdf(tabel: dict[str, pd.DataFrame], rentang: str):
    from fpdf import FPDF

    pdf = FPDF(orientation="L", unit="mm", format="A4")
    pdf.set_auto_page_break(True, 14)
    pdf.set_margins(14, 14, 14)
    for judul, df in tabel.items():
        pdf.add_page()
        pdf.set_fill_color(26, 23, 48)
        pdf.rect(0, 0, 297, 22, "F")
        pdf.set_fill_color(255, 200, 100)
        pdf.rect(14, 6, 10, 10, "F")
        pdf.set_xy(28, 6)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Helvetica", "B", 15)
        pdf.cell(60, 6, "Layara", new_x="LMARGIN", new_y="NEXT")
        pdf.set_x(28)
        pdf.set_font("Helvetica", "", 8)
        pdf.cell(60, 4, "Ruang manajer bioskop")
        pdf.set_xy(14, 28)
        pdf.set_text_color(26, 23, 48)
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 7, _ascii(judul), new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(90, 84, 110)
        ket = f"Dibuat {date.today().isoformat()}  |  {D.label_data()}"
        if judul == "Prakiraan tiket":
            ket += f"  |  {rentang}"
        if judul == "Tiket yang sudah terjual":
            ket += "  |  Hari 1-3"
        pdf.cell(0, 5, _ascii(ket), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(3)
        lebar_total = 297 - 28
        total_asli = len(df)
        df = df.head(300)
        panjang = [max(len(str(c)), *(len(str(v)) for v in df[c])) for c in df.columns]
        panjang = [min(p, 60) for p in panjang]
        skala = lebar_total / sum(panjang)
        lebar = [p * skala for p in panjang]
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_fill_color(45, 35, 68)
        pdf.set_text_color(255, 255, 255)
        for c, w in zip(df.columns, lebar):
            pdf.cell(w, 7, _ascii(c), border=0, fill=True)
        pdf.ln()
        pdf.set_font("Helvetica", "", 8)
        pdf.set_text_color(26, 23, 48)
        for i, row in enumerate(df.itertuples(index=False)):
            pdf.set_fill_color(247, 244, 238) if i % 2 == 0 else pdf.set_fill_color(255, 255, 255)
            if pdf.get_y() > 190:
                pdf.add_page()
            for v, w in zip(row, lebar):
                txt = D.angka(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and judul != "Prakiraan tiket" or (
                    isinstance(v, (int, float)) and judul == "Prakiraan tiket") else str(v)
                pdf.cell(w, 6, _ascii(txt)[: int(w * 0.62) + 8], border=0, fill=True)
            pdf.ln()
        if total_asli > 300:
            pdf.ln(2)
            pdf.set_font("Helvetica", "I", 8)
            pdf.cell(0, 5, _ascii(f"Menampilkan 300 baris pertama dari {total_asli}. Gunakan Excel atau CSV untuk data lengkap."))
    return bytes(pdf.output()), _nama("pdf"), "application/pdf"


def buat(bagian: list[str], rentang: str, fmt: str, selesai: set[str]):
    tabel = kumpulkan(bagian, rentang, selesai)
    if fmt == "Excel":
        return ke_excel(tabel)
    if fmt == "CSV":
        return ke_csv(tabel)
    return ke_pdf(tabel, rentang)


@st.cache_data(show_spinner=False, max_entries=12)
def buat_cache(bagian: tuple, rentang: str, fmt: str, selesai: frozenset, sumber: str):
    return buat(list(bagian), rentang, fmt, set(selesai))
