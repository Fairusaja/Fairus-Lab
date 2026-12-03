"""Tampilan, animasi, dan suara FAIRUS ULTIMATE SUITE.

CSS dan JavaScript ada di fx_assets.py (dibuat dari dev/fx.css dan dev/fx.js).
- Bagian dasar JS jalan tanpa pustaka luar: suara (Web Audio), pencarian cepat, pengaturan, maskot,
  simbol melayang, angka naik, timer kuis, tur, dan penyimpanan di browser.
- Bagian animasi (GSAP, ScrollTrigger, Lenis, Motion) dimuat dari CDN jsDelivr. Kalau gagal dimuat,
  semua fitur dasar dan semua konten tetap jalan.

Streamlit tidak mengizinkan <script> di st.markdown, jadi skrip dimuat lewat komponen kecil
yang menyuntikkannya ke halaman utama.
"""
import json
import re
from html import escape

import streamlit as st
import streamlit.components.v1 as components

from art import hero_svg
from data import HOME
from fx_assets import FX_CSS, FX_JS

_DESC = {}
_CAT = {}
_COLORS = {}
_TOOLS = []


def set_tools(tools, colors):
    """tools: [(nama halaman, deskripsi, kategori)]; colors: {kategori: warna}."""
    global _TOOLS
    _TOOLS = list(tools)
    _COLORS.update(colors)
    for name, desc, cat in tools:
        _DESC[name] = desc
        _CAT[name] = cat


# ---------- pemuat skrip ----------
_LOADER = """
<script>
(function () {
  try {
    var p = window.parent;
    p.__fxTools = __TOOLS__;
    if (p.__fairusFXInjected) return;
    p.__fairusFXInjected = true;
    var s = p.document.createElement('script');
    s.textContent = __CODE__;
    p.document.head.appendChild(s);
  } catch (e) { console.warn('FAIRUS FX nonaktif:', e); }
})();
</script>
"""


def _js(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def inject_fx(favs=(), recent=()):
    """Pasang CSS dan muat skrip. Panggil sekali per run, setelah set_tools()."""
    st.markdown("<style>\n" + FX_CSS + "\n</style>", unsafe_allow_html=True)
    recent = list(recent)
    tools = [{"i": i, "n": n, "d": d, "c": c, "f": 1 if n in favs else 0,
              "r": (recent.index(n) + 1) if n in recent else 0}
             for i, (n, d, c) in enumerate(_TOOLS)]
    code = _LOADER.replace("__TOOLS__", _js(tools)).replace("__CODE__", _js(FX_JS))
    components.html(code, height=0)


def set_accent(cat):
    """Warna aksen halaman mengikuti kategori tool."""
    color = _COLORS.get(cat)
    if color:
        st.markdown(f'<div class="fx-accent"></div><style>:root{{--acc:{color}}}</style>', unsafe_allow_html=True)


# ---------- navigasi ----------
def _home():
    st.session_state.page = HOME


def _goto(page):
    st.session_state.page = page


def _toggle_fav():
    favs = st.session_state.favs
    page = st.session_state.get("page")
    if page in favs:
        favs.remove(page)
    elif page and page != HOME:
        favs.append(page)


# ---------- format ----------
def fmt_num(v, decimals=None):
    """Angka untuk tampilan: pemisah ribuan, desimal dipangkas, bilangan raksasa jadi notasi ilmiah."""
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, int):
        s = str(abs(v))
        if len(s) > 24:
            return f"{'-' if v < 0 else ''}{s[0]}.{s[1:6]}e+{len(s) - 1}"
        return f"{v:,}"
    v = float(v)
    if v != v or v in (float("inf"), float("-inf")):
        return str(v)
    if abs(v) >= 1e15 or (v != 0 and abs(v) < 1e-9):
        return f"{v:.6e}"
    s = f"{v:,.{decimals}f}" if decimals is not None else f"{v:,.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ---------- helper HTML ----------
def _words(text):
    """Pecah per kata. Kata yang diapit *bintang* diberi gradasi dan huruf tebal."""
    out = []
    for word in text.split():
        m = re.match(r"^\*(.+?)\*(\W*)$", word)
        if m:
            out.append(f'<span class="w"><span class="wi hl">{escape(m.group(1) + m.group(2))}</span></span>')
        else:
            out.append(f'<span class="w"><span class="wi">{escape(word)}</span></span>')
    return "".join(out)


