"""Alat developer: JSON, regex, hash/encode, timestamp, UUID."""
import hashlib
import html as htmllib
import json
import re
import secrets
import uuid
from datetime import datetime, timedelta, timezone
from html import escape
from urllib.parse import quote, unquote

import pandas as pd
import streamlit as st

import store
import ui
from fx import big_result, page_title
from tools_text import b64_decode, b64_encode, from_hex, to_hex

WIB = timezone(timedelta(hours=7))

# ======================= logika murni =======================
def json_parse(text):
    if len(text) > 200_000:
        raise ValueError("JSON terlalu besar (maksimal 200.000 karakter).")
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"Baris {e.lineno}, kolom {e.colno}: {e.msg}") from e


def json_dump(obj, indent=2, sort_keys=False, minify=False):
    if minify:
        return json.dumps(obj, ensure_ascii=False, sort_keys=sort_keys, separators=(",", ":"))
    return json.dumps(obj, ensure_ascii=False, sort_keys=sort_keys, indent=indent)


def json_stats(obj):
    """Kedalaman, jumlah kunci, dan jumlah tiap jenis nilai."""
    counts = {"objek": 0, "array": 0, "teks": 0, "angka": 0, "boolean": 0, "null": 0}
    keys = [0]

    def walk(x, depth):
        if isinstance(x, dict):
            counts["objek"] += 1
            keys[0] += len(x)
            return max([walk(v, depth + 1) for v in x.values()] + [depth])
        if isinstance(x, list):
            counts["array"] += 1
            return max([walk(v, depth + 1) for v in x] + [depth])
        if isinstance(x, bool):
            counts["boolean"] += 1
        elif isinstance(x, (int, float)):
            counts["angka"] += 1
        elif isinstance(x, str):
            counts["teks"] += 1
        else:
            counts["null"] += 1
        return depth - 1        # nilai biasa bukan wadah, jadi tidak menambah kedalaman
    return {"depth": walk(obj, 1), "keys": keys[0], **counts}


def regex_risky(pattern):
    """Deteksi kuantor bersarang seperti (a+)+ yang bisa membuat regex macet."""
    return bool(re.search(r"\((?:[^()\\]|\\.)*[+*](?:[^()\\]|\\.)*\)\s*(?:[+*]|\{\d+,?\d*\})", pattern))


def regex_run(pattern, text, flags=0, limit=500):
    if not pattern:
        raise ValueError("Isi pola regex dulu.")
    if len(text) > 5000:
        raise ValueError("Teks uji terlalu panjang (maksimal 5000 karakter).")
    if regex_risky(pattern):
        raise ValueError("Pola ini berisiko membuat regex macet (kuantor bersarang seperti (a+)+).")
    try:
        rx = re.compile(pattern, flags)
    except re.error as e:
        raise ValueError(f"Regex tidak valid: {e}") from e
    out = []
    for m in rx.finditer(text):
        out.append({"span": m.span(), "text": m.group(0), "groups": m.groups(), "named": m.groupdict()})
        if len(out) >= limit:
            break
    return rx, out


def regex_highlight(text, matches):
    parts, pos = [], 0
    for m in matches:
        a, b = m["span"]
        if a == b or a < pos:
            continue
        parts.append(escape(text[pos:a]) + f"<mark>{escape(text[a:b])}</mark>")
        pos = b
    parts.append(escape(text[pos:]))
    return "".join(parts)


HASHES = {"MD5": "md5", "SHA-1": "sha1", "SHA-256": "sha256", "SHA-512": "sha512", "SHA3-256": "sha3_256", "BLAKE2b": "blake2b"}


def hash_text(text, algo):
    return hashlib.new(HASHES[algo], text.encode("utf-8")).hexdigest()


def url_encode(text):
    return quote(text, safe="")


def url_decode(text):
    return unquote(text)


def ts_to_dt(ts):
    ts = float(ts)
    if abs(ts) > 1e11:      # milidetik
        ts /= 1000
    try:
        return datetime.fromtimestamp(ts, tz=timezone.utc)
    except (OverflowError, OSError, ValueError) as e:
        raise ValueError("Timestamp di luar jangkauan.") from e


