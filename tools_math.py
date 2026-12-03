"""Tool matematika yang dirombak: Matematika, Geometri 2D (gambar hidup), Trigonometri, Konversi Satuan."""
import math
from fractions import Fraction
from html import escape

import pandas as pd
import streamlit as st

import fx
import store
import ui
from fx import big_result, page_title
from steps import gcd_lcm_steps


# ======================= logika murni =======================
def percent_of(p, x):
    return x * p / 100


def what_percent(a, b):
    if b == 0:
        raise ValueError("Pembanding tidak boleh nol.")
    return a / b * 100


def pct_change(old, new):
    if old == 0:
        raise ValueError("Nilai awal tidak boleh nol.")
    return (new - old) / abs(old) * 100


def frac_calc(n1, d1, n2, d2, op):
    """Hasil dua pecahan sebagai Fraction (sudah sederhana)."""
    if d1 == 0 or d2 == 0:
        raise ValueError("Penyebut tidak boleh nol.")
    a, b = Fraction(int(n1), int(d1)), Fraction(int(n2), int(d2))
    if op == "+":
        return a + b
    if op == "−":
        return a - b
    if op == "×":
        return a * b
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan pecahan bernilai nol.")
    return a / b


def mixed(fr):
    """'2 1/3' untuk pecahan tak wajar, selain itu 'a/b' atau bilangan bulat."""
    if fr.denominator == 1:
        return str(fr.numerator)
    whole, rem = divmod(abs(fr.numerator), fr.denominator)
    sign = "-" if fr.numerator < 0 else ""
    return f"{sign}{whole} {rem}/{fr.denominator}" if whole else f"{sign}{rem}/{fr.denominator}"


UNITS = {
    "Panjang": {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000, "inci": 0.0254, "kaki": 0.3048, "yard": 0.9144, "mil": 1609.344},
    "Massa": {"mg": 1e-6, "g": 1e-3, "kg": 1, "ton": 1000, "ons": 0.1, "pon (lb)": 0.45359237, "oz": 0.0283495},
    "Waktu": {"detik": 1, "menit": 60, "jam": 3600, "hari": 86400, "minggu": 604800},
    "Volume": {"mL": 0.001, "liter": 1, "m³": 1000, "cup": 0.24, "sendok makan": 0.015, "galon AS": 3.78541},
    "Luas": {"cm²": 1e-4, "m²": 1, "are": 100, "hektare": 1e4, "km²": 1e6, "acre": 4046.856},
    "Kecepatan": {"m/detik": 1, "km/jam": 1 / 3.6, "mil/jam": 0.44704, "knot": 0.514444},
    "Data": {"bit": 0.125, "byte": 1, "KB": 1024, "MB": 1024 ** 2, "GB": 1024 ** 3, "TB": 1024 ** 4},
}
TEMPS = ["Celsius", "Fahrenheit", "Kelvin", "Reamur"]


def convert_unit(category, value, src, dst):
    t = UNITS[category]
    return value * t[src] / t[dst]


def convert_temp(value, src, dst):
    c = {"Celsius": value, "Fahrenheit": (value - 32) * 5 / 9, "Kelvin": value - 273.15, "Reamur": value * 5 / 4}[src]
    return {"Celsius": c, "Fahrenheit": c * 9 / 5 + 32, "Kelvin": c + 273.15, "Reamur": c * 4 / 5}[dst]


# ---- bangun datar: hasil (luas, keliling, keterangan) dan gambar SVG ----
def _svg(inner, vb="0 0 360 250"):
    return f'<div class="geo"><svg viewBox="{vb}" role="img" aria-label="Gambar bangun datar">{inner}</svg></div>'


def _t(x, y, s, cls=""):
    return f'<text x="{x:.1f}" y="{y:.1f}"' + (f' class="{cls}"' if cls else "") + f'>{escape(s)}</text>'


def _poly(pts, cls="fill"):
    return f'<polygon class="{cls}" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>'


