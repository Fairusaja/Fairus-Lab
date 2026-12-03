"""Tool baru: Flashcard buatan sendiri, cicilan pinjaman, dan bunga majemuk dengan grafik."""
import random
from html import escape

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

import fx
import store
from finance import compound_schedule, loan_schedule
from fx import big_result, page_title

_THEME_SYNC = """
function syncTheme(){try{var rs=parent.getComputedStyle(parent.document.documentElement);
['--fg','--surface','--surface2','--bd','--sh','--acc','--mark','--muted','--prim','--prim-fg'].forEach(function(k){
var v=rs.getPropertyValue(k).trim();if(v)document.documentElement.style.setProperty(k,v)})}catch(e){}}
syncTheme();
try{new MutationObserver(syncTheme).observe(parent.document.documentElement,{attributes:true,attributeFilter:['data-fxbg']})}catch(e){}
"""


def _csv(df):
    return df.to_csv(index=False).encode("utf-8-sig")


def _rp(v):
    return "Rp " + fx.fmt_num(round(v), 0)


# =====================================================================
# Flashcard
# =====================================================================
_FLIP = """
<style>
:root{--fg:#0F1B3D;--surface:#fff;--bd:#0F1B3D;--sh:#0F1B3D;--acc:#7048E8;--muted:#55627F}
*{box-sizing:border-box}
body{margin:0;font-family:'Instrument Sans',system-ui,sans-serif;color:var(--fg);background:transparent}
.wrap{perspective:1200px;padding:6px 10px 16px}
.card{position:relative;width:100%;max-width:580px;height:250px;margin:0 auto;cursor:pointer;transform-style:preserve-3d;
  transition:transform .6s cubic-bezier(.3,1.3,.5,1);outline:none}
.card:focus-visible{outline:3px solid var(--acc);outline-offset:6px;border-radius:24px}
.card.flip{transform:rotateY(180deg)}
.face{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;display:flex;align-items:center;
  justify-content:center;text-align:center;padding:34px 22px 30px;border:2px solid var(--bd);border-radius:22px;box-shadow:6px 6px 0 var(--sh);
  background:var(--surface);overflow:auto}
.back{transform:rotateY(180deg);background:color-mix(in srgb,var(--acc) 15%,var(--surface))}
.tag{position:absolute;top:12px;left:18px;font-weight:700;font-size:.8rem;color:var(--muted)}
.hint{position:absolute;bottom:10px;left:0;right:0;font-size:.8rem;color:var(--muted)}
.txt{font-weight:800;font-size:clamp(1.15rem,4.4vw,1.75rem);line-height:1.3;word-break:break-word;white-space:pre-wrap;margin:auto}
@media (prefers-reduced-motion:reduce){.card{transition:none}}
</style>
<div class="wrap"><div class="card" id="c" tabindex="0" role="button" aria-label="Kartu hafalan. Tekan Enter atau ketuk untuk membalik.">
<div class="face"><span class="tag">Pertanyaan</span><div class="txt">__Q__</div><span class="hint">Ketuk kartu untuk membalik</span></div>
<div class="face back"><span class="tag">Jawaban</span><div class="txt">__A__</div></div></div></div>
<script>
__SYNC__
var c=document.getElementById('c');
function flip(){c.classList.toggle('flip');try{parent.__fxPlay&&parent.__fxPlay('flip')}catch(e){}}
c.addEventListener('click',flip);
c.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();flip()}});
</script>
"""


def _flip_card(q, a):
    html = _FLIP.replace("__Q__", escape(q)).replace("__A__", escape(a)).replace("__SYNC__", _THEME_SYNC)
    components.html(html, height=285)


def _deck(name):
    for d in st.session_state.decks:
        if d["name"] == name:
            return d
    return None


def _fc_begin(cards_idx, shuffle):
    S = st.session_state
    order = list(cards_idx)
    if shuffle:
        random.shuffle(order)
    S.fc_order, S.fc_pos, S.fc_studying = order, 0, True
    S.fc_round_known = []


def _fc_start(name):
    d = _deck(name)
    if not d or not d["cards"]:
        return
    S = st.session_state
    S.fc_deck = name
    _fc_begin(range(len(d["cards"])), S.get("fc_shuffle", True))
    S.fc_known = []


def _fc_retry(name):
    S = st.session_state
    d = _deck(name)
    unknown = [i for i in range(len(d["cards"])) if i not in S.fc_known]
    _fc_begin(unknown, S.get("fc_shuffle", True))


