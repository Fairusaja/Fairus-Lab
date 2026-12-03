"""Game: Hitung Kilat, Tebak Angka, Roda Keputusan."""
import json
import random
import time

import streamlit as st
import streamlit.components.v1 as components

import fx
import store
import ui
from fx import big_result, page_title

LEVELS = {"Mudah": 12, "Sedang": 10, "Sulit": 15}   # detik per soal
N_Q = 10


# ======================= logika murni =======================
def make_question(level, rng):
    """(teks soal, jawaban bulat). Semua jawaban bilangan bulat."""
    if level == "Mudah":
        a, b = rng.randint(2, 20), rng.randint(2, 20)
        if rng.random() < 0.5:
            return f"{a} + {b}", a + b
        a, b = max(a, b), min(a, b)
        return f"{a} − {b}", a - b
    if level == "Sedang":
        k = rng.choice(["+", "−", "×"])
        if k == "×":
            a, b = rng.randint(2, 12), rng.randint(2, 12)
            return f"{a} × {b}", a * b
        a, b = rng.randint(20, 99), rng.randint(20, 99)
        if k == "+":
            return f"{a} + {b}", a + b
        a, b = max(a, b), min(a, b)
        return f"{a} − {b}", a - b
    k = rng.choice(["×", "÷", "+", "−"])
    if k == "×":
        a, b = rng.randint(11, 25), rng.randint(3, 12)
        return f"{a} × {b}", a * b
    if k == "÷":
        b, q = rng.randint(3, 12), rng.randint(5, 30)
        return f"{b * q} ÷ {b}", q
    a, b = rng.randint(100, 999), rng.randint(100, 999)
    if k == "+":
        return f"{a} + {b}", a + b
    a, b = max(a, b), min(a, b)
    return f"{a} − {b}", a - b


def kilat_points(elapsed, limit, combo):
    """(total, dasar, cepat, kombo)."""
    base = 5
    speed = 3 if elapsed <= limit / 2 else 0
    bonus = min(max(combo - 1, 0), 5)
    return base + speed + bonus, base, speed, bonus


def parse_int(text):
    t = text.strip().replace(" ", "").replace("−", "-")
    if not t or not t.lstrip("-").isdigit() or len(t) > 12:
        raise ValueError("Isi dengan angka bulat.")
    return int(t)


def guess_hint(guess, secret):
    return "pas" if guess == secret else ("terlalu kecil" if guess < secret else "terlalu besar")


# ======================= Hitung Kilat =======================
def _kl_start():
    S = st.session_state
    rng = random.Random()
    level = S.get("kl_level", "Sedang")
    S.kl = {"active": True, "done": False, "level": level, "limit": LEVELS[level], "idx": 0, "score": 0, "correct": 0, "combo": 0, "maxc": 0,
            "qs": [make_question(level, rng) for _ in range(N_Q)], "qstart": 0.0, "qidx": -1, "answered": False, "last": None, "warn": "",
            "run": int(time.time() * 1000) % 10 ** 9}


def _kl_finish_answer(idx, result, elapsed):
    S = st.session_state
    kl = S.kl
    kl["answered"] = True
    kl["warn"] = ""
    store.touch_streak()
    last = {"result": result, "pts": 0, "ans": kl["qs"][idx][1], "parts": ""}
    if result == "ok":
        kl["combo"] += 1
        kl["correct"] += 1
        kl["maxc"] = max(kl["maxc"], kl["combo"])
        total, base, speed, bonus = kilat_points(elapsed, kl["limit"], kl["combo"])
        kl["score"] += total
        store.add_points(total)
        last["pts"] = total
        last["parts"] = f"dasar +{base}" + (f" · cepat +{speed}" if speed else "") + (f" · kombo +{bonus}" if bonus else "")
        if kl["combo"] >= 3:
            store.emit("combo", kl["combo"])
    else:
        kl["combo"] = 0
    kl["last"] = last


def _kl_answer(idx):
    S = st.session_state
    kl = S.get("kl")
    if not kl or not kl["active"] or kl["answered"] or kl["idx"] != idx:
        return
    try:
        val = parse_int(S.get(f"kl_ans_{kl['run']}_{idx}", ""))
    except ValueError as e:
        kl["warn"] = str(e)
        return
    elapsed = time.time() - kl["qstart"]
    if elapsed > kl["limit"] + 3:
        _kl_finish_answer(idx, "timeout", elapsed)
    else:
        _kl_finish_answer(idx, "ok" if val == kl["qs"][idx][1] else "bad", elapsed)


