"""Status aplikasi: nilai awal, simpan dan muat dari browser, riwayat, favorit, streak, lencana.

Data kemajuan disimpan di localStorage browser milik pengguna (bukan di server).
Alurnya:
  - Python menulis JSON ke localStorage lewat komponen kecil (persist).
  - Saat halaman dibuka, skrip di fx.py membaca localStorage lalu mengisikannya ke
    kolom teks tersembunyi `fx_sync`; Python membacanya sekali (maybe_hydrate).
Kalau browser memblokir penyimpanan, app tetap jalan, hanya kemajuan tidak tersimpan.
"""
import json
import re
import time
from datetime import datetime, timedelta, timezone

import streamlit as st
import streamlit.components.v1 as components

from data import BADGES, LEVELS

WIB = timezone(timedelta(hours=7))
HISTORY_LIMIT = 150
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def now_wib():
    return datetime.now(WIB)


def today_str():
    return now_wib().strftime("%Y-%m-%d")


def default_state():
    """Data yang disimpan di browser. Selalu mengembalikan objek baru."""
    return {
        "points": 0, "quiz_done": 0, "best_combo": 0, "best_pct": 0, "daily_count": 0, "best_fast": 0,
        "favs": [], "recent": [], "seen": [], "badges": [],
        "streak": {"count": 0, "best": 0, "last": ""},
        "daily": {"date": "", "done": False, "ok": False},
        "decks": [], "history": [], "notes": [], "tasks": [], "habits": [], "events": [],
    }


PERSISTED = tuple(default_state().keys())


def _runtime_defaults():
    """Data sesi saja (tidak disimpan)."""
    return {
        "page": None, "fx_hydrated": False, "_persisted": "", "_events": [], "_toasts": [],
        "quiz_questions": None, "quiz_index": 0, "quiz_score": 0, "quiz_active": False,
        "quiz_answered": False, "quiz_combo": 0, "quiz_max_combo": 0, "quiz_correct": 0,
        "quiz_limit": 20, "quiz_qstart": 0.0, "quiz_qstart_idx": -1, "quiz_last": None,
        "quiz_summary": None, "quiz_run": 0,
        "fc_deck": None, "fc_order": [], "fc_pos": 0, "fc_known": [], "fc_studying": False,
    }


# ---------- validasi data dari browser ----------
def _int(v, lo=0, hi=10 ** 7):
    try:
        return max(lo, min(hi, int(v)))
    except (TypeError, ValueError):
        return lo


def _str(v, n):
    return v[:n] if isinstance(v, str) else ""


def _name_list(v, valid, limit):
    out = []
    if isinstance(v, list):
        for x in v:
            if isinstance(x, str) and x in valid and x not in out:
                out.append(x)
    return out[:limit]