def _g(v):
    return f"{v:,.2f}".rstrip("0").rstrip(".")


def geo_persegi(s):
    k = 150
    x, y = (360 - k) / 2, 40
    return {"luas": s * s, "keliling": 4 * s}, _svg(f'<rect class="fill" x="{x}" y="{y}" width="{k}" height="{k}" rx="2"/>' + _t(180, y + k + 24, f"s = {_g(s)}")
                                                    + _t(x - 6, y + k / 2, f"{_g(s)}").replace("<text", '<text style="text-anchor:end"'))


def geo_persegi_panjang(p, l):
    k = min(260 / p, 150 / l)
    w, h = p * k, l * k
    x, y = (360 - w) / 2, (210 - h) / 2 + 10
    return {"luas": p * l, "keliling": 2 * (p + l), "diagonal": math.hypot(p, l)}, _svg(
        f'<rect class="fill" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2"/><line class="dim" x1="{x:.1f}" y1="{y:.1f}" x2="{x + w:.1f}" y2="{y + h:.1f}"/>'
        + _t(180, y + h + 22, f"p = {_g(p)}") + _t(x - 8, y + h / 2 + 4, f"l = {_g(l)}").replace("<text", '<text style="text-anchor:end"'))


def geo_segitiga(a, t):
    side = math.hypot(a / 2, t)
    k = min(260 / a, 160 / t)
    w, h = a * k, t * k
    x0, y0 = (360 - w) / 2, 205
    return {"luas": a * t / 2, "keliling": a + 2 * side, "sisi miring (sama kaki)": side}, _svg(
        _poly([(x0, y0), (x0 + w, y0), (180, y0 - h)]) + f'<line class="dim" x1="180" y1="{y0 - h:.1f}" x2="180" y2="{y0}"/>'
        + _t(180, y0 + 22, f"alas = {_g(a)}") + _t(188, y0 - h / 2, f"t = {_g(t)}").replace("<text", '<text style="text-anchor:start"'))


