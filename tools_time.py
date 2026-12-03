"""Waktu & rencana: umur, hitung mundur, zona waktu, stopwatch, kalkulator tanggal."""
import time
from datetime import date, datetime, timedelta, timezone

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from dateutil.relativedelta import relativedelta

import fx
import store
import ui
from fx import big_result, page_title

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]


# ======================= logika murni =======================
def age_parts(birth, today):
    rd = relativedelta(today, birth)
    return rd.years, rd.months, rd.days


def next_birthday(birth, today):
    """Tanggal ulang tahun berikutnya (hari ini dihitung). Lahir 29 Feb dirayakan 28 Feb di tahun biasa, sama dengan hitung umur."""
    for year in (today.year, today.year + 1):
        try:
            d = date(year, birth.month, birth.day)
        except ValueError:
            d = date(year, 2, 28)
        if d >= today:
            return d
    return date(today.year + 1, birth.month, birth.day)


_ZODIAC = [((1, 20), "Capricorn ♑"), ((2, 19), "Aquarius ♒"), ((3, 21), "Pisces ♓"), ((4, 20), "Aries ♈"), ((5, 21), "Taurus ♉"),
           ((6, 21), "Gemini ♊"), ((7, 23), "Cancer ♋"), ((8, 23), "Leo ♌"), ((9, 23), "Virgo ♍"), ((10, 23), "Libra ♎"),
           ((11, 22), "Scorpio ♏"), ((12, 22), "Sagitarius ♐")]


def zodiac(d):
    md = (d.month, d.day)
    for cut, name in _ZODIAC:
        if md < cut:
            return name
    return "Capricorn ♑"


def shio(year):
    return ["Monyet", "Ayam", "Anjing", "Babi", "Tikus", "Kerbau", "Macan", "Kelinci", "Naga", "Ular", "Kuda", "Kambing"][year % 12]


def generation(year):
    if year <= 1964:
        return "Baby Boomer"
    if year <= 1980:
        return "Generasi X"
    if year <= 1996:
        return "Milenial"
    if year <= 2012:
        return "Generasi Z"
    return "Generasi Alpha"


def workdays(start, end, holidays=()):
    """Jumlah hari kerja (Senin-Jumat) dari start sampai sebelum end. Negatif bila end sebelum start."""
    sign = 1
    if end < start:
        start, end, sign = end, start, -1
    hol = set(holidays)
    n, d = 0, start
    while d < end:
        if d.weekday() < 5 and d not in hol:
            n += 1
        d += timedelta(days=1)
    return sign * n


def add_workdays(start, n, holidays=()):
    hol, d, step = set(holidays), start, (1 if n >= 0 else -1)
    left = abs(n)
    while left:
        d += timedelta(days=step)
        if d.weekday() < 5 and d not in hol:
            left -= 1
    return d


ZONES = [("WIB (Jakarta)", "Asia/Jakarta", 7), ("WITA (Makassar)", "Asia/Makassar", 8), ("WIT (Jayapura)", "Asia/Jayapura", 9), ("UTC", "UTC", 0),
         ("Singapura", "Asia/Singapore", 8), ("Tokyo", "Asia/Tokyo", 9), ("Seoul", "Asia/Seoul", 9), ("Dubai", "Asia/Dubai", 4),
         ("Mekkah / Riyadh", "Asia/Riyadh", 3), ("London", "Europe/London", 0), ("Paris", "Europe/Paris", 1),
         ("New York", "America/New_York", -5), ("Los Angeles", "America/Los_Angeles", -8), ("Sydney", "Australia/Sydney", 10)]
ZONE_NAMES = [z[0] for z in ZONES]


def _tz(label):
    for lab, iana, off in ZONES:
        if lab == label:
            if ZoneInfo is not None:
                try:
                    return ZoneInfo(iana)
                except Exception:  # noqa: BLE001  (data zona waktu tidak ada di sistem)
                    pass
            return timezone(timedelta(hours=off))
    raise ValueError("Zona waktu tidak dikenal.")


def convert_time(naive, from_label, to_labels):
    """Ubah jam dari satu zona ke banyak zona. Mengembalikan [(label, datetime, selisih_hari)]."""
    src = naive.replace(tzinfo=_tz(from_label))
    out = []
    for lab in to_labels:
        t = src.astimezone(_tz(lab))
        out.append((lab, t, (t.date() - src.date()).days))
    return out


def days_label(target, today):
    n = (target - today).days
    if n == 0:
        return "Hari ini!"
    return f"{n} hari lagi" if n > 0 else f"Sudah lewat {-n} hari"


# ======================= tampilan =======================
def _fmt_date(d):
    return f"{HARI[d.weekday()]}, {d.day} {BULAN[d.month - 1]} {d.year}"