def clean_state(raw, valid_pages, valid_badges=None):
    """Bersihkan data dari browser: jenis, panjang, dan nilai dipaksa aman."""
    valid_pages = set(valid_pages)
    valid_badges = set(BADGES if valid_badges is None else valid_badges)
    s = default_state()
    if not isinstance(raw, dict):
        return s
    for k in ("points", "quiz_done", "best_combo", "daily_count", "best_fast"):
        s[k] = _int(raw.get(k))
    s["best_pct"] = _int(raw.get("best_pct"), 0, 100)
    s["favs"] = _name_list(raw.get("favs"), valid_pages, 30)
    s["recent"] = _name_list(raw.get("recent"), valid_pages, 6)
    s["seen"] = _name_list(raw.get("seen"), valid_pages, 40)
    s["badges"] = _name_list(raw.get("badges"), valid_badges, 40)
    st_ = raw.get("streak")
    if isinstance(st_, dict):
        last = st_.get("last")
        s["streak"] = {"count": _int(st_.get("count"), 0, 100000), "best": _int(st_.get("best"), 0, 100000),
                       "last": last if isinstance(last, str) and DATE_RE.match(last) else ""}
    dl = raw.get("daily")
    if isinstance(dl, dict):
        d = dl.get("date")
        s["daily"] = {"date": d if isinstance(d, str) and DATE_RE.match(d) else "",
                      "done": bool(dl.get("done")), "ok": bool(dl.get("ok"))}
    decks = []
    if isinstance(raw.get("decks"), list):
        for dk in raw["decks"][:30]:
            if not isinstance(dk, dict):
                continue
            cards = []
            for c in (dk.get("cards") if isinstance(dk.get("cards"), list) else [])[:300]:
                if isinstance(c, dict) and _str(c.get("q"), 300).strip() and _str(c.get("a"), 600).strip():
                    cards.append({"q": _str(c["q"], 300), "a": _str(c["a"], 600)})
            name = _str(dk.get("name"), 40).strip()
            if name:
                decks.append({"name": name, "cards": cards})
    s["decks"] = decks
    hist = []
    if isinstance(raw.get("history"), list):
        for h in raw["history"][:HISTORY_LIMIT]:
            if isinstance(h, dict):
                hist.append({"t": _str(h.get("t"), 20), "tool": _str(h.get("tool"), 40), "ket": _str(h.get("ket"), 300)})
    s["history"] = hist
    notes = []
    if isinstance(raw.get("notes"), list):
        for n in raw["notes"][:100]:
            if isinstance(n, dict) and _str(n.get("text"), 2000).strip():
                notes.append({"time": _str(n.get("time"), 20), "text": _str(n["text"], 2000)})
    s["notes"] = notes
    tasks = []
    if isinstance(raw.get("tasks"), list):
        for i, t in enumerate(raw["tasks"][:100]):
            if isinstance(t, dict) and _str(t.get("text"), 200).strip():
                tasks.append({"id": _int(t.get("id"), 0, 10 ** 9) or i + 1, "text": _str(t["text"], 200),
                              "done": bool(t.get("done"))})
    s["tasks"] = tasks
    habits = []
    if isinstance(raw.get("habits"), list):
        for i, h in enumerate(raw["habits"][:20]):
            if isinstance(h, dict) and _str(h.get("name"), 40).strip():
                days = []
                for d in (h.get("days") if isinstance(h.get("days"), list) else [])[-400:]:
                    if isinstance(d, str) and DATE_RE.match(d) and d not in days:
                        days.append(d)
                habits.append({"id": _int(h.get("id"), 0, 10 ** 9) or i + 1, "name": _str(h["name"], 40), "days": days})
    s["habits"] = habits
    events = []
    if isinstance(raw.get("events"), list):
        for i, e in enumerate(raw["events"][:30]):
            if isinstance(e, dict) and _str(e.get("name"), 60).strip() and isinstance(e.get("date"), str) and DATE_RE.match(e["date"]):
                try:
                    datetime.strptime(e["date"], "%Y-%m-%d")
                except ValueError:
                    continue
                events.append({"id": _int(e.get("id"), 0, 10 ** 9) or i + 1, "name": _str(e["name"], 60), "date": e["date"]})
    s["events"] = events
    return s


# ---------- sesi ----------
def init(valid_pages):
    """Siapkan session_state lalu isi dari browser bila sudah tersedia."""
    S = st.session_state
    for k, v in {**default_state(), **_runtime_defaults()}.items():
        if k not in S:
            S[k] = v
    maybe_hydrate(valid_pages)


def maybe_hydrate(valid_pages):
    S = st.session_state
    raw = S.get("fx_sync", "")
    if S.get("fx_hydrated") or not raw:
        return
    try:
        data = json.loads(raw)
    except (TypeError, ValueError):
        data = {}
    if isinstance(data, dict) and data:
        for k, v in clean_state(data, valid_pages).items():
            S[k] = v
    S.fx_hydrated = True


def sync_widget():
    """Kolom teks tersembunyi tempat skrip browser menitipkan data tersimpan."""
    st.text_input("fx_sync", key="fx_sync", label_visibility="collapsed")


def persist():
    """Tulis data ke localStorage (hanya bila berubah dan setelah data lama dimuat)."""
    S = st.session_state
    if not S.get("fx_hydrated"):
        return
    payload = json.dumps({k: S[k] for k in PERSISTED}, ensure_ascii=False, separators=(",", ":"))
    if payload == S.get("_persisted"):
        return
    S._persisted = payload
    lit = json.dumps(payload).replace("</", "<\\/")
    components.html(
        "<script>try{parent.localStorage.setItem('fairus_state'," + lit + ")}catch(e){}</script>", height=0)


def export_json():
    S = st.session_state
    return json.dumps({k: S[k] for k in PERSISTED}, ensure_ascii=False, indent=1)


def import_json(text, valid_pages):
    """Impor cadangan. Mengembalikan (berhasil, pesan)."""
    try:
        data = json.loads(text)
    except (TypeError, ValueError):
        return False, "File bukan JSON yang valid."
    if not isinstance(data, dict) or not (set(data) & set(PERSISTED)):
        return False, "File ini bukan cadangan FAIRUS."
    for k, v in clean_state(data, valid_pages).items():
        st.session_state[k] = v
    return True, "Cadangan berhasil dimuat."


