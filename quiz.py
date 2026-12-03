"""Kuis: timer per soal, kombo beruntun, lencana, streak harian, dan tantangan harian."""
import random
import time

import streamlit as st

import fx
import store
from data import BADGES, QUIZ, QUIZ_SPEEDS, daily_question
from fx import page_title

BASE = 10          # poin dasar per jawaban benar
SPEED_BONUS = 5    # bonus bila dijawab dalam separuh waktu pertama
COMBO_STEP = 2     # bonus per jawaban benar beruntun (mulai dari yang ke-2)
COMBO_MAX = 10     # batas bonus kombo
GRACE = 3          # detik toleransi jaringan sebelum jawaban dianggap lewat waktu
DAILY_POINTS = 20


# ---------- logika (callback, jalan sebelum halaman digambar ulang) ----------
def _ckey(idx):
    """Kunci pilihan jawaban unik per putaran kuis (soal berbeda tidak berbagi kunci)."""
    return f"quiz_choice_{st.session_state.quiz_run}_{idx}"


def _prepare(n_q):
    qs = random.sample(QUIZ, min(n_q, len(QUIZ)))
    out = []
    for q, opts, correct in qs:
        order = list(range(len(opts)))
        random.shuffle(order)
        out.append((q, [opts[i] for i in order], order.index(correct)))
    return out


def _start():
    S = st.session_state
    S.quiz_questions = _prepare(S.get("quiz_nq", 10))
    S.quiz_limit = QUIZ_SPEEDS.get(S.get("quiz_speed"), 20)
    S.quiz_index, S.quiz_score, S.quiz_correct = 0, 0, 0
    S.quiz_combo, S.quiz_max_combo = 0, 0
    S.quiz_active, S.quiz_answered = True, False
    S.quiz_qstart_idx, S.quiz_last, S.quiz_summary = -1, None, None
    S.quiz_badges_start = list(S.badges)
    S.quiz_run += 1


def _answer(idx, result, elapsed):
    S = st.session_state
    q, opts, correct = S.quiz_questions[idx]
    S.quiz_answered = True
    store.touch_streak()
    last = {"result": result, "gained": 0, "base": 0, "speed": 0, "combo_b": 0,
            "elapsed": elapsed, "answer": opts[correct]}
    if result == "ok":
        S.quiz_combo += 1
        S.quiz_correct += 1
        S.quiz_max_combo = max(S.quiz_max_combo, S.quiz_combo)
        last["base"] = BASE
        last["speed"] = SPEED_BONUS if elapsed <= S.quiz_limit / 2 else 0
        last["combo_b"] = min((S.quiz_combo - 1) * COMBO_STEP, COMBO_MAX)
        last["gained"] = last["base"] + last["speed"] + last["combo_b"]
        S.quiz_score += last["gained"]
        store.add_points(last["gained"])
        S.best_combo = max(S.best_combo, S.quiz_combo)
        if S.quiz_combo >= 3:
            store.emit("combo", S.quiz_combo)
        if S.quiz_combo >= 5:
            store.award("kombo5")
        if S.quiz_combo >= 10:
            store.award("kombo10")
        if elapsed <= 3:
            store.award("kilat")
    else:
        S.quiz_combo = 0
    last["combo"] = S.quiz_combo
    S.quiz_last = last


def _check(idx):
    S = st.session_state
    if S.quiz_answered or S.quiz_index != idx:
        return
    choice = S.get(_ckey(idx))
    if choice is None:
        return
    elapsed = time.time() - S.quiz_qstart
    _, opts, correct = S.quiz_questions[idx]
    if elapsed > S.quiz_limit + GRACE:
        _answer(idx, "timeout", elapsed)
    else:
        _answer(idx, "ok" if opts.index(choice) == correct else "bad", elapsed)


def _timeout(idx):
    S = st.session_state
    if S.quiz_active and not S.quiz_answered and S.quiz_index == idx:
        _answer(idx, "timeout", time.time() - S.quiz_qstart)


def _next(idx):
    S = st.session_state
    if S.quiz_index != idx:
        return
    S.quiz_index += 1
    S.quiz_answered, S.quiz_last = False, None
    if S.quiz_index >= len(S.quiz_questions):
        _complete()