def page_umur():
    page_title("🎂 Umur & Ulang Tahun")
    today = store.now_wib().date()
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("um_in"):
        birth = st.date_input("Tanggal lahir", value=date(2005, 6, 15), min_value=date(1900, 1, 1), max_value=today, key="um_birth")
        st.caption("Tanggal tidak dikirim ke mana pun. Semua dihitung di browser dan server sesaat.")
    y, m, d = age_parts(birth, today)
    nb = next_birthday(birth, today)
    with right:
        big_result("Umurmu", f"{y} tahun {m} bulan {d} hari", stamp="UMUR", long=True)
    ui.kv([("Total hari hidup", f"{(today - birth).days:,}"), ("Lahir pada hari", HARI[birth.weekday()]),
           ("Ulang tahun berikutnya", f"{_fmt_date(nb)} ({days_label(nb, today)})"),
           ("Ulang tahun ke", nb.year - birth.year), ("Zodiak", zodiac(birth)), ("Shio (perkiraan)", shio(birth.year)),
           ("Generasi", generation(birth.year))])
    st.caption("Shio dihitung dari tahun Masehi. Tahun baru Imlek bisa jatuh setelah 1 Januari, jadi hasilnya perkiraan.")


def _ev_add():
    S = st.session_state
    name = S.get("ev_name", "").strip()[:60]
    d = S.get("ev_date")
    if name and isinstance(d, date) and len(S.events) < 30:
        S.events.append({"id": int(time.time() * 1000) % 10 ** 9, "name": name, "date": d.strftime("%Y-%m-%d")})
    S.ev_name = ""


def _ev_del(eid):
    st.session_state.events = [e for e in st.session_state.events if e["id"] != eid]


def page_mundur():
    page_title("⏳ Hitung Mundur")
    S = st.session_state
    today = store.now_wib().date()
    with ui.panel("ev_add"):
        c1, c2, c3 = st.columns([3, 2, 1])
        c1.text_input("Nama acara", key="ev_name", placeholder="Contoh: Ujian akhir", label_visibility="collapsed", max_chars=60)
        c2.date_input("Tanggal", value=today + timedelta(days=30), key="ev_date", label_visibility="collapsed")
        c3.button("Tambah", on_click=_ev_add, key="ev_btn", use_container_width=True)
    if not S.events:
        ui.callout("Belum ada acara. Tambahkan ujian, liburan, atau ulang tahun temanmu. Disimpan di browser ini.", "🗓️")
        return
    for e in sorted(S.events, key=lambda x: x["date"]):
        d = datetime.strptime(e["date"], "%Y-%m-%d").date()
        n = (d - today).days
        with ui.panel(f"ev_{e['id']}"):
            a, b = st.columns([4, 1])
            a.markdown(f"**{e['name']}**  \n{_fmt_date(d)}")
            b.button("Hapus", key=f"ev_del_{e['id']}", on_click=_ev_del, args=(e["id"],))
            big_result(days_label(d, today), str(abs(n)) if n else "0", suffix=" hari", stamp="HARI INI" if n == 0 else ("LEWAT" if n < 0 else "MENUNGGU"),
                       kind="warn" if n < 0 else ("good" if n == 0 else ""))


def page_zona():
    page_title("🌐 Zona Waktu")
    now = store.now_wib()
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("zn_in"):
        src = st.selectbox("Dari zona", ZONE_NAMES, key="zn_src")
        c1, c2 = st.columns(2)
        d = c1.date_input("Tanggal", value=now.date(), key="zn_d")
        t = c2.time_input("Jam", value=now.time().replace(second=0, microsecond=0), key="zn_t", step=300)
        dest = st.multiselect("Ke zona", ZONE_NAMES, default=["WIB (Jakarta)", "WITA (Makassar)", "WIT (Jayapura)", "London", "New York", "Tokyo"], key="zn_dest")
    with right:
        rows = [{"Zona": lab, "Jam": tt.strftime("%H:%M"), "Tanggal": f"{tt.day} {BULAN[tt.month - 1][:3]}" + (" (+1)" if dd > 0 else " (−1)" if dd < 0 else "")}
                for lab, tt, dd in convert_time(datetime.combine(d, t), src, dest or [])]
        if rows:
            st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
        if ZoneInfo is None:
            st.caption("Data zona waktu tidak tersedia, jam musim panas tidak dihitung.")


