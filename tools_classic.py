"""Halaman bawaan (dipindahkan dari app.py). Beberapa sudah ditulis ulang di tools_math.py."""
import math
import statistics
from datetime import timedelta

import pandas as pd
import streamlit as st

import fx
import quiz
import store
import tools_new as tn
from data import TOOL_NAMES
from fx import big_result, page_title
from steps import gcd_lcm_steps, quadratic_steps

S = st.session_state


def log(tool, message):
    store.log_activity(tool, message)


def fmt(value, decimals=4):
    if isinstance(value, (int, float)):
        return f"{value:,.{decimals}f}".rstrip("0").rstrip(".")
    return str(value)


def money(value):
    return fx.fmt_num(round(value, 2))


def p_matematika():
    page_title("🧮 Matematika")
    mode = st.selectbox("Pilih jenis perhitungan", [
        "Operasi dasar", "Pangkat dan akar", "Persentase",
        "FPB dan KPK", "Faktorial", "Pecahan sederhana",
    ])

    if mode == "Operasi dasar":
        a = st.number_input("Angka pertama", value=12.0, key="math_a")
        b = st.number_input("Angka kedua", value=4.0, key="math_b")
        op = st.selectbox("Operasi", ["Penjumlahan (+)", "Pengurangan (-)", "Perkalian (×)", "Pembagian (÷)", "Modulus (%)"])
        if st.button("Hitung", key="basic_calc"):
            if op.startswith("Penjumlahan"):
                result = a + b
            elif op.startswith("Pengurangan"):
                result = a - b
            elif op.startswith("Perkalian"):
                result = a * b
            elif op.startswith("Pembagian"):
                result = None if b == 0 else a / b
            else:
                result = None if b == 0 else a % b
            if result is None:
                st.error("Bilangan kedua tidak boleh nol untuk operasi ini.")
            else:
                big_result("Hasil", fx.fmt_num(result), stamp="HASIL", note=f"{fmt(a)} {op} {fmt(b)}")
                log("Matematika", f"{fmt(a)} {op} {fmt(b)} = {fmt(result)}")

    elif mode == "Pangkat dan akar":
        x = st.number_input("Bilangan", value=9.0, key="power_x")
        n = st.number_input("Pangkat", value=2, step=1, key="power_n")
        if st.button("Hitung pangkat dan akar"):
            try:
                st.write(f"**Pangkat:** {fmt(x)}^{int(n)} = {fmt(x ** int(n))}")
            except (ZeroDivisionError, OverflowError):
                st.error("Hasil pangkat tidak bisa dihitung (pembagian nol atau terlalu besar).")
            if x >= 0:
                st.write(f"**Akar kuadrat:** √{fmt(x)} = {fmt(math.sqrt(x))}")
            else:
                st.info("Akar kuadrat real tidak tersedia untuk bilangan negatif.")

    elif mode == "Persentase":
        x = st.number_input("Nilai awal", value=250.0, key="pct_x")
        p = st.number_input("Persentase (%)", value=15.0, key="pct_p")
        big_result(f"{fmt(p)}% dari {fmt(x)}", fx.fmt_num(x * p / 100), stamp="PERSEN")

    elif mode == "FPB dan KPK":
        a = int(st.number_input("Bilangan bulat pertama", min_value=1, max_value=10 ** 12, value=24, step=1, key="fpb_a"))
        b = int(st.number_input("Bilangan bulat kedua", min_value=1, max_value=10 ** 12, value=36, step=1, key="fpb_b"))
        lines, g, k = gcd_lcm_steps([a, b])
        c1, c2 = st.columns(2)
        with c1:
            big_result("FPB", str(g), stamp="FPB")
        with c2:
            big_result("KPK", str(k), stamp="KPK")
        with st.expander("Lihat langkah penyelesaian", expanded=True):
            st.markdown("\n\n".join(lines))

    elif mode == "Faktorial":
        n = st.number_input("Bilangan bulat (0–170)", min_value=0, max_value=170, value=5, step=1)
        st.success(f"{int(n)}! = {math.factorial(int(n))}")

    else:
        col1, col2 = st.columns(2)
        with col1:
            n1 = st.number_input("Pembilang pecahan 1", value=1, step=1)
            d1 = st.number_input("Penyebut pecahan 1", min_value=1, value=2, step=1)
        with col2:
            n2 = st.number_input("Pembilang pecahan 2", value=1, step=1)
            d2 = st.number_input("Penyebut pecahan 2", min_value=1, value=3, step=1)
        operation = st.selectbox("Operasi pecahan", ["+", "-", "×", "÷"])
        if operation == "+":
            num, den = int(n1) * int(d2) + int(n2) * int(d1), int(d1) * int(d2)
        elif operation == "-":
            num, den = int(n1) * int(d2) - int(n2) * int(d1), int(d1) * int(d2)
        elif operation == "×":
            num, den = int(n1) * int(n2), int(d1) * int(d2)
        else:
            num, den = int(n1) * int(d2), int(d1) * int(n2)
        if den == 0:
            st.error("Tidak bisa membagi dengan pecahan bernilai nol.")
        else:
            g = math.gcd(abs(num), abs(den))
            big_result("Hasil pecahan", f"{num // g}/{den // g}", stamp="HASIL")