def dt_to_ts(dt):
    return int(dt.timestamp())


def make_uuids(n):
    return [str(uuid.uuid4()) for _ in range(n)]


def make_token(kind, length):
    if kind == "Hex":
        return secrets.token_hex(length)[:length]
    if kind == "URL-safe":
        return secrets.token_urlsafe(length)[:length]
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789"
    return "".join(secrets.choice(alphabet) for _ in range(length))


# ======================= tampilan =======================
_SAMPLE = '{"nama": "Fairus", "umur": 17, "hobi": ["coding", "baca"], "aktif": true, "alamat": null}'


def page_json():
    page_title("🧰 JSON Formatter")
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("js_in"):
        text = st.text_area("JSON", value=_SAMPLE, key="js_txt", height=260, max_chars=200000)
        c1, c2 = st.columns(2)
        indent = ui.seg("Indentasi", [2, 4], "js_ind", fmt=lambda v: f"{v} spasi")
        sort = c1.toggle("Urutkan kunci", key="js_sort") if hasattr(st, "toggle") else False
        mini = c2.toggle("Kecilkan (minify)", key="js_min") if hasattr(st, "toggle") else False
    with right, ui.panel("js_out"):
        try:
            obj = json_parse(text)
            st.success("JSON valid")
            st.code(json_dump(obj, int(indent), sort, mini), language="json")
            s = json_stats(obj)
            ui.kv([("Kedalaman", s["depth"]), ("Jumlah kunci", s["keys"]), ("Objek", s["objek"]), ("Array", s["array"]),
                   ("Teks", s["teks"]), ("Angka", s["angka"])])
        except ValueError as e:
            st.error(str(e))


def page_regex():
    page_title("🧪 Uji Regex")
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("rx_in"):
        ui.presets("rx", [("Email", {"rx_pat": r"[\w.+-]+@[\w-]+\.[\w.]+", "rx_txt": "Hubungi aku di fairus@mail.com atau admin@situs.co.id"}),
                          ("Angka", {"rx_pat": r"\d+", "rx_txt": "Ada 3 apel, 12 jeruk, dan 150 mangga."}),
                          ("Kata", {"rx_pat": r"\b\w{5,}\b", "rx_txt": "Belajar regex itu menyenangkan sekali"})])
        pat = st.text_input("Pola (regex)", value=r"(\w+)@(\w+)\.com", key="rx_pat", max_chars=200)
        txt = st.text_area("Teks uji", value="surat ke ani@mail.com dan budi@kantor.com", key="rx_txt", height=140, max_chars=5000)
        fl = st.multiselect("Opsi", ["Abaikan huruf besar (i)", "Multi-baris (m)", "Titik cocok baris baru (s)"], key="rx_fl")
        rep = st.text_input("Ganti dengan (opsional, boleh \\1)", key="rx_rep", max_chars=100)
    flags = (re.I if fl and "Abaikan huruf besar (i)" in fl else 0) | (re.M if fl and "Multi-baris (m)" in fl else 0) | (re.S if fl and "Titik cocok baris baru (s)" in fl else 0)
    with right, ui.panel("rx_out"):
        try:
            rx, ms = regex_run(pat, txt, flags)
            real = [m for m in ms if m["span"][0] != m["span"][1]]
            st.markdown(f"**{len(real)} kecocokan**")
            ui.html(f'<div class="rx">{regex_highlight(txt, ms)}</div>')
            if real:
                rows = [{"No": i + 1, "Cocok": m["text"], "Posisi": f"{m['span'][0]}–{m['span'][1]}",
                         "Grup": ", ".join(str(g) for g in m["groups"]) or "-"} for i, m in enumerate(real)]
                st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
            if rep:
                try:
                    st.markdown("**Hasil penggantian**")
                    st.code(rx.sub(rep, txt), language=None)
                except (re.error, IndexError) as e:
                    st.warning(f"Pola pengganti tidak valid: {e}")
        except ValueError as e:
            st.error(str(e))
    with st.expander("Contekan regex"):
        st.markdown("`\\d` angka · `\\w` huruf/angka/_ · `\\s` spasi · `.` karakter apa saja · `+` satu atau lebih · `*` nol atau lebih · "
                    "`?` opsional · `{2,4}` jumlah · `[abc]` salah satu · `(...)` grup · `^` awal · `$` akhir · `\\b` batas kata")