_STOPWATCH = """
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@600..800&family=Plus+Jakarta+Sans:wght@500..700&display=swap" rel="stylesheet">
<style>
:root{--fg:#0F1B3D;--surface:rgba(255,255,255,.7);--bd:rgba(80,70,170,.2);--acc:#0D9488;--muted:#55627F}
*{box-sizing:border-box}body{margin:0;font-family:'Plus Jakarta Sans',system-ui,sans-serif;color:var(--fg);text-align:center;background:transparent}
.tabs{display:inline-flex;gap:4px;padding:4px;border:1px solid var(--bd);border-radius:14px;background:var(--surface);margin:6px 0 14px}
button{font:700 14px 'Plus Jakarta Sans',sans-serif;border:1px solid var(--bd);border-radius:12px;padding:9px 16px;background:var(--surface);color:var(--fg);cursor:pointer}
button:hover{filter:brightness(1.08)}button:focus-visible,input:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.tabs button{border:0;background:transparent}.tabs .on{background:var(--acc);color:#fff}
.go{background:var(--acc);color:#fff;border-color:transparent}
.big{font:800 clamp(2.6rem,12vw,4.2rem) 'Sora',sans-serif;letter-spacing:-.03em;font-variant-numeric:tabular-nums;margin:6px 0 14px}
.ctl{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-bottom:12px}
ol{list-style:none;margin:8px auto 0;padding:0;max-width:340px;max-height:170px;overflow:auto;text-align:left}
li{display:flex;justify-content:space-between;padding:6px 10px;border-bottom:1px solid var(--bd);font-variant-numeric:tabular-nums;font-size:14px}
li span:first-child{color:var(--muted)}
.row{display:flex;gap:8px;justify-content:center;align-items:center;margin-bottom:10px}
input{width:84px;padding:9px;border-radius:12px;border:1px solid var(--bd);background:var(--surface);color:var(--fg);font:700 16px 'Plus Jakarta Sans',sans-serif;text-align:center}
[hidden]{display:none!important}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
<div class="tabs"><button class="on" data-t="sw">Stopwatch</button><button data-t="tm">Timer mundur</button></div>
<section id="sw"><div class="big" id="swt" role="timer">00:00.00</div>
<div class="ctl"><button class="go" id="swgo">Mulai</button><button id="swlap">Lap</button><button id="swrs">Reset</button></div><ol id="laps"></ol></section>
<section id="tm" hidden><div class="big" id="tmt" role="timer">05:00</div>
<div class="row"><input id="tmm" type="number" min="0" max="999" value="5" aria-label="Menit"> : <input id="tms" type="number" min="0" max="59" value="0" aria-label="Detik"></div>
<div class="ctl"><button data-p="60">1m</button><button data-p="300">5m</button><button data-p="600">10m</button><button data-p="1500">25m</button></div>
<div class="ctl"><button class="go" id="tmgo">Mulai</button><button id="tmrs">Reset</button></div></section>
<script>
function syncTheme(){try{var rs=parent.getComputedStyle(parent.document.documentElement);
['--fg','--surface','--bd','--acc','--muted'].forEach(function(k){var v=rs.getPropertyValue(k).trim();if(v)document.documentElement.style.setProperty(k,v)})}catch(e){}}
syncTheme();try{new MutationObserver(syncTheme).observe(parent.document.documentElement,{attributes:true,attributeFilter:['data-fxbg']})}catch(e){}
var $=function(i){return document.getElementById(i)};
document.querySelectorAll('.tabs button').forEach(function(b){b.onclick=function(){document.querySelectorAll('.tabs button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');$('sw').hidden=b.dataset.t!=='sw';$('tm').hidden=b.dataset.t!=='tm'}});
function p2(n){return('0'+n).slice(-2)}
function fmt(ms){var t=Math.floor(ms/10),cs=t%100,s=Math.floor(t/100)%60,m=Math.floor(t/6000);return p2(m)+':'+p2(s)+'.'+p2(cs)}
var swRun=false,swBase=0,swStart=0,swRaf=0,lastLap=0,laps=[];
function swTick(){if(!swRun)return;$('swt').textContent=fmt(swBase+performance.now()-swStart);swRaf=requestAnimationFrame(swTick)}
$('swgo').onclick=function(){if(swRun){swBase+=performance.now()-swStart;swRun=false;cancelAnimationFrame(swRaf);$('swgo').textContent='Lanjut';$('swt').textContent=fmt(swBase)}else{swStart=performance.now();swRun=true;$('swgo').textContent='Jeda';swTick()}};
$('swlap').onclick=function(){var cur=swRun?swBase+performance.now()-swStart:swBase;if(cur<=0)return;laps.push([cur,cur-lastLap]);lastLap=cur;var li=document.createElement('li');li.innerHTML='<span>Lap '+laps.length+'</span><span>+'+fmt(cur-(laps.length>1?laps[laps.length-2][0]:0))+'</span><b>'+fmt(cur)+'</b>';$('laps').prepend(li);try{parent.__fxPlay&&parent.__fxPlay('tick')}catch(e){}};
$('swrs').onclick=function(){swRun=false;cancelAnimationFrame(swRaf);swBase=0;lastLap=0;laps=[];$('swt').textContent='00:00.00';$('swgo').textContent='Mulai';$('laps').innerHTML=''};
var tmRun=false,tmEnd=0,tmLeft=300,tmIv=0;
function tmDraw(){var s=Math.ceil(tmLeft);$('tmt').textContent=p2(Math.floor(s/60))+':'+p2(s%60)}
function tmSet(){tmLeft=Math.max(0,(+$('tmm').value||0)*60+(+$('tms').value||0));tmDraw()}
function beep(){try{var AC=window.AudioContext||window.webkitAudioContext,a=new AC();[880,1046,1318].forEach(function(f,i){var o=a.createOscillator(),g=a.createGain(),t=a.currentTime+i*.2;o.frequency.value=f;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.25,t+.02);g.gain.exponentialRampToValueAtTime(.0001,t+.28);o.connect(g);g.connect(a.destination);o.start(t);o.stop(t+.3)})}catch(e){}}
function tmStop(){tmRun=false;clearInterval(tmIv);$('tmgo').textContent='Mulai'}
$('tmgo').onclick=function(){if(tmRun){tmStop();return}if(tmLeft<=0)tmSet();if(tmLeft<=0)return;tmEnd=Date.now()+tmLeft*1000;tmRun=true;$('tmgo').textContent='Jeda';tmIv=setInterval(function(){tmLeft=Math.max(0,(tmEnd-Date.now())/1000);tmDraw();if(tmLeft<=0){tmStop();beep()}},200)};
$('tmrs').onclick=function(){tmStop();tmSet()};
$('tmm').oninput=$('tms').oninput=function(){if(!tmRun)tmSet()};
document.querySelectorAll('[data-p]').forEach(function(b){b.onclick=function(){tmStop();var s=+b.dataset.p;$('tmm').value=Math.floor(s/60);$('tms').value=s%60;tmSet()}});
tmSet();
</script>
"""