def p_geo2d():
    page_title("📐 Geometri 2D")
    shape = st.selectbox("Pilih bangun datar", [
        "Persegi", "Persegi panjang", "Segitiga",
        "Lingkaran", "Jajar genjang", "Trapesium",
        "Belah ketupat", "Layang-layang",
    ])
    if shape == "Persegi":
        s = st.number_input("Panjang sisi", min_value=0.0, value=5.0)
        st.success(f"Luas = {fmt(s*s)} | Keliling = {fmt(4*s)}")
    elif shape == "Persegi panjang":
        p = st.number_input("Panjang", min_value=0.0, value=8.0)
        l = st.number_input("Lebar", min_value=0.0, value=4.0)
        st.success(f"Luas = {fmt(p*l)} | Keliling = {fmt(2*(p+l))}")
    elif shape == "Segitiga":
        a = st.number_input("Alas", min_value=0.0, value=8.0)
        t = st.number_input("Tinggi", min_value=0.0, value=5.0)
        st.success(f"Luas = {fmt(0.5*a*t)}")
        st.caption("Keliling membutuhkan panjang ketiga sisi.")
        x = st.number_input("Sisi 1", min_value=0.0, value=5.0)
        y = st.number_input("Sisi 2", min_value=0.0, value=6.0)
        z = st.number_input("Sisi 3", min_value=0.0, value=7.0)
        st.write("Keliling =", fmt(x + y + z))
    elif shape == "Lingkaran":
        r = st.number_input("Jari-jari", min_value=0.0, value=7.0)
        st.success(f"Luas = {fmt(math.pi*r*r)} | Keliling = {fmt(2*math.pi*r)}")
    elif shape == "Jajar genjang":
        a = st.number_input("Alas", min_value=0.0, value=8.0)
        t = st.number_input("Tinggi", min_value=0.0, value=4.0)
        sisi = st.number_input("Panjang sisi miring", min_value=0.0, value=5.0)
        st.success(f"Luas = {fmt(a*t)} | Keliling = {fmt(2*(a+sisi))}")
    elif shape == "Trapesium":
        a = st.number_input("Sisi sejajar atas", min_value=0.0, value=8.0)
        b = st.number_input("Sisi sejajar bawah", min_value=0.0, value=12.0)
        t = st.number_input("Tinggi", min_value=0.0, value=5.0)
        st.success(f"Luas = {fmt((a+b)*t/2)}")
    elif shape == "Belah ketupat":
        d1 = st.number_input("Diagonal 1", min_value=0.0, value=8.0)
        d2 = st.number_input("Diagonal 2", min_value=0.0, value=6.0)
        s = st.number_input("Panjang sisi", min_value=0.0, value=5.0)
        st.success(f"Luas = {fmt(d1*d2/2)} | Keliling = {fmt(4*s)}")
    else:
        d1 = st.number_input("Diagonal 1", min_value=0.0, value=8.0)
        d2 = st.number_input("Diagonal 2", min_value=0.0, value=6.0)
        a = st.number_input("Sisi pendek", min_value=0.0, value=5.0)
        b = st.number_input("Sisi panjang", min_value=0.0, value=7.0)
        st.success(f"Luas = {fmt(d1*d2/2)} | Keliling = {fmt(2*(a+b))}")