def geo_heron(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("Ketiga sisi tidak bisa membentuk segitiga (jumlah dua sisi harus lebih besar dari sisi ketiga).")
    s = (a + b + c) / 2
    luas = math.sqrt(max(s * (s - a) * (s - b) * (s - c), 0))
    x = (c * c + a * a - b * b) / (2 * a)       # B=(0,0), C=(a,0), A=(x,y)
    y = math.sqrt(max(c * c - x * x, 0))
    k = min(260 / max(a, abs(x), a - x, 1e-9), 160 / max(y, 1e-9))
    pts = [(0, 0), (a, 0), (x, y)]
    minx = min(p[0] for p in pts)
    wid = max(p[0] for p in pts) - minx
    k = min(260 / wid, 160 / max(y, 1e-9))
    ox = (360 - wid * k) / 2 - minx * k
    scr = [(ox + px * k, 205 - py * k) for px, py in pts]
    return {"luas": luas, "keliling": a + b + c, "tinggi dari sisi a": 2 * luas / a}, _svg(
        _poly(scr) + _t((scr[0][0] + scr[1][0]) / 2, 228, f"a = {_g(a)}") + _t((scr[1][0] + scr[2][0]) / 2 + 14, (scr[1][1] + scr[2][1]) / 2, f"b = {_g(b)}")
        + _t((scr[0][0] + scr[2][0]) / 2 - 14, (scr[0][1] + scr[2][1]) / 2, f"c = {_g(c)}"))


def geo_lingkaran(r):
    return {"luas": math.pi * r * r, "keliling": 2 * math.pi * r, "diameter": 2 * r}, _svg(
        '<circle class="fill" cx="180" cy="120" r="85"/><line class="ln" x1="180" y1="120" x2="265" y2="120"/><circle class="pt" cx="180" cy="120" r="4"/>'
        + _t(224, 112, f"r = {_g(r)}"))


def geo_jajar_genjang(a, t, s):
    if s < t:
        raise ValueError("Sisi miring tidak boleh lebih pendek dari tinggi.")
    off = math.sqrt(s * s - t * t)
    k = min(240 / (a + off), 150 / t)
    A, T, O = a * k, t * k, off * k
    x0, y0 = (360 - (A + O)) / 2, 200
    return {"luas": a * t, "keliling": 2 * (a + s)}, _svg(
        _poly([(x0, y0), (x0 + A, y0), (x0 + A + O, y0 - T), (x0 + O, y0 - T)]) + f'<line class="dim" x1="{x0 + O:.1f}" y1="{y0 - T:.1f}" x2="{x0 + O:.1f}" y2="{y0}"/>'
        + _t(x0 + A / 2, y0 + 22, f"alas = {_g(a)}") + _t(x0 + O + 6, y0 - T / 2, f"t = {_g(t)}").replace("<text", '<text style="text-anchor:start"'))


def geo_trapesium(a, b, t):
    if a <= 0 or b <= 0:
        raise ValueError("Sisi sejajar harus lebih dari nol.")
    leg = math.hypot(abs(b - a) / 2, t)
    k = min(260 / max(a, b), 150 / t)
    A, B, T = a * k, b * k, t * k
    y0 = 200
    return {"luas": (a + b) * t / 2, "keliling (sama kaki)": a + b + 2 * leg}, _svg(
        _poly([(180 - B / 2, y0), (180 + B / 2, y0), (180 + A / 2, y0 - T), (180 - A / 2, y0 - T)])
        + _t(180, y0 - T - 8, f"a = {_g(a)}") + _t(180, y0 + 22, f"b = {_g(b)}") + _t(180 + max(A, B) / 4 + 6, y0 - T / 2, f"t = {_g(t)}"))


def geo_belah_ketupat(d1, d2):
    side = math.hypot(d1 / 2, d2 / 2)
    k = min(280 / d1, 170 / d2)
    W, H = d1 * k, d2 * k
    cy = 120
    return {"luas": d1 * d2 / 2, "keliling": 4 * side, "sisi": side}, _svg(
        _poly([(180 - W / 2, cy), (180, cy - H / 2), (180 + W / 2, cy), (180, cy + H / 2)])
        + f'<line class="dim" x1="{180 - W / 2:.1f}" y1="{cy}" x2="{180 + W / 2:.1f}" y2="{cy}"/><line class="dim" x1="180" y1="{cy - H / 2:.1f}" x2="180" y2="{cy + H / 2:.1f}"/>'
        + _t(180, cy - 6, f"d1 = {_g(d1)}") + _t(180 + 8, cy + H / 4, f"d2 = {_g(d2)}").replace("<text", '<text style="text-anchor:start"'))


def geo_layang(d1, d2, up):
    if not 0 < up < d1:
        raise ValueError("Bagian atas diagonal harus di antara 0 dan panjang diagonal.")
    a = math.hypot(d2 / 2, up)
    b = math.hypot(d2 / 2, d1 - up)
    k = min(170 / d1, 280 / d2)
    W, U, Dn = d2 * k, up * k, (d1 - up) * k
    cy = 20 + U
    return {"luas": d1 * d2 / 2, "keliling": 2 * (a + b), "sisi atas": a, "sisi bawah": b}, _svg(
        _poly([(180, cy - U), (180 + W / 2, cy), (180, cy + Dn), (180 - W / 2, cy)])
        + f'<line class="dim" x1="{180 - W / 2:.1f}" y1="{cy:.1f}" x2="{180 + W / 2:.1f}" y2="{cy:.1f}"/><line class="dim" x1="180" y1="{cy - U:.1f}" x2="180" y2="{cy + Dn:.1f}"/>'
        + _t(180 + W / 4, cy - 6, f"d2 = {_g(d2)}") + _t(188, cy + Dn / 2, f"d1 = {_g(d1)}").replace("<text", '<text style="text-anchor:start"'))


def unit_circle_svg(deg):
    r, cx, cy = 90, 130, 115
    rad = math.radians(deg)
    px, py = cx + r * math.cos(rad), cy - r * math.sin(rad)
    arc_r = 24
    ex, ey = cx + arc_r * math.cos(rad), cy - arc_r * math.sin(rad)
    large = 1 if (deg % 360) > 180 else 0
    arc = f'<path class="arc" d="M{cx + arc_r} {cy} A{arc_r} {arc_r} 0 {large} 0 {ex:.1f} {ey:.1f} L{cx} {cy} Z"/>' if 0 < deg % 360 else ""
    return _svg(
        f'<line class="ax" x1="{cx - r - 15}" y1="{cy}" x2="{cx + r + 15}" y2="{cy}"/><line class="ax" x1="{cx}" y1="{cy - r - 15}" x2="{cx}" y2="{cy + r + 15}"/>'
        f'<circle class="ax" cx="{cx}" cy="{cy}" r="{r}"/>{arc}'
        f'<line class="dim" x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{cy}"/><line class="dim" x1="{px:.1f}" y1="{py:.1f}" x2="{cx}" y2="{py:.1f}"/>'
        f'<line class="ln" x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}"/><circle class="pt" cx="{px:.1f}" cy="{py:.1f}" r="5"/>'
        + _t(px + (16 if math.cos(rad) >= 0 else -16), py - 8, f"({math.cos(rad):.2f}; {math.sin(rad):.2f})").replace("<text", '<text style="font-size:11px"'),
        "0 0 260 230")


# ======================= tampilan =======================
def p_matematika():
    page_title("🧮 Matematika")
    S = st.session_state
    mode = ui.seg("Jenis hitungan", ["Operasi", "Pangkat & akar", "Persen", "FPB & KPK", "Faktorial", "Pecahan"], "mt_mode")
    if mode == "Operasi":
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("op_in"):
            ui.presets("op", [("144 ÷ 12", {"mt_a": 144.0, "mt_b": 12.0, "mt_op": "÷"}), ("7 × 8", {"mt_a": 7.0, "mt_b": 8.0, "mt_op": "×"}),
                              ("17 mod 5", {"mt_a": 17.0, "mt_b": 5.0, "mt_op": "mod"}), ("2 ^ 10", {"mt_a": 2.0, "mt_b": 10.0, "mt_op": "^"})])
            a = st.number_input("Angka pertama", value=12.0, key="mt_a", format="%g")
            op = ui.seg("Operasi", ["+", "−", "×", "÷", "mod", "^"], "mt_op")
            b = st.number_input("Angka kedua", value=4.0, key="mt_b", format="%g")
        try:
            if op == "+":
                res = a + b
            elif op == "−":
                res = a - b
            elif op == "×":
                res = a * b
            elif op == "÷":
                res = a / b
            elif op == "mod":
                res = a % b
            else:
                if abs(b) > 1000 or (a == 0 and b < 0):
                    raise ValueError("Pangkat terlalu besar atau tidak terdefinisi.")
                res = a ** b
                if isinstance(res, complex):
                    raise ValueError("Hasilnya bilangan kompleks.")
            with right:
                big_result("Hasil", fx.fmt_num(res), stamp="HASIL", note=f"{fx.fmt_num(a)} {op} {fx.fmt_num(b)}")
                if op == "÷" and float(a).is_integer() and float(b).is_integer():
                    ui.kv([("Hasil bagi bulat", int(a // b)), ("Sisa", int(a % b))])
                if st.button("Simpan ke riwayat", key="mt_save"):
                    store.log_activity("Matematika", f"{fx.fmt_num(a)} {op} {fx.fmt_num(b)} = {fx.fmt_num(res)}")
                    st.toast("Tersimpan di Riwayat")
        except (ZeroDivisionError, ValueError, OverflowError) as e:
            with right:
                st.error("Tidak bisa dibagi nol." if isinstance(e, ZeroDivisionError) else (str(e) or "Hasil terlalu besar."))
    elif mode == "Pangkat & akar":
        with ui.panel("pw_in"):
            x = st.number_input("Bilangan", value=9.0, key="pw_x", format="%g")
            n = st.number_input("Pangkat (bulat)", value=2, step=1, min_value=-50, max_value=50, key="pw_n")
        rows = []
        try:
            rows.append((f"{fx.fmt_num(x)} ^ {int(n)}", fx.fmt_num(x ** int(n))))
        except (ZeroDivisionError, OverflowError):
            rows.append((f"{fx.fmt_num(x)} ^ {int(n)}", "tidak terdefinisi"))
        rows += [("Kuadrat", fx.fmt_num(x * x)), ("Kubik", fx.fmt_num(x ** 3))]
        rows.append(("Akar kuadrat", fx.fmt_num(math.sqrt(x)) if x >= 0 else "tidak real"))
        rows.append(("Akar kubik", fx.fmt_num(math.copysign(abs(x) ** (1 / 3), x))))
        big_result("Hasil pangkat", rows[0][1], stamp="PANGKAT", note=rows[0][0])
        ui.kv(rows[1:])
    elif mode == "Persen":
        sub = ui.seg("Hitung", ["X% dari Y", "X adalah berapa % dari Y", "Perubahan persen"], "pc_sub")
        c1, c2 = st.columns(2)
        try:
            if sub == "X% dari Y":
                p = c1.number_input("Persentase (%)", value=15.0, key="pc_p", format="%g")
                y = c2.number_input("Dari nilai", value=250.0, key="pc_y", format="%g")
                big_result(f"{fx.fmt_num(p)}% dari {fx.fmt_num(y)}", fx.fmt_num(percent_of(p, y)), stamp="PERSEN")
            elif sub == "X adalah berapa % dari Y":
                x = c1.number_input("Nilai X", value=45.0, key="pc_x", format="%g")
                y = c2.number_input("Dari nilai Y", value=180.0, key="pc_y2", format="%g")
                big_result(f"{fx.fmt_num(x)} dari {fx.fmt_num(y)}", fx.fmt_num(what_percent(x, y)), suffix="%", stamp="PERSEN")
            else:
                a = c1.number_input("Nilai awal", value=80.0, key="pc_a", format="%g")
                b = c2.number_input("Nilai akhir", value=100.0, key="pc_b", format="%g")
                ch = pct_change(a, b)
                big_result("Naik" if ch >= 0 else "Turun", fx.fmt_num(abs(ch)), suffix="%", stamp="NAIK" if ch >= 0 else "TURUN", kind="good" if ch >= 0 else "warn")
        except ValueError as e:
            st.error(str(e))
    elif mode == "FPB & KPK":
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("fp_in"):
            ui.presets("fp", [("24 dan 36", {"fpb_a": 24, "fpb_b": 36}), ("48 dan 180", {"fpb_a": 48, "fpb_b": 180}), ("17 dan 29", {"fpb_a": 17, "fpb_b": 29})])
            a = int(st.number_input("Bilangan pertama", min_value=1, max_value=10 ** 12, value=24, step=1, key="fpb_a"))
            b = int(st.number_input("Bilangan kedua", min_value=1, max_value=10 ** 12, value=36, step=1, key="fpb_b"))
        lines, g, k = gcd_lcm_steps([a, b])
        with right:
            c1, c2 = st.columns(2)
            with c1:
                big_result("FPB", str(g), stamp="FPB")
            with c2:
                big_result("KPK", str(k), stamp="KPK")
        with st.expander("Lihat langkah penyelesaian", expanded=True):
            st.markdown("\n\n".join(lines))
    elif mode == "Faktorial":
        n = st.slider("Bilangan bulat n", 0, 170, 10, key="fk_n")
        f = math.factorial(n)
        big_result(f"{n}!", fx.fmt_num(f) if n <= 20 else fx.fmt_num(float(f)), stamp="FAKTORIAL",
                   note=f"{len(str(f))} digit" + (f" · {n}! = {f}" if n <= 25 else ""), long=n > 15)
    else:
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("fr_in"):
            c1, c2 = st.columns(2)
            n1 = c1.number_input("Pembilang 1", value=1, step=1, key="fr_n1")
            d1 = c2.number_input("Penyebut 1", min_value=1, value=2, step=1, key="fr_d1")
            op = ui.seg("Operasi", ["+", "−", "×", "÷"], "fr_op")
            n2 = c1.number_input("Pembilang 2", value=1, step=1, key="fr_n2")
            d2 = c2.number_input("Penyebut 2", min_value=1, value=3, step=1, key="fr_d2")
        with right:
            try:
                r = frac_calc(n1, d1, n2, d2, op)
                big_result("Hasil", f"{r.numerator}/{r.denominator}" if r.denominator != 1 else str(r.numerator), stamp="PECAHAN")
                ui.kv([("Pecahan campuran", mixed(r)), ("Desimal", fx.fmt_num(float(r), 6)), ("Persen", fx.fmt_num(float(r) * 100, 4) + "%")])
            except ValueError as e:
                st.error(str(e))


def p_geo2d():
    page_title("📐 Geometri 2D")
    shape = ui.seg("Bangun", ["Persegi", "Persegi panjang", "Segitiga", "Lingkaran", "Jajar genjang", "Trapesium", "Belah ketupat", "Layang-layang"], "g2_shape")
    left, right = st.columns([1, 1], gap="large")

    def num(label, key, val):
        return st.number_input(label, min_value=0.1, value=val, step=0.5, key=key, format="%g")
    try:
        with left, ui.panel("g2_in"):
            if shape == "Persegi":
                res, svg = geo_persegi(num("Panjang sisi", "g2_s", 5.0))
            elif shape == "Persegi panjang":
                res, svg = geo_persegi_panjang(num("Panjang", "g2_p", 8.0), num("Lebar", "g2_l", 4.0))
            elif shape == "Segitiga":
                how = ui.seg("Diketahui", ["Alas dan tinggi", "Tiga sisi (Heron)"], "g2_tri")
                if how == "Alas dan tinggi":
                    res, svg = geo_segitiga(num("Alas", "g2_a", 8.0), num("Tinggi", "g2_t", 5.0))
                else:
                    res, svg = geo_heron(num("Sisi a (alas)", "g2_ha", 7.0), num("Sisi b", "g2_hb", 6.0), num("Sisi c", "g2_hc", 5.0))
            elif shape == "Lingkaran":
                res, svg = geo_lingkaran(num("Jari-jari", "g2_r", 7.0))
            elif shape == "Jajar genjang":
                res, svg = geo_jajar_genjang(num("Alas", "g2_ja", 8.0), num("Tinggi", "g2_jt", 4.0), num("Sisi miring", "g2_js", 5.0))
            elif shape == "Trapesium":
                res, svg = geo_trapesium(num("Sisi sejajar atas", "g2_ta", 6.0), num("Sisi sejajar bawah", "g2_tb", 12.0), num("Tinggi", "g2_tt", 5.0))
            elif shape == "Belah ketupat":
                res, svg = geo_belah_ketupat(num("Diagonal 1", "g2_b1", 8.0), num("Diagonal 2", "g2_b2", 6.0))
            else:
                d1 = num("Diagonal 1 (tegak)", "g2_k1", 8.0)
                res, svg = geo_layang(d1, num("Diagonal 2 (mendatar)", "g2_k2", 6.0), st.slider("Panjang bagian atas diagonal 1", 0.1, float(d1) - 0.1, min(float(d1) * 0.4, float(d1) - 0.1), 0.1, key="g2_kup"))
        with right:
            ui.html(svg)
            big_result("Luas", fx.fmt_num(res["luas"], 4), stamp="LUAS", note=None if "keliling" not in res else f"Keliling {fx.fmt_num(res['keliling'], 4)}")
            extra = [(k.capitalize(), fx.fmt_num(v, 4)) for k, v in res.items() if k not in ("luas", "keliling")]
            if extra:
                ui.kv(extra)
    except ValueError as e:
        with right:
            st.error(str(e))


def p_trigo():
    page_title("📈 Trigonometri")
    mode = ui.seg("Fitur", ["Lingkaran satuan", "Pythagoras"], "tg_mode")
    if mode == "Lingkaran satuan":
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("tr_in"):
            ui.presets("tr", [("30°", {"tr_deg": 30}), ("45°", {"tr_deg": 45}), ("60°", {"tr_deg": 60}), ("90°", {"tr_deg": 90}), ("180°", {"tr_deg": 180})])
            deg = st.slider("Sudut (derajat)", 0, 360, 30, 1, key="tr_deg")
            rad = math.radians(deg)
            ui.kv([("Radian", f"{rad:.4f} (= {deg / 180:.3g} π)")])
        with right:
            ui.html(unit_circle_svg(deg).replace("<svg", "<svg", 1))
        c = math.cos(rad)
        ui.kv([("sin", fx.fmt_num(math.sin(rad), 4)), ("cos", fx.fmt_num(c, 4)), ("tan", "tidak terdefinisi" if abs(c) < 1e-9 else fx.fmt_num(math.tan(rad), 4))])
    else:
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("py_in"):
            find = ui.seg("Cari", ["Sisi miring c", "Sisi siku-siku"], "py_find")
            a = st.number_input("Sisi siku-siku a", min_value=0.1, value=3.0, step=0.5, key="py_a", format="%g")
            if find == "Sisi miring c":
                b = st.number_input("Sisi siku-siku b", min_value=0.1, value=4.0, step=0.5, key="py_b", format="%g")
            else:
                c_ = st.number_input("Sisi miring c", min_value=0.1, value=5.0, step=0.5, key="py_c", format="%g")
        with right:
            if find == "Sisi miring c":
                big_result("Sisi miring c = √(a² + b²)", fx.fmt_num(math.hypot(a, b), 4), stamp="HASIL", note=f"Sudut di depan a: {math.degrees(math.atan2(a, b)):.1f}°")
            elif c_ <= a:
                st.error("Sisi miring harus lebih panjang dari sisi siku-siku.")
            else:
                big_result("Sisi siku-siku b = √(c² − a²)", fx.fmt_num(math.sqrt(c_ * c_ - a * a), 4), stamp="HASIL")


def _swap_units():
    S = st.session_state
    S.uc_from, S.uc_to = S.uc_to, S.uc_from


def p_satuan():
    page_title("📏 Konversi Satuan")
    S = st.session_state
    cat = ui.seg("Kategori", list(UNITS) + ["Suhu"], "uc_cat", default="Panjang")
    names = TEMPS if cat == "Suhu" else list(UNITS[cat])
    if S.get("uc_from") not in names:
        S.uc_from = names[0]
    if S.get("uc_to") not in names:
        S.uc_to = names[min(1, len(names) - 1)]
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("uc_in"):
        val = st.number_input("Nilai", value=1.0, key="uc_val", format="%g")
        c1, c2, c3 = st.columns([5, 2, 5])
        c1.selectbox("Dari", names, key="uc_from")
        c2.markdown("&nbsp;")
        c2.button("⇄", on_click=_swap_units, key="uc_swap", help="Tukar satuan", use_container_width=True)
        c3.selectbox("Ke", names, key="uc_to")
    src, dst = S.uc_from, S.uc_to
    conv = (lambda v, f, t: convert_temp(v, f, t)) if cat == "Suhu" else (lambda v, f, t: convert_unit(cat, v, f, t))
    with right:
        big_result(f"{fx.fmt_num(val)} {src} menjadi", fx.fmt_num(conv(val, src, dst)), suffix=f" {dst}", stamp="HASIL")
    rows = [{"Satuan": n, "Nilai": fx.fmt_num(conv(val, src, n))} for n in names if n != src]
    st.markdown("**Semua satuan sekaligus**")
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
