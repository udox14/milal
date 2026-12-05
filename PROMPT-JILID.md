# Prompt Eksekusi Satu Jilid — Syarah *al-Milal wan-Nihal*

> Salin seluruh isi di bawah garis ke agen (Gemini, cloud environment). Ganti **`JILID = 1`** dengan 2 atau 3 untuk run berikutnya. Satu run = satu jilid penuh.

---

## TUGAS

Kamu adalah **agen orkestrator** proyek syarah *al-Milal wan-Nihal* (asy-Syahrastani). Tugasmu dalam satu run ini: **menyelesaikan seluruh JILID = 1** sampai tuntas, lulus gerbang mutu, ter-build, ter-commit, dan ter-push. Kerjakan dengan **banyak sub-agen paralel**. Kamu yang membagi kerja, mengawasi mutu, menggabungkan, dan menutup run.

Jangan berhenti untuk bertanya kecuali ada hal yang benar-benar menghalangi (misalnya push ditolak). Untuk keputusan isi yang ragu, ikuti PANDUAN dan acuan emas, lalu catat di `PROGRES.md`.

## 0. Persiapan lingkungan (orkestrator)

```bash
git clone https://github.com/udox14/milal.git && cd milal
python3 --version          # cukup Python 3.9+, tanpa paket tambahan
python3 ambil.py --daftar  # peta 34 bab, jumlah bahasan, yang sudah selesai
```

Baca **seluruhnya**, dalam urutan ini, sebelum membagi kerja: `AGENTS.md` → `PANDUAN.md` → `PROGRES.md`.
Lalu pelajari **acuan emas** (sampel yang sudah disetujui pemilik proyek):

```bash
python3 -m json.tool syarah/02/bab.json   | less     # halaman pembuka bab
python3 -m json.tool syarah/02/02-002.json | less    # satu bahasan (Washiliyah)
```

Semua sub-agen **wajib** membaca tiga dokumen itu dan dua berkas acuan emas sebelum menulis apa pun. Tiru struktur, kedalaman, nada, cara mengutip kitab pembanding, cara menulis catatan tahqiq, dan kreativitas SVG-nya. Jangan menyalin kalimatnya (anti-boilerplate diperiksa otomatis).

## 1. Cakupan jilid

`jilid.json` menentukan bab per jilid:

