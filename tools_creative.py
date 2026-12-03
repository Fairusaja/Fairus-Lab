"""Kreatif: palet warna, gradien CSS, rasio dan ukuran gambar."""
import colorsys
import math
import re
from html import escape

import pandas as pd
import streamlit as st

import ui
from fx import big_result, page_title

# ======================= logika murni =======================
def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{3}", h):
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError("Format HEX harus seperti #6D4AFF atau #fff.")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(r, g, b):
    return "#{:02x}{:02x}{:02x}".format(*(max(0, min(255, int(round(v)))) for v in (r, g, b)))


def rgb_to_hsl(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return h * 360, s * 100, l * 100


def hsl_to_rgb(h, s, l):
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, max(0, min(100, l)) / 100, max(0, min(100, s)) / 100)
    return r * 255, g * 255, b * 255


def shift_hue(hexcol, deg, dl=0.0):
    h, s, l = rgb_to_hsl(*hex_to_rgb(hexcol))
    return rgb_to_hex(*hsl_to_rgb(h + deg, s, l + dl))


def harmonies(hexcol):
    """Nama harmoni -> daftar HEX."""
    h, s, l = rgb_to_hsl(*hex_to_rgb(hexcol))
    mono = [rgb_to_hex(*hsl_to_rgb(h, s, v)) for v in (20, 35, 50, 65, 80)]
    return {
        "Komplementer": [hexcol, shift_hue(hexcol, 180)],
        "Analog": [shift_hue(hexcol, -30), hexcol, shift_hue(hexcol, 30)],
        "Triadik": [hexcol, shift_hue(hexcol, 120), shift_hue(hexcol, 240)],
        "Tetradik": [hexcol, shift_hue(hexcol, 90), shift_hue(hexcol, 180), shift_hue(hexcol, 270)],
        "Split-komplementer": [hexcol, shift_hue(hexcol, 150), shift_hue(hexcol, 210)],
        "Monokrom": mono,
    }


def scale(hexcol, steps=9):
    """Dari terang ke gelap: campuran dengan putih dan hitam."""
    r, g, b = hex_to_rgb(hexcol)
    half = steps // 2
    out = []
    for i in range(half, 0, -1):
        f = i / (half + 1)
        out.append(rgb_to_hex(r + (255 - r) * f, g + (255 - g) * f, b + (255 - b) * f))
    out.append(hexcol)
    for i in range(1, half + 1):
        f = i / (half + 1)
        out.append(rgb_to_hex(r * (1 - f), g * (1 - f), b * (1 - f)))
    return out


def luminance(rgb):
    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(h1, h2):
    a, b = luminance(hex_to_rgb(h1)), luminance(hex_to_rgb(h2))
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def wcag(ratio):
    return {"AA teks biasa": ratio >= 4.5, "AA teks besar": ratio >= 3, "AAA teks biasa": ratio >= 7, "AAA teks besar": ratio >= 4.5}


def gradient_css(colors, angle=135, kind="linear"):
    stops = ", ".join(colors)
    if kind == "radial":
        return f"radial-gradient(circle, {stops})"
    if kind == "conic":
        return f"conic-gradient(from {angle}deg, {stops}, {colors[0]})"
    return f"linear-gradient({angle}deg, {stops})"


def simplify_ratio(w, h):
    g = math.gcd(int(w), int(h))
    return int(w) // g, int(h) // g


def cm_to_px(cm, dpi):
    return cm / 2.54 * dpi


def px_to_cm(px, dpi):
    return px / dpi * 2.54


SIZE_PRESETS = [("Full HD", 1920, 1080), ("4K UHD", 3840, 2160), ("Instagram post", 1080, 1080), ("Instagram story / Reels", 1080, 1920),
                ("Thumbnail YouTube", 1280, 720), ("Banner Facebook", 820, 312), ("A4 (300 dpi)", 2480, 3508), ("Pas foto 3x4 (300 dpi)", 354, 472)]


# ======================= tampilan =======================
def _picker(label, default, key):
    return st.color_picker(label, default, key=key)


