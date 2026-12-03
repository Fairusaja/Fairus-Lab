"""Kesehatan, perjalanan, dapur, dan rumah. Logika murni di atas, tampilan di bawah."""
import math
import time
from datetime import date, datetime, timedelta

import pandas as pd
import streamlit as st

import fx
import store
import ui
from fx import big_result, page_title


# ======================= logika murni =======================
def bmi_value(weight_kg, height_cm):
    h = height_cm / 100
    return weight_kg / (h * h)


def bmi_category(b, scheme="WHO"):
    """(label, jenis) dengan jenis 'good' / 'warn' / 'bad' untuk warna kartu hasil."""
    if scheme == "WHO":
        cuts = [(18.5, "Kurus", "warn"), (25, "Normal", "good"), (30, "Berat berlebih", "warn")]
        last = ("Obesitas", "bad")
    else:  # kategori Asia-Pasifik
        cuts = [(18.5, "Kurus", "warn"), (23, "Normal", "good"), (25, "Berisiko berlebih", "warn"), (30, "Obesitas I", "bad")]
        last = ("Obesitas II", "bad")
    for upper, label, kind in cuts:
        if b < upper:
            return label, kind
    return last


def ideal_range(height_cm, scheme="WHO"):
    h = (height_cm / 100) ** 2
    return 18.5 * h, (24.9 if scheme == "WHO" else 22.9) * h


def bmr_mifflin(weight, height_cm, age, male):
    return 10 * weight + 6.25 * height_cm - 5 * age + (5 if male else -161)


ACTIVITY = {"Duduk seharian": 1.2, "Olahraga ringan 1–3x/minggu": 1.375, "Olahraga sedang 3–5x/minggu": 1.55,
            "Aktif 6–7x/minggu": 1.725, "Sangat aktif / pekerja fisik": 1.9}
GOAL_DELTA = {"Turunkan": -400, "Jaga": 0, "Naikkan": 300}
MACRO_PRESETS = {"Seimbang (50/25/25)": (0.50, 0.25, 0.25), "Tinggi protein (40/30/30)": (0.40, 0.30, 0.30),
                 "Rendah karbo (25/35/40)": (0.25, 0.35, 0.40)}


def calorie_plan(weight, height_cm, age, male, activity_factor, goal):
    """BMR, TDEE, dan target kalori. Target tidak diturunkan di bawah BMR."""
    bmr = bmr_mifflin(weight, height_cm, age, male)
    tdee = bmr * activity_factor
    target = max(tdee + GOAL_DELTA[goal], bmr)
    return bmr, tdee, target


def macro_grams(target_kcal, carb_pct, protein_pct, fat_pct):
    return (target_kcal * carb_pct / 4, target_kcal * protein_pct / 4, target_kcal * fat_pct / 9)


def water_ml(weight_kg, exercise_min=0, hot=False):
    return weight_kg * 33 + exercise_min * 12 + (500 if hot else 0)


def _hhmm(dt):
    return dt.strftime("%H:%M")


def sleep_bedtimes(wake_h, wake_m, latency=15):
    """Jam tidur untuk 6, 5, dan 4 siklus (9, 7,5, dan 6 jam)."""
    base = datetime(2000, 1, 2, wake_h, wake_m)
    return [(c, _hhmm(base - timedelta(minutes=90 * c + latency))) for c in (6, 5, 4)]


def sleep_wakeups(bed_h, bed_m, latency=15):
    """Jam bangun untuk 4, 5, dan 6 siklus."""
    base = datetime(2000, 1, 1, bed_h, bed_m) + timedelta(minutes=latency)
    return [(c, _hhmm(base + timedelta(minutes=90 * c))) for c in (4, 5, 6)]


def habit_streak(days, today):
    """Hari beruntun yang selesai, berakhir hari ini (atau kemarin bila hari ini belum dicentang)."""
    have = set(days)
    d = today if today.strftime("%Y-%m-%d") in have else today - timedelta(days=1)
    n = 0
    while d.strftime("%Y-%m-%d") in have:
        n += 1
        d -= timedelta(days=1)
    return n