def p_geo3d():
    page_title("🧊 Geometri 3D")
    shape = st.selectbox("Pilih bangun ruang", [
        "Kubus", "Balok", "Tabung", "Kerucut", "Bola",
        "Prisma segitiga", "Limas segiempat",
    ])
    if shape == "Kubus":
        s = st.number_input("Sisi", min_value=0.0, value=4.0)
        st.success(f"Volume = {fmt(s**3)} | Luas permukaan = {fmt(6*s*s)}")
    elif shape == "Balok":
        p = st.number_input("Panjang", min_value=0.0, value=6.0)
        l = st.number_input("Lebar", min_value=0.0, value=4.0)
        t = st.number_input("Tinggi", min_value=0.0, value=3.0)
        st.success(f"Volume = {fmt(p*l*t)} | Luas permukaan = {fmt(2*(p*l+p*t+l*t))}")
    elif shape == "Tabung":
        r = st.number_input("Jari-jari", min_value=0.0, value=3.0)
        t = st.number_input("Tinggi", min_value=0.0, value=8.0)
        st.success(f"Volume = {fmt(math.pi*r*r*t)} | Luas permukaan = {fmt(2*math.pi*r*(r+t))}")
    elif shape == "Kerucut":
        r = st.number_input("Jari-jari", min_value=0.0, value=3.0)
        t = st.number_input("Tinggi", min_value=0.0, value=4.0)
        s = math.sqrt(r * r + t * t)
        st.success(f"Volume = {fmt(math.pi*r*r*t/3)} | Luas permukaan = {fmt(math.pi*r*(r+s))}")
        st.caption(f"Garis pelukis = {fmt(s)}")
    elif shape == "Bola":
        r = st.number_input("Jari-jari", min_value=0.0, value=5.0)
        st.success(f"Volume = {fmt(4*math.pi*r**3/3)} | Luas permukaan = {fmt(4*math.pi*r*r)}")
    elif shape == "Prisma segitiga":
        a = st.number_input("Alas segitiga", min_value=0.0, value=4.0)
        h = st.number_input("Tinggi segitiga", min_value=0.0, value=3.0)
        panjang = st.number_input("Panjang prisma", min_value=0.0, value=8.0)
        st.success(f"Volume = {fmt(0.5*a*h*panjang)}")
        st.caption("Luas permukaan memerlukan keliling alas segitiga.")
    else:
        luas_alas = st.number_input("Luas alas", min_value=0.0, value=25.0)
        tinggi = st.number_input("Tinggi limas", min_value=0.0, value=6.0)
        st.success(f"Volume = {fmt(luas_alas*tinggi/3)}")
        st.caption("Luas permukaan memerlukan luas seluruh sisi tegak.")


def p_aljabar():
    page_title("📊 Aljabar & Statistik")
    tab1, tab2 = st.tabs(["Persamaan Kuadrat", "Statistik Data"])
    with tab1:
        st.write("Bentuk persamaan: **ax² + bx + c = 0**")
        a = st.number_input("Koefisien a", value=1.0, key="qa")
        b = st.number_input("Koefisien b", value=-5.0, key="qb")
        c = st.number_input("Koefisien c", value=6.0, key="qc")
        if st.button("Cari akar persamaan", key="quad_go"):
            if a == 0:
                st.error("Koefisien a tidak boleh nol.")
            else:
                lines, roots = quadratic_steps(a, b, c)
                d = b * b - 4 * a * c
                if d > 0:
                    big_result("Dua akar real", f"x₁ = {fmt(roots[0])}   x₂ = {fmt(roots[1])}", stamp="D > 0",
                               note=f"Diskriminan D = {fmt(d)}")
                    log("Persamaan kuadrat", f"{fmt(a)}x² + {fmt(b)}x + {fmt(c)} = 0 -> x1={fmt(roots[0])}, x2={fmt(roots[1])}")
                elif d == 0:
                    big_result("Akar kembar", f"x = {fmt(roots[0])}", stamp="D = 0", note="Diskriminan D = 0")
                    log("Persamaan kuadrat", f"{fmt(a)}x² + {fmt(b)}x + {fmt(c)} = 0 -> x={fmt(roots[0])}")
                else:
                    real, imag = -b / (2 * a), math.sqrt(-d) / (2 * abs(a))
                    big_result("Akar kompleks", f"{fmt(real)} ± {fmt(imag)}i", stamp="D < 0", kind="warn",
                               note=f"Diskriminan D = {fmt(d)}, tidak ada akar real")
                with st.expander("Lihat langkah penyelesaian", expanded=True):
                    st.markdown("\n\n".join(lines))
    with tab2:
        raw = st.text_input("Masukkan data dipisahkan koma", "70, 80, 80, 90, 100")
        try:
            data = [float(v.strip()) for v in raw.split(",") if v.strip()]
            if not data:
                raise ValueError
            st.metric("Mean (rata-rata)", fmt(statistics.mean(data)))
            st.metric("Median", fmt(statistics.median(data)))
            modes = statistics.multimode(data)
            st.metric("Modus", ", ".join(fmt(m) for m in modes))
            st.metric("Rentang", fmt(max(data) - min(data)))
            st.caption(f"Jumlah data: {len(data)}")
        except (ValueError, statistics.StatisticsError):
            st.error("Data tidak valid. Contoh: 70, 80, 90")


def p_trigo():
    page_title("📈 Trigonometri")
    mode = st.radio("Pilih fitur", ["Sin, Cos, Tan", "Teorema Pythagoras"], horizontal=True)
    if mode == "Sin, Cos, Tan":
        angle = st.number_input("Sudut (derajat)", value=30.0)
        rad = math.radians(angle)
        st.write(f"**sin({fmt(angle)}°)** = {fmt(math.sin(rad))}")
        st.write(f"**cos({fmt(angle)}°)** = {fmt(math.cos(rad))}")
        if abs(math.cos(rad)) < 1e-12:
            st.warning("Tan tidak terdefinisi pada sudut ini.")
        else:
            st.write(f"**tan({fmt(angle)}°)** = {fmt(math.tan(rad))}")
    else:
        a = st.number_input("Sisi siku-siku a", min_value=0.0, value=3.0)
        b = st.number_input("Sisi siku-siku b", min_value=0.0, value=4.0)
        big_result("Sisi miring c = √(a² + b²)", fx.fmt_num(math.hypot(a, b)), stamp="HASIL")


def p_keuangan():
    page_title("💰 Keuangan")
    st.warning("Gunakan untuk simulasi dan pembelajaran. Hasil bukan nasihat keuangan.")
    mode = st.selectbox("Pilih kalkulator", [
        "Diskon", "Pajak", "Cicilan pinjaman", "Bunga majemuk", "Bunga sederhana",
        "Target tabungan", "Pembagian tagihan", "Anggaran bulanan",
        "Untung dan rugi",
    ])
    if mode == "Diskon":
        price = st.number_input("Harga awal (Rp)", min_value=0.0, value=150000.0)
        disc = st.number_input("Diskon (%)", min_value=0.0, max_value=100.0, value=20.0)
        big_result("Harga setelah diskon", money(price * (1 - disc / 100)), prefix="Rp ", stamp="DISKON",
                   note=f"Potongan Rp {money(price * disc / 100)}")
    elif mode == "Pajak":
        price = st.number_input("Harga sebelum pajak (Rp)", min_value=0.0, value=100000.0)
        tax = st.number_input("Pajak (%)", min_value=0.0, value=11.0)
        big_result("Total setelah pajak", money(price * (1 + tax / 100)), prefix="Rp ", stamp="PAJAK",
                   note=f"Pajak Rp {money(price * tax / 100)}")
    elif mode == "Cicilan pinjaman":
        tn.ui_cicilan()
    elif mode == "Bunga majemuk":
        tn.ui_bunga_majemuk()
    elif mode == "Bunga sederhana":
        p = st.number_input("Modal awal", min_value=0.0, value=1000000.0)
        r = st.number_input("Bunga per tahun (%)", min_value=0.0, value=5.0)
        t = st.number_input("Waktu (tahun)", min_value=0.0, value=2.0)
        interest = p * r / 100 * t
        big_result("Total akhir", money(p + interest), prefix="Rp ", stamp="BUNGA", note=f"Bunga Rp {money(interest)}")
    elif mode == "Target tabungan":
        target = st.number_input("Target tabungan (Rp)", min_value=0.0, value=5000000.0)
        current = st.number_input("Tabungan sekarang (Rp)", min_value=0.0, value=500000.0)
        monthly = st.number_input("Setoran per bulan (Rp)", min_value=0.0, value=300000.0)
        remaining = max(0, target - current)
        st.write(f"Kekurangan: **Rp {fmt(remaining)}**")
        if monthly > 0:
            big_result("Estimasi waktu", str(math.ceil(remaining / monthly)), suffix=" bulan", stamp="TARGET")
        else:
            st.info("Isi setoran bulanan lebih dari nol untuk menghitung estimasi.")
    elif mode == "Pembagian tagihan":
        total = st.number_input("Total tagihan (Rp)", min_value=0.0, value=240000.0)
        people = st.number_input("Jumlah orang", min_value=1, value=4, step=1)
        big_result("Per orang", money(total / people), prefix="Rp ", stamp="PATUNGAN")
    elif mode == "Anggaran bulanan":
        income = st.number_input("Pemasukan (Rp)", min_value=0.0, value=2000000.0)
        needs = st.number_input("Kebutuhan (Rp)", min_value=0.0, value=1000000.0)
        wants = st.number_input("Keinginan (Rp)", min_value=0.0, value=400000.0)
        savings = st.number_input("Tabungan (Rp)", min_value=0.0, value=400000.0)
        balance = income - needs - wants - savings
        st.metric("Sisa anggaran", f"Rp {fmt(balance)}")
        if balance < 0:
            st.error("Alokasi melebihi pemasukan.")
        else:
            st.success("Anggaran masih dalam batas pemasukan.")
    else:
        cost = st.number_input("Harga modal", min_value=0.0, value=50000.0)
        sell = st.number_input("Harga jual", min_value=0.0, value=65000.0)
        diff = sell - cost
        big_result("Keuntungan" if diff >= 0 else "Kerugian", money(abs(diff)), prefix="Rp ",
                   stamp="UNTUNG" if diff >= 0 else "RUGI", kind="good" if diff >= 0 else "bad")


def p_kurs():
    page_title("🌍 Mata Uang")
    st.info("Kurs di bawah adalah angka contoh untuk latihan, bukan kurs real-time. Periksa kurs resmi sebelum transaksi.")
    rates = {
        "USD": 1.0, "IDR": 16600, "EUR": 0.92, "GBP": 0.77,
        "JPY": 156, "SGD": 1.30, "MYR": 4.20, "CNY": 7.20,
        "KRW": 1390, "SAR": 3.75, "AUD": 1.53, "CAD": 1.40,
        "INR": 84, "THB": 34, "PHP": 58, "CHF": 0.88,
    }
    amount = st.number_input("Jumlah", min_value=0.0, value=100.0)
    col1, col2 = st.columns(2)
    with col1:
        source = st.selectbox("Dari", list(rates.keys()), index=0)
    with col2:
        target = st.selectbox("Ke", list(rates.keys()), index=1)
    converted = amount / rates[source] * rates[target]
    big_result(f"{fmt(amount)} {source} setara", money(converted), suffix=f" {target}", stamp="KURS")
    with st.expander("Lihat angka referensi yang digunakan"):
        st.json(rates)


def p_satuan():
    page_title("📏 Konversi Satuan")
    category = st.selectbox("Kategori", ["Panjang", "Massa", "Suhu", "Waktu", "Volume", "Luas"])
    units = {
        "Panjang": {"mm": 0.001, "cm": 0.01, "m": 1, "km": 1000, "inch": 0.0254, "feet": 0.3048, "mile": 1609.344},
        "Massa": {"mg": 0.000001, "g": 0.001, "kg": 1, "ton": 1000, "lb": 0.45359237},
        "Waktu": {"detik": 1, "menit": 60, "jam": 3600, "hari": 86400},
        "Volume": {"mL": 0.001, "liter": 1, "m³": 1000, "galon AS": 3.78541},
        "Luas": {"cm²": 0.0001, "m²": 1, "hektare": 10000, "km²": 1000000},
    }
    if category == "Suhu":
        val = st.number_input("Nilai suhu", value=25.0)
        from_u = st.selectbox("Dari", ["Celsius", "Fahrenheit", "Kelvin"])
        to_u = st.selectbox("Ke", ["Celsius", "Fahrenheit", "Kelvin"])
        if from_u == "Celsius":
            celsius = val
        elif from_u == "Fahrenheit":
            celsius = (val - 32) * 5 / 9
        else:
            celsius = val - 273.15
        if to_u == "Celsius":
            result = celsius
        elif to_u == "Fahrenheit":
            result = celsius * 9 / 5 + 32
        else:
            result = celsius + 273.15
        big_result(f"{fmt(val)} {from_u} menjadi", fx.fmt_num(result), suffix=f" {to_u}", stamp="HASIL")
    else:
        choices = list(units[category].keys())
        val = st.number_input("Nilai", min_value=0.0, value=1.0)
        c1, c2 = st.columns(2)
        with c1:
            from_u = st.selectbox("Dari", choices)
        with c2:
            to_u = st.selectbox("Ke", choices, index=min(1, len(choices) - 1))
        result = val * units[category][from_u] / units[category][to_u]
        big_result(f"{fmt(val)} {from_u} menjadi", fx.fmt_num(result), suffix=f" {to_u}", stamp="HASIL")


def p_bilangan():
    page_title("💻 Sistem Bilangan")
    mode = st.radio("Jenis input", ["Desimal", "Biner", "Oktal", "Heksadesimal"], horizontal=True)
    raw = st.text_input("Masukkan bilangan", "42")
    base_map = {"Desimal": 10, "Biner": 2, "Oktal": 8, "Heksadesimal": 16}
    try:
        number = int(raw.strip(), base_map[mode])
        st.success(f"Desimal: {number}")
        st.write(f"Biner: `{bin(number)[2:]}`")
        st.write(f"Oktal: `{oct(number)[2:]}`")
        st.write(f"Heksadesimal: `{hex(number)[2:].upper()}`")
    except ValueError:
        st.error("Bilangan tidak sesuai dengan basis yang dipilih.")


