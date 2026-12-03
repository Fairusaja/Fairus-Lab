"""Data statis FAIRUS ULTIMATE SUITE: daftar tool, kategori, soal kuis, lencana."""
import random
from datetime import date

HOME = "🏠 Dashboard"

# (nama halaman, deskripsi singkat, kategori). Nama halaman harus unik dan sama dengan judul di page_title().
TOOLS = [
    # ---- Matematika ----
    ("🧮 Matematika", "Operasi dasar, pangkat, persen, FPB/KPK berlangkah, pecahan.", "Matematika"),
    ("🔬 Kalkulator Ilmiah", "Ketik rumus bebas: sin, log, akar, faktorial.", "Matematika"),
    ("🧩 Persamaan & Sistem", "Linear, polinomial, dan sistem 2–3 variabel.", "Matematika"),
    ("🔢 Matriks", "Jumlah, kali, determinan, invers, transpos.", "Matematika"),
    ("📉 Kalkulus & Grafik", "Turunan berlangkah, integral, limit, grafik.", "Matematika"),
    ("🎲 Peluang", "Permutasi, kombinasi, dan distribusi binomial.", "Matematika"),
    ("🔍 Teori Bilangan", "Prima, faktor, Fibonacci, FPB dan KPK.", "Matematika"),
    ("📐 Geometri 2D", "Bangun datar dengan gambar yang ikut berubah.", "Matematika"),
    ("🧊 Geometri 3D", "Volume dan luas permukaan bangun ruang.", "Matematika"),
    ("📊 Aljabar & Statistik", "Persamaan kuadrat berlangkah, mean, median, modus.", "Matematika"),
    ("📈 Trigonometri", "Sin, cos, tan, Pythagoras, dan lingkaran satuan.", "Matematika"),
    # ---- Keuangan ----
    ("💰 Keuangan", "Diskon, pajak, cicilan, bunga majemuk, target tabungan.", "Keuangan"),
    ("🧾 Bagi Tagihan", "Patungan makan bareng, lengkap pajak dan servis.", "Keuangan"),
    ("🌍 Mata Uang", "Konversi berbagai mata uang.", "Keuangan"),
    # ---- Belajar ----
    ("🧠 Kuis & Poin", "Timer, kombo, lencana, dan streak harian.", "Belajar"),
    ("🃏 Flashcard", "Buat kartu hafalan sendiri dengan animasi balik.", "Belajar"),
    ("🎓 Hitung IPK", "Hitung IPS dan IPK dari tabel nilai.", "Belajar"),
    # ---- Kesehatan ----
    ("❤️ BMI & Berat Ideal", "Indeks massa tubuh dengan pengukur visual.", "Kesehatan"),
    ("🔥 Kalori & Makro", "Kebutuhan kalori harian, makro, dan air minum.", "Kesehatan"),
    ("😴 Kalkulator Tidur", "Jam tidur dan bangun berdasarkan siklus 90 menit.", "Kesehatan"),
    ("✅ Pelacak Kebiasaan", "Centang kebiasaan harian dan jaga streak-nya.", "Kesehatan"),
    # ---- Teks & Bahasa ----
    ("🔡 Terbilang & Romawi", "Angka jadi kata bahasa Indonesia, plus angka Romawi.", "Teks & Bahasa"),
    ("🕵️ Sandi & Enkode", "Caesar, Morse, biner, Base64, dan sandi lain.", "Teks & Bahasa"),
    ("✍️ Generator Teks", "Lorem ipsum, slug URL, singkatan, dan huruf judul.", "Teks & Bahasa"),
    ("🆚 Bandingkan Teks", "Lihat beda dua teks dengan sorotan warna.", "Teks & Bahasa"),
    ("🔤 Alat Teks", "Hitung kata, ubah huruf, rapikan baris.", "Teks & Bahasa"),
    # ---- Developer ----
    ("🧰 JSON Formatter", "Rapikan, kecilkan, dan periksa JSON.", "Developer"),
    ("🧪 Uji Regex", "Coba regex dengan sorotan hasil langsung.", "Developer"),
    ("🔏 Hash & Encode", "MD5, SHA, Base64, URL, dan HTML encode.", "Developer"),
    ("🕰️ Timestamp & UUID", "Unix timestamp, UUID, dan token acak.", "Developer"),
    ("💻 Sistem Bilangan", "Biner, oktal, desimal, heksadesimal.", "Developer"),
    # ---- Kreatif ----
    ("🎨 Palet Warna", "Harmoni warna, konversi HEX/RGB/HSL, dan kontras.", "Kreatif"),
    ("🌈 Gradien CSS", "Buat gradien dengan pratinjau dan kode CSS.", "Kreatif"),
    ("🖼️ Rasio & Ukuran", "Rasio gambar, ukuran cetak, dan piksel.", "Kreatif"),
    # ---- Waktu ----
    ("🎂 Umur & Ulang Tahun", "Umur tepat, hari lahir, zodiak, dan hitung mundur.", "Waktu"),
    ("⏳ Hitung Mundur", "Hitung mundur acara pentingmu, tersimpan di browser.", "Waktu"),
    ("🌐 Zona Waktu", "Ubah jam antar WIB, WITA, WIT, dan kota dunia.", "Waktu"),
    ("⏱️ Stopwatch & Timer", "Stopwatch dengan lap dan timer mundur.", "Waktu"),
    ("🍅 Timer Fokus", "Pomodoro dengan cincin, bunyi, dan suara hujan.", "Waktu"),
    ("📅 Tanggal & Waktu", "Jam, selisih tanggal, tambah hari, hari kerja.", "Waktu"),
    # ---- Game ----
    ("🏁 Hitung Kilat", "Adu cepat berhitung, dapat poin dan kombo.", "Game"),
    ("🔮 Tebak Angka", "Tebak angka rahasia dengan petunjuk.", "Game"),
    ("🌀 Roda Keputusan", "Putar roda untuk memilih dari daftarmu.", "Game"),
    ("🎡 Pengacak", "Koin, dadu, undi nama, bagi tim, angka acak.", "Game"),
    # ---- Utilitas ----
    ("📏 Konversi Satuan", "Panjang, massa, suhu, dan lainnya, bisa ditukar.", "Utilitas"),
    ("⛽ Biaya Perjalanan", "Hitung BBM, tol, dan patungan perjalanan.", "Utilitas"),
    ("🍳 Konversi Masak", "Cup, sendok, dan gram untuk bahan dapur.", "Utilitas"),
    ("🧱 Cat & Keramik", "Perkiraan cat dan keramik untuk ruangan.", "Utilitas"),
    ("🔐 Pembuat Password", "Password acak yang kuat dan aman.", "Utilitas"),
    ("📝 Produktivitas", "Daftar tugas dan catatan cepat.", "Utilitas"),
    # ---- Lainnya ----
    ("📜 Riwayat", "Catatan perhitungan, bisa diunduh sebagai CSV.", "Lainnya"),
    ("👤 Tentang", "Info aplikasi, data tersimpan, dan pintasan.", "Lainnya"),
]
CATEGORIES = ["Semua", "Matematika", "Keuangan", "Belajar", "Kesehatan", "Teks & Bahasa", "Developer",
              "Kreatif", "Waktu", "Game", "Utilitas", "Lainnya"]