def page_stopwatch():
    page_title("⏱️ Stopwatch & Timer")
    components.html(_STOPWATCH, height=470)
    st.caption("Berjalan selama halaman ini terbuka. Pindah halaman akan mengatur ulang.")


def page_tanggal():
    page_title("📅 Tanggal & Waktu")
    now = store.now_wib()
    tabs = st.tabs(["Sekarang", "Selisih", "Tambah/kurang", "Hari kerja"])
    with tabs[0]:
        big_result("Waktu sekarang (WIB)", now.strftime("%H:%M:%S"), stamp="WIB")
        ui.kv([("Tanggal", _fmt_date(now.date())), ("Hari ke", f"{now.timetuple().tm_yday} dari {366 if now.year % 4 == 0 and (now.year % 100 or now.year % 400 == 0) else 365}"),
               ("Minggu ke", now.isocalendar()[1])])
    with tabs[1]:
        c1, c2 = st.columns(2)
        a = c1.date_input("Tanggal awal", value=now.date(), key="tg_a")
        b = c2.date_input("Tanggal akhir", value=now.date() + timedelta(days=30), key="tg_b")
        lo, hi = (a, b) if a <= b else (b, a)
        y, m, d = age_parts(lo, hi)
        big_result("Selisih", str(abs((b - a).days)), suffix=" hari", stamp="SELISIH", note=f"{y} tahun {m} bulan {d} hari · {abs((b - a).days) // 7} minggu {abs((b - a).days) % 7} hari")
    with tabs[2]:
        c1, c2 = st.columns(2)
        start = c1.date_input("Mulai dari", value=now.date(), key="ad_s")
        n = c2.number_input("Tambah (+) atau kurang (−) hari", value=45, step=1, min_value=-36500, max_value=36500, key="ad_n")
        big_result("Hasilnya", _fmt_date(start + timedelta(days=int(n))), stamp="TANGGAL", long=True)
    with tabs[3]:
        c1, c2 = st.columns(2)
        a = c1.date_input("Dari", value=now.date(), key="wd_a")
        b = c2.date_input("Sampai (tidak termasuk)", value=now.date() + timedelta(days=30), key="wd_b")
        raw = st.text_input("Hari libur (opsional, format 2026-12-25, pisahkan koma)", key="wd_h", max_chars=300)
        hol = []
        for tok in raw.split(","):
            tok = tok.strip()
            if tok:
                try:
                    hol.append(datetime.strptime(tok, "%Y-%m-%d").date())
                except ValueError:
                    st.warning(f"Tanggal libur '{tok}' diabaikan (format salah).")
        big_result("Hari kerja", str(abs(workdays(a, b, hol))), suffix=" hari", stamp="KERJA", note="Senin sampai Jumat, tanpa hari libur nasional kecuali yang kamu isi")