def _fc_mark(known):
    S = st.session_state
    if S.fc_pos < len(S.fc_order):
        if known:
            S.fc_known.append(S.fc_order[S.fc_pos])
        S.fc_pos += 1
        if S.fc_pos >= len(S.fc_order):
            first = store.touch_streak()
            d = _deck(S.fc_deck)
            store.log_activity("Flashcard", f"Sesi '{S.fc_deck}': {len(set(S.fc_known))}/{len(d['cards']) if d else 0} hafal")
            if first:
                store.toast("🔥 Streak hari ini tercatat")


def _fc_back():
    S = st.session_state
    S.fc_pos = max(0, S.fc_pos - 1)


def _fc_stop():
    st.session_state.fc_studying = False


def _create_deck():
    S = st.session_state
    name = S.get("fc_newname", "").strip()[:40]
    if not name:
        S.fc_msg = ("warn", "Isi nama deck dulu.")
    elif _deck(name):
        S.fc_msg = ("warn", f"Deck '{name}' sudah ada.")
    elif len(S.decks) >= 30:
        S.fc_msg = ("warn", "Maksimal 30 deck.")
    else:
        S.decks.append({"name": name, "cards": []})
        S.fc_msg = ("ok", f"Deck '{name}' dibuat. Tambahkan kartunya di bawah.")
        S.fc_pick = name
    S.fc_newname = ""


def _delete_deck(name):
    S = st.session_state
    S.decks = [d for d in S.decks if d["name"] != name]
    S.fc_studying = False
    S.fc_pick = S.decks[0]["name"] if S.decks else None
    S.fc_msg = ("ok", f"Deck '{name}' dihapus.")


def _total_cards():
    return sum(len(d["cards"]) for d in st.session_state.decks)


def _after_add():
    if _total_cards() >= 10:
        store.award("kartu")


def _add_card(name):
    S = st.session_state
    d = _deck(name)
    q, a = S.get("fc_q", "").strip(), S.get("fc_a", "").strip()
    if not d:
        return
    if not q or not a:
        S.fc_msg = ("warn", "Isi sisi depan dan belakang kartu.")
    elif len(d["cards"]) >= 300:
        S.fc_msg = ("warn", "Maksimal 300 kartu per deck.")
    else:
        d["cards"].append({"q": q[:300], "a": a[:600]})
        S.fc_msg = ("ok", "Kartu ditambahkan.")
        _after_add()
    S.fc_q = ""
    S.fc_a = ""


def _import_cards(name):
    S = st.session_state
    d = _deck(name)
    added = 0
    for line in S.get("fc_bulk", "").splitlines():
        if "|" not in line:
            continue
        q, _, a = line.partition("|")
        q, a = q.strip(), a.strip()
        if q and a and len(d["cards"]) < 300:
            d["cards"].append({"q": q[:300], "a": a[:600]})
            added += 1
    S.fc_msg = ("ok", f"{added} kartu diimpor.") if added else ("warn", "Tidak ada baris yang valid. Format: depan | belakang")
    if added:
        S.fc_bulk = ""
        _after_add()


def _delete_card(name):
    S = st.session_state
    d = _deck(name)
    n = S.get("fc_del")
    if d and n and 1 <= n <= len(d["cards"]):
        d["cards"].pop(n - 1)
        S.fc_studying = False
        S.fc_msg = ("ok", f"Kartu {n} dihapus.")


