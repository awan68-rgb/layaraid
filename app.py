import hashlib

import streamlit as st

import data_sumber as D
import laporan as L
from css import css
from ui import grafik_ganda

st.set_page_config(page_title="Layara · Prakiraan tiket bioskop", page_icon="🎞️", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown(css(), unsafe_allow_html=True)

ss = st.session_state
with st.spinner("Menyiapkan prakiraan tiket…"):
    D.siapkan()

PAGES = ["beranda", "film", "rek", "lap", "bantuan"]
NAMA = {"beranda": "Beranda", "film": "Cari Film", "rek": "Saran", "lap": "Laporan", "bantuan": "Bantuan"}
SEMUA = "Semua"
RNG = {"Semua hari": (1, 10), "Sudah terjual (hari 1–3)": (1, 3), "Prakiraan (hari 4–10)": (4, 10)}
KEM_TEKS = {"Tinggi": "Kemungkinan besar masih tayang di hari-hari berikutnya.",
            "Sedang": "Belum pasti masih tayang. Pantau penjualannya.",
            "Rendah": "Bisa jadi segera turun layar."}

for k, v in {"page": "beranda", "film": D.URUTAN[0], "city": None, "cin": None, "cmp": None,
             "rng": "Semua hari", "tab": "Pertahankan", "done": set(), "notice": None,
             "rep_range": "Hari 4–10", "fmt": "Excel", "rek_n": 12, "rek_tab_lalu": None,
             "pf": "Semua", "chk_prak": True, "chk_saran": True, "chk_terj": False}.items():
    ss.setdefault(k, v)
if "mulai" not in ss:
    ss.mulai = True
    qp = st.query_params
    if qp.get("p") in PAGES:
        ss.page = qp["p"]
    if qp.get("f") in D.FILMS:
        ss.film = qp["f"]
ss.setdefault("nav_r", ss.page)


# ------------------------------------------------------------ aksi
def go(page, tab=None):
    ss.page = page
    ss.nav_r = page
    if tab:
        ss.tab = tab


def buka_film(judul):
    ss.film, ss.city, ss.cin, ss.cmp = judul, None, None, None
    ss.w_cmp = "Tidak ada"
    go("film")


def toggle_done(judul):
    if judul in ss.done:
        ss.done.discard(judul)
        ss.notice = ("Tanda dihapus", "Film ini kembali ditandai belum dicek.")
    else:
        ss.done.add(judul)
        ss.notice = ("Sudah ditandai", "Film ini ditandai sudah dicek.")


def simpan(nama):
    def f():
        v = ss["w_" + nama]
        ss[nama] = None if v in (SEMUA, "Tidak ada") else v
        if nama == "city":
            ss.cin = None
        if nama == "film":
            ss.city = ss.cin = None
            if ss.cmp == ss.film:
                ss.cmp = None
                ss.w_cmp = "Tidak ada"
    return f


def simpan_biasa(nama):
    return lambda: ss.__setitem__(nama, ss["w_" + nama])


def pil(box, nama, opsi, fmtf=str):
    with st.container(key=box):
        st.radio(nama, opsi, index=opsi.index(ss[nama]), key="w_" + nama, format_func=fmtf, horizontal=True,
                 label_visibility="collapsed", on_change=simpan_biasa(nama))


def warna(judul):
    h = int(hashlib.md5(judul.encode()).hexdigest()[:4], 16) % 360
    return f"linear-gradient(145deg,hsl({h},58%,34%),hsl({(h + 45) % 360},62%,14%))"


def poster(judul, rank=None, besar=False):
    f = D.FILMS[judul]
    gn = " · ".join(f["genre"][:2]) if f["genre"] else ""
    rk = f'<div class="rk">{rank}</div>' if rank else ""
    ag = f'<div class="ag">{f["umur"]}</div>' if f["umur"] else ""
    return (f'<div class="poster{" lg" if besar else ""}" style="background:{warna(judul)}">{rk}{ag}'
            f'<div class="tt">{judul}</div>{f"<div class=gn>{gn}</div>" if gn else ""}'
            f'<div class="tk">{D.angka(f["total"])} tiket</div></div>')


def chip_kem(k):
    return f'<span class="chip {k}">Masih tayang: {k}</span>'


def pt(judul, sub):
    st.markdown(f'<div class="pt-h"><h1>{judul}</h1><p>{sub}</p></div>', unsafe_allow_html=True)


def keadaan(judul, teks):
    st.markdown(f'<div class="state"><h3>{judul}</h3><p>{teks}</p></div>', unsafe_allow_html=True)


# ------------------------------------------------------------ kepala & menu
with st.container(key="hdr"):
    a, b = st.columns([1.1, 3], vertical_alignment="center")
    a.markdown('<div class="wm">LAYARA<small>Prakiraan tiket bioskop</small></div>', unsafe_allow_html=True)
    with b, st.container(key="nav"):
        st.radio("Menu", PAGES, key="nav_r", format_func=NAMA.get, horizontal=True, label_visibility="collapsed",
                 on_change=lambda: go(ss.nav_r))

if D.GALAT:
    st.warning(D.GALAT + " Aplikasi memakai data contoh.")


# ------------------------------------------------------------ BERANDA
def p_beranda():
    top = D.URUTAN[:5]
    sl = ""
    for i, t in enumerate(top):
        f = D.FILMS[t]
        meta = " · ".join(x for x in [" / ".join(f["genre"][:3]), f["umur"], f["sutradara"]] if x)
        sl += (f'<div class="slide{" on" if i == 0 else ""}" style="background:{warna(t)}">'
               f'<div class="lab">Peringkat {i + 1} · perkiraan paling laku</div><h2>{t}</h2><div class="meta">{meta}</div>'
               f'<div class="big"><b>{D.angka(f["total"])}</b><span>tiket diperkirakan terjual dalam 7 hari ke depan</span></div>'
               f'<span class="go">Lihat detail</span></div>')
    dots = "".join(f'<i data-i="{i}"{" class=on" if i == 0 else ""}></i>' for i in range(len(top)))
    with st.container(key="hero"):
        st.markdown(f'<div class="feat">{sl}<div class="dots">{dots}</div></div>', unsafe_allow_html=True)
        for i, t in enumerate(top):
            st.button(t, key=f"hb_{i}", on_click=buka_film, args=(t,))

    g = D.seri_gabungan()
    saran = D.hitung_saran()
    cek = saran["Pantau"] + saran["Kurangi"]
    st.markdown(f'<div class="stats"><div class="stat"><b>{D.angka(g["total"])}</b><span>tiket diperkirakan terjual, hari ke-4 sampai ke-10</span></div>'
                f'<div class="stat"><b>{len(D.FILMS)}</b><span>film dipantau</span></div>'
                f'<div class="stat"><b>{D.n_bioskop()}</b><span>bioskop di {len(D.KOTA)} kota</span></div>'
                f'<div class="stat cek"><b>{cek}</b><span>film perlu dicek jumlah layarnya</span></div></div>', unsafe_allow_html=True)

    with st.container(key="cepat"):
        st.selectbox("Cari film", D.URUTAN, index=None, placeholder="Ketik judul film…", key="w_q",
                     label_visibility="collapsed", on_change=lambda: buka_film(ss.w_q))
    st.markdown('<div class="sec-h"><h3>Film terlaris</h3><span>Urut dari perkiraan tiket terbanyak · klik untuk melihat detail</span></div>',
                unsafe_allow_html=True)
    pil("tabs", "pf", ["Semua", "Perlu dicek", "Aman"])
    if ss.pf == "Perlu dicek":
        daftar = [t for t in D.URUTAN if D.FILMS[t]["saran"] != "Pertahankan"][:10]
    elif ss.pf == "Aman":
        daftar = [t for t in D.URUTAN if D.FILMS[t]["saran"] == "Pertahankan"][:10]
    else:
        daftar = D.URUTAN[:10]
    with st.container(key="posters"):
        for r in range(0, len(daftar), 5):
            cols = st.columns(5, gap="medium")
            for col, (i, tt) in zip(cols, list(enumerate(daftar, 1))[r:r + 5]):
                with col, st.container(key=f"klik_p{i}_{ss.pf[:2]}"):
                    st.markdown(poster(tt, i), unsafe_allow_html=True)
                    st.button(tt, key=f"bp_{i}_{ss.pf[:2]}", on_click=buka_film, args=(tt,))

    st.markdown('<div style="height:14px"></div>', unsafe_allow_html=True)
    kiri, kanan = st.columns([1.9, 1], gap="medium")
    with kiri, st.container(key="pn1"):
        xs = list(range(1, 11))
        seri = [{"nama": "Sudah terjual", "warna": "#E8E8EE", "nilai": g["lalu"] + [None] * 7},
                {"nama": "Prakiraan", "warna": "#F5B335", "putus": True, "nilai": [None, None, g["lalu"][2]] + g["prak"]}]
        st.markdown('<h3 style="font:700 28px var(--disp)">Tiket per hari</h3>'
                    '<div class="sub">Gabungan semua film dan bioskop. Hari dihitung sejak film tayang.</div>'
                    '<div class="legend"><span><i></i>Sudah terjual (hari 1–3)</span><span><i class="d"></i>Prakiraan (hari 4–10)</span></div>'
                    + grafik_ganda(xs, seri, bayangan_dari=3), unsafe_allow_html=True)
    with kanan:
        st.markdown(f'<div class="cek-box"><b>{cek} film perlu dicek</b><p>Penjualannya diperkirakan melambat. '
                    f'Cek sebelum membagi layar.</p></div>', unsafe_allow_html=True)
        with st.container(key="link_rek"):
            st.button("Lihat saran layar →", on_click=go, args=("rek", "Pantau"))


# ------------------------------------------------------------ CARI FILM
def p_film():
    pt("Cari Film", "Pilih film, lalu lihat berapa tiket yang diperkirakan terjual.")
    with st.container(key="formcard"):
        c1, c2, c3 = st.columns([2.2, 1, 1], gap="medium")
        c1.selectbox("Film", D.URUTAN, index=D.URUTAN.index(ss.film), key="w_film", on_change=simpan("film"))
        kotas = sorted({d["kota"] for d in D.FILMS[ss.film]["bioskop"].values()})
        c2.selectbox("Kota", [SEMUA] + kotas, index=([SEMUA] + kotas).index(ss.city) if ss.city in kotas else 0,
                     key="w_city", on_change=simpan("city"))
        bios = [n for n, _ in D.bioskop_di(ss.city, ss.film)]
        c3.selectbox("Bioskop", [SEMUA] + bios, index=([SEMUA] + bios).index(ss.cin) if ss.cin in bios else 0,
                     key="w_cin", on_change=simpan("cin"))

    data = D.seri_film(ss.film, ss.city, ss.cin)
    if data is None:
        keadaan("Belum ada data", "Belum ada prakiraan untuk pilihan ini. Coba pilih kota atau bioskop lain.")
        return
    f = D.FILMS[ss.film]
    info = []
    if f["sutradara"]:
        info.append(f"<b>Sutradara</b> {f['sutradara']}")
    if f["pemeran"]:
        info.append(f"<b>Pemeran</b> {', '.join(f['pemeran'])}")
    chips = "".join(f'<span class="chip">{x}</span>' for x in f["genre"]) + (f'<span class="chip">{f["umur"]}</span>' if f["umur"] else "")
    lokasi = ss.cin or ss.city or "semua bioskop"
    st.markdown(f'<div class="panel"><div class="fh"><div style="background:{warna(ss.film)}" class="poster lg">'
                f'<div class="tt">{ss.film}</div></div><div><h2>{ss.film}</h2><div>{chips}</div>'
                f'<div class="info">{"<br>".join(info)}</div>'
                f'<div class="no"><strong>{D.angka(data["total"])}</strong><span>tiket diperkirakan terjual di {lokasi}, hari ke-4 sampai ke-10</span></div>'
                f'<div class="kem">{chip_kem(f["kemungkinan"])} {KEM_TEKS[f["kemungkinan"]]}</div></div></div></div>',
                unsafe_allow_html=True)

    with st.container(key="pn2"):
        st.markdown('<h3 style="font:700 28px var(--disp)">Tiket per hari</h3>'
                    '<div class="sub">Hari dihitung sejak film tayang. Hari 1–3 sudah tercatat, hari 4–10 adalah prakiraan.</div>',
                    unsafe_allow_html=True)
        pil("rngbox", "rng", list(RNG))
        ops = ["Tidak ada"] + [t for t in D.URUTAN if t != ss.film]
        st.selectbox("Bandingkan dengan film lain (boleh dikosongkan)", ops,
                     index=ops.index(ss.cmp) if ss.cmp in ops else 0, key="w_cmp", on_change=simpan("cmp"))
        lo, hi = RNG[ss.rng]
        xs = list(range(lo, hi + 1))
        lalu = data["lalu"] + [None] * 7
        prak = [None, None, data["lalu"][2]] + data["prak"]
        seri = [{"nama": "Sudah terjual", "warna": "#E8E8EE", "nilai": [lalu[x - 1] for x in xs]},
                {"nama": "Prakiraan", "warna": "#F5B335", "putus": True, "nilai": [prak[x - 1] for x in xs]}]
        leg = '<span><i></i>Sudah terjual</span><span><i class="d"></i>Prakiraan</span>'
        if ss.cmp:
            b = D.seri_film(ss.cmp)
            pb = [None] * 3 + b["prak"]
            seri.append({"nama": ss.cmp, "warna": "#5CC8FF", "putus": True, "nilai": [pb[x - 1] for x in xs]})
            leg += f'<span><i class="c"></i>{ss.cmp} (prakiraan, semua bioskop)</span>'
        st.markdown(f'<div class="legend">{leg}</div>' + grafik_ganda(xs, seri, bayangan_dari=3 if lo <= 3 < hi else None),
                    unsafe_allow_html=True)

        if ss.cmp:
            hb = D.seri_film(ss.cmp)["prak"]
            baris = "".join(f'<tr><td>Hari {k + 4}</td><td class="n">{D.angka(data["prak"][k])}</td><td class="n">{D.angka(hb[k])}</td></tr>' for k in range(7))
            st.markdown('<table class="tb" style="margin-top:14px"><thead><tr><th>Prakiraan</th>'
                        f'<th class="n">{ss.film}</th><th class="n" style="color:var(--cy)">{ss.cmp}</th></tr></thead><tbody>{baris}</tbody></table>',
                        unsafe_allow_html=True)

    with st.container(key="pn3"):
        rows = sorted(D.pilih(ss.film, ss.city, ss.cin).items(), key=lambda kv: -kv[1]["total"])
        tot = len(rows)
        rows = rows[:15]
        tr = "".join(f'<tr><td>{n}</td><td class="k">{d["kota"]}</td><td class="n">{D.angka(d["total"])}</td></tr>' for n, d in rows)
        st.markdown('<h3 style="font:700 28px var(--disp)">Per bioskop</h3><div class="sub" style="margin-bottom:8px">Perkiraan tiket hari ke-4 sampai ke-10</div>'
                    f'<table class="tb"><thead><tr><th>Bioskop</th><th>Kota</th><th class="n">Tiket</th></tr></thead><tbody>{tr}</tbody></table>',
                    unsafe_allow_html=True)
        if tot > 15:
            st.caption(f"15 dari {tot} bioskop")


# ------------------------------------------------------------ SARAN LAYAR
def p_rek():
    pt("Saran Layar", "Film mana yang layarnya sebaiknya dipertahankan, dicek ulang, atau dikurangi.")
    saran = D.hitung_saran()
    with st.container(key="tabs"):
        st.radio("Saran", ["Pertahankan", "Pantau", "Kurangi"], index=["Pertahankan", "Pantau", "Kurangi"].index(ss.tab),
                 key="w_tab", format_func=lambda n: f"{n} · {saran[n]}", horizontal=True, label_visibility="collapsed",
                 on_change=simpan_biasa("tab"))
    tab = ss.tab
    st.markdown(f'<div class="intro {tab}">{D.SARAN_INTRO[tab]}</div>', unsafe_allow_html=True)
    with st.container(key="salin"):
        st.caption("Ringkasan saran")
        st.code(f"Saran layar Layara\nPertahankan: {saran['Pertahankan']} film\nPantau: {saran['Pantau']} film\n"
                f"Kurangi: {saran['Kurangi']} film\nPrediksi by team saya_akan_lawan", language=None)
    semua = [t for t in D.URUTAN if D.FILMS[t]["saran"] == tab]
    if ss.rek_tab_lalu != tab:
        ss.rek_n, ss.rek_tab_lalu = 12, tab
    for t in semua[:ss.rek_n]:
        f = D.FILMS[t]
        sudah = t in ss.done
        nama, kota = f["utama"]
        with st.container(key=f"rekrow_{t}"):
            st.markdown(f'<div class="mini" style="background:{warna(t)}"></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="rek"><h4>{t}</h4><div class="lok">Terlaris di {nama}</div><p>{f["alasan"]}</p>'
                        f'{chip_kem(f["kemungkinan"])}<span class="chip">{D.angka(f["total"])} tiket</span></div>',
                        unsafe_allow_html=True)
            with st.container(key=("tdon_" if sudah else "td_") + t):
                st.button("✓ Sudah dicek" if sudah else "Tandai sudah dicek", key=f"tdb_{t}", on_click=toggle_done, args=(t,))
    if len(semua) > ss.rek_n:
        with st.container(key="more"):
            st.button(f"Tampilkan lebih banyak ({len(semua) - ss.rek_n} film lagi)", key="morebtn",
                      on_click=lambda: ss.update(rek_n=ss.rek_n + 12))


# ------------------------------------------------------------ LAPORAN
def p_lap():
    pt("Unduh Laporan", "Pilih isi dan format, lalu unduh untuk dibawa ke rapat atau dikirim ke tim.")
    kiri, kanan = st.columns([1.9, 1], gap="medium")
    with kiri, st.container(key="formcard"):
        st.markdown('<div class="sec">1. Isi laporan</div>', unsafe_allow_html=True)
        for key, judul, ket in [("chk_prak", "Prakiraan tiket", "Per film dan bioskop"),
                                ("chk_saran", "Saran pembagian layar", "Film yang dipertahankan, dipantau, atau dikurangi"),
                                ("chk_terj", "Tiket yang sudah terjual", "Penjualan hari 1–3")]:
            with st.container(key=key.replace("chk_", "cb_")):
                st.checkbox(f"**{judul}**  \n{ket}", key=key)
        st.markdown('<div class="sec">2. Rentang hari</div>', unsafe_allow_html=True)
        pil("rngbox", "rep_range", list(L.RENTANG))
        st.markdown('<div class="sec">3. Format</div>', unsafe_allow_html=True)
        pil("fmt", "fmt", ["Excel", "CSV", "PDF"])
    bagian = [k for k, w in [("prakiraan", ss.chk_prak), ("saran", ss.chk_saran), ("terjual", ss.chk_terj)] if w]
    rentang = ss.rep_range if "prakiraan" in bagian else ("Hari 1–3" if bagian else ss.rep_range)
    with kanan, st.container(key="ringbox"):
        ring = '<div class="ringkas"><h3>Ringkasan</h3>'
        if bagian:
            ring += f'<div class="m">{len(bagian)} bagian · {rentang} · {ss.fmt}</div><p>Isi laporan berasal dari {D.label_data().lower()}.</p>'
            if ss.fmt == "CSV" and len(bagian) > 1:
                ring += '<p>CSV dipisah per bagian dan dikemas dalam satu berkas ZIP.</p>'
        else:
            ring += '<div class="err">Centang minimal satu isi laporan sebelum mengunduh.</div>'
        st.markdown(ring + "</div>", unsafe_allow_html=True)
        if bagian:
            data, nama, mime = L.buat_cache(tuple(bagian), ss.rep_range, ss.fmt, frozenset(ss.done), D.SUMBER)
        else:
            data, nama, mime = b"", "kosong.txt", "text/plain"
        st.download_button("Unduh laporan", data, file_name=nama, mime=mime, disabled=not bagian, key="dl",
                           on_click=lambda: ss.update(notice=("Laporan siap", "Berkas laporan sudah diunduh.")),
                           use_container_width=True)


# ------------------------------------------------------------ BANTUAN
def p_bantuan():
    pt("Bantuan", "Jawaban singkat untuk pertanyaan yang sering muncul.")
    kem = ("Seberapa besar kemungkinan film masih diputar di hari-hari berikutnya. Dari rata-rata peluang terjual, "
           "dibobot jumlah tiket. Tinggi: 90% ke atas. Sedang: 75–90%. Rendah: di bawah 75%."
           if D.SUMBER == "model" else "Seberapa besar kemungkinan film masih diputar di hari-hari berikutnya.")
    tanya = [("Bagaimana cara mencari film?", "Buka Cari Film, ketik atau pilih judulnya. Kota dan bioskop boleh dipilih kalau mau melihat satu lokasi saja."),
             ("Apa arti garis putih dan kuning di grafik?", "Garis putih adalah tiket yang sudah terjual di hari 1–3. Garis kuning putus-putus adalah perkiraan hari 4–10. Hari dihitung sejak film mulai tayang."),
             ("Apa itu Pertahankan, Pantau, dan Kurangi?", "Saran jumlah layar untuk sebuah film. Pertahankan: masih laris. Pantau: perlu dilihat lagi. Kurangi: penjualan diperkirakan turun."),
             ("Apa arti \"Masih tayang\"?", kem),
             ("Apakah angkanya pasti?", "Tidak. Itu perkiraan dari model, jadi bisa berbeda dengan penjualan sebenarnya.")]
    html = "".join(f'<details class="kamus"{" open" if i == 0 else ""}><summary>{a}</summary><p>{b}</p></details>' for i, (a, b) in enumerate(tanya))
    st.markdown(f'<div class="panel" style="margin-top:20px">{html}</div>', unsafe_allow_html=True)


{"beranda": p_beranda, "film": p_film, "rek": p_rek, "lap": p_lap, "bantuan": p_bantuan}[ss.page]()

try:
    st.query_params["p"] = ss.page
    if ss.page == "film":
        st.query_params["f"] = ss.film
    elif "f" in st.query_params:
        del st.query_params["f"]
except Exception:
    pass

asal = "Prediksi by team saya_akan_lawan" if D.SUMBER == "model" else "Data contoh untuk mencoba tampilan"
st.markdown(f'<div class="foot"><span>{asal}</span></div>', unsafe_allow_html=True)

if ss.notice:
    jd, msg = ss.notice
    ss.notice = None
    st.markdown(f'<div class="toastbox"><b>{jd}</b><span>{msg}</span></div>', unsafe_allow_html=True)

import json
import streamlit.components.v1 as components
_JS = "\n(function(){\n var L=window.__lay={i:0,t:Date.now(),drag:false}, d=document, w=window;\n function hitung(){\n  d.querySelectorAll('.stat b,.feat .big b').forEach(function(el){\n   if(el.dataset.n) return;\n   var t=el.textContent.trim(), n=parseInt(t.replace(/\\./g,''),10);\n   if(isNaN(n)) return; el.dataset.n=t;\n   var t0=null;\n   function f(ts){ if(!t0)t0=ts; var p=Math.min((ts-t0)/1100,1), e=1-Math.pow(1-p,3);\n     el.textContent=Math.round(n*e).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.'); if(p<1) w.requestAnimationFrame(f); else el.textContent=t; }\n   w.requestAnimationFrame(f);\n  });\n }\n function slides(){return d.querySelectorAll('.feat .slide');}\n function show(i){var s=slides(); if(!s.length)return; i=(i%s.length+s.length)%s.length; L.i=i; L.t=Date.now();\n  s.forEach(function(e,k){e.classList.toggle('on',k==i);});\n  d.querySelectorAll('.feat .dots i').forEach(function(e,k){e.classList.toggle('on',k==i);});}\n function sinkron(){var s=slides(); if(s.length&&!s[L.i%s.length].classList.contains('on')) show(L.i);}\n w.setInterval(function(){ if(Date.now()-L.t>=6000) show(L.i+1); },1000);\n var x0=null;\n function mulai(e,x){x0=(e.target.closest&&e.target.closest('.feat'))?x:null;}\n function selesai(x){ if(x0===null) return; var dx=x-x0; x0=null; if(Math.abs(dx)>50){L.drag=true; show(L.i+(dx<0?1:-1));} }\n d.addEventListener('mousedown',function(e){mulai(e,e.clientX);});\n d.addEventListener('mouseup',function(e){selesai(e.clientX);});\n d.addEventListener('touchstart',function(e){mulai(e,e.touches[0].clientX);},{passive:true});\n d.addEventListener('touchend',function(e){selesai(e.changedTouches[0].clientX);});\n d.addEventListener('dragstart',function(e){if(e.target.closest&&e.target.closest('.feat')) e.preventDefault();});\n d.addEventListener('click',function(e){\n  var f=e.target.closest&&e.target.closest('.feat'); if(!f) return;\n  if(L.drag){L.drag=false;return;}\n  var dot=e.target.closest('.dots i');\n  if(dot){show(parseInt(dot.dataset.i,10));return;}\n  var b=d.querySelector('.st-key-hb_'+L.i+' button'); if(b) b.click();\n });\n new w.MutationObserver(function(){hitung();sinkron();}).observe(d.body,{childList:true,subtree:true});\n hitung();\n})();\n"
components.html("<script>(function(){var w=window.parent,d=w.document;if(w.__lay3)return;w.__lay3=1;var s=d.createElement('script');s.textContent=" + json.dumps(_JS) + ";d.head.appendChild(s);})();</script>", height=0)