def _kl_timeout(idx):
    kl = st.session_state.get("kl")
    if kl and kl["active"] and not kl["answered"] and kl["idx"] == idx:
        _kl_finish_answer(idx, "timeout", time.time() - kl["qstart"])


def _kl_next(idx):
    S = st.session_state
    kl = S.kl
    if kl["idx"] != idx:
        return
    kl["idx"] += 1
    kl["answered"], kl["last"] = False, None
    if kl["idx"] >= N_Q:
        kl["active"], kl["done"] = False, True
        S.best_fast = max(S.best_fast, kl["score"])
        store.log_activity("Hitung Kilat", f"{kl['level']}: {kl['correct']}/{N_Q} benar, skor {kl['score']}, kombo terbaik {kl['maxc']}")


def _kl_reset():
    st.session_state.kl = None


def page_kilat():
    page_title("🏁 Hitung Kilat")
    S = st.session_state
    kl = S.get("kl")
    if not kl:
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("kl_start"):
            st.markdown("Jawab 10 soal hitung secepat mungkin. Benar dapat **5 poin**, cepat **+3**, dan jawaban benar beruntun menambah bonus kombo.")
            S.kl_level = ui.seg("Tingkat", list(LEVELS), "kl_lv", default=S.get("kl_level", "Sedang"))
            st.caption(f"Waktu per soal: {LEVELS[S.kl_level]} detik")
            st.button("🚀 Mulai", type="primary", on_click=_kl_start, key="kl_go")
        with right:
            ui.kv([("Rekor skor", S.best_fast), ("Total poinmu", S.points)])
        return
    if kl["done"]:
        big_result("Skor akhir", kl["score"], suffix=" poin", stamp="SELESAI", kind="good" if kl["correct"] >= 6 else "warn",
                   note=f"{kl['correct']} dari {N_Q} benar · kombo terbaik {kl['maxc']} · tingkat {kl['level']}")
        if kl["score"] and kl["score"] >= S.best_fast:
            st.success("Rekor barumu!")
        st.button("Main lagi", type="primary", on_click=_kl_reset, key="kl_again")
        return
    idx, limit = kl["idx"], kl["limit"]
    if not kl["answered"] and kl["qidx"] != idx:
        kl["qstart"], kl["qidx"] = time.time(), idx
    chips = [(f"Soal {idx + 1} / {N_Q}", ""), (f"⭐ {kl['score']}", "")]
    if kl["combo"] >= 2:
        chips.append((f"🔥 Kombo x{kl['combo']}", "hot"))
    fx.chips(chips)
    text, ans = kl["qs"][idx]
    big_result("Hitung", f"{text} = ?", stamp=kl["level"].upper(), long=True)
    if not kl["answered"]:
        fx.qtimer(f"kl{kl['run']}-{idx}", max(0.0, limit - (time.time() - kl["qstart"])), limit)
        with st.form(f"kl_form_{idx}", clear_on_submit=True):
            st.text_input("Jawabanmu", key=f"kl_ans_{kl['run']}_{idx}", placeholder="Ketik angka lalu Enter", max_chars=12)
            st.form_submit_button("Jawab", type="primary", on_click=_kl_answer, args=(idx,))
        if kl["warn"]:
            st.warning(kl["warn"])
        st.button("Waktu habis", key="quiz_timeout", on_click=_kl_timeout, args=(idx,))
        return
    last = kl["last"]
    if last["result"] == "ok":
        big_result("Benar", f"+{last['pts']} poin", stamp="BENAR!", kind="good", note=last["parts"])
    elif last["result"] == "bad":
        big_result("Belum tepat", str(last["ans"]), stamp="SALAH", kind="bad", note="Itu jawaban yang benar. Kombo kembali ke 0.")
    else:
        big_result("Waktu habis", str(last["ans"]), stamp="TERLAMBAT", kind="warn", note="Itu jawaban yang benar. Kombo kembali ke 0.")
    st.button("Lihat hasil" if idx + 1 >= N_Q else "Soal berikutnya", key=f"kl_next_{idx}", type="primary", on_click=_kl_next, args=(idx,))