def page_flashcard():
    page_title("🃏 Flashcard")
    S = st.session_state
    names = [d["name"] for d in S.decks]
    msg = S.get("fc_msg")
    if msg:
        del S["fc_msg"]
        (st.success if msg[0] == "ok" else st.warning)(msg[1])

    tab_study, tab_manage = st.tabs(["Belajar", "Kelola kartu"])

    with tab_manage:
        st.markdown("**Buat deck baru**")
        c1, c2 = st.columns([3, 1])
        c1.text_input("Nama deck", key="fc_newname", placeholder="Contoh: Rumus Fisika", label_visibility="collapsed", max_chars=40)
        c2.button("Buat deck", on_click=_create_deck, key="fc_create")
        if not names:
            st.info("Belum ada deck. Buat satu dulu, lalu tambahkan kartu.")
        else:
            if S.get("fc_pick") not in names:
                S.fc_pick = names[0]
            name = st.selectbox("Deck yang dikelola", names, key="fc_pick")
            d = _deck(name)
            with st.form("fc_add_form", clear_on_submit=False):
                st.text_input("Sisi depan (pertanyaan)", key="fc_q", max_chars=300)
                st.text_area("Sisi belakang (jawaban)", key="fc_a", max_chars=600, height=90)
                st.form_submit_button("Tambah kartu", on_click=_add_card, args=(name,))
            with st.expander("Impor banyak kartu sekaligus"):
                st.caption("Satu kartu per baris, dipisah tanda | (garis tegak). Contoh: Ibu kota Jepang | Tokyo")
                st.text_area("Daftar kartu", key="fc_bulk", height=130, label_visibility="collapsed")
                st.button("Impor kartu", on_click=_import_cards, args=(name,), key="fc_import")
            st.caption(f"Deck '{name}' berisi {len(d['cards'])} kartu · total semua deck {_total_cards()} kartu.")
            if d["cards"]:
                df = pd.DataFrame({"No": range(1, len(d["cards"]) + 1), "Depan": [c["q"] for c in d["cards"]],
                                   "Belakang": [c["a"] for c in d["cards"]]})
                st.dataframe(df, hide_index=True, use_container_width=True)
                a1, a2 = st.columns([1, 1])
                S.fc_del = min(max(int(S.get("fc_del", 1)), 1), len(d["cards"]))  # jaga di dalam batas setelah ada kartu dihapus
                a1.number_input("Hapus kartu nomor", min_value=1, max_value=len(d["cards"]), value=1, step=1, key="fc_del")
                a2.markdown("&nbsp;")
                a2.button("Hapus kartu itu", on_click=_delete_card, args=(name,), key="fc_delbtn")
                st.download_button("Unduh deck (CSV)", _csv(df), file_name=f"flashcard_{name}.csv".replace(" ", "_"),
                                   mime="text/csv", key="fc_dl")
            st.divider()
            ok = st.checkbox(f"Saya yakin ingin menghapus deck '{name}'", key="fc_confirm")
            st.button("Hapus deck", disabled=not ok, on_click=_delete_deck, args=(name,), key="fc_deldeck")

    with tab_study:
        usable = [d["name"] for d in S.decks if d["cards"]]
        if not usable:
            st.info("Belum ada kartu untuk dipelajari. Buka tab **Kelola kartu** untuk membuat deck dan menambah kartu.")
            return
        if S.get("fc_study_pick") not in usable:
            S.fc_study_pick = usable[0]
        name = st.selectbox("Pilih deck", usable, key="fc_study_pick")
        d = _deck(name)
        if not S.fc_studying or S.fc_deck != name:
            S.fc_studying = False
            st.write(f"Deck ini punya **{len(d['cards'])} kartu**. Balik kartu, lalu tandai hafal atau belum.")
            st.checkbox("Acak urutan kartu", value=True, key="fc_shuffle")
            st.button("▶ Mulai belajar", type="primary", on_click=_fc_start, args=(name,), key="fc_go")
            return
        order, pos = S.fc_order, S.fc_pos
        if pos >= len(order):
            known = len(set(S.fc_known))
            total = len(d["cards"])
            fx.big_result("Hafal", f"{known} / {total}", stamp="SESI SELESAI", kind="good" if known == total else "warn",
                          note="Semua kartu sudah hafal. Mantap!" if known == total else f"{total - known} kartu masih perlu diulang.")
            if known < total:
                st.button("Ulangi yang belum hafal", type="primary", on_click=_fc_retry, args=(name,), key="fc_retry")
            st.button("Mulai dari awal", on_click=_fc_start, args=(name,), key="fc_restart")
            st.button("Selesai", on_click=_fc_stop, key="fc_stop")
            return
        card = d["cards"][order[pos]]
        fx.chips([(f"Kartu {pos + 1} / {len(order)}", ""), (f"✓ Hafal {len(set(S.fc_known))}", "")])
        st.progress(pos / len(order))
        _flip_card(card["q"], card["a"])
        b1, b2 = st.columns(2)
        b1.button("✗ Belum hafal", on_click=_fc_mark, args=(False,), key=f"fc_no_{pos}", use_container_width=True)
        b2.button("✓ Hafal", type="primary", on_click=_fc_mark, args=(True,), key=f"fc_yes_{pos}", use_container_width=True)
        b3, b4 = st.columns(2)
        b3.button("◀ Sebelumnya", on_click=_fc_back, disabled=pos == 0, key=f"fc_prev_{pos}", use_container_width=True)
        b4.button("Berhenti", on_click=_fc_stop, key=f"fc_quit_{pos}", use_container_width=True)


