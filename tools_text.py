"""Teks & bahasa: terbilang, angka Romawi, sandi, generator teks, pembanding teks."""
import base64
import difflib
import random
import re
import unicodedata
from decimal import Decimal, InvalidOperation
from html import escape

import streamlit as st

import fx
import ui
from fx import big_result, page_title

# ======================= logika murni =======================
_SAT = ["nol", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh", "sebelas"]


def _tb(n):
    if n < 12:
        return _SAT[n]
    if n < 20:
        return _SAT[n - 10] + " belas"
    if n < 100:
        t, s = divmod(n, 10)
        return _SAT[t] + " puluh" + (" " + _SAT[s] if s else "")
    if n < 200:
        return "seratus" + (" " + _tb(n - 100) if n > 100 else "")
    if n < 1000:
        h, r = divmod(n, 100)
        return _SAT[h] + " ratus" + (" " + _tb(r) if r else "")
    if n < 2000:
        return "seribu" + (" " + _tb(n - 1000) if n > 1000 else "")
    for unit, name in ((10 ** 12, "triliun"), (10 ** 9, "miliar"), (10 ** 6, "juta"), (1000, "ribu")):
        if n >= unit:
            q, r = divmod(n, unit)
            return _tb(q) + " " + name + (" " + _tb(r) if r else "")
    return ""


def terbilang(text, rupiah=False):
    """Angka (teks) -> kata bahasa Indonesia. Mendukung negatif dan desimal. ValueError bila tidak valid."""
    raw = text.strip().replace(" ", "")
    if "," in raw and "." not in raw:
        raw = raw.replace(",", ".")          # 3,14 gaya Indonesia
    else:
        raw = raw.replace(",", "")           # 1,000.5 gaya Inggris
    try:
        d = Decimal(raw)
    except InvalidOperation:
        raise ValueError("Bukan angka yang valid.")
    if not d.is_finite():
        raise ValueError("Bukan angka yang valid.")
    neg = d < 0
    d = abs(d)
    whole = int(d)
    if whole >= 10 ** 15:
        raise ValueError("Angka terlalu besar (maksimal di bawah 1 kuadriliun).")
    frac = format(d - whole, "f")[2:].rstrip("0")[:12] if d != whole else ""
    out = _tb(whole)
    if frac:
        out += " koma " + " ".join(_SAT[int(ch)] for ch in frac)
    if rupiah:
        out += " rupiah"
    return ("minus " if neg and (whole or frac) else "") + out


_ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def to_roman(n):
    if not 1 <= n <= 3999:
        raise ValueError("Angka Romawi hanya untuk 1 sampai 3999.")
    out = ""
    for v, s in _ROMAN:
        while n >= v:
            out += s
            n -= v
    return out


def from_roman(s):
    s = s.strip().upper()
    if not s or not re.fullmatch(r"[IVXLCDM]+", s):
        raise ValueError("Gunakan huruf I, V, X, L, C, D, M saja.")
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, ch in enumerate(s):
        total += -vals[ch] if i + 1 < len(s) and vals[ch] < vals[s[i + 1]] else vals[ch]
    if to_roman(total) != s:
        raise ValueError("Penulisan Romawi itu tidak baku.")
    return total


def caesar(text, k):
    def sh(ch):
        if "a" <= ch <= "z":
            return chr((ord(ch) - 97 + k) % 26 + 97)
        if "A" <= ch <= "Z":
            return chr((ord(ch) - 65 + k) % 26 + 65)
        return ch
    return "".join(sh(c) for c in text)


def atbash(text):
    def sh(ch):
        if "a" <= ch <= "z":
            return chr(122 - (ord(ch) - 97))
        if "A" <= ch <= "Z":
            return chr(90 - (ord(ch) - 65))
        return ch
    return "".join(sh(c) for c in text)


_MORSE = {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-",
          "L": ".-..", "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-", "U": "..-", "V": "...-",
          "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--..", "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-", "5": ".....",
          "6": "-....", "7": "--...", "8": "---..", "9": "----.", ".": ".-.-.-", ",": "--..--", "?": "..--..", "!": "-.-.--", "'": ".----.",
          "/": "-..-.", "-": "-....-", ":": "---..."}
_MORSE_REV = {v: k for k, v in _MORSE.items()}


def morse_encode(text):
    words = []
    for word in text.upper().split():
        words.append(" ".join(_MORSE[c] for c in word if c in _MORSE))
    return " / ".join(w for w in words if w)


def morse_decode(code):
    words = []
    for w in re.split(r"\s*/\s*|\s{3,}", code.strip()):
        letters = [_MORSE_REV.get(tok, "?") for tok in w.split()]
        words.append("".join(letters))
    return " ".join(words)


def to_binary(text):
    return " ".join(f"{b:08b}" for b in text.encode("utf-8"))


def from_binary(code):
    tokens = code.split()
    if not tokens or any(not re.fullmatch(r"[01]{8}", t) for t in tokens):
        raise ValueError("Isi dengan kelompok 8 digit 0 dan 1, dipisah spasi.")
    return bytes(int(t, 2) for t in tokens).decode("utf-8")


def to_hex(text):
    return " ".join(f"{b:02x}" for b in text.encode("utf-8"))


def from_hex(code):
    tokens = code.split()
    if not tokens or any(not re.fullmatch(r"[0-9a-fA-F]{2}", t) for t in tokens):
        raise ValueError("Isi dengan pasangan heksadesimal dua digit, dipisah spasi.")
    return bytes(int(t, 16) for t in tokens).decode("utf-8")


def b64_encode(text):
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def b64_decode(code):
    try:
        return base64.b64decode(code.strip(), validate=True).decode("utf-8")
    except Exception as e:  # noqa: BLE001
        raise ValueError("Bukan Base64 yang valid.") from e


_LOREM = ("lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua enim ad minim "
          "veniam quis nostrud exercitation ullamco laboris nisi aliquip ex ea commodo consequat duis aute irure in reprehenderit voluptate velit "
          "esse cillum fugiat nulla pariatur excepteur sint occaecat cupidatat non proident sunt culpa qui officia deserunt mollit anim id est laborum").split()


def lorem(paragraphs=3, sentences=4, classic_start=True, seed=None):
    rng = random.Random(seed)
    out = []
    for p in range(paragraphs):
        sents = []
        for s in range(sentences):
            n = rng.randint(7, 14)
            words = [rng.choice(_LOREM) for _ in range(n)]
            if classic_start and p == 0 and s == 0:
                words[:5] = ["lorem", "ipsum", "dolor", "sit", "amet"]
            sents.append(" ".join(words).capitalize() + ".")
        out.append(" ".join(sents))
    return "\n\n".join(out)


def slugify(text):
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"-{2,}", "-", re.sub(r"[^a-z0-9]+", "-", t)).strip("-")


