"""Perhitungan keuangan murni (tanpa Streamlit): bunga majemuk dan cicilan pinjaman."""


def compound_schedule(p, rate_pct, years, n=12, monthly=0.0):
    """Simulasi bunga majemuk per bulan. Setoran bulanan masuk di akhir bulan.

    n = berapa kali bunga digandakan dalam setahun. Tenor dibulatkan ke bulan.
    Tanpa setoran, hasilnya sama persis dengan rumus p * (1 + r/n) ** (n * t).
    Mengembalikan dict: rows (per tahun), final, invested, interest.
    """
    months = max(0, int(round(years * 12)))
    n = max(1, int(n))
    r_m = (1 + rate_pct / 100 / n) ** (n / 12) - 1
    bal, deposited = float(p), 0.0
    rows, y_start, y_dep, y_int = [], bal, 0.0, 0.0
    year = 0
    for m in range(1, months + 1):
        interest = bal * r_m
        bal += interest + monthly
        deposited += monthly
        y_dep += monthly
        y_int += interest
        if m % 12 == 0 or m == months:
            year += 1
            rows.append({"Tahun": year if m % 12 == 0 else round(m / 12, 2), "Saldo awal": y_start,
                         "Setoran": y_dep, "Bunga": y_int, "Saldo akhir": bal})
            y_start, y_dep, y_int = bal, 0.0, 0.0
    invested = p + deposited
    return {"rows": rows, "final": bal, "invested": invested, "interest": bal - invested}


def loan_schedule(pokok, rate_pct, months, method="anuitas"):
    """Jadwal cicilan pinjaman.

    method "anuitas": cicilan tetap, bunga dihitung dari sisa pokok (efektif).
    method "flat": bunga dihitung dari pokok awal, cicilan tetap.
    Mengembalikan dict: rows, cicilan (per bulan, bulan pertama), total_bayar, total_bunga.
    """
    months = max(1, int(months))
    rows, sisa = [], float(pokok)
    i = rate_pct / 100 / 12
    if method == "flat":
        bunga_flat = pokok * i
        pokok_bulan = pokok / months
        pay = pokok_bulan + bunga_flat
        for m in range(1, months + 1):
            sisa = max(0.0, sisa - pokok_bulan)
            rows.append({"Bulan": m, "Cicilan": pay, "Pokok": pokok_bulan, "Bunga": bunga_flat,
                         "Sisa pinjaman": sisa if m < months else 0.0})
    else:
        pay = pokok / months if i == 0 else pokok * i / (1 - (1 + i) ** -months)
        for m in range(1, months + 1):
            bunga = sisa * i
            pokok_bulan = pay - bunga
            if m == months:
                pokok_bulan = sisa
            sisa = max(0.0, sisa - pokok_bulan)
            rows.append({"Bulan": m, "Cicilan": pokok_bulan + bunga, "Pokok": pokok_bulan, "Bunga": bunga,
                         "Sisa pinjaman": sisa})
    total = sum(r["Cicilan"] for r in rows)
    return {"rows": rows, "cicilan": rows[0]["Cicilan"], "total_bayar": total, "total_bunga": total - pokok}