def trip_cost(distance_km, kmpl, price_per_l, round_trip=True, toll=0.0, parking=0.0, people=1):
    dist = distance_km * (2 if round_trip else 1)
    liters = dist / kmpl
    fuel = liters * price_per_l
    total = fuel + toll + parking
    return {"distance": dist, "liters": liters, "fuel": fuel, "total": total, "per_person": total / max(1, people)}


INGREDIENTS = {  # gram per 1 cup (240 ml), nilai perkiraan umum
    "Tepung terigu": 120, "Gula pasir": 200, "Gula halus": 120, "Mentega": 227, "Minyak goreng": 218,
    "Susu cair": 245, "Air": 240, "Madu": 340, "Garam halus": 288, "Beras": 185, "Cokelat bubuk": 85, "Maizena": 128,
}
VOL_ML = {"cup": 240, "sendok makan": 15, "sendok teh": 5, "ml": 1}


def to_grams(ingredient, amount, unit):
    return amount * VOL_ML[unit] * INGREDIENTS[ingredient] / 240


def from_grams(ingredient, grams, unit):
    return grams / (INGREDIENTS[ingredient] / 240) / VOL_ML[unit]


def c_to_f(c):
    return c * 9 / 5 + 32


def f_to_c(f):
    return (f - 32) * 5 / 9


def room_materials(length, width, height, doors, windows, coats=2, coverage=10.0, tile_w_cm=40.0, tile_l_cm=40.0, waste_pct=10.0):
    wall = max(0.0, 2 * (length + width) * height - doors * 1.8 - windows * 1.2)
    floor = length * width
    paint_l = wall * coats / coverage
    tiles = math.ceil(floor / (tile_w_cm * tile_l_cm / 10000) * (1 + waste_pct / 100)) if floor > 0 else 0
    return {"wall": wall, "floor": floor, "paint_l": paint_l, "tiles": tiles}


# ======================= tampilan =======================
def _rp(v):
    return "Rp " + fx.fmt_num(round(v))


def page_bmi():
    page_title("❤️ BMI & Berat Ideal")
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("bmi_in"):
        ui.presets("bmi", [("Contoh: 58 kg, 165 cm", {"bmi_w": 58.0, "bmi_h": 165.0}),
                           ("Contoh: 72 kg, 172 cm", {"bmi_w": 72.0, "bmi_h": 172.0}),
                           ("Contoh: 95 kg, 170 cm", {"bmi_w": 95.0, "bmi_h": 170.0})])
        w = st.number_input("Berat badan (kg)", min_value=20.0, max_value=300.0, value=65.0, step=0.5, key="bmi_w")
        h = st.number_input("Tinggi badan (cm)", min_value=100.0, max_value=250.0, value=170.0, step=0.5, key="bmi_h")
        scheme = ui.seg("Standar", ["WHO", "Asia-Pasifik"], "bmi_s")
    b = bmi_value(w, h)
    label, kind = bmi_category(b, scheme)
    lo, hi = ideal_range(h, scheme)
    with right:
        big_result("BMI kamu", f"{b:.1f}", stamp=label.upper(), kind=kind, note=f"Standar {scheme}")
        if scheme == "WHO":
            bands = [(18.5, "#60A5FA"), (25, "#34D399"), (30, "#FBBF24"), (40, "#F87171")]
            marks = ["12", "18,5", "25", "30", "40"]
        else:
            bands = [(18.5, "#60A5FA"), (23, "#34D399"), (25, "#FBBF24"), (30, "#FB923C"), (40, "#F87171")]
            marks = ["12", "18,5", "23", "25", "30", "40"]
        ui.gauge(b, 12, 40, bands, marks, f"{b:.1f}")
    with ui.panel("bmi_out"):
        ui.kv([("Berat ideal (rentang)", f"{lo:.1f} – {hi:.1f} kg"), ("Kategori", label)])
        if w > hi:
            ui.callout(f"Untuk masuk rentang normal, berat perlu turun sekitar {w - hi:.1f} kg dari sekarang.")
        elif w < lo:
            ui.callout(f"Untuk masuk rentang normal, berat perlu naik sekitar {lo - w:.1f} kg dari sekarang.")
        else:
            ui.callout("Beratmu sudah di rentang normal untuk tinggi badan ini.", "✅")
        st.caption("BMI hanya gambaran kasar. Ia tidak membedakan otot dan lemak, dan tidak berlaku untuk anak, ibu hamil, "
                   "atau atlet. Bukan diagnosis medis.")