def _title_html(text, level, extra):
    plain = text.replace("*", "")
    return (f'<div class="fx-title {extra}" role="heading" aria-level="{level}" '
            f'aria-label="{escape(plain)}">{_words(text)}</div>')


def page_title(text):
    """Header halaman tool: tombol kembali, ikon, judul per kata, deskripsi, dan tombol favorit."""
    icon, _, title = text.partition(" ")
    S = st.session_state
    cat = _CAT.get(text, "")
    set_accent(cat)
    st.button("Beranda", key="back_home", icon=":material/arrow_back:", on_click=_home)
    st.button("Favorit", key="fav_toggle", on_click=_toggle_fav)
    is_fav = S.get("page") in S.get("favs", [])
    fav = (f'<span class="fx-fav" role="button" tabindex="0" aria-pressed="{str(is_fav).lower()}" '
           f'aria-label="{"Hapus dari favorit" if is_fav else "Tambah ke favorit"}">'
           f'{"★ Favorit" if is_fav else "☆ Favorit"}</span>')
    st.markdown(
        '<div class="tool-head">'
        f'<span class="fx-page" data-cat="{escape(cat)}" hidden></span>'
        f'<div class="tool-ic" aria-hidden="true">{escape(icon)}</div>'
        f'<div class="tool-tx">{_title_html(title, 1, "fx-h1")}'
        f'<p class="tool-d">{escape(_DESC.get(text, ""))}</p></div>{fav}'
        '</div>',
        unsafe_allow_html=True,
    )


def section_title(text):
    st.markdown(_title_html(text, 2, "fx-h2"), unsafe_allow_html=True)


def render_hero(title, subtitle, phrases=(), badge="", stats=()):
    """Hero dua kolom. title boleh memakai *kata* untuk gradasi."""
    rot = ""
    if phrases:
        rot = ('<p class="hero-line">Siap untuk <span class="rot">'
               + "".join(f"<b>{escape(p)}</b>" for p in phrases) + "</span>?</p>")
    badge_html = f'<span class="hero-badge"><i></i>{escape(badge)}</span>' if badge else ""
    stats_html = ('<div class="hero-stats">' + "".join(f"<div><b>{escape(str(n))}</b><span>{escape(label)}</span></div>"
                                                       for n, label in stats) + "</div>") if stats else ""
    st.markdown(
        '<div class="hero">'
        '<div class="hero-shape s1"></div><div class="hero-shape s2"></div><div class="hero-shape s3"></div>'
        '<div class="hero-inner">'
        '<div class="hero-logo" role="img" aria-label="Logo FAIRUS">⚡</div>'
        f'{badge_html}{_title_html(title, 1, "fx-hero")}'
        f'<p>{escape(subtitle)}</p>{rot}'
        '<span class="hero-hint">Pilih tool di bawah untuk mulai</span>'
        '<div class="hero-cta"><span class="cta solid" role="button" tabindex="0" data-act="tools">Mulai jelajah →</span>'
        '<span class="cta" role="button" tabindex="0" data-act="search">🔍 Cari cepat <kbd>Ctrl K</kbd></span></div>'
        f'{stats_html}</div>'
        f'<div class="hero-art" aria-hidden="false">{hero_svg()}</div>'
        '</div>',
        unsafe_allow_html=True,
    )


def render_features(items):
    """items: [(ikon, judul, teks, warna)] -> kartu fitur ala landing page."""
    cards = "".join(
        f'<div class="fx-feat" style="--c:{escape(c)}"><div class="ft-ic" aria-hidden="true">{escape(i)}</div>'
        f'<b>{escape(t)}</b><p>{escape(d)}</p></div>' for i, t, d, c in items)
    st.markdown(f'<div class="fx-feats">{cards}</div>', unsafe_allow_html=True)


def render_marquee(items):
    row = "".join(f"<span>{escape(i)}</span>" for i in items)
    st.markdown(f'<div class="fx-marquee" aria-hidden="true"><div class="fx-track">{row}{row}</div></div>',
                unsafe_allow_html=True)