def reset_all():
    for k, v in default_state().items():
        st.session_state[k] = v


# ---------- riwayat ----------
def log_activity(tool, message):
    S = st.session_state
    S.history.insert(0, {"t": now_wib().strftime("%Y-%m-%d %H:%M"), "tool": tool, "ket": message})
    del S.history[HISTORY_LIMIT:]


def history_csv():
    """Riwayat sebagai CSV (UTF-8 dengan BOM supaya terbaca benar di Excel)."""
    import pandas as pd
    rows = [{"Waktu (WIB)": h["t"], "Tool": h["tool"], "Keterangan": h["ket"]} for h in st.session_state.history]
    df = pd.DataFrame(rows, columns=["Waktu (WIB)", "Tool", "Keterangan"])
    return df.to_csv(index=False).encode("utf-8-sig")


# ---------- favorit dan terakhir dipakai ----------
def toggle_fav(page):
    S = st.session_state
    if page in S.favs:
        S.favs.remove(page)
    else:
        S.favs.append(page)


def touch_page(page, home):
    """Catat halaman yang dibuka: terakhir dipakai + daftar tool yang pernah dibuka."""
    S = st.session_state
    if page == home or not page:
        return
    if page in S.recent:
        S.recent.remove(page)
    S.recent.insert(0, page)
    del S.recent[6:]
    if page not in S.seen:
        S.seen.append(page)
        if len(S.seen) >= 10:
            award("penjelajah")


# ---------- poin, level, streak, lencana ----------
def add_points(n):
    S = st.session_state
    S.points += n
    if S.points >= 500:
        award("poin500")


def level_info(points):
    idx = 0
    for i, (floor, _, _) in enumerate(LEVELS):
        if points >= floor:
            idx = i
    floor, name, emoji = LEVELS[idx]
    nxt = LEVELS[idx + 1][0] if idx + 1 < len(LEVELS) else None
    pct = 100 if nxt is None else int(100 * (points - floor) / (nxt - floor))
    return {"name": name, "emoji": emoji, "floor": floor, "next": nxt, "pct": pct}


def touch_streak():
    """Catat bahwa hari ini ada latihan. Mengembalikan True bila ini aktivitas pertama hari ini."""
    S = st.session_state
    today = now_wib().date()
    st_ = S.streak
    try:
        last = datetime.strptime(st_["last"], "%Y-%m-%d").date() if st_["last"] else None
    except ValueError:
        last = None
    if last == today:
        return False
    st_["count"] = st_["count"] + 1 if last == today - timedelta(days=1) else 1
    st_["best"] = max(st_["best"], st_["count"])
    st_["last"] = today.strftime("%Y-%m-%d")
    if st_["count"] >= 3:
        award("streak3")
    if st_["count"] >= 7:
        award("streak7")
    return True


def streak_now():
    """Streak yang masih berlaku (0 bila kemarin dan hari ini belum latihan)."""
    st_ = st.session_state.streak
    try:
        last = datetime.strptime(st_["last"], "%Y-%m-%d").date() if st_["last"] else None
    except ValueError:
        return 0
    if last is None:
        return 0
    return st_["count"] if (now_wib().date() - last).days <= 1 else 0


def award(bid):
    """Beri lencana. True bila baru didapat."""
    S = st.session_state
    if bid not in BADGES or bid in S.badges:
        return False
    S.badges.append(bid)
    emoji, name, _ = BADGES[bid]
    toast(f"{emoji} Lencana baru: {name}")
    emit("badge")
    return True


# ---------- toast dan penanda peristiwa untuk efek di browser ----------
def toast(message):
    st.session_state._toasts.append(message)


def flush_toasts():
    S = st.session_state
    for m in S._toasts:
        st.toast(m)
    S._toasts = []


def emit(evt, n=0):
    """Penanda peristiwa (combo, badge) yang dibaca fx.js untuk suara dan reaksi maskot."""
    st.session_state._events.append((evt, int(n)))


def render_events():
    """Selalu dirender: membawa penanda hidrasi (data-hyd) dan peristiwa baru untuk fx.js."""
    S = st.session_state
    base = int(time.time() * 1000)
    html = "".join(f'<span class="fx-evt" data-evt="{e}" data-n="{n}" data-id="{base}-{i}"></span>'
                   for i, (e, n) in enumerate(S._events))
    S._events = []
    hyd = "1" if S.get("fx_hydrated") else "0"
    st.markdown(f'<div class="fx-evts" data-hyd="{hyd}" aria-hidden="true">{html}</div>', unsafe_allow_html=True)