def _complete():
    S = st.session_state
    total = len(S.quiz_questions)
    correct = S.quiz_correct
    pct = round(100 * correct / total)
    S.quiz_done += 1
    S.best_pct = max(S.best_pct, pct)
    store.award("pemula")
    if S.quiz_done >= 5:
        store.award("maestro")
    if correct == total:
        store.award("sempurna")
    store.log_activity("Kuis & Poin", f"Selesai: {correct}/{total} benar, skor {S.quiz_score}, kombo terbaik {S.quiz_max_combo}")
    S.quiz_summary = {"score": S.quiz_score, "correct": correct, "total": total, "pct": pct,
                      "combo": S.quiz_max_combo, "balloons": correct >= max(1, total // 2),
                      "new": [b for b in S.badges if b not in S.get("quiz_badges_start", [])]}
    S.quiz_active = False
    S.quiz_questions = None


def _again():
    st.session_state.quiz_summary = None


# ---------- tampilan ----------
def _render_start():
    st.write(f"Jawab sebelum waktu habis. Benar **{BASE} poin**, cepat **+{SPEED_BONUS}**, "
             f"dan tiap jawaban benar beruntun menambah bonus kombo **+{COMBO_STEP}** (maksimal +{COMBO_MAX}).")
    c1, c2 = st.columns(2)
    c1.radio("Jumlah soal", [10, 20], horizontal=True, key="quiz_nq", format_func=lambda v: f"{v} soal")
    c2.radio("Kecepatan", list(QUIZ_SPEEDS), index=1, horizontal=True, key="quiz_speed")
    st.button("🚀 Mulai kuis baru", type="primary", on_click=_start)


def _render_question():
    S = st.session_state
    idx, qs, limit = S.quiz_index, S.quiz_questions, S.quiz_limit
    q, opts, _ = qs[idx]
    if not S.quiz_answered and S.quiz_qstart_idx != idx:
        S.quiz_qstart, S.quiz_qstart_idx = time.time(), idx
    chips = [(f"Soal {idx + 1} / {len(qs)}", ""), (f"⭐ {S.quiz_score}", "")]
    if S.quiz_combo >= 2:
        chips.append((f"🔥 Kombo x{S.quiz_combo}", "hot"))
    fx.chips(chips)
    st.progress(idx / len(qs))
    st.markdown(f"### {q}")
    if not S.quiz_answered:
        left = max(0.0, limit - (time.time() - S.quiz_qstart))
        fx.qtimer(f"{S.quiz_run}-{idx}", left, limit)
        choice = st.radio("Pilih jawaban", opts, index=None, key=_ckey(idx))
        st.button("Periksa jawaban", key=f"check_{idx}", type="primary", disabled=choice is None,
                  on_click=_check, args=(idx,))
        st.button("Waktu habis", key="quiz_timeout", on_click=_timeout, args=(idx,))
        return
    last = S.quiz_last
    if last["result"] == "ok":
        parts = [f"dasar +{last['base']}"]
        if last["speed"]:
            parts.append(f"cepat +{last['speed']}")
        if last["combo_b"]:
            parts.append(f"kombo +{last['combo_b']}")
        fx.big_result("Jawaban benar", f"+{last['gained']} poin", stamp="BENAR!", kind="good", note=" · ".join(parts))
    elif last["result"] == "bad":
        fx.big_result("Belum tepat", last["answer"], stamp="SALAH", kind="bad", note="Itu jawaban yang benar. Kombo kembali ke 0.")
    else:
        fx.big_result("Waktu habis", last["answer"], stamp="TERLAMBAT", kind="warn", note="Itu jawaban yang benar. Kombo kembali ke 0.")
    final = idx + 1 >= len(qs)
    st.button("Lihat hasil" if final else "Pertanyaan berikutnya", key=f"next_{idx}", type="primary",
              on_click=_next, args=(idx,))


def _render_summary():
    S = st.session_state
    r = S.quiz_summary
    if r.get("balloons"):
        r["balloons"] = False
        st.balloons()
    fx.big_result("Skor kuis", r["score"], suffix=" poin", stamp="SELESAI",
                  kind="good" if r["pct"] >= 50 else "warn",
                  note=f"{r['correct']} dari {r['total']} benar ({r['pct']}%) · kombo terbaik {r['combo']}")
    if r["new"]:
        names = ", ".join(f"{BADGES[b][0]} {BADGES[b][1]}" for b in r["new"] if b in BADGES)
        st.success(f"Lencana baru: {names}")
    st.button("Main lagi", type="primary", on_click=_again)


def page_kuis():
    page_title("🧠 Kuis & Poin")
    S = st.session_state
    info = store.level_info(S.points)
    fx.level_card(info, S.points, store.streak_now())
    tab_play, tab_badge = st.tabs(["Main", "Lencana & rekor"])
    with tab_play:
        if S.quiz_active and S.quiz_questions:
            _render_question()
        elif S.quiz_summary:
            _render_summary()
        else:
            _render_start()
    with tab_badge:
        a, b, c = st.columns(3)
        a.metric("Kuis selesai", S.quiz_done)
        b.metric("Kombo terbaik", S.best_combo)
        c.metric("Akurasi terbaik", f"{S.best_pct}%")
        st.caption(f"Streak terbaik: {S.streak['best']} hari. Streak bertambah bila kamu latihan di hari yang berurutan "
                   "(menurut waktu WIB).")
        fx.badge_grid(BADGES, S.badges)


# ---------- tantangan harian ----------
def _daily_answer():
    S = st.session_state
    q, opts, correct = daily_question(store.now_wib().date())
    choice = S.get(f"daily_choice_{store.today_str()}")
    if choice is None or S.daily["done"]:
        return
    ok = opts.index(choice) == correct
    S.daily = {"date": store.today_str(), "done": True, "ok": ok}
    store.touch_streak()
    store.award("harian")
    S.daily_count += 1
    if ok:
        store.add_points(DAILY_POINTS)
    store.log_activity("Tantangan harian", "Benar" if ok else "Belum tepat")


def daily_card():
    S = st.session_state
    today = store.today_str()
    if S.daily["date"] != today:
        S.daily = {"date": today, "done": False, "ok": False}
    q, opts, correct = daily_question(store.now_wib().date())
    with st.container(border=True):
        st.markdown(f"**🎯 Tantangan hari ini** · +{DAILY_POINTS} poin bila benar")
        if S.daily["done"]:
            if S.daily["ok"]:
                st.success(f"Selesai! Jawabanmu benar: {opts[correct]}. Sampai jumpa besok.")
            else:
                st.info(f"Belum tepat. Jawabannya: {opts[correct]}. Coba lagi besok ya.")
            return
        st.write(q)
        choice = st.radio("Jawabanmu", opts, index=None, key=f"daily_choice_{today}", label_visibility="collapsed")
        st.button("Jawab", key="daily_go", type="primary", disabled=choice is None, on_click=_daily_answer)