# ======================= Tebak Angka =======================
def _tg_new():
    S = st.session_state
    hi = {"1 – 50": 50, "1 – 100": 100, "1 – 1000": 1000}[S.get("tg_range", "1 – 100")]
    S.tg = {"secret": random.randint(1, hi), "max": hi, "guesses": [], "won": False, "paid": False}


def _tg_guess():
    S = st.session_state
    tg = S.get("tg")
    if not tg or tg["won"]:
        return
    g = int(S.get("tg_in", 0))
    if g < 1 or g > tg["max"]:
        return
    tg["guesses"].append(g)
    if g == tg["secret"]:
        tg["won"] = True
        pts = max(3, 12 - len(tg["guesses"]))
        store.add_points(pts)
        store.touch_streak()
        tg["pts"] = pts
        store.log_activity("Tebak Angka", f"Benar dalam {len(tg['guesses'])} tebakan (1-{tg['max']})")


def page_tebak():
    page_title("🔮 Tebak Angka")
    S = st.session_state
    tg = S.get("tg")
    if not tg:
        with ui.panel("tg_start"):
            st.markdown("Aku memikirkan satu angka rahasia. Tebak, dan aku beri petunjuk lebih besar atau lebih kecil. Makin sedikit tebakan, makin banyak poin.")
            ui.seg("Rentang", ["1 – 50", "1 – 100", "1 – 1000"], "tg_range", default="1 – 100")
            st.button("🔮 Mulai", type="primary", on_click=_tg_new, key="tg_go")
        return
    lo, hi = 1, tg["max"]
    for g in tg["guesses"]:
        if g < tg["secret"]:
            lo = max(lo, g + 1)
        elif g > tg["secret"]:
            hi = min(hi, g - 1)
    if tg["won"]:
        big_result("Tebakanmu benar!", str(tg["secret"]), stamp="BENAR!", kind="good", note=f"{len(tg['guesses'])} tebakan · +{tg.get('pts', 0)} poin")
        st.button("Main lagi", type="primary", on_click=_tg_new, key="tg_again")
        st.button("Ganti rentang", on_click=lambda: S.__setitem__("tg", None), key="tg_change")
    else:
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("tg_play"):
            st.number_input(f"Tebakanmu ({lo} – {hi})", min_value=1, max_value=tg["max"], value=min(max(lo, 1), hi) if hi >= lo else 1, step=1, key=f"tg_in")
            st.button("Tebak", type="primary", on_click=_tg_guess, key="tg_btn")
        with right:
            if tg["guesses"]:
                last = tg["guesses"][-1]
                big_result(f"Tebakan ke-{len(tg['guesses'])}: {last}", guess_hint(last, tg["secret"]).capitalize(), stamp="PETUNJUK", kind="warn", long=True)
            ui.kv([("Angka ada di antara", f"{lo} dan {hi}"), ("Jumlah tebakan", len(tg["guesses"]))])
            ui.callout("Tips: tebak angka tengah rentang. Dengan cara ini angka 1 sampai 100 selalu bisa ketemu dalam 7 tebakan.", "🎯")
    if tg["guesses"]:
        st.caption("Tebakanmu: " + ", ".join(str(g) for g in tg["guesses"]))