_SMALL = {"dan", "di", "ke", "dari", "yang", "untuk", "dengan", "atau", "pada", "dalam", "of", "the", "and", "to", "in", "a", "an"}


def title_case(text):
    words = text.split()
    return " ".join(w.lower() if (i and w.lower() in _SMALL) else w[:1].upper() + w[1:].lower() for i, w in enumerate(words))


def acronym(text):
    return "".join(w[0].upper() for w in re.findall(r"[A-Za-zÀ-ÿ0-9]+", text) if w.lower() not in _SMALL or True)


def diff_html(a, b):
    """Bandingkan dua teks per kata. Mengembalikan (html, kata_ditambah, kata_dihapus, kemiripan 0..1)."""
    ta, tb = re.findall(r"\s+|\S+", a), re.findall(r"\s+|\S+", b)
    if len(ta) > 6000 or len(tb) > 6000:
        raise ValueError("Teks terlalu panjang (maksimal sekitar 3000 kata per sisi).")
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    parts, add, rem = [], 0, 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            parts.append(escape("".join(ta[i1:i2])))
            continue
        if op in ("delete", "replace"):
            seg = "".join(ta[i1:i2])
            rem += sum(1 for t in ta[i1:i2] if not t.isspace())
            parts.append(f"<del>{escape(seg)}</del>")
        if op in ("insert", "replace"):
            seg = "".join(tb[j1:j2])
            add += sum(1 for t in tb[j1:j2] if not t.isspace())
            parts.append(f"<ins>{escape(seg)}</ins>")
    return "".join(parts), add, rem, sm.ratio()


# ======================= tampilan =======================
def page_terbilang():
    page_title("🔡 Terbilang & Romawi")
    mode = ui.seg("Mode", ["Angka → kata", "Romawi"], "tb_mode")
    if mode == "Angka → kata":
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("tb_in"):
            ui.presets("tb", [("1.250.000", {"tb_txt": "1250000"}), ("3,14", {"tb_txt": "3,14"}), ("-2025", {"tb_txt": "-2025"}), ("1 miliar", {"tb_txt": "1000000000"})])
            txt = st.text_input("Angka", value="1250000", key="tb_txt", max_chars=40, help="Boleh pakai koma desimal (3,14) atau titik ribuan.")
            rp = st.toggle("Tambah 'rupiah'", key="tb_rp") if hasattr(st, "toggle") else st.checkbox("Tambah 'rupiah'", key="tb_rp")
        with right:
            try:
                words = terbilang(txt.replace(".", "") if re.fullmatch(r"-?\d{1,3}(\.\d{3})+(,\d+)?", txt.strip()) else txt, rp)
                big_result("Terbilang", words[:1].upper() + words[1:], stamp="TERBILANG", long=True)
            except ValueError as e:
                st.error(str(e))
        ui.callout("Cocok untuk kwitansi dan surat. Satu juta ditulis 'satu juta', sedangkan seribu dan seratus ditulis 'seribu' dan 'seratus'.", "🧾")
    else:
        c1, c2 = st.columns(2, gap="large")
        with c1, ui.panel("rm_a"):
            n = st.number_input("Angka biasa (1–3999)", min_value=1, max_value=3999, value=2025, step=1, key="rm_n")
            big_result("Romawi", to_roman(int(n)), stamp="ROMAWI")
        with c2, ui.panel("rm_b"):
            s = st.text_input("Romawi ke angka", value="MMXXV", key="rm_s", max_chars=20)
            try:
                big_result("Angka", from_roman(s), stamp="ANGKA")
            except ValueError as e:
                st.error(str(e))