def page_kalori():
    page_title("🔥 Kalori & Makro")
    tab_k, tab_a = st.tabs(["Kalori & makro", "Air minum"])
    with tab_k:
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("kal_in"):
            male = ui.seg("Jenis kelamin", ["Pria", "Wanita"], "kal_sex") == "Pria"
            c1, c2 = st.columns(2)
            age = c1.number_input("Umur (tahun)", min_value=15, max_value=90, value=25, step=1, key="kal_age")
            w = c2.number_input("Berat (kg)", min_value=30.0, max_value=250.0, value=65.0, step=0.5, key="kal_w")
            h = c1.number_input("Tinggi (cm)", min_value=120.0, max_value=230.0, value=168.0, step=0.5, key="kal_h")
            act = st.selectbox("Aktivitas", list(ACTIVITY), index=1, key="kal_act")
            goal = ui.seg("Tujuan", list(GOAL_DELTA), "kal_goal", default="Jaga")
            mp = st.selectbox("Pembagian makro", list(MACRO_PRESETS), key="kal_mp")
        bmr, tdee, target = calorie_plan(w, h, age, male, ACTIVITY[act], goal)
        carb, prot, fat = MACRO_PRESETS[mp]
        gc, gp, gf = macro_grams(target, carb, prot, fat)
        with right:
            big_result("Target kalori harian", f"{target:,.0f}", suffix=" kkal", stamp=goal.upper(), kind="good",
                       note=f"BMR {bmr:,.0f} · kebutuhan jaga berat {tdee:,.0f} kkal")
            ui.kv([("Karbohidrat", f"{gc:,.0f} g"), ("Protein", f"{gp:,.0f} g"), ("Lemak", f"{gf:,.0f} g")])
            st.bar_chart(pd.DataFrame({"kkal": [gc * 4, gp * 4, gf * 9]}, index=["Karbo", "Protein", "Lemak"]))
        ui.callout("Perkiraan umum (rumus Mifflin-St Jeor). Target tidak diturunkan di bawah BMR. Untuk kondisi khusus atau "
                   "program diet, tanyakan dokter atau ahli gizi.", "ℹ️")
    with tab_a:
        c1, c2 = st.columns(2)
        wt = c1.number_input("Berat badan (kg)", min_value=20.0, max_value=250.0, value=65.0, step=0.5, key="air_w")
        ex = c2.number_input("Olahraga hari ini (menit)", min_value=0, max_value=300, value=30, step=5, key="air_ex")
        hot = st.toggle("Cuaca panas atau banyak berkeringat", key="air_hot") if hasattr(st, "toggle") else st.checkbox("Cuaca panas", key="air_hot")
        ml = water_ml(wt, ex, hot)
        big_result("Kebutuhan air minum", f"{ml / 1000:.1f}", suffix=" liter", stamp="CUKUP AIR", kind="good",
                   note=f"Sekitar {ml / 250:.0f} gelas (250 ml)")
        ui.callout("Angka ini perkiraan kasar dan sudah termasuk air dari makanan dan minuman lain. Dengarkan rasa haus dan "
                   "warna urine.", "💧")