def render_tools(items, prefix="a", favs=()):
    """items: list (nomor, nama_halaman, deskripsi, kategori). Kartu bisa diklik; tombol Streamlit
    tersembunyi di belakangnya yang benar-benar memindahkan halaman. prefix membedakan kunci
    bila tool yang sama tampil di beberapa bagian."""
    cards = []
    for i, page, desc, cat in items:
        icon, _, title = page.partition(" ")
        star = '<span class="fx-star" aria-label="Favorit">★</span>' if page in favs else ""
        cards.append(
            f'<div class="fx-card" role="button" tabindex="0" data-go="{prefix}_{i}" aria-label="Buka {escape(title)}" '
            f'style="--ca:{_COLORS.get(cat, "#2447F5")}">{star}'
            '<div class="fx-card-in">'
            f'<div class="fx-ic">{escape(icon)}</div>'
            f'<div class="fx-card-t">{escape(title)}</div>'
            f'<div class="fx-card-d">{escape(desc)}</div>'
            f'<span class="fx-tag">{escape(cat)}</span><span class="fx-open">Buka</span>'
            '</div></div>'
        )
    st.markdown(f'<div class="fx-grid">{"".join(cards)}</div>', unsafe_allow_html=True)
    for i, page, _, _ in items:
        st.button(page, key=f"go_{prefix}_{i}", on_click=_goto, args=(page,))


def render_jump_buttons():
    """Tombol tersembunyi untuk semua tool, dipakai pencarian cepat dari halaman mana pun."""
    st.button("Beranda", key="jump_home", on_click=_home)
    for i, (name, _, _) in enumerate(_TOOLS):
        st.button(name, key=f"jump_{i}", on_click=_goto, args=(name,))


def category_header(cat, count):
    color = _COLORS.get(cat, "#2447F5")
    st.markdown(f'<div class="fx-sec" style="--ca:{color}"><span class="dot"></span><b>{escape(cat)}</b>'
                f'<span class="cnt">{count} tool</span></div>', unsafe_allow_html=True)


def render_footer():
    st.markdown('<div class="fx-foot">Dibuat oleh <b>Fairus</b> · Versi 5.0 · Python + Streamlit</div>',
                unsafe_allow_html=True)


# ---------- kartu hasil, kuis, level, lencana ----------
def big_result(label, value, prefix="", suffix="", decimals=None, stamp="HASIL", kind="", note="", long=False):
    """Kartu hasil besar dengan cap. value angka (naik dari 0 di browser) atau teks (tampil apa adanya).
    kind: '' (aksen kategori), 'good', 'warn', 'bad'."""
    text = value if isinstance(value, str) else fmt_num(value, decimals)
    html = (f'<div class="bigres {kind}{" long" if long else ""}" role="status"><div class="br-l">{escape(label)}</div>'
            f'<div class="br-v"><span class="bn">{escape(prefix + text + suffix)}</span></div>'
            + (f'<div class="br-n">{escape(note)}</div>' if note else "")
            + f'<div class="stamp" aria-hidden="true">{escape(stamp)}</div>'
            + '<span class="br-copy" role="button" tabindex="0" aria-label="Salin hasil">Salin</span></div>')
    st.markdown(html, unsafe_allow_html=True)


def qtimer(qid, left, total):
    """Penanda timer kuis. Batang dan angkanya digambar oleh skrip di browser."""
    st.markdown(f'<div class="qtimer" data-qid="{escape(str(qid))}" data-left="{left:.1f}" data-total="{total}"></div>',
                unsafe_allow_html=True)


def chips(items):
    """items: [(teks, kelas)] -> deretan chip."""
    body = "".join(f'<span class="chip {cls}">{escape(t)}</span>' for t, cls in items)
    st.markdown(f'<div class="qhead">{body}</div>', unsafe_allow_html=True)


def level_card(info, points, streak):
    nxt = (f"{info['next'] - points} poin lagi ke level berikutnya" if info["next"] else "Level tertinggi tercapai")
    st.markdown(
        '<div class="lvl"><div class="lvl-top">'
        f'<span>{info["emoji"]} {escape(info["name"])}</span>'
        f'<span>⭐ {points:,} poin · 🔥 {streak} hari</span></div>'
        f'<div class="lvl-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{info["pct"]}">'
        f'<i style="width:{info["pct"]}%"></i></div><small>{nxt}</small></div>',
        unsafe_allow_html=True)


def badge_grid(badges, earned):
    cells = []
    for bid, (emoji, name, rule) in badges.items():
        off = "" if bid in earned else " off"
        cells.append(f'<div class="bdg{off}"><div class="e">{emoji}</div><b>{escape(name)}</b><small>{escape(rule)}</small></div>')
    st.markdown(f'<div class="bdg-grid">{"".join(cells)}</div>', unsafe_allow_html=True)
