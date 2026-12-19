"""Ikon, grafik SVG, dan gaya (CSS) Layara."""
from __future__ import annotations
import math
from urllib.parse import quote

_P = {
    "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/>',
    "film": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7 3v18M17 3v18M3 8h4M3 12h18M3 16h4M17 8h4M17 16h4"/>',
    "bulb": '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6M10 22h4"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
    "help": '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "right": '<path d="m9 18 6-6-6-6"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "alert": '<path d="m21.7 18-8-14a2 2 0 0 0-3.4 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.7-3Z"/><path d="M12 9v4M12 17h.01"/>',
    "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
    "swap": '<path d="M8 3 4 7l4 4"/><path d="M4 7h16"/><path d="m16 21 4-4-4-4"/><path d="M20 17H4"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M10 9H8M16 13H8M16 17H8"/>',
    "minus": '<path d="M5 12h14"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "chart": '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="m19 9-5 5-4-4-3 3"/>',
    "sort": '<path d="m21 16-4 4-4-4M17 20V4M3 8l4-4 4 4M7 4v16"/>',
}


def svg(name: str, size: int = 20, color: str = "currentColor", sw: float = 2) -> str:
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_P[name]}</svg>')


def uri(name: str, sw: float = 2) -> str:
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#000" '
         f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{_P[name]}</svg>')
    return "url(\"data:image/svg+xml," + quote(s, safe="") + "\")"


LOGO = ('<svg class="logo" width="38" height="38" viewBox="0 0 40 40" aria-hidden="true">'
        '<rect width="40" height="40" rx="10" fill="#FFC864"/>'
        '<path d="M11 10v20h19" fill="none" stroke="#1A1730" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="16" y="20" width="3.4" height="6" rx="1" fill="#1A1730"/>'
        '<rect x="21.5" y="15" width="3.4" height="11" rx="1" fill="#1A1730"/>'
        '<rect x="27" y="18" width="3.4" height="8" rx="1" fill="#1A1730"/></svg>')

AVATAR = ('<span class="avatar" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" '
          'stroke="#7A4B00" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + _P["user"] + '</svg></span>')


# ---------------------------------------------------------------- grafik
def _langkah(maks: float) -> float:
    n = 10 ** math.floor(math.log10(max(maks, 1) / 4))
    for m in (1, 2, 2.5, 3, 4, 5, 8, 10, 20):
        s = m * n
        if s * 4 >= maks * 1.03:
            return s
    return 10 * n


def _rb(v: float) -> str:
    if v >= 1_000_000:
        t = f"{v/1_000_000:.2f}".rstrip("0").rstrip(".").replace(".", ",")
        return f"{t} jt"
    if v >= 1000:
        x = v / 1000
        t = f"{x:.1f}".rstrip("0").rstrip(".").replace(".", ",")
        return f"{t} rb"
    return str(int(v))


def _fmt(v: float) -> str:
    return f"{int(round(v)):,}".replace(",", ".")


def grafik(xs, seri, *, W=880, H=330, bayangan_dari=None, label_y=True, label_x=None, judul_x="Hari"):
    """Grafik garis SVG. seri = [{nama, warna, putus, nilai(list sejajar xs, None boleh), titik(bool)}]."""
    maks = max((v for s in seri for v in s["nilai"] if v is not None), default=1)
    st = _langkah(maks)
    top = st * 4
    kiri = 54 if label_y else 14
    kanan, atas, bawah = 16, 14, 34
    pw, ph = W - kiri - kanan, H - atas - bawah
    n = len(xs)

    def X(i):
        return kiri + (pw * (i / (n - 1) if n > 1 else 0.5))

    def Y(v):
        return atas + ph * (1 - v / top)

    o = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">']
    for k in range(5):
        y = Y(st * k)
        o.append(f'<line x1="{kiri}" x2="{W-kanan}" y1="{y:.1f}" y2="{y:.1f}" class="gl{" base" if k == 0 else ""}"/>')
        if label_y:
            o.append(f'<text x="{kiri-10}" y="{y+4:.1f}" text-anchor="end" class="ty">{_rb(st*k)}</text>')
    if bayangan_dari is not None and bayangan_dari in xs:
        i0 = xs.index(bayangan_dari)
        x0 = X(i0)
        if i0 < n - 1:
            o.append(f'<rect x="{x0:.1f}" y="{atas}" width="{W-kanan-x0+0:.1f}" height="{ph}" class="fc"/>')
            o.append(f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="{atas}" y2="{atas+ph}" class="vl"/>')
    for i, x in enumerate(xs):
        lab = label_x(x) if label_x else f"{judul_x} {x}"
        anchor = "middle"
        xx = X(i)
        if i == n - 1 and len(lab) > 3:
            anchor = "end"
        if i == 0 and len(lab) > 3 and not label_y:
            anchor = "start"
        o.append(f'<text x="{xx:.1f}" y="{H-10}" text-anchor="{anchor}" class="tx">{lab}</text>')
    for s in seri:
        pts = [(X(i), Y(v), i, v) for i, v in enumerate(s["nilai"]) if v is not None]
        if not pts:
            continue
        d = " ".join(("M" if j == 0 else "L") + f"{x:.1f},{y:.1f}" for j, (x, y, _, _) in enumerate(pts))
        cls = "ln dash" if s.get("putus") else "ln"
        o.append(f'<path d="{d}" fill="none" stroke="{s["warna"]}" class="{cls}"/>')
        if s.get("titik", True):
            for x, y, i, v in pts:
                tip = f'{s["nama"]} · {judul_x} {xs[i]} · {_fmt(v)} tiket'
                o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" stroke="{s["warna"]}" stroke-width="2" class="pt">'
                         f'<title>{tip}</title></circle>')
    o.append("</svg>")
    return "".join(o)


def grafik_ganda(xs, seri, bayangan_dari=None, label_x=None, judul_x="Hari", hanya_sempit=False, **kw):
    """Dua versi (lebar & sempit) supaya teks tetap terbaca di ponsel; CSS memilih salah satu."""
    if hanya_sempit:
        return '<div class="cw always">' + grafik(xs, seri, W=440, H=300, bayangan_dari=bayangan_dari, label_x=label_x, judul_x=judul_x, **kw) + "</div>"
    lebar = grafik(xs, seri, W=880, H=330, bayangan_dari=bayangan_dari, label_x=label_x, judul_x=judul_x, **kw)
    sempit = grafik(xs, seri, W=440, H=320, bayangan_dari=bayangan_dari, label_x=(lambda x: str(x)) if label_x is None else label_x,
                    judul_x=judul_x, **kw)
    return f'<div class="cw lebar">{lebar}</div><div class="cw sempit">{sempit}</div>'