CAT_COLORS = {
    "Matematika": "#4F46E5", "Keuangan": "#059669", "Belajar": "#7C3AED", "Kesehatan": "#E11D48",
    "Teks & Bahasa": "#0284C7", "Developer": "#D97706", "Kreatif": "#DB2777", "Waktu": "#0D9488",
    "Game": "#EA580C", "Utilitas": "#65A30D", "Lainnya": "#64748B",
}
TOOL_NAMES = [t[0] for t in TOOLS]
assert len(set(TOOL_NAMES)) == len(TOOL_NAMES), "nama tool harus unik"

# (pertanyaan, pilihan, indeks jawaban benar)
QUIZ = [
    ("Berapakah 12 × 12?", ["124", "144", "132", "154"], 1),
    ("Ibu kota Indonesia adalah ...", ["Bandung", "Jakarta", "Surabaya", "Medan"], 1),
    ("Planet terdekat dari Matahari adalah ...", ["Mars", "Venus", "Merkurius", "Bumi"], 2),
    ("Hasil 100 ÷ 4 adalah ...", ["20", "25", "30", "40"], 1),
    ("Bahasa yang digunakan untuk membuat aplikasi ini adalah ...", ["Java", "Python", "HTML", "CSS"], 1),
    ("Organ yang memompa darah adalah ...", ["Paru-paru", "Jantung", "Hati", "Ginjal"], 1),
    ("Berapakah 15²?", ["200", "215", "225", "250"], 2),
    ("Rumus kimia air adalah ...", ["CO₂", "O₂", "H₂O", "NaCl"], 2),
    ("Benua terbesar di dunia adalah ...", ["Afrika", "Asia", "Eropa", "Australia"], 1),
    ("50% dari 200 adalah ...", ["50", "75", "100", "150"], 2),
    ("Pencipta bahasa Python adalah ...", ["Guido van Rossum", "Bill Gates", "Ada Lovelace", "Dennis Ritchie"], 0),
    ("Segitiga memiliki ... sisi.", ["2", "3", "4", "5"], 1),
    ("Satuan arus listrik adalah ...", ["Volt", "Watt", "Ampere", "Ohm"], 2),
    ("Mata uang Jepang adalah ...", ["Won", "Yuan", "Yen", "Ringgit"], 2),
    ("Hasil 9 × 9 adalah ...", ["72", "81", "91", "99"], 1),
    ("Planet terbesar di tata surya adalah ...", ["Bumi", "Mars", "Jupiter", "Saturnus"], 2),
    ("Alat untuk mengukur suhu adalah ...", ["Barometer", "Termometer", "Penggaris", "Kompas"], 1),
    ("1 kilometer sama dengan ... meter.", ["100", "1.000", "10", "10.000"], 1),
    ("Kepanjangan CPU adalah ...", ["Central Processing Unit", "Computer Power Unit", "Central Program User", "Control Personal Unit"], 0),
    ("Hasil 2⁵ adalah ...", ["16", "24", "32", "64"], 2),
]

