FAIRUS ULTIMATE SUITE (v5.0)
Aplikasi Python berbasis Streamlit: 52 tool dalam 11 kategori (matematika, keuangan, belajar, kesehatan, teks, developer, kreatif, waktu, game, utilitas). Tampilan modern gelap bergaya neon (bisa diganti terang), efek pembuka, efek scroll dua arah, dan pencarian cepat.

File yang harus ada di repository
app.py  data.py  store.py  quiz.py  steps.py  finance.py  ui.py  art.py  fx.py  fx_assets.py
tools_classic.py  tools_math.py  tools_new.py  tools_extra.py  tools_life.py
tools_text.py  tools_dev.py  tools_creative.py  tools_time.py  tools_fun.py
requirements.txt
.streamlit/config.toml
fx_assets.py dibuat otomatis dari dev/fx.css dan dev/fx.js (folder dev/ opsional).

Menjalankan
Python 3.9 atau lebih baru, lalu pip install -r requirements.txt
streamlit run app.py
Deploy
Upload semua file ke GitHub, buka https://share.streamlit.io, pilih repo, branch main, file app.py.

Menambah tool baru
Tulis fungsi page_xxx() yang memanggil page_title("🆕 Nama Tool").
Daftarkan di PAGES pada app.py.
Tambahkan baris ("🆕 Nama Tool", "deskripsi", "Kategori") di data.TOOLS.
Mengedit tampilan
Ubah dev/fx.css atau dev/fx.js, lalu jalankan python dev/build.py.

Data tersimpan
Poin, lencana, streak, favorit, flashcard, kebiasaan, hitung mundur, tugas, catatan, dan riwayat disimpan di browser pengguna (localStorage), bukan di server. Menu Tentang punya cadangan dan pemulihan data. Jam dan streak memakai WIB.

Catatan
Animasi GSAP, ScrollTrigger, dan Lenis dimuat dari CDN jsDelivr. Kalau gagal, semua konten dan fitur dasar tetap jalan.
Kalau terasa berat di HP, aktifkan Mode hemat di pengaturan (ikon ⚙️).
Kurs mata uang adalah angka contoh. Hitungan kesehatan hanya perkiraan umum, bukan nasihat medis.