def page_tidur():
    page_title("😴 Kalkulator Tidur")
    mode = ui.seg("Mode", ["Aku harus bangun jam…", "Aku mau tidur jam…"], "tdr_mode")
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("tdr_in"):
        if mode.startswith("Aku harus"):
            t = st.time_input("Jam bangun", value=datetime(2000, 1, 1, 6, 0).time(), key="tdr_wake", step=300)
        else:
            t = st.time_input("Jam tidur", value=datetime(2000, 1, 1, 23, 0).time(), key="tdr_bed", step=300)
        lat = st.slider("Waktu untuk tertidur (menit)", 0, 45, 15, 5, key="tdr_lat")
    with right:
        if mode.startswith("Aku harus"):
            res = sleep_bedtimes(t.hour, t.minute, lat)
            st.markdown("**Tidurlah pada salah satu jam ini:**")
            ui.kv([(f"{c} siklus ({c * 1.5:g} jam)", hhmm) for c, hhmm in res])
        else:
            res = sleep_wakeups(t.hour, t.minute, lat)
            st.markdown("**Bangunlah pada salah satu jam ini:**")
            ui.kv([(f"{c} siklus ({c * 1.5:g} jam)", hhmm) for c, hhmm in res])
        ui.callout("Satu siklus tidur sekitar 90 menit. Bangun di akhir siklus biasanya terasa lebih segar daripada "
                   "terbangun di tengahnya. Kebanyakan orang dewasa butuh 7 sampai 9 jam.", "🌙")


def _habit_toggle(hid, day):
    for h in st.session_state.habits:
        if h["id"] == hid:
            if day in h["days"]:
                h["days"].remove(day)
            else:
                h["days"].append(day)
            del h["days"][:-400]


def _habit_add():
    S = st.session_state
    name = S.get("hb_new", "").strip()[:40]
    if name and len(S.habits) < 20:
        S.habits.append({"id": int(time.time() * 1000) % 10 ** 9, "name": name, "days": []})
    S.hb_new = ""


def _habit_del(hid):
    st.session_state.habits = [h for h in st.session_state.habits if h["id"] != hid]


def page_kebiasaan():
    page_title("✅ Pelacak Kebiasaan")
    S = st.session_state
    today = store.now_wib().date()
    tstr = today.strftime("%Y-%m-%d")
    with ui.panel("hb_add"):
        c1, c2 = st.columns([4, 1])
        c1.text_input("Kebiasaan baru", key="hb_new", placeholder="Contoh: Baca 10 halaman", label_visibility="collapsed", max_chars=40)
        c2.button("Tambah", on_click=_habit_add, key="hb_add_btn", use_container_width=True)
    if not S.habits:
        ui.callout("Belum ada kebiasaan. Tambahkan satu, lalu centang tiap hari. Datanya tersimpan di browser ini.", "🌱")
        return
    done_today = sum(1 for h in S.habits if tstr in h["days"])
    ui.kv([("Selesai hari ini", f"{done_today} / {len(S.habits)}"),
           ("Streak terbaik sekarang", f"{max(habit_streak(h['days'], today) for h in S.habits)} hari")])
    for h in S.habits:
        days = set(h["days"])
        with ui.panel(f"hb_{h['id']}"):
            a, b = st.columns([4, 1])
            a.markdown(f"**{h['name']}**")
            b.button("Hapus", key=f"hb_del_{h['id']}", on_click=_habit_del, args=(h["id"],))
            checked = tstr in days
            st.checkbox("Selesai hari ini", value=checked, key=f"hb_chk_{h['id']}_{tstr}",
                        on_change=_habit_toggle, args=(h["id"], tstr))
            strip = "".join(
                f'<i class="{"on" if (today - timedelta(days=k)).strftime("%Y-%m-%d") in days else ""}'
                f'{" today" if k == 0 else ""}" title="{(today - timedelta(days=k)).strftime("%d/%m")}"></i>'
                for k in range(20, -1, -1))
            ui.html(f'<div class="habit-strip" aria-label="21 hari terakhir">{strip}</div>')
            last30 = sum(1 for k in range(30) if (today - timedelta(days=k)).strftime("%Y-%m-%d") in days)
            st.caption(f"Streak {habit_streak(days, today)} hari · {last30}/30 hari terakhir ({round(last30 / 30 * 100)}%)")
    rows = [{"Hari": (today - timedelta(days=k)).strftime("%d/%m"),
             "Selesai": sum(1 for h in S.habits if (today - timedelta(days=k)).strftime("%Y-%m-%d") in h["days"])}
            for k in range(13, -1, -1)]
    st.markdown("**14 hari terakhir**")
    st.bar_chart(pd.DataFrame(rows).set_index("Hari"))