# id: (emoji, nama, syarat)
BADGES = {
    "pemula": ("🌱", "Langkah Pertama", "Selesaikan satu kuis."),
    "maestro": ("🎓", "Maestro Kuis", "Selesaikan 5 kuis."),
    "sempurna": ("💯", "Skor Sempurna", "Jawab semua soal dalam satu kuis dengan benar."),
    "kombo5": ("🔥", "Kombo 5", "5 jawaban benar beruntun."),
    "kombo10": ("⚡", "Kombo 10", "10 jawaban benar beruntun."),
    "kilat": ("⏱️", "Kilat", "Jawab benar dalam 3 detik."),
    "streak3": ("📅", "Rajin 3 Hari", "Streak belajar 3 hari berturut-turut."),
    "streak7": ("🗓️", "Rajin 7 Hari", "Streak belajar 7 hari berturut-turut."),
    "poin500": ("🏆", "Kolektor Poin", "Kumpulkan 500 poin."),
    "penjelajah": ("🧭", "Penjelajah", "Buka 10 tool yang berbeda."),
    "kartu": ("🃏", "Pembuat Kartu", "Buat 10 flashcard."),
    "harian": ("🎯", "Pejuang Harian", "Selesaikan tantangan harian."),
}

LEVELS = [(0, "BEGINNER", "🌱"), (50, "ADVANCED", "🥉"), (150, "EXPERT", "🥈"),
          (300, "MASTER", "🥇"), (500, "LEGEND", "🏆")]

# Mode kuis: nama -> detik per soal
QUIZ_SPEEDS = {"Santai (30 dtk)": 30, "Normal (20 dtk)": 20, "Kilat (10 dtk)": 10}


def daily_question(day):
    """Satu soal per hari, sama untuk semua orang pada hari itu."""
    rng = random.Random(day.toordinal() if isinstance(day, date) else int(day))
    q, opts, correct = QUIZ[rng.randrange(len(QUIZ))]
    order = list(range(len(opts)))
    rng.shuffle(order)
    return q, [opts[i] for i in order], order.index(correct)