# =====================================================================
# Keuangan: bunga majemuk dan cicilan
# =====================================================================
def ui_bunga_majemuk():
    c1, c2 = st.columns(2)
    p = c1.number_input("Modal awal (Rp)", min_value=0.0, value=10_000_000.0, step=1_000_000.0, key="cp")
    monthly = c2.number_input("Setoran tiap bulan (Rp)", min_value=0.0, value=0.0, step=100_000.0, key="cmonthly")
    r = c1.number_input("Bunga per tahun (%)", min_value=0.0, value=6.0, step=0.5, key="cr")
    t = c2.number_input("Lama (tahun)", min_value=0.0, max_value=60.0, value=5.0, step=0.5, key="ct")
    n = st.selectbox("Bunga digandakan", [1, 2, 4, 12, 365], index=3, key="cn",
                     format_func=lambda v: {1: "Tahunan", 2: "Semester", 4: "Triwulan", 12: "Bulanan", 365: "Harian"}[v])
    res = compound_schedule(p, r, t, n, monthly)
    if not res["rows"]:
        st.info("Isi lama menabung minimal 1 bulan.")
        return
    big_result("Nilai akhir", res["final"], prefix="Rp ", decimals=0, stamp="TUMBUH", kind="good",
               note=f"Dari modal {_rp(p)} selama {fx.fmt_num(t)} tahun")
    a, b = st.columns(2)
    a.metric("Total modal + setoran", _rp(res["invested"]))
    b.metric("Total bunga didapat", _rp(res["interest"]))
    rows = [{"Tahun": 0, "Saldo": p, "Modal + setoran": p}]
    for row in res["rows"]:
        rows.append({"Tahun": row["Tahun"], "Saldo": row["Saldo akhir"],
                     "Modal + setoran": p + monthly * round(row["Tahun"] * 12)})
    chart = pd.DataFrame(rows).set_index("Tahun")
    st.markdown("**Pertumbuhan saldo**")
    st.line_chart(chart)
    table = pd.DataFrame(res["rows"]).round(0)
    with st.expander("Lihat tabel per tahun"):
        st.dataframe(table, hide_index=True, use_container_width=True)
    d1, d2 = st.columns(2)
    d1.download_button("Unduh tabel (CSV)", _csv(table), file_name="bunga_majemuk.csv", mime="text/csv", key="cdl")
    if d2.button("Simpan ke riwayat", key="csave"):
        store.log_activity("Bunga majemuk", f"{_rp(p)} + {_rp(monthly)}/bln, {r}%/th, {t} th -> {_rp(res['final'])}")
        st.toast("Tersimpan di Riwayat")


def ui_cicilan():
    c1, c2 = st.columns(2)
    pokok = c1.number_input("Pokok pinjaman (Rp)", min_value=0.0, value=10_000_000.0, step=1_000_000.0, key="lp")
    rate = c2.number_input("Bunga per tahun (%)", min_value=0.0, value=12.0, step=0.5, key="lr")
    tenor = c1.number_input("Tenor (bulan)", min_value=1, max_value=480, value=12, step=1, key="lt")
    method = c2.radio("Perhitungan bunga", ["Anuitas (menurun)", "Flat"], key="lm",
                      help="Anuitas: bunga dihitung dari sisa pokok. Flat: dari pokok awal, jadi total bunga lebih besar.")
    if pokok <= 0:
        st.info("Isi pokok pinjaman lebih dari 0.")
        return
    L = loan_schedule(pokok, rate, int(tenor), "flat" if method == "Flat" else "anuitas")
    big_result("Cicilan per bulan", L["cicilan"], prefix="Rp ", decimals=0, stamp="CICILAN",
               note=f"{int(tenor)} bulan · {method.split(' ')[0].lower()}")
    a, b = st.columns(2)
    a.metric("Total dibayar", _rp(L["total_bayar"]))
    b.metric("Total bunga", _rp(L["total_bunga"]))
    st.caption(f"Bunga sama dengan {L['total_bunga'] / pokok * 100:.1f}% dari pokok.")
    df = pd.DataFrame(L["rows"])
    st.markdown("**Komposisi tiap cicilan** (pokok dan bunga)")
    st.bar_chart(df.set_index("Bulan")[["Pokok", "Bunga"]])
    st.markdown("**Sisa pinjaman**")
    st.line_chart(df.set_index("Bulan")[["Sisa pinjaman"]])
    table = df.round(0)
    with st.expander("Lihat jadwal angsuran"):
        st.dataframe(table, hide_index=True, use_container_width=True)
    d1, d2 = st.columns(2)
    d1.download_button("Unduh jadwal (CSV)", _csv(table), file_name="jadwal_cicilan.csv", mime="text/csv", key="ldl")
    if d2.button("Simpan ke riwayat", key="lsave"):
        store.log_activity("Cicilan", f"{_rp(pokok)}, {rate}%/th, {int(tenor)} bln ({method}) -> {_rp(L['cicilan'])}/bln")
        st.toast("Tersimpan di Riwayat")