def page_perjalanan():
    page_title("⛽ Biaya Perjalanan")
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("trip_in"):
        ui.presets("trip", [("Jakarta → Bandung", {"trip_d": 150.0, "trip_k": 12.0, "trip_toll": 90000.0}),
                            ("Keliling kota", {"trip_d": 25.0, "trip_k": 14.0, "trip_toll": 0.0}),
                            ("Motor 30 km", {"trip_d": 30.0, "trip_k": 40.0, "trip_toll": 0.0})])
        d = st.number_input("Jarak sekali jalan (km)", min_value=0.0, max_value=5000.0, value=150.0, step=5.0, key="trip_d")
        k = st.number_input("Konsumsi kendaraan (km per liter)", min_value=1.0, max_value=100.0, value=12.0, step=0.5, key="trip_k")
        p = st.number_input("Harga BBM (Rp per liter)", min_value=0.0, value=13000.0, step=500.0, key="trip_p")
        c1, c2 = st.columns(2)
        toll = c1.number_input("Tol (Rp)", min_value=0.0, value=0.0, step=5000.0, key="trip_toll")
        park = c2.number_input("Parkir & lainnya (Rp)", min_value=0.0, value=0.0, step=5000.0, key="trip_park")
        people = st.number_input("Jumlah penumpang (patungan)", min_value=1, max_value=50, value=2, step=1, key="trip_ppl")
        rt = st.toggle("Pulang-pergi", value=True, key="trip_rt") if hasattr(st, "toggle") else st.checkbox("Pulang-pergi", value=True, key="trip_rt")
        spd = st.slider("Kecepatan rata-rata (km/jam)", 20, 120, 60, 5, key="trip_spd")
    r = trip_cost(d, k, p, rt, toll, park, int(people))
    with right:
        big_result("Total biaya", r["total"], prefix="Rp ", decimals=0, stamp="PERJALANAN", note=f"{r['distance']:,.0f} km · {r['liters']:.1f} liter BBM")
        ui.kv([("Per orang", _rp(r["per_person"])), ("BBM", _rp(r["fuel"])), ("Waktu tempuh", f"{r['distance'] / spd:.1f} jam")])
        parts = pd.DataFrame({"Rp": [r["fuel"], toll, park]}, index=["BBM", "Tol", "Parkir"])
        st.bar_chart(parts)


