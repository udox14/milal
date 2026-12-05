# Aturan Wajib Proyek Syarah *al-Milal wan-Nihal* (`C:\DATA\milal`, repo `udox14/milal`)

Aturan ini melengkapi `PANDUAN.md` dan `PROGRES.md` (ketiganya wajib dibaca di awal sesi). Jangan membaca `data.json`, `sumber/*.txt` utuh, atau HTML di `dist/` secara langsung. Gunakan `ambil.py` dan `cari.py`.

## 1. Gerbang mutu (non-negotiable)
- Setiap halaman yang ditulis atau diubah **wajib lulus** `python3 cek_mutu.py <halaman/rentang>` dengan **`TOTAL ISSUES: 0`** sebelum `python3 build.py N`. bab.json: `python3 cek_mutu.py N`.
- `python3 build.py N` wajib selesai tanpa GALAT. Perbarui `PROGRES.md`, commit, dan push di akhir sesi.
- Sebelum bab dinyatakan selesai: `python3 cek_mutu.py N --lengkap` → 0.
- `AMBANG`, `KATALOG`, dan aturan keragaman SVG di `cek_mutu.py` hanya diubah atas permintaan Udox.

## 2. Setiap halaman lengkap, tanpa tier
- **Setiap halaman** memuat: terjemah utuh, ringkasan, kosakata, penjelasan + ≥ 1 SVG, peta posisi (`pp`), tanggapan Ahlussunnah dengan dalil (`ah`), catatan tahqiq (`kr`), pelajaran (`is`), miskonsepsi (`nt`). Pemecahan halaman **tidak boleh** menurunkan kedalaman.
- Kedalaman mengikuti **L** dan **jenis** (`firqah` / `tokoh` / `masalah` / `munazharah` / `bayan`), lihat PANDUAN §5. Jenis boleh ditimpa dengan `jn`, **tidak boleh diturunkan demi menghindari ambang**.
- Penjelasan **tidak mengulang isi matan**. Dilarang menyalin paragraf antar-halaman (anti-boilerplate); rujuk silang dengan menyebut nama bahasan.
- Halaman pembuka bab (`bab.json`) ditulis sebelum halaman pertama bab itu.

## 3. Matan, terjemah, riwayat
- `mt` opsional. Bila ditulis: harakat **Opsi B**. Kata, `<span class="q">`, dan `<p class="sh">` wajib tetap.
- `tr` **utuh** (≥ 95% panjang matan), natural, `<p>` **1-ke-1** dengan matan (judul `<p class="sh">` berpasangan). Ayat diberi rujukan *QS. s:a*.
- `tk`: setiap riwayat yang diperiksa dicatat `{r, s, d}`. **Jangan mengarang derajat** (PANDUAN §6).
- Salah ketik sumber yang mengubah makna: catat di `kr`, lalu perbaiki lewat `sumber/koreksi.json` ("ganti") + `python3 sumber/parse.py` (parse.py menolak bila halaman yang sudah disyarah bergeser).

## 4. Kutipan dan ayat
- Kotak kutipan Arab `<figure class="dalil">` **hanya dari Maqalat al-Islamiyyin, al-Farq bayna al-Firaq, atau al-Fishal** (`sumber/`), disalin dari `cari.py … --baris`, diuji `cari.py cek …`, dengan `<cite>` yang cocok (±1 halaman). **Dilarang** mengutip catatan muhaqqiq modern mana pun.
- Ayat di syarah **selalu** `<span class="ay" data-r="s:a">﴿…﴾</span>` dari `cari.py ayat s:a`. Ayat ≥ 5 kata Arab **wajib di baris tersendiri** `<p class="ayb">…</p>`.
- Rujukan lain: parafrase Indonesia dengan atribusi, tanpa kutipan Arab dan tanpa nomor halaman.

## 5. Sikap
- Ahlussunnah wal Jama'ah (Asy'ari–Maturidi), **adil dan santun**: pendapat lawan dipaparkan sekuat mungkin sebelum ditanggapi.
- Firqah yang masih hidup: posisinya diambil dari ulama mereka yang muktabar; **tanpa vonis kafir kepada individu atau komunitas hari ini**. Hukum dari ulama klasik dicatat sebagai pendapat ulama itu beserta konteksnya.

## 6. Visual
- Setiap `<svg>` wajib `data-bentuk` dari KATALOG (PANDUAN §10). **Jangan flowchart melulu**: bentuk mengikuti makna. `alur` ≤ 20% per bab, bentuk yang sama tidak boleh berturut-turut.
- Hanya kelas resmi `sv-*`, tanpa `#hex`, tanpa teks keluar bentuk atau saling tumpuk.

## 7. Gaya bahasa dan format
- Ramah pembaca umum, guru, dan siswa: hangat, natural, **tanpa jargon akademis Barat**, **tanpa kata "unit", "halaman", maupun kode internal** di teks pembaca; pakai "bahasan", "pembahasan", "uraian", atau nama firqahnya.
- Ejaan: **Al-Qur'an**, **taubat**, nama firqah sesuai daftar istilah baku di `PROGRES.md`. Transliterasi gaya seri (PANDUAN §8).
- Kosakata `mf`: persis `<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…`, **tanpa** `<thead>`/`<tbody>`; `mfn` = jumlah baris data.
- Peta posisi `pp`: header persis PANDUAN §6.
- Tokoh: `<b class="tkh" data-t="Kunci">` dan kunci wajib ada di `syarah/tokoh.json` (atau, saat kerja paralel, di berkas `syarah/tokoh-tambahan/NN-PAKET.json` milik agen itu; digabung dengan `gabung_tokoh.py`).
- Larangan: `<a href="#…">`; mengubah atau menghapus penanda ayat/sub-judul di `mt`; mengubah `data.json` dengan tangan.