def page_sandi():
    page_title("🕵️ Sandi & Enkode")
    methods = ["Caesar", "ROT13", "Atbash", "Morse", "Biner", "Heksa", "Base64", "Balik teks"]
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("sd_in"):
        method = st.selectbox("Metode", methods, key="sd_m")
        enc = ui.seg("Arah", ["Enkode", "Dekode"], "sd_dir") == "Enkode"
        shift = st.slider("Geseran huruf", 1, 25, 3, key="sd_k") if method == "Caesar" else 3
        text = st.text_area("Teks", value="Halo dunia! Selamat belajar.", key="sd_txt", height=150, max_chars=3000)
    err, res = None, ""
    try:
        if method == "Caesar":
            res = caesar(text, shift if enc else -shift)
        elif method == "ROT13":
            res = caesar(text, 13)
        elif method == "Atbash":
            res = atbash(text)
        elif method == "Morse":
            res = morse_encode(text) if enc else morse_decode(text)
        elif method == "Biner":
            res = to_binary(text) if enc else from_binary(text)
        elif method == "Heksa":
            res = to_hex(text) if enc else from_hex(text)
        elif method == "Base64":
            res = b64_encode(text) if enc else b64_decode(text)
        else:
            res = text[::-1]
    except (ValueError, UnicodeDecodeError) as e:
        err = str(e) if isinstance(e, ValueError) else "Hasil dekode bukan teks UTF-8 yang valid."
    with right, ui.panel("sd_out"):
        st.markdown("**Hasil**")
        if err:
            st.error(err)
        else:
            st.code(res or " ", language=None)
            ui.kv([("Panjang masukan", f"{len(text)} huruf"), ("Panjang hasil", f"{len(res)} huruf")])
        ui.callout("Ini untuk belajar dan bermain. Sandi klasik mudah dipecahkan, jangan dipakai untuk menyembunyikan data penting.", "🔐")


def page_generator():
    page_title("✍️ Generator Teks")
    tabs = st.tabs(["Lorem ipsum", "Slug URL", "Huruf judul", "Singkatan"])
    with tabs[0]:
        c1, c2, c3 = st.columns(3)
        p = c1.number_input("Paragraf", min_value=1, max_value=12, value=3, step=1, key="lr_p")
        s = c2.number_input("Kalimat per paragraf", min_value=1, max_value=10, value=4, step=1, key="lr_s")
        classic = c3.toggle("Mulai 'Lorem ipsum'", value=True, key="lr_c") if hasattr(st, "toggle") else True
        if st.button("Buat ulang", key="lr_new"):
            st.session_state.lr_seed = random.random()
        st.code(lorem(int(p), int(s), classic, st.session_state.get("lr_seed", 1)), language=None)
    with tabs[1]:
        t = st.text_input("Judul atau kalimat", "Resep Nasi Goreng Spesial 2025!", key="sl_t", max_chars=200)
        big_result("Slug URL", slugify(t) or "-", stamp="SLUG", long=True)
    with tabs[2]:
        t = st.text_input("Teks", "belajar python dan streamlit untuk pemula", key="tc_t", max_chars=300)
        big_result("Huruf judul", title_case(t) or "-", stamp="JUDUL", long=True)
    with tabs[3]:
        t = st.text_input("Frasa", "Institut Teknologi Bandung", key="ac_t", max_chars=200)
        big_result("Singkatan", acronym(t) or "-", stamp="SINGKATAN")


def page_diff():
    page_title("🆚 Bandingkan Teks")
    c1, c2 = st.columns(2, gap="large")
    with c1, ui.panel("df_a"):
        a = st.text_area("Teks awal", value="Aku suka belajar matematika setiap pagi.", key="df_a_t", height=150, max_chars=20000)
    with c2, ui.panel("df_b"):
        b = st.text_area("Teks baru", value="Aku suka belajar fisika dan matematika setiap malam.", key="df_b_t", height=150, max_chars=20000)
    try:
        html, add, rem, ratio = diff_html(a, b)
    except ValueError as e:
        st.error(str(e))
        return
    ui.kv([("Kemiripan", f"{ratio * 100:.0f}%"), ("Kata ditambah", add), ("Kata dihapus", rem)])
    ui.html(f'<div class="diff" aria-label="Hasil perbandingan">{html}</div>')
    st.caption("Hijau = baru, merah dicoret = dihapus.")