def page_palet():
    page_title("🎨 Palet Warna")
    tabs = st.tabs(["Harmoni", "Skala", "Konversi", "Kontras"])
    with tabs[0]:
        base = _picker("Warna dasar", "#6D4AFF", "pl_base")
        for name, cols in harmonies(base).items():
            st.markdown(f"**{name}**")
            ui.swatches([(c, "dasar" if c == base else "") for c in cols])
    with tabs[1]:
        base = _picker("Warna dasar", "#0EA5E9", "sc_base")
        ui.swatches([(c, f"{i + 1}") for i, c in enumerate(scale(base, 9))])
        st.caption("Dari paling terang ke paling gelap. Kolom tengah adalah warna dasarmu.")
    with tabs[2]:
        left, right = st.columns(2, gap="large")
        with left, ui.panel("cv_in"):
            hx = st.text_input("HEX", value="#6D4AFF", key="cv_hex", max_chars=9)
        with right:
            try:
                r, g, b = hex_to_rgb(hx)
                h, s, l = rgb_to_hsl(r, g, b)
                ui.swatches([(rgb_to_hex(r, g, b), "warna")])
                ui.kv([("RGB", f"{r}, {g}, {b}"), ("HSL", f"{h:.0f}°, {s:.0f}%, {l:.0f}%"), ("CSS", f"rgb({r} {g} {b})")])
            except ValueError as e:
                st.error(str(e))
    with tabs[3]:
        c1, c2 = st.columns(2)
        fg = c1.color_picker("Warna teks", "#FFFFFF", key="ct_fg")
        bg = c2.color_picker("Warna latar", "#6D4AFF", key="ct_bg")
        ratio = contrast_ratio(fg, bg)
        ui.html(f'<div class="callout" style="background:{escape(bg)};color:{escape(fg)};border-color:transparent;font-weight:700;font-size:1.1rem">'
                f'Contoh teks di atas warna latar ini</div>')
        big_result("Rasio kontras", f"{ratio:.2f}", suffix=":1", stamp="LULUS AA" if ratio >= 4.5 else "KURANG", kind="good" if ratio >= 4.5 else "warn")
        ui.kv([(k, "Lulus" if v else "Tidak") for k, v in wcag(ratio).items()])


def page_gradien():
    page_title("🌈 Gradien CSS")
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("gr_in"):
        ui.presets("gr", [("Senja", {"gr_n": 3, "gr_c0": "#FF9A8B", "gr_c1": "#FF6A88", "gr_c2": "#FF99AC"}),
                          ("Samudra", {"gr_n": 2, "gr_c0": "#2193B0", "gr_c1": "#6DD5ED"}),
                          ("Neon", {"gr_n": 3, "gr_c0": "#3B82F6", "gr_c1": "#8B5CF6", "gr_c2": "#F0ABFC"})])
        n = ui.seg("Jumlah warna", [2, 3, 4], "gr_n", default=3)
        defaults = ["#3B82F6", "#8B5CF6", "#F0ABFC", "#22D3EE"]
        cols = [st.color_picker(f"Warna {i + 1}", defaults[i], key=f"gr_c{i}") for i in range(int(n))]
        kind = ui.seg("Jenis", ["linear", "radial", "conic"], "gr_kind")
        angle = st.slider("Sudut", 0, 360, 135, 5, key="gr_ang") if kind != "radial" else 0
    css = gradient_css(cols, angle, kind)
    with right:
        ui.html(f'<div class="grad-prev" style="background:{escape(css)}" role="img" aria-label="Pratinjau gradien"></div>')
        st.code(f"background: {css};", language="css")


def page_rasio():
    page_title("🖼️ Rasio & Ukuran")
    tabs = st.tabs(["Rasio", "Ubah ukuran", "Cetak ↔ piksel", "Ukuran populer"])
    with tabs[0]:
        c1, c2 = st.columns(2)
        w = c1.number_input("Lebar (px)", min_value=1, value=1920, step=1, key="rs_w")
        h = c2.number_input("Tinggi (px)", min_value=1, value=1080, step=1, key="rs_h")
        a, b = simplify_ratio(w, h)
        big_result("Rasio aspek", f"{a}:{b}", stamp="RASIO", note=f"{w:,} × {h:,} piksel · {w * h / 1e6:.2f} megapiksel")
    with tabs[1]:
        c1, c2, c3 = st.columns(3)
        w0 = c1.number_input("Lebar asli", min_value=1, value=4000, step=1, key="rz_w0")
        h0 = c2.number_input("Tinggi asli", min_value=1, value=3000, step=1, key="rz_h0")
        mode = c3.selectbox("Yang diketahui", ["Lebar baru", "Tinggi baru"], key="rz_m")
        val = st.number_input("Nilai baru (px)", min_value=1, value=800, step=10, key="rz_v")
        if mode == "Lebar baru":
            big_result("Tinggi baru", f"{round(val * h0 / w0):,}", suffix=" px", stamp="UKURAN", note=f"{val} × {round(val * h0 / w0)} px")
        else:
            big_result("Lebar baru", f"{round(val * w0 / h0):,}", suffix=" px", stamp="UKURAN", note=f"{round(val * w0 / h0)} × {val} px")
    with tabs[2]:
        c1, c2 = st.columns(2)
        cm = c1.number_input("Ukuran cetak (cm)", min_value=0.1, value=21.0, step=0.5, key="pr_cm")
        dpi = c2.selectbox("Resolusi (dpi)", [72, 150, 300, 600], index=2, key="pr_dpi")
        ui.kv([(f"{cm:g} cm pada {dpi} dpi", f"{cm_to_px(cm, dpi):,.0f} px"), ("Kebalikannya: 1000 px", f"{px_to_cm(1000, dpi):.1f} cm")])
    with tabs[3]:
        df = pd.DataFrame([{"Keperluan": n, "Lebar": a, "Tinggi": b, "Rasio": "{}:{}".format(*simplify_ratio(a, b))} for n, a, b in SIZE_PRESETS])
        st.dataframe(df, hide_index=True, use_container_width=True)