def page_hash():
    page_title("🔏 Hash & Encode")
    tabs = st.tabs(["Hash", "Base64", "URL", "HTML & Hex"])
    with tabs[0]:
        txt = st.text_area("Teks", value="halo dunia", key="hs_txt", height=100, max_chars=20000)
        for a in HASHES:
            st.markdown(f"**{a}**")
            st.code(hash_text(txt, a), language=None)
        ui.callout("Hash ini cepat, jadi jangan dipakai untuk menyimpan kata sandi. Untuk itu pakai bcrypt atau argon2.", "⚠️")
    with tabs[1]:
        enc = ui.seg("Arah", ["Enkode", "Dekode"], "b64_dir") == "Enkode"
        txt = st.text_area("Teks", value="Halo dunia", key="b64_txt", height=100, max_chars=20000)
        try:
            st.code(b64_encode(txt) if enc else b64_decode(txt), language=None)
        except ValueError as e:
            st.error(str(e))
    with tabs[2]:
        enc = ui.seg("Arah", ["Enkode", "Dekode"], "url_dir") == "Enkode"
        txt = st.text_input("Teks", value="cari kopi & teh?", key="url_txt", max_chars=2000)
        st.code(url_encode(txt) if enc else url_decode(txt), language=None)
    with tabs[3]:
        txt = st.text_input("Teks", value="<b>Halo & selamat</b>", key="ht_txt", max_chars=2000)
        st.markdown("**HTML escape**")
        st.code(htmllib.escape(txt), language=None)
        st.markdown("**HTML unescape**")
        st.code(htmllib.unescape(txt), language=None)
        st.markdown("**Heksadesimal (UTF-8)**")
        st.code(to_hex(txt), language=None)


def page_timestamp():
    page_title("🕰️ Timestamp & UUID")
    tabs = st.tabs(["Timestamp → tanggal", "Tanggal → timestamp", "UUID & token"])
    with tabs[0]:
        now = int(datetime.now(timezone.utc).timestamp())
        ts = st.number_input("Unix timestamp (detik atau milidetik)", value=now, step=1, key="ts_in")
        try:
            dt = ts_to_dt(ts)
            big_result("UTC", dt.strftime("%Y-%m-%d %H:%M:%S"), stamp="UTC", long=True)
            ui.kv([("WIB", dt.astimezone(WIB).strftime("%d %b %Y, %H:%M:%S")), ("ISO 8601", dt.isoformat())])
        except ValueError as e:
            st.error(str(e))
    with tabs[1]:
        c1, c2 = st.columns(2)
        d = c1.date_input("Tanggal", value=store.now_wib().date(), key="ts_d")
        t = c2.time_input("Jam (WIB)", value=store.now_wib().time().replace(second=0, microsecond=0), key="ts_t", step=60)
        dt = datetime.combine(d, t, tzinfo=WIB)
        big_result("Unix timestamp", str(dt_to_ts(dt)), stamp="DETIK")
        ui.kv([("Milidetik", dt_to_ts(dt) * 1000)])
    with tabs[2]:
        n = st.slider("Jumlah UUID", 1, 10, 3, key="uu_n")
        if st.button("Buat ulang", key="uu_new"):
            st.session_state.uu_seed = secrets.token_hex(4)
        key = st.session_state.get("uu_seed", "x")
        st.code("\n".join(make_uuids(n)) if key else "", language=None)
        c1, c2 = st.columns(2)
        kind = c1.selectbox("Jenis token", ["Alfanumerik", "Hex", "URL-safe"], key="tk_kind")
        ln = c2.slider("Panjang", 8, 64, 24, key="tk_len")
        st.code(make_token(kind, ln), language=None)