def p_produktif():
    page_title("📝 Produktivitas")
    tab1, tab2 = st.tabs(["Daftar Tugas", "Catatan"])
    with tab1:
        task = st.text_input("Tulis tugas baru", placeholder="Contoh: Belajar matematika", max_chars=200)
        if st.button("Tambah tugas") and task.strip():
            nid = max([t["id"] for t in S.tasks], default=0) + 1
            S.tasks.append({"id": nid, "text": task.strip(), "done": False})
            st.rerun()
        for item in list(S.tasks):
            col1, col2 = st.columns([5, 1])
            with col1:
                item["done"] = st.checkbox(item["text"], value=item["done"], key=f"task_{item['id']}")
            with col2:
                if st.button("Hapus", key=f"delete_task_{item['id']}"):
                    S.tasks.remove(item)
                    st.rerun()
        st.caption("Tugas dan catatan disimpan di browser ini saja (bukan di server).")
    with tab2:
        note = st.text_area("Tulis catatan", placeholder="Ide, rumus, atau pengingat...", max_chars=2000)
        if st.button("Simpan catatan") and note.strip():
            S.notes.append({"time": store.now_wib().strftime("%d-%m-%Y %H:%M"), "text": note.strip()})
            del S.notes[:-100]
            st.success("Catatan ditambahkan.")
        for item in reversed(S.notes):
            with st.expander(item["time"]):
                st.write(item["text"])


def p_riwayat():
    page_title("📜 Riwayat")
    if not S.history:
        st.info("Belum ada aktivitas tercatat.")
    else:
        df = pd.DataFrame([{"Waktu (WIB)": h["t"], "Tool": h["tool"], "Keterangan": h["ket"]} for h in S.history])
        st.dataframe(df, hide_index=True, use_container_width=True)
    c1, c2 = st.columns(2)
    c1.download_button("Unduh riwayat (CSV)", store.history_csv(), file_name="riwayat_fairus.csv", mime="text/csv",
                       disabled=not S.history, key="hist_dl")
    if c2.button("Hapus riwayat", disabled=not S.history):
        S.history = []
        st.rerun()
    st.caption("Riwayat disimpan di browser ini. Hasil dari tombol Hitung dan Simpan ke riwayat tercatat di sini.")


def p_tentang():
    page_title("👤 Tentang")
    st.markdown("""
    ## ⚡ FAIRUS ULTIMATE SUITE
    **Versi:** 5.0  
    **Pembuat:** Fairus  
    **Teknologi:** Python + Streamlit  
    **Tujuan:** Alat bantu belajar, perhitungan, dan produktivitas.

    Aplikasi ini dibuat sebagai proyek pembelajaran. Hasil perhitungan
    sebaiknya diperiksa kembali untuk kebutuhan penting.
    """)
    st.markdown("**Pintasan:** `Ctrl+K` atau `/` untuk cari cepat · `Esc` untuk menutup · ketuk logo ⚡ lima kali untuk kejutan.")
    st.info("Privasi: aplikasi publik dapat dibuka orang lain. Jangan masukkan kata sandi, alamat, nomor identitas, atau informasi pribadi.")

    st.subheader("Data tersimpan")
    st.caption("Poin, lencana, streak, favorit, flashcard, tugas, catatan, dan riwayat disimpan di browser ini (localStorage), "
               "bukan di server. Ganti browser atau hapus data situs, dan datanya hilang. Pakai cadangan di bawah untuk memindahkannya.")
    st.download_button("Unduh cadangan (JSON)", store.export_json(), file_name="cadangan_fairus.json",
                       mime="application/json", key="backup_dl")
    up = st.file_uploader("Pulihkan dari cadangan", type="json", key="backup_up")
    if up is not None and st.button("Muat cadangan", key="backup_load"):
        try:
            ok, msg = store.import_json(up.getvalue().decode("utf-8"), TOOL_NAMES)
        except UnicodeDecodeError:
            ok, msg = False, "File tidak bisa dibaca sebagai teks UTF-8."
        (st.success if ok else st.error)(msg)
    sure = st.checkbox("Saya yakin ingin menghapus semua data tersimpan", key="reset_ok")
    if st.button("Hapus semua data", disabled=not sure, key="reset_go"):
        store.reset_all()
        st.success("Semua data dihapus.")
    st.caption("© Fairus — Personal learning project")