def page_masak():
    page_title("🍳 Konversi Masak")
    tab_a, tab_b, tab_c = st.tabs(["Takaran ↔ gram", "Oven", "Ubah porsi"])
    with tab_a:
        left, right = st.columns([1, 1], gap="large")
        with left, ui.panel("ck_in"):
            ing = st.selectbox("Bahan", list(INGREDIENTS), key="ck_ing")
            amt = st.number_input("Jumlah", min_value=0.0, value=1.0, step=0.25, key="ck_amt")
            unit = st.selectbox("Satuan", list(VOL_ML), key="ck_unit")
        with right:
            g = to_grams(ing, amt, unit)
            big_result(f"{fx.fmt_num(amt)} {unit} {ing.lower()}", f"{g:,.0f}", suffix=" gram", stamp="GRAM")
            ui.kv([(f"{fx.fmt_num(g)} g dalam", f"{from_grams(ing, g, u):,.2f} {u}") for u in ("cup", "sendok makan", "sendok teh")])
        st.caption("Nilai perkiraan umum. Kepadatan bahan berbeda antar merek dan cara menakar.")
    with tab_b:
        c1, c2 = st.columns(2)
        c = c1.number_input("Suhu (°C)", value=180.0, step=10.0, key="ov_c")
        f = c2.number_input("Suhu (°F)", value=356.0, step=10.0, key="ov_f")
        ui.kv([(f"{c:g} °C", f"{c_to_f(c):.0f} °F"), (f"{f:g} °F", f"{f_to_c(f):.0f} °C")])
        ui.callout("Oven gas: kecil sekitar 150 °C, sedang sekitar 180 °C, besar sekitar 220 °C.", "🔥")
    with tab_c:
        c1, c2 = st.columns(2)
        old = c1.number_input("Porsi di resep", min_value=1, value=4, step=1, key="pr_old")
        new = c2.number_input("Porsi yang kamu mau", min_value=1, value=6, step=1, key="pr_new")
        raw = st.text_area("Bahan (satu per baris: jumlah lalu nama)", "200 gram tepung\n2 butir telur\n1.5 cup susu", key="pr_txt", height=120)
        ratio = new / old
        rows = []
        for line in raw.splitlines():
            parts = line.strip().split(" ", 1)
            try:
                rows.append(f"{float(parts[0]) * ratio:g} {parts[1] if len(parts) > 1 else ''}")
            except (ValueError, IndexError):
                if line.strip():
                    rows.append(line.strip() + "  (jumlah tidak terbaca)")
        st.markdown(f"**Bahan untuk {int(new)} porsi** (x{ratio:g})")
        st.code("\n".join(rows) or "-")


def page_cat():
    page_title("🧱 Cat & Keramik")
    left, right = st.columns([1, 1], gap="large")
    with left, ui.panel("cat_in"):
        c1, c2, c3 = st.columns(3)
        l = c1.number_input("Panjang (m)", min_value=0.5, max_value=100.0, value=4.0, step=0.1, key="cat_l")
        w = c2.number_input("Lebar (m)", min_value=0.5, max_value=100.0, value=3.0, step=0.1, key="cat_w")
        h = c3.number_input("Tinggi (m)", min_value=1.0, max_value=10.0, value=2.8, step=0.1, key="cat_h")
        c1, c2 = st.columns(2)
        doors = c1.number_input("Jumlah pintu", min_value=0, max_value=20, value=1, step=1, key="cat_door")
        wins = c2.number_input("Jumlah jendela", min_value=0, max_value=30, value=2, step=1, key="cat_win")
        coats = st.slider("Lapis cat", 1, 4, 2, key="cat_coat")
        cov = st.number_input("Daya sebar cat (m² per liter per lapis)", min_value=4.0, max_value=20.0, value=10.0, step=0.5, key="cat_cov")
        tw = st.number_input("Lebar keramik (cm)", min_value=10.0, max_value=120.0, value=40.0, step=5.0, key="cat_tw")
        tl = st.number_input("Panjang keramik (cm)", min_value=10.0, max_value=120.0, value=40.0, step=5.0, key="cat_tl")
        waste = st.slider("Cadangan untuk potongan (%)", 0, 25, 10, key="cat_waste")
    r = room_materials(l, w, h, int(doors), int(wins), coats, cov, tw, tl, waste)
    with right:
        big_result("Cat dinding", r["paint_l"], suffix=" liter", decimals=1, stamp="CAT", note=f"Luas dinding {r['wall']:.1f} m² · {coats} lapis")
        big_result("Keramik lantai", f"{r['tiles']:,}", suffix=" keping", stamp="KERAMIK", note=f"Luas lantai {r['floor']:.1f} m² · cadangan {waste}%")
    ui.callout("Pintu dihitung 1,8 m² dan jendela 1,2 m² per buah. Ini perkiraan. Beli sedikit lebih banyak dan cek daya sebar di kemasan cat.", "🏠")