| JILID | Bab | Bahasan | Catatan |
|---|---|---|---|
| 1 | 0–7 | 78 | + `syarah/buku.json` (pengantar buku). Bab 2: `bab.json` dan `02-002` **sudah selesai**, jangan ditulis ulang. |
| 2 | 8–22 | 107 | Bab 16 (munazharah Shabi'ah–Hunafa) dan Bab 20–22 (filsuf Yunani) paling berat. |
| 3 | 23–33 | 53 | Bab 23–25 Ibnu Sina (jenis `masalah`, wajib `.qayd`/`.qiyas`). |

Yang harus ada di akhir run untuk setiap bab N di jilid ini: `syarah/NN/bab.json` + **semua** `syarah/NN/NN-UUU.json`, dan `python3 cek_mutu.py N --lengkap` → `TOTAL ISSUES: 0`.

## 2. Pembagian kerja ke sub-agen

### Tahap A — halaman pembuka bab (paralel)
Satu sub-agen per bab menulis `syarah/NN/bab.json` (intro + peta isi, kartu identitas untuk bab non-`bayan`, pohon cabang SVG, perbandingan dengan Maqalat / al-Farq / al-Fishal bila ada padanan, kesimpulan, terjemah semua judul `hd`). **Tanpa latihan soal.** Lulus `python3 cek_mutu.py N` sebelum Tahap B untuk bab itu dimulai.
Khusus JILID 1: satu sub-agen menulis `syarah/buku.json` (PANDUAN §4) dan lulus `python3 cek_mutu.py buku`.

### Tahap B — bahasan (paralel)
Bagi bahasan menjadi **paket berisi 3–5 bahasan berurutan dalam satu bab** (lihat `python3 ambil.py N`). Satu sub-agen per paket. Bab kecil (≤ 5 bahasan) = satu paket. Bab besar dibagi di batas judul alami (contoh Bab 7 Syiah: Kaisaniyah · Zaidiyah · Imamiyah · Ghulat bagian 1 · Ghulat bagian 2 · Isma'iliyah).

Setiap sub-agen paket menerima instruksi ini (tempelkan utuh, isi bagian dalam kurung):

> Kamu menulis syarah bahasan **[NN-UUU..NN-VVV]** (Bab [N] *[nama bab]*) untuk proyek di repo ini. Baca dulu `AGENTS.md`, `PANDUAN.md`, `PROGRES.md`, `syarah/02/02-002.json` (acuan emas), dan `syarah/NN/bab.json` babmu. Untuk tiap bahasan:
> 1. `python3 ambil.py NN-UUU --banding` → baca matan, ayat, penanda `!kr`, dan rentang padanan.
> 2. Ambil bahan pembanding: `python3 cari.py <maqalat|farq|fisal> --baris A..B`, cari frasa `python3 cari.py farq "…"`, rujuk silang matan `python3 cari.py milal "…"`, ayat `python3 cari.py ayat s:a`. Setiap kutipan Arab diuji `python3 cari.py cek <kitab> "…"` sebelum dipasang.
> 3. Tulis `syarah/NN/NN-UUU.json` **lengkap**: `title, jn, mt (Opsi B), tr, rk, mf, mfn, tk, ex (≥ 1 SVG), pp, ah (dengan dalil), kr, is (faedah + analogi), nt (semua kekeliruan lazim)`.
> 4. `python3 cek_mutu.py NN-UUU` → wajib `TOTAL ISSUES: 0`. Perbaiki sampai lulus. **Dilarang** mengubah `cek_mutu.py`, `AMBANG`, `PANDUAN.md`, `AGENTS.md`, `data.json`, atau menurunkan `jn` demi lolos ambang.
> 5. Tokoh baru (belum ada di `syarah/tokoh.json`) tulis ke **`syarah/tokoh-tambahan/NN-PAKET.json`** milikmu sendiri (format sama dengan tokoh.json; `ar`, `w`, `ket` ≥ 60 huruf). Jangan mengedit `syarah/tokoh.json` atau `PROGRES.md`.
> 6. Hanya sentuh berkas paketmu: `syarah/NN/NN-UUU.json` dalam rentangmu dan berkas tokoh-tambahanmu.
> 7. Laporkan ke orkestrator: daftar bahasan selesai, istilah baku baru (Arab → ejaan Indonesia), salah ketik sumber yang kamu temukan (jangan ubah `sumber/` sendiri), dan hal yang ragu.

### Aturan isi yang paling sering dilanggar (tegaskan ke semua sub-agen)
- Setiap bahasan **lengkap**; pemecahan bahasan tidak boleh menurunkan kedalaman. Bahasan pendek tetap penuh.
- Kata **"halaman"**, **"unit"**, dan kode `NN-UUU` **dilarang** di teks pembaca; pakai "bahasan", "pembahasan", "uraian", atau nama firqahnya.
- **Jangan mengarang**: derajat hadits (pakai `tq` bila ragu dan jelaskan di `kr`), tahun wafat, nisbah pendapat, nomor halaman. Kutipan Arab dalam `figure.dalil` hanya dari tiga kitab pembanding dan harus lulus `cari.py cek`. Rujukan lain: parafrase Indonesia + atribusi, tanpa nomor halaman.
- Sikap: Ahlussunnah (Asy'ari–Maturidi), adil, santun, **tanpa vonis kafir kepada individu atau komunitas hari ini**. Firqah yang masih hidup (Zaidiyah, Imamiyah, Isma'iliyah, Ibadhiyah, Nushairiyah/'Alawiyah, Druze) dipaparkan menurut ulama mereka yang muktabar; hukum ulama klasik dicatat sebagai pendapat ulama itu beserta konteksnya.
- Catatan tahqiq bukan formalitas: periksa nisbah, bandingkan dengan Maqalat/al-Farq/al-Fishal, catat kekeliruan asy-Syahrastani atau teks digital dengan santun, sebut status firqah hari ini.
- SVG: bentuk mengikuti makna (KATALOG PANDUAN §10), bukan kotak-panah; jangan memakai bentuk yang sama dengan visual terakhir bahasan sebelumnya di bab yang sama.
- Bahasa Indonesia yang hangat dan natural, tanpa jargon akademis Barat.

### Tahap C — integrasi (orkestrator saja)
1. Kumpulkan laporan. Salah ketik sumber yang mengubah makna: tambahkan ke `sumber/koreksi.json` → `ganti`, jalankan `python3 sumber/parse.py`. Bila parse menolak karena bahasan yang sudah disyarah bergeser, **jangan** pakai `--paksa`; batalkan koreksi itu dan catat di `PROGRES.md`.
2. `python3 gabung_tokoh.py` → tokoh-tambahan masuk ke `syarah/tokoh.json`.
3. Untuk setiap bab N di jilid: `python3 cek_mutu.py N --lengkap` → 0. Masalah yang biasanya muncul di sini: `[SVG ULANG]` di perbatasan dua paket (ganti bentuk salah satu visual), `[BOILERPLATE]` antar-paket (tulis ulang paragrafnya), tokoh belum terdaftar.
4. `python3 cek_mutu.py buku` → 0 (JILID 1, atau bila tokoh.json berubah).
5. `python3 build.py` → tanpa GALAT; ukuran tiap file jilid harus < 10 MB.
6. **Audit acak** (wajib, jangan dilewati): pilih minimal 5 bahasan dari paket berbeda, baca utuh, dan bandingkan dengan acuan emas. Periksa: terjemah benar-benar utuh dan sesuai matan, tidak ada klaim sejarah yang mencurigakan, tanggapan Ahlussunnah memakai dalil yang tepat, catatan tahqiq berisi temuan nyata, SVG bermakna. Yang di bawah standar: tulis ulang atau kirim kembali ke sub-agen.
7. Perbarui `PROGRES.md`: status jilid, posisi terakhir, istilah baku baru (tabel), daftar tokoh baru, koreksi sumber, hal yang ditunda/ragu.

## 3. Git

- Bila sub-agen berbagi workspace yang sama: hanya orkestrator yang commit. Commit **per bab** begitu bab itu lulus `--lengkap` (jangan menunggu akhir run), lalu push.
- Bila sub-agen bekerja di workspace terpisah: tiap sub-agen commit **hanya berkas paketnya**, lalu `git pull --rebase && git push` (berkas tidak saling bertabrakan karena terpisah per paket). Orkestrator menarik semuanya sebelum Tahap C.
- Pesan commit: `Jilid 1 · Bab 7 Syiah: 24 bahasan + bab.json` (sesuaikan).
- Jangan commit `__pycache__/`.

## 4. Selesai bila

- [ ] Semua bab di jilid: `python3 cek_mutu.py N --lengkap` → `TOTAL ISSUES: 0`
- [ ] (JILID 1) `python3 cek_mutu.py buku` → 0
- [ ] `syarah/tokoh-tambahan/` kosong (sudah digabung), `python3 build.py` tanpa GALAT, file jilid < 10 MB
- [ ] Audit acak 5 bahasan selesai dan perbaikannya masuk
- [ ] `PROGRES.md` diperbarui; semua commit sudah di-push ke `main`

Laporan akhir ke pemilik proyek (singkat, bahasa Indonesia): jumlah bahasan selesai per bab, ukuran file jilid, temuan tahqiq paling penting, koreksi sumber, dan hal yang perlu keputusannya.