# ======================= Roda Keputusan =======================
_WHEEL = """
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600..800&display=swap" rel="stylesheet">
<style>:root{--fg:#0F1B3D;--muted:#55627F}*{box-sizing:border-box}body{margin:0;text-align:center;font-family:'Sora',system-ui,sans-serif;color:var(--fg);background:transparent}
canvas{display:block;margin:6px auto 10px;max-width:100%}
button{font:700 15px 'Sora',sans-serif;border:0;border-radius:14px;padding:12px 28px;background:linear-gradient(135deg,#3B82F6,#8B5CF6);color:#fff;cursor:pointer;box-shadow:0 12px 28px -10px rgba(99,102,241,.8)}
button:disabled{opacity:.6;cursor:default}button:focus-visible{outline:3px solid #A78BFA;outline-offset:3px}
#res{font:800 1.5rem 'Sora',sans-serif;margin:14px 8px 4px;min-height:2.2rem;word-break:break-word}</style>
<canvas id="w" aria-label="Roda keputusan"></canvas><button id="go">Putar roda</button><div id="res" role="status" aria-live="polite"></div>
<script>
var OPTS=__OPTS__,COL=['#6366F1','#EC4899','#F59E0B','#10B981','#06B6D4','#8B5CF6','#EF4444','#84CC16'];
function syncTheme(){try{var rs=parent.getComputedStyle(parent.document.documentElement);['--fg','--muted'].forEach(function(k){var v=rs.getPropertyValue(k).trim();if(v)document.documentElement.style.setProperty(k,v)})}catch(e){}}
syncTheme();try{new MutationObserver(syncTheme).observe(parent.document.documentElement,{attributes:true,attributeFilter:['data-fxbg']})}catch(e){}
var cv=document.getElementById('w'),cx=cv.getContext('2d'),rot=0,spin=false,W=300,TAU=Math.PI*2,n=OPTS.length,seg=TAU/n;
function size(){W=Math.max(220,Math.min(document.body.clientWidth-16,400));var d=Math.min(window.devicePixelRatio||1,2);cv.style.width=W+'px';cv.style.height=W+'px';cv.width=W*d;cv.height=W*d;cx.setTransform(d,0,0,d,0,0);draw()}
function draw(){var R=W/2-10;cx.clearRect(0,0,W,W);cx.save();cx.translate(W/2,W/2+4);cx.rotate(rot);
for(var i=0;i<n;i++){cx.beginPath();cx.moveTo(0,0);cx.arc(0,0,R,i*seg,(i+1)*seg);cx.closePath();cx.fillStyle=COL[i%COL.length];cx.fill();cx.strokeStyle='rgba(255,255,255,.55)';cx.lineWidth=2;cx.stroke();
cx.save();cx.rotate(i*seg+seg/2);cx.textAlign='right';cx.fillStyle='#fff';cx.font='700 '+Math.max(11,Math.min(20,Math.round(R/ (n>10?9:7))))+'px Sora,sans-serif';var t=OPTS[i];if(t.length>16)t=t.slice(0,15)+'…';cx.fillText(t,R-14,5);cx.restore()}
cx.beginPath();cx.arc(0,0,22,0,TAU);cx.fillStyle='#fff';cx.fill();cx.restore();
cx.beginPath();cx.moveTo(W/2-12,2);cx.lineTo(W/2+12,2);cx.lineTo(W/2,30);cx.closePath();cx.fillStyle='#0F1B3D';cx.fill();cx.strokeStyle='#fff';cx.lineWidth=2;cx.stroke()}
function idxAt(){var a=(((-Math.PI/2-rot)%TAU)+TAU)%TAU;return Math.floor(a/seg)%n}
function tick(){try{parent.__fxPlay&&parent.__fxPlay('tick')}catch(e){}}
document.getElementById('go').onclick=function(){if(spin)return;spin=true;this.disabled=true;document.getElementById('res').textContent='';
var start=rot,total=(5+Math.random()*3)*TAU+Math.random()*TAU,t0=performance.now(),dur=4300,last=idxAt(),self=this;
(function f(t){var k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);rot=start+total*e;draw();var i=idxAt();if(i!==last){last=i;tick()}
if(k<1)requestAnimationFrame(f);else{spin=false;self.disabled=false;document.getElementById('res').textContent='🎉 '+OPTS[idxAt()];try{parent.__fxPlay&&parent.__fxPlay('ok')}catch(e){}}})(t0)};
window.addEventListener('resize',size);size();
</script>
"""


def parse_options(text, limit=24):
    out = []
    for line in text.splitlines():
        t = line.strip()[:40]
        if t:
            out.append(t)
    return out[:limit]


def page_roda():
    page_title("🌀 Roda Keputusan")
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("wh_in"):
        ui.presets("wh", [("Makan apa?", {"wh_txt": "Nasi goreng\nMie ayam\nSate\nBakso\nGado-gado"}), ("Siapa yang piket?", {"wh_txt": "Ani\nBudi\nCitra\nDewi"}),
                          ("Ya atau tidak", {"wh_txt": "Ya\nTidak"})])
        txt = st.text_area("Pilihan (satu per baris, maksimal 24)", value="Nasi goreng\nMie ayam\nSate\nBakso\nGado-gado", key="wh_txt", height=180, max_chars=1500)
    opts = parse_options(txt)
    with right:
        if len(opts) < 2:
            st.info("Isi minimal dua pilihan.")
        else:
            components.html(_WHEEL.replace("__OPTS__", json.dumps(opts, ensure_ascii=False).replace("</", "<\\/")), height=520)
