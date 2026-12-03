import streamlit as st

import fx
import quiz
import store
import tools_classic as tc
import tools_creative as tcr
import tools_dev as td
import tools_extra as tx
import tools_fun as tf
import tools_life as tl
import tools_math as tm
import tools_new as tn
import tools_text as tt
import tools_time as tti
from data import BADGES, CATEGORIES, CAT_COLORS, HOME, TOOL_NAMES, TOOLS

# ==========================================================
# FAIRUS ULTIMATE SUITE
# Created by Fairus | Educational multifunction toolkit
# Menambah tool: tulis fungsi page_xxx(), daftarkan di PAGES, dan tambahkan baris di data.TOOLS.
# ==========================================================

st.set_page_config(
    page_title="FAIRUS ULTIMATE SUITE",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PAGES = {
    "🧮 Matematika": tm.p_matematika, "🔬 Kalkulator Ilmiah": tx.page_ilmiah, "🧩 Persamaan & Sistem": tx.page_persamaan,
    "🔢 Matriks": tx.page_matriks, "📉 Kalkulus & Grafik": tx.page_kalkulus, "🎲 Peluang": tx.page_peluang,
    "🔍 Teori Bilangan": tx.page_bilangan, "📐 Geometri 2D": tm.p_geo2d, "🧊 Geometri 3D": tc.p_geo3d,
    "📊 Aljabar & Statistik": tc.p_aljabar, "📈 Trigonometri": tm.p_trigo,
    "💰 Keuangan": tc.p_keuangan, "🧾 Bagi Tagihan": tx.page_tagihan, "🌍 Mata Uang": tc.p_kurs,
    "🧠 Kuis & Poin": quiz.page_kuis, "🃏 Flashcard": tn.page_flashcard, "🎓 Hitung IPK": tx.page_ipk,
    "❤️ BMI & Berat Ideal": tl.page_bmi, "🔥 Kalori & Makro": tl.page_kalori, "😴 Kalkulator Tidur": tl.page_tidur,
    "✅ Pelacak Kebiasaan": tl.page_kebiasaan,
    "🔡 Terbilang & Romawi": tt.page_terbilang, "🕵️ Sandi & Enkode": tt.page_sandi, "✍️ Generator Teks": tt.page_generator,
    "🆚 Bandingkan Teks": tt.page_diff, "🔤 Alat Teks": tx.page_teks,
    "🧰 JSON Formatter": td.page_json, "🧪 Uji Regex": td.page_regex, "🔏 Hash & Encode": td.page_hash,
    "🕰️ Timestamp & UUID": td.page_timestamp, "💻 Sistem Bilangan": tc.p_bilangan,
    "🎨 Palet Warna": tcr.page_palet, "🌈 Gradien CSS": tcr.page_gradien, "🖼️ Rasio & Ukuran": tcr.page_rasio,
    "🎂 Umur & Ulang Tahun": tti.page_umur, "⏳ Hitung Mundur": tti.page_mundur, "🌐 Zona Waktu": tti.page_zona,
    "⏱️ Stopwatch & Timer": tti.page_stopwatch, "🍅 Timer Fokus": tx.page_fokus, "📅 Tanggal & Waktu": tti.page_tanggal,
    "🏁 Hitung Kilat": tf.page_kilat, "🔮 Tebak Angka": tf.page_tebak, "🌀 Roda Keputusan": tf.page_roda, "🎡 Pengacak": tx.page_acak,
    "📏 Konversi Satuan": tm.p_satuan, "⛽ Biaya Perjalanan": tl.page_perjalanan, "🍳 Konversi Masak": tl.page_masak,
    "🧱 Cat & Keramik": tl.page_cat, "🔐 Pembuat Password": tx.page_password, "📝 Produktivitas": tc.p_produktif,
    "📜 Riwayat": tc.p_riwayat, "👤 Tentang": tc.p_tentang,
}
assert set(PAGES) == set(TOOL_NAMES), "PAGES dan data.TOOLS harus berisi nama halaman yang sama"

FEATURES = [
    ("⚡", "Langsung jadi", "Hasil muncul saat kamu mengetik, tanpa tombol hitung yang bertele-tele.", "#4F46E5"),
    ("📱", "Nyaman di HP", "Tampilan responsif dengan suara, getar halus, dan pencarian cepat.", "#0D9488"),
    ("🔒", "Datamu di browser", "Poin, catatan, dan kartu tersimpan di perangkatmu, bukan di server.", "#DB2777"),
]

# ---------- STATE, PENYIMPANAN, STYLE, ANIMASI ----------
fx.set_tools(TOOLS, CAT_COLORS)
store.init(TOOL_NAMES)
S = st.session_state
if S.page not in TOOL_NAMES and S.page != HOME:
    S.page = HOME
page = S.page
if S.get("_touched") != page:
    S._touched = page
    store.touch_page(page, HOME)
fx.inject_fx(S.favs, S.recent)
store.sync_widget()
fx.render_jump_buttons()


def home():
    n_tools, n_cat = len(TOOLS), len(CATEGORIES) - 1
    fx.render_hero(
        "Satu suite untuk *menghitung*, *belajar*, dan *berkreasi.*",
        "Kalkulator, alat belajar, kesehatan, teks, kode, warna, dan game dalam satu tempat. Cepat, rapi, dan nyaman dipakai di HP.",
        ["menghitung", "belajar", "berkreasi", "berlatih kuis", "memilih dengan roda"],
        badge=f"{n_tools} tool siap pakai", stats=[(n_tools, "tool"), (n_cat, "kategori"), ("100%", "jalan di browser")],
    )
    fx.section_title("Kenapa FAIRUS?")
    fx.render_features(FEATURES)

    fx.section_title("Progresmu")
    c1, c2, c3 = st.columns(3)
    c1.metric("⭐ Total Poin", S.points)
    c2.metric("🔥 Streak Harian", f"{store.streak_now()} hari")
    c3.metric("🏅 Lencana", f"{len(S.badges)} / {len(BADGES)}")
    fx.level_card(store.level_info(S.points), S.points, store.streak_now())
    quiz.daily_card()

    items = {name: (i, name, desc, c) for i, (name, desc, c) in enumerate(TOOLS)}
    if S.favs:
        fx.section_title("Favorit")
        fx.render_tools([items[n] for n in S.favs if n in items], prefix="f", favs=S.favs)
    recent = [n for n in S.recent if n in items and n not in S.favs]
    if recent:
        fx.section_title("Terakhir dipakai")
        fx.render_tools([items[n] for n in recent[:4]], prefix="r", favs=S.favs)

    fx.section_title("Semua tool")
    query = st.text_input("Cari tool", key="tool_q", label_visibility="collapsed",
                          placeholder="Cari tool: matriks, password, BMI, regex, warna...")
    cat = st.pills("Kategori", CATEGORIES, default="Semua", key="tool_cat", label_visibility="collapsed") or "Semua" \
        if hasattr(st, "pills") else "Semua"
    q = query.strip().lower()
    if q or cat != "Semua":
        shown = [(i, n, d, c) for i, (n, d, c) in enumerate(TOOLS)
                 if (cat == "Semua" or c == cat) and (not q or q in f"{n} {d} {c}".lower())]
        if shown:
            fx.render_tools(shown, prefix="a", favs=S.favs)
        else:
            st.info("Tidak ada tool yang cocok. Coba kata kunci lain.")
    else:
        for k, group in enumerate(CATEGORIES[1:]):
            members = [(i, n, d, c) for i, (n, d, c) in enumerate(TOOLS) if c == group]
            if members:
                fx.category_header(group, len(members))
                fx.render_tools(members, prefix=f"c{k}", favs=S.favs)
    st.caption("Tips: ketuk ★ Favorit di dalam tool, tekan Ctrl+K untuk cari cepat, dan ketuk simbol yang melayang.")
    fx.render_footer()


if page == HOME:
    home()
else:
    PAGES[page]()

# ---------- AKHIR HALAMAN: toast, penanda peristiwa, simpan ke browser ----------
store.flush_toasts()
store.render_events()
store.persist()
