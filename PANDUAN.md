# PANDUAN Syarah *al-Milal wan-Nihal*

> **Status: DIKUNCI v1.0 (2026-12-05)** setelah sampel (`syarah/02/bab.json` + `syarah/02/02-002.json` Washiliyah) disetujui Udox. Sampel itu adalah **acuan emas**: tiru struktur, kedalaman, nada, dan cara memakai kitab pembanding. Panduan ini, `AGENTS.md`, dan `AMBANG` di `cek_mutu.py` hanya diubah atas permintaan Udox.

## 1. Tujuan

Buku digital *al-Milal wan-Nihal* karya Abul Fath Muhammad bin 'Abdul Karim asy-Syahrastani (w. 548 H/1153 M) untuk pembaca web Maktabah/Kitabuna. Isinya matan Arab, terjemah utuh, dan penjelasan. Kitab ini tidak punya syarah. Karena itu, lapisan penjelasan dibangun sendiri dengan pembanding tiga kitab firaq: *Maqalat al-Islamiyyin* (al-Asy'ari), *al-Farq bayna al-Firaq* (al-Baghdadi), dan *al-Fishal* (Ibnu Hazm).

Watak kitabnya: **deskriptif dan ringkas**. Asy-Syahrastani menyusun per firqah dan per tokoh, memaparkan pendapat mereka dengan istilah mereka sendiri, dan jarang memvonis. Ia sering menyebut nama tanpa keterangan, memakai istilah kalam dan falsafah yang padat, dan kadang keliru menisbahkan. Tugas penjelasan:

1. **membedah ajaran**: apa maksud tiap pendapat, istilah apa yang dipakai, dan apa akar masalahnya (bukan parafrase matan);
2. **melacak tokoh dan sejarah**: siapa pendirinya, kapan dan di mana, dari firqah mana ia bercabang, dan apakah masih ada hari ini;
3. **membandingkan** dengan al-Asy'ari, al-Baghdadi, dan Ibnu Hazm (sepakat, berbeda, menambah);
4. **men-tahqiq**: nisbah yang diperselisihkan, bantahan dari sumber firqah itu sendiri, kekeliruan asy-Syahrastani, riwayat dan derajatnya;
5. **menanggapi** dari posisi Ahlussunnah wal Jama'ah (Asy'ari–Maturidi) dengan dalil, **adil dan santun, tanpa gaya polemik**;
6. **membumikan** untuk pengajaran (akidah dan sejarah pemikiran Islam di MA/pesantren): cara menjelaskan ke siswa, kekeliruan yang lazim.

Pembaca sasaran: guru dan siswa MA, santri, dan pembaca umum yang serius. Dikerjakan halaman demi halaman, lintas chat.

### Sikap buku ini
- Berpijak pada **Ahlussunnah wal Jama'ah (Asy'ari–Maturidi)**, sejalan dengan asy-Syahrastani sendiri.
- **Adil kepada lawan**: pendapat suatu firqah dipaparkan sekuat mungkin sebelum ditanggapi. Bila sumber firqah itu sendiri berbeda dengan nukilan asy-Syahrastani, sebutkan.
- **Firqah yang masih hidup** (Ibadhiyah, Zaidiyah, Imamiyah Itsna 'Asyariyah, Isma'iliyah, 'Alawiyah/Nushairiyah, Druze, dll.) disebut dengan nama yang mereka pakai, posisinya diambil dari ulama mereka yang muktabar, dan **tidak ada vonis kafir kepada individu atau komunitas hari ini**. Hukum yang dinukil dari ulama klasik dicatat sebagai pendapat ulama itu, beserta konteksnya.
- Pandangan Atsari/Salafi dicatat singkat dan netral bila relevan (sifat, istiwa', kalam), tanpa memvonis.
- Bab filsafat: paparkan dengan jernih, lalu tanggapi lewat jalur mutakallimin (al-Ghazali dalam *Tahafut al-Falasifah*, ar-Razi, dll.).

## 2. Isi folder `C:\DATA\milal`

| File | Fungsi | Diubah? |
|---|---|---|
| `PANDUAN.md` | aturan ini | hanya bila Udox minta (setelah dikunci) |
| `AGENTS.md` | aturan wajib ringkas (gerbang mutu, larangan) | hanya bila Udox minta |
| `PROGRES.md` | status, istilah baku, catatan antar-chat | **ya, tiap akhir chat** |
| `data.json` | kerangka: 34 bab, 238 halaman | jangan (hasil `sumber/parse.py`) |
| `syarah/buku.json` | pengantar buku + peta seluruh kitab | ya, sekali |
| `syarah/tokoh.json` | daftar tokoh untuk popup | **ya, bertambah** |
| `syarah/tokoh-tambahan/BB.json` | tokoh baru per bab saat banyak agen bekerja paralel (format sama dengan tokoh.json) | ya; digabung oleh `gabung_tokoh.py` |
| `gabung_tokoh.py` | memindahkan isi `tokoh-tambahan/` ke `tokoh.json` (dijalankan satu agen saja, di akhir) | tidak |
| `syarah/NN/bab.json` | isian halaman pembuka bab | **ya** |
| `syarah/NN/NN-UUU.json` | isian satu halaman | **ya, ini kerjanya** |
| `alat.py` | pustaka bersama (tidak dijalankan langsung) | tidak |
| `ambil.py` | bahan kerja: peta bab, matan halaman, ayat, padanan di kitab pembanding | tidak |
| `cari.py` | ayat (rasm Utsmani + terjemah Kemenag), pencarian dan kutipan kitab pembanding, pencarian matan | tidak |
| `cek_mutu.py` | gerbang mutu (harus `TOTAL ISSUES: 0`) | `AMBANG` hanya bila Udox minta |
| `build.py` | validasi, gabung, tulis `dist/*.html`, ringkasan PROGRES | tidak |
| `template.html`, `style.css` | pembaca (tema **Zamrud Tinta + Kunyit**) | hanya bila perlu fitur baru |
| `jilid.json` | **3 jilid HTML** mengikuti 3 jilid cetakan al-Wakil | tidak |
| `sumber/` | teks sumber, pengurai, peta padanan, koreksi (lihat `sumber/README.md`) | sumber baru disimpan di sini |

## 3. Alur satu chat

1. Baca `PANDUAN.md`, `AGENTS.md`, `PROGRES.md` (cukup tiga ini). **Jangan** membaca `data.json`, `sumber/*.txt` utuh, atau `dist/`.
2. `python3 ambil.py N` → peta Bab N: judul bertingkat dan daftar halaman (id, halaman cetak, L, tebakan jenis, jumlah ayat, paragraf riwayat, `!kr` = catatan tahqiq diperketat). Tambah `--banding` untuk melihat rentang padanan.
3. Per halaman: `python3 ambil.py NN-UUU --banding` → jalur judul, matan polos, ayat dalam matan beserta rujukannya, penanda tahqiq, dan rentang padanan di Maqalat / al-Farq / al-Fishal.
4. Ambil isi padanan **sepotong-sepotong**: `python3 cari.py farq --baris A..B` (maks 400 baris). Cari frasa: `python3 cari.py maqalat "واصل"`. Rujuk silang di matan sendiri: `python3 cari.py milal "المنزلة بين المنزلتين"`. Ayat: `python3 cari.py ayat 2:106`.
5. Sekali per bab, sebelum halaman pertamanya: tulis `syarah/NN/bab.json` (§4).
6. Tulis `syarah/NN/NN-UUU.json` (§4).
7. `python3 cek_mutu.py NN-UUU` (atau rentang `NN-UUU..NN-VVV`) → harus `TOTAL ISSUES: 0`. Untuk bab.json: `python3 cek_mutu.py N`.
8. `python3 build.py N` → tanpa GALAT.
9. Perbarui `PROGRES.md`: halaman selesai, posisi terakhir, istilah baku baru, tokoh baru, hal yang ditunda. Commit dan push.
10. Laporkan singkat ke Udox: halaman yang selesai, ukuran file, hal yang perlu keputusannya.

Target per chat: kira-kira 3–5 halaman (rata-rata ±2.700 huruf matan). Akhir bab: `python3 cek_mutu.py N --lengkap`.

## 4. Format file

### Prinsip: setiap halaman lengkap
Pemecahan halaman hanya untuk kenyamanan baca. **Setiap halaman wajib memuat semua komponen** di bawah ini, dengan kedalaman penuh. Kalau satu firqah dipecah jadi lima halaman, penjelasannya juga lima kali lipat, bukan isi yang sama disebar ke lima halaman. Setiap halaman harus bisa dibaca sendiri: hal penting yang sudah dijelaskan di halaman lain diringkas ulang secukupnya dengan rujuk silang ("lihat bahasan Washiliyah"), bukan "lihat halaman sebelumnya". (Kata "halaman" hanya dipakai di dokumen kerja ini; di teks pembaca selalu "bahasan"/"uraian", §8.) Isi kitab tidak boleh dikurangi sedikit pun; yang boleh hanya menambah.

### `syarah/NN/NN-UUU.json`
```json
{
  "id": "02-002",
  "title": "Washiliyah dan Empat Pokok Iktizal",
  "jn": "firqah",
  "mt": "<p>…opsional: matan berharakat Opsi B…</p>",
  "tr": "<p class=\"sh\">…terjemah judul…</p><p>…terjemah utuh…</p>",
  "rk": "<ol class=\"rk\"><li>…</li></ol>",
  "mf": "<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…</table>", "mfn": 6,
  "tk": [{"r": "<span class=\"ai\" lang=\"ar\">الْقَدَرِيَّةُ مَجُوسُ هَذِهِ الْأُمَّةِ</span>", "s": "Abu Dawud no. 4691, dari Ibnu 'Umar", "d": "hs"}],
  "ex": "<h4>1. …</h4><p>…</p><figure class=\"viz\">…<svg data-bentuk=\"…\">…</svg>…</figure>",
  "pp": "<div class=\"tbl pp\"><table><tr><th>Masalah</th><th>Pendapat yang dibahas</th><th>Ahlussunnah</th><th>Keterangan</th></tr>…</table></div>",
  "ah": "<p>…tanggapan Ahlussunnah…</p><div class=\"hujjah\"><p>…</p></div>",
  "kr": "<p>…catatan tahqiq…</p>",
  "is": "<p>…pelajaran dan pengajaran…</p>",
  "nt": "<section class=\"nb nb-k\">…</section>",
  "catatan": "bebas, tidak ditampilkan"
}
```

| Isian | Tampil sebagai | Isi |
|---|---|---|
| `title` | judul halaman | 2–9 kata, tema halaman |
| `jn` | label jenis | timpa tebakan bila keliru: `firqah` / `tokoh` / `masalah` / `munazharah` / `bayan` (§5). Jangan menurunkan jenis demi menghindari ambang. |
| `mt` | matan | **opsional**. Bila ditulis: **harakat Opsi B** (hadits, atsar, syair, istilah kunci, nama yang rawan salah baca diberi harakat; prosa gundul). `<span class="q">` dan `<p class="sh">` wajib tetap, kata tidak boleh berubah. Paragraf panjang boleh dipecah `</p><p>`. |
| `tr` | Terjemah | **utuh** (≥ 95% panjang matan), natural, **jumlah `<p>` 1-ke-1 dengan matan**, judul `<p class="sh">` berpasangan. Ayat ditulis miring dengan rujukan (*QS. 3:19*). |
| `rk` | Ringkasan Inti | 3–6 butir benang merah |
| `mf` + `mfn` | Kosakata | tabel 3 kolom (§9): istilah kalam, falsafah, nama firqah; default tertutup |
| `tk` | Takhrij Riwayat | riwayat (hadits/atsar) di matan yang **sudah diperiksa**: `r`, `s`, `d` (§6). Minimal setengah jumlah paragraf riwayat dari `ambil.py` (dibulatkan ke atas). |
| `ex` | Penjelasan | `<h4>1. …</h4>` bernomor: konteks dan tokoh, bedah tiap pendapat dan istilahnya, akar masalah, perbandingan dengan kitab pembanding, dan **minimal satu visual SVG** (§10). **Bukan parafrase matan.** |
| `pp` | Peta Posisi | tabel 4 kolom persis (§6): tiap masalah yang dibahas di halaman ini, pendapat yang dibahas, posisi Ahlussunnah, keterangan (firqah lain yang sepakat/berbeda, catatan). |
| `ah` | Tanggapan Ahlussunnah | posisi Asy'ari–Maturidi atas pendapat di halaman ini **dengan dalil**: ayat (`<span class="ay">`), kutipan pembanding (`figure.dalil`), atau `<div class="hujjah">` untuk dalil akal. Adil, santun, tanpa polemik. |
| `kr` | Catatan Tahqiq | wajib di setiap halaman (§11): nisbah, sumber, kekeliruan, perkembangan sesudahnya. |
| `is` | Pelajaran dan Pengajaran | faedah (`.cards`) dan **analogi untuk mengajarkannya** (`<div class="kasus"><b>Analogi untuk mengajarkan</b>…</div>`). **Kekeliruan yang lazim tidak ditaruh di sini**, tetapi di `nt`. |
| `nt` | Miskonsepsi | `<section class="nb nb-k">` berisi `.kr` (Keliru / Yang benar): **semua** kekeliruan yang lazim, termasuk salah paham siswa/pembaca. |

### `syarah/NN/bab.json` (halaman pembuka bab)
```json
{
  "kn": 2,
  "id": "Mu'tazilah",
  "intro": "<p>…kemunculan, kedudukan, isi bab ini, kaitan dengan bab lain…</p><div class=\"peta\">…</div>",
  "kartu": "<div class=\"kartu-firqah\"><h5>Mu'tazilah <span class=\"ar\" lang=\"ar\">المعتزلة</span></h5><dl><dt>Tokoh</dt><dd>…</dd><dt>Masa</dt><dd>…</dd><dt>Wilayah</dt><dd>…</dd><dt>Induk</dt><dd>…</dd><dt>Status kini</dt><dd>…</dd></dl></div>",
  "pohon": "<figure class=\"viz\"><p class=\"vt\">…</p><svg data-bentuk=\"pohon\" …>…</svg><figcaption>…</figcaption></figure>",
  "banding": "<p>…sepakat/berbeda/menambah dibanding Maqalat, al-Farq, al-Fishal…</p><figure class=\"dalil\">…</figure>",
  "ks": "<ol class=\"ksl\"><li>…</li></ol>",
  "hd": {"0": "1. Washiliyah", "1": "2. Hudzailiyah"},
  "catatan": ""
}
```
- `intro` ≥ 1.500 huruf, ditutup `<div class="peta">` dengan `<div class="cNs"><b>…</b><small>…</small></div>` (peta isi bab, tiap butir menunjuk bahasan).
- `kartu`: **wajib** untuk bab berjenis bukan `bayan` (lihat `ambil.py N`, "jenis bab"). Baris `<dt>` minimal: **Tokoh, Masa, Wilayah, Status kini** (boleh tambah Induk, Julukan, Kitab rujukan, dll.).
- `pohon`: satu visual cabang-cabang bab (bentuk `pohon` / `sungai` / `radial` / `simpul` / `timeline` / `peta` / `kosmos`).
- `banding` ≥ 800 huruf dengan minimal 1 kutipan dari **tiap** kitab pembanding yang dipetakan untuk bab itu (lihat `ambil.py N --banding`). Bab tanpa padanan boleh mengosongkannya.
- `ks`: 4–8 butir kesimpulan. **Tanpa latihan soal** (keputusan Udox: al-Milal bukan bahan ujian; yang bukan dari kitab dibatasi pada alat bantu memahami).
- `hd`: terjemah **semua** judul di bab (indeks dari `ambil.py N`).

### `syarah/buku.json` (sekali)
`{"pengantar": "<p>…</p>", "peta": "<figure class=\"viz\">…<svg data-bentuk=\"…\">…</svg>…</figure>"}`. Isi pengantar (≥ 3.000 huruf): biografi asy-Syahrastani (termasuk tuduhan condong ke Isma'iliyah dan duduk perkaranya), kedudukan *al-Milal* di antara kitab firaq, metode beliau (empat kaidah, penyusunan per tokoh, tartib hisabi (susunan berhitung)), sikap buku digital ini (§1), dan cara membacanya.

### `syarah/tokoh.json`
```json
{"Washil bin 'Atha'": {"ar": "واصل بن عطاء", "w": "w. 131 H", "ket": "<p>Pendiri Mu'tazilah, murid al-Hasan al-Bashri …≥ 60 huruf…</p>"}}
```
Di teks: `<b class="tkh" data-t="Washil bin 'Atha'">Washil bin 'Atha'</b>` → popup. Tokoh diberi tanda ini pada **penyebutan pertama di setiap halaman**. Kunci = ejaan baku Indonesia. Daftar tokoh yang sudah ada tercatat di `PROGRES.md`. Filsuf Yunani memakai ejaan Indonesia yang lazim (Thales, Anaxagoras, Empedokles, Pythagoras, Sokrates, Plato, Aristoteles, Plotinus, Porfirius) dengan nama Arab di `ar`.

## 5. Kedalaman: proporsional, menurut jenis (tanpa tier)

**L** = panjang matan halaman (huruf, terlihat di `ambil.py`). Angka pasti ada di `AMBANG` (`cek_mutu.py`).

| Jenis | Ciri | Fokus | `ex` minimal | Wajib tambahan |
|---|---|---|---|---|
| **firqah** | profil dan pendapat satu firqah/sub-firqah | tokoh, akar, bedah tiap pendapat | 0,9 × L (min 2.400) | tokoh utama bertanda `b.tkh` |
| **tokoh** | pendapat/hikmah seorang filsuf atau hakim | siapa dia sebenarnya, maksud pendapatnya, ketepatan nukilan | 0,9 × L (min 2.400) | tokoh bertanda `b.tkh` |
| **masalah** | satu masalah kalam/falsafah (mis. masail Ibnu Sina) | bedah istilah, susunan dalil, titik kritis | 1,0 × L (min 2.600) | `.qayd` atau `.qiyas` |
| **munazharah** | debat (Shabi'ah vs Hunafa', Ibrahim vs penyembah bintang) | argumen tiap pihak dan jawabannya | 1,0 × L (min 2.600) | ≥ 1 kartu `.syubhat`; ≥ 2 `.kr` di `nt` |
| **bayan** | muqaddimah, pengantar, ijtihad, ilmu dan tradisi Arab | kaidah, pembagian, contoh | 0,85 × L (min 2.300) | `.cards` di `is` |

Ketentuan umum untuk **semua** halaman:
- `<h4>` bernomor: 3 + L/1.600–2.000.
- **Minimal satu SVG** di `ex` (apa pun L-nya).
- Kosakata `max(4, L/800)` baris (maks 12).
- Peta posisi `max(3, L/900)` baris (maks 8), isi kolom 2–4 rata-rata ≥ 90 huruf per baris.
- Tanggapan Ahlussunnah ≥ max(700, 0,25 × L) huruf (masalah: 800 / 0,30; bayan: 600 / 0,20), dengan dalil.
- Catatan tahqiq ≥ 400 huruf; **≥ 700 bila `ambil.py` menandai `!kr`**.
- `is` ≥ 10–12% L (min 500).
- Halaman dengan L ≥ 3.500 di bab yang punya padanan: **≥ 1 kutipan** kitab pembanding.

## 6. Komponen wajib (HTML persis)

**Peta posisi (`pp`)**: header persis seperti ini, 4 kolom.
```html
<div class="tbl pp"><table><tr><th>Masalah</th><th>Pendapat yang dibahas</th><th>Ahlussunnah</th><th>Keterangan</th></tr>
<tr><td>Sifat Allah</td><td>Dinafikan: Allah 'alim bi dzatihi tanpa sifat ilmu</td><td>Sifat ma'ani qadim, qa'im bi dzatihi</td><td>Sejalan dengan Jahmiyah; kelak Abu Hasyim menyebutnya "ahwal"</td></tr></table></div>
```
Untuk halaman yang bukan firqah (muqaddimah, filsafat, tradisi Arab), kolom kedua berisi pendapat/klaim yang dibahas di halaman itu (asy-Syahrastani, filsuf, kaum Jahiliyah).

**Tanggapan Ahlussunnah (`ah`)**: prosa + dalil. Dalil akal memakai:
```html
<div class="hujjah"><p>…susunan argumen akal…</p></div>
```
**Kartu identitas (`bab.json` → `kartu`)**
```html
<div class="kartu-firqah"><h5>Khawarij <span class="ar" lang="ar">الخوارج</span></h5><dl>
<dt>Tokoh</dt><dd>…</dd><dt>Masa</dt><dd>…</dd><dt>Wilayah</dt><dd>…</dd><dt>Induk</dt><dd>…</dd><dt>Status kini</dt><dd>…</dd></dl></div>
```
**Bedah istilah (masalah)**
```html
<div class="qayd"><p class="qd-def" lang="ar">وَاجِبُ الْوُجُودِ</p><ol>
<li><b lang="ar">وَاجِبُ</b> … <span class="pill p-good">memasukkan</span> … <span class="pill p-bad">mengeluarkan</span> …</li></ol></div>
```
**Susunan dalil**
```html
<div class="qiyas"><div><small>Muqaddimah</small>…</div><div><small>Muqaddimah</small>…</div>
<div class="q-x">↓</div><div class="q-n"><small>Natijah</small>…</div></div>
```
**Kartu syubhat/munazharah** (tutup **persis** dengan `</div><!--/syubhat-->`)
```html
<div class="syubhat"><p class="sy-q">…argumen yang dibantah…</p><p class="sy-src">Diusung: …</p>
<ol class="sy-a"><li>…jawaban langkah 1…</li><li>…</li></ol>
<p class="sy-k">…penguatan dari ulama lain / kitab pembanding…</p>
<p class="sy-ajar">…cara menjelaskannya ke siswa…</p></div><!--/syubhat-->
```
**Tarjih** (opsional, bila ada khilaf internal): `<div class="tarjih"><b>…</b><p>…</p></div>`.

**Ayat di syarah**: selalu disalin dari `python3 cari.py ayat s:a`: `<span class="ay" data-r="3:19">﴿…﴾</span>`. Ayat ≥ 5 kata Arab **wajib di baris tersendiri** `<p class="ayb"><span class="ay" data-r="…">﴿…﴾</span></p>`.

**Takhrij riwayat (`tk`)**: kode derajat `sh` shahih · `hs` hasan · `df` dha'if · `mw` maudhu' · `la` tidak ditemukan asalnya · `mq` mauquf · `mqt` maqthu' · `tq` hanya menyebut sumber. **Jangan mengarang derajat.** Bila tidak yakin, pakai `tq` dan jelaskan di `kr`. Hadits iftiraq (73 golongan) wajib dibahas jalur dan perbedaan redaksinya ("al-jama'ah", "ma ana 'alaihi wa ashhabi") di catatan tahqiq halaman tempat ia muncul.

## 7. Rujukan dan aturan nukilan

- **Pembanding** (ada di `sumber/`, boleh dikutip berbahasa Arab):
  - *Maqalat al-Islamiyyin wa Ikhtilaf al-Mushallin*, Abul Hasan al-Asy'ari (w. 324 H), ed. Hellmut Ritter, Wiesbaden 1400 H/1980 (cet. 3).
  - *al-Farq bayna al-Firaq*, 'Abdul Qahir al-Baghdadi (w. 429 H), Dar al-Afaq al-Jadidah, Beirut 1977.
  - *al-Fishal fi al-Milal wa al-Ahwa' wa an-Nihal*, Ibnu Hazm (w. 456 H), Maktabah al-Khanji, Kairo, 5 jilid.
  - Ketiganya dari korpus OpenITI (teks Syamilah).
- **Kotak kutipan Arab (`figure.dalil`) hanya dari tiga kitab itu.** Salin dari keluaran `cari.py … --baris`, bukan dari ingatan. Uji dulu dengan `cari.py cek farq "…"`. Halaman `<cite>` dari penanda `‹akhir hlm. j/h›` (±1 diterima). Format cite: `Maqalat al-Islamiyyin, 1/164` · `al-Farq bayna al-Firaq, 1/114` · `al-Fishal, 4/198`.
- **Catatan kaki muhaqqiq modern tidak dipakai**: catatan al-Wakil (edisi matan) tidak ada di sumber dan memang tidak boleh dikutip, begitu pula pengantar/catatan muhaqqiq kitab pembanding.
- Ejaan boleh dirapikan (hamzah, ya/alif maqshurah, ta marbuthah). `cek_mutu` menerima kutipan bila ≥ 90% katanya cocok berurutan.
- **Rujukan lain** (tidak ada di `sumber/`), ditulis sebagai **parafrase Indonesia dengan atribusi**, tanpa kutipan Arab dan tanpa nomor halaman: *al-Ibanah* dan *al-Luma'* (al-Asy'ari), *Ushul ad-Din* (al-Baghdadi), *at-Tabshir fi ad-Din* (al-Isfarayini), *Tabshirat al-Adillah* (Abul Mu'in an-Nasafi), *Nihayat al-Iqdam* (asy-Syahrastani sendiri), *Tahafut al-Falasifah* dan *Fadha'ih al-Bathiniyyah* (al-Ghazali), *I'tiqadat Firaq al-Muslimin* (ar-Razi), *al-Mawaqif* dan syarahnya, *Firaq asy-Syi'ah* (an-Naubakhti), sumber Ibadhi/Zaidi/Imami/Isma'ili yang muktabar untuk catatan tahqiq, kitab hadits dan rijal, serta ensiklopedia/kajian modern yang tepercaya untuk data sejarah.
- Bila asy-Syahrastani menukil dari al-Ka'bi, al-Asy'ari, atau al-Baghdadi, tunjukkan teks aslinya bila ada di `sumber/` dan berguna.

## 8. Gaya bahasa

- Bahasa Indonesia baku yang **natural, hangat, mengalir**, seperti guru yang menerangkan di kelas. Bukan terjemahan kaku, bukan makalah jurnal.
- **Dilarang jargon akademis Barat** (*epistemologis, ontologis, eksistensial, pedagogis, retoris, dialektis, hermeneutik, diskursus, paradigma, konstruksi, heresiografi, doksografi*, dll.; `cek_mutu` memeriksanya). Istilah Arab dipakai dengan arti sederhananya langsung.
- **Dilarang menyebut kata "unit", "halaman", maupun kode internal (`02-002`)** di teks pembaca (keputusan Udox: pembaca tidak perlu tahu bahwa teks dipecah per halaman). Pakai **"bahasan"**, **"pembahasan"**, **"uraian"**, **"bagian"**, atau nama firqah/tokohnya ("uraian Washiliyah ini", "bahasan Nazhzhamiyah nanti"). `cek_mutu` memeriksanya.
- Ejaan baku: **Al-Qur'an**, **taubat**, *Ahlussunnah wal Jama'ah*, *Mu'tazilah*, *Khawarij*, *Syiah*, *Murji'ah*, *Jabriyah*, *Shifatiyah*, *Asy'ariyah*, *Karramiyah*, *Musyabbihah*, *Isma'iliyah*, *Imamiyah*, *Zaidiyah*, *Ibadhiyah*, *Majusi*, *Shabi'ah*, *Barahimah*. Istilah baru dicatat di `PROGRES.md`.
- Transliterasi miring `<em>`: *'ain* = ', *hamzah* = ', *al-* bersambung (*asy-Syahrastani*, *an-Nazhzham*), tanpa titik/garis diakritik. Nama lazim pakai ejaan Indonesia.
- Arab di prosa: `<span lang="ar">…</span>`. Lafaz yang dibahas: `<span class="ai" lang="ar">`.
- ﷺ untuk Nabi. *radhiyallahu 'anhu/'anha/'anhuma* ditulis lengkap di terjemah. *rahimahullah* untuk ulama Ahlussunnah.
- Hormat kepada asy-Syahrastani tetapi jujur: nukilan yang keliru atau lemah dikoreksi dengan santun beserta alasannya.

## 9. Katalog komponen (CSS ada di `style.css`)

Semua komponen seri berlaku: `.viz`, `.flow` (dibatasi, §10), `.fork`, `.ladder`, `.tbl` / `.tbl cmp`, kosakata, `.irab`, `.faidah`, `.kisah`, `.kasus`, `.cards`, `.kr-box`, `.nb-k` / `.kr`, `.peta`, `.ksl`, `.pill`, `.qayd`, `.qiyas`, `.tarjih`, `.syubhat`. Ditambah komponen khusus al-Milal: `.tbl.pp`, `.hujjah`, `.kartu-firqah` (§6).

**Kosakata (`mf`)**: persis 3 kolom, **tanpa** `<thead>`/`<tbody>`.
```html
<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>
<tr><td><span class="lf">الْمَنْزِلَةُ</span><span class="sr">نَزَلَ – يَنْزِلُ – مَنْزِلَةً</span></td><td>kedudukan</td><td>…≥ 40 huruf…</td></tr></table>
```
Kolom 1: lafaz berharakat dan `.sr` (tashrif atau mufrad/jamak) di ≥ 80% baris. Kolom 2: arti ringkas. Kolom 3: rata-rata ≥ 75 huruf.

**Kotak kutipan pembanding**
```html
<figure class="dalil"><p class="dq" lang="ar">…teks dari cari.py…</p><figcaption>"…terjemah…"</figcaption><cite>al-Farq bayna al-Firaq, 1/114</cite></figure>
```
**Miskonsepsi (`nt`)**
```html
<section class="nb nb-k"><h5>Kekeliruan yang sering terjadi</h5>
<div class="kr"><div class="k-x"><span class="tag">Keliru</span><p>…</p></div><div class="k-b"><span class="tag">Yang benar</span><p>…</p></div></div></section>
```

## 10. SVG harus kreatif, bukan flowchart melulu

**Prinsip**: bentuk visual mengikuti **makna** bahasannya. Percabangan firqah berbentuk pohon atau sungai. Rentang pendapat (jabr ↔ qadar) berbentuk spektrum. Tarjih berbentuk timbangan. Kosmologi emanasi Ibnu Sina berbentuk lapisan falak. Dualisme Majusi berbentuk cermin terang–gelap. Kotak-kotak bersambung panah adalah pilihan terakhir.

Setiap `<svg>` **wajib** punya `data-bentuk` dari KATALOG:

| `data-bentuk` | Cocok untuk | Gagasan bentuk |
|---|---|---|
| `pohon` | percabangan firqah, pembagian | batang–cabang–daun melengkung (bukan kotak berjajar) |
| `sungai` | silsilah guru–murid, pecahan dari satu induk | aliran bercabang dari mata air ke muara |
| `timeline` | urutan peristiwa, imam, masa tokoh | garis waktu, titik peristiwa, label tahun |
| `peta` | sebaran wilayah (Bashrah, Kufah, Khurasan, Maghrib, Oman, Yaman) | garis pantai/wilayah sederhana, titik kota |
| `spektrum` | rentang pendapat (jabr ↔ qadar, tanzih ↔ tasybih) | garis gradasi dengan penanda posisi firqah |
| `timbangan` | tarjih, pro-kontra | mizan dua piring, lengan miring ke pendapat kuat |
| `perisai` | syubhat dan bantahan | panah syubhat menghantam perisai berisi jawaban |
| `cermin` | dua kutub berhadapan (nur–zhulmah, Yazdan–Ahriman, Hunafa–Shabi'ah) | dua sisi simetris dengan garis tengah |
| `kosmos` | falak, akal-akal, emanasi, alam atas–bawah | lingkaran konsentris/orbit berlapis |
| `lingkaran` | lapisan konsentris, cakupan | lingkaran bertumpuk dari inti ke luar |
| `radial` | satu pusat banyak cabang | roda/bunga, kelopak = butir |
| `venn` | irisan dua pendapat (Mu'tazilah ∩ Jahmiyah) | lingkaran beririsan |
| `tangga` | jenjang (maratib imam, tingkatan dakwah Isma'ili) | anak tangga naik |
| `piramida` | hierarki | segitiga berlapis |
| `gunung` | puncak, kesulitan bertingkat | siluet gunung, jalur mendaki |
| `jembatan` | penghubung dua hal (filsafat → kalam) | lengkung jembatan antar-tepi |
| `siklus` | proses berulang (tanasukh, daur) | lingkaran panah melengkung |
| `gelombang` | naik-turun (fase sejarah, revolusi) | kurva naik-turun |
| `naskah` | kitab, risalah, mushaf, tulisan | lembar/gulungan dengan contoh tulisan |
| `simpul` | jejaring konsep yang saling terkait | simpul lingkaran bertaut garis lengkung |
| `matriks` | perbandingan dua sumbu | kisi 2×2 atau 3×3 |
| `kartu` | profil tokoh berjajar | kartu dengan inisial melingkar |
| `alur` | proses sebab-akibat yang memang linear | **dibatasi**: ≤ 20% visual satu bab |

Aturan yang diperiksa `cek_mutu`:
1. `data-bentuk` wajib dan harus ada di KATALOG.
2. Setiap SVG memuat minimal satu `circle`/`ellipse`/`path`/`polygon`. SVG yang ≥ 75% bentuknya `rect` (≥ 4 rect) ditolak sebagai "kotak monoton", kecuali `matriks`/`kartu`.
3. Dalam satu bab (pohon bab.json, lalu urutan halaman): bentuk yang sama **tidak boleh berturut-turut**. `alur` (termasuk `.flow` HTML) ≤ 20%. Satu bentuk ≤ 35% (bila ≥ 6 visual).
4. Hanya kelas resmi `sv-*`: kotak `sv-box sv-acc sv-q sv-gold sv-bad`; teks `sv-t sv-s sv-n sv-ar sv-cn`, warna teks `sv-acc-t sv-q-t sv-gold-t sv-bad-t`; garis `sv-ln`. Panah `<polygon fill="var(--ink-3)">`. **Tanpa `#hex`.** Tanpa teks keluar kotak/lingkaran atau saling tumpuk.
5. Teks Arab di SVG pakai `sv-ar` dan tetap pendek.

Kerangka:
```html
<figure class="viz"><p class="vt">Judul visual</p>
<svg viewBox="0 0 560 260" data-bentuk="spektrum" role="img" aria-label="…">…</svg>
<figcaption>keterangan singkat</figcaption></figure>
```

## 11. Catatan tahqiq (`kr`) — wajib di setiap halaman

Isi yang diharapkan (pilih yang relevan, minimal 400 huruf):
- **Nisbah**: apakah pendapat yang dinukil benar milik tokoh/firqah itu? Bandingkan dengan Maqalat, al-Farq, al-Fishal, dan sumber firqah itu sendiri.
- **Kekeliruan nukilan atau nama**: nama yang salah tulis, tokoh yang tertukar, filsuf Yunani yang nukilannya bersumber dari doksografi Arab yang tidak tepat (mis. "asy-Syaikh al-Yunani" sebenarnya Plotinus; banyak "hikmah" yang dinisbahkan ke filsuf tertentu bersifat legenda).
- **Riwayat**: jalur dan derajat hadits yang dipakai, perbedaan redaksi.
- **Perkembangan sesudahnya**: firqah itu punah atau masih ada, berubah bagaimana, di mana komunitasnya hari ini.
- **Teks**: salah ketik pada sumber digital yang memengaruhi makna (catat juga di `sumber/koreksi.json` bila perlu diperbaiki).

`ambil.py` menandai `!kr` bila matan memuat kata kunci berikut (daftar `KRITIS_RX` di `alat.py`): nama firqah yang masih hidup atau yang nisbahnya sering diperselisihkan (Ibadhiyah, Zaidiyah, Imamiyah, Isma'iliyah, Nushairiyah, Asy'ariyah, Karramiyah, Musyabbihah, Ashhabul Hadits, Hanabilah, Salaf, Rafidhah, Hasyawiyah, Bathiniyah), hadits iftiraq, dan vonis takfir. Catatan tahqiq lalu wajib ≥ 700 huruf dan **harus** membahas hal yang ditandai.

## 12. Sebelum menutup chat

- [ ] `python3 cek_mutu.py <halaman/rentang>` → `TOTAL ISSUES: 0`
- [ ] `python3 cek_mutu.py N` (bila bab.json ditulis/diubah) → 0
- [ ] `python3 build.py N` tanpa GALAT
- [ ] `PROGRES.md` diperbarui (halaman selesai, posisi, istilah baku, tokoh, keputusan baru)
- [ ] `git add -A && git commit && git push`
- [ ] Lapor ke Udox

## 13. Keputusan (DIKUNCI v1.0, 2026-12-05)

1. Sumber matan: edisi 'Abdul 'Aziz al-Wakil (Mu'assasat al-Halabi, 3 jilid) dari korpus OpenITI (`0548Shahrastani.MilalWaNihal.Shamela0011812-ara1`), dipilih karena berharakat tanda baca dan bersub-judul. Nomor rujukan catatan kaki muhaqqiq dibuang.
2. Halaman: satu firqah/tokoh/masalah per halaman; yang panjang dipecah di batas alami, yang pendek digabung dengan saudaranya (±2.200 huruf, maks ±3.600) → **238 halaman** dalam **34 bab**.
3. **Setiap halaman lengkap**: matan + terjemah, ringkasan, kosakata, penjelasan + ≥ 1 SVG, peta posisi, tanggapan Ahlussunnah + dalil, catatan tahqiq, pelajaran, miskonsepsi. Kualitas tidak boleh dikurangi karena pemecahan.
4. Halaman pembuka bab: pengantar + peta isi, kartu identitas (bab firqah/tokoh), pohon cabang, perbandingan dengan kitab pembanding, kesimpulan. Tanpa latihan soal.
5. Harakat Opsi B (sebagian), seperti seri sebelumnya.
6. Jenis: firqah / tokoh / masalah / munazharah / bayan. Tanpa tier A/B/C.
7. Pembanding yang boleh dikutip Arab: Maqalat al-Islamiyyin, al-Farq bayna al-Firaq, al-Fishal.
8. Sikap: Ahlussunnah (Asy'ari–Maturidi), adil, tanpa polemik dan tanpa takfir kepada komunitas hari ini.
9. SVG kreatif dengan katalog bentuk dan aturan keragaman (§10).
10. Tema: **Zamrud Tinta + Kunyit** (`--accent:#1C5A52`, `--gold:#A8680F`), terang dan gelap.
11. 3 jilid HTML mengikuti 3 jilid cetakan al-Wakil (Jilid 1: Bab 0–7; Jilid 2: Bab 8–22; Jilid 3: Bab 23–33).

## 14. Eksekusi satu jilid dengan banyak agen

Cakupan jilid ada di `jilid.json` (Jilid 1 = Bab 0–7 + `buku.json`; Jilid 2 = Bab 8–22; Jilid 3 = Bab 23–33). Yang sudah ada (cek `ambil.py --daftar`) tidak ditulis ulang.

1. **Orkestrator** membaca dokumen ini, `AGENTS.md`, `PROGRES.md`, dan acuan emas (`syarah/02/bab.json`, `syarah/02/02-002.json`), lalu membagi kerja.
2. **Tahap A**: satu sub-agen per bab menulis `bab.json` (lulus `cek_mutu.py N`). Jilid 1: satu sub-agen menulis `buku.json` (lulus `cek_mutu.py buku`).
3. **Tahap B**: bahasan dibagi menjadi paket 3–5 bahasan berurutan dalam satu bab, satu sub-agen per paket. Sub-agen membaca dokumen yang sama dan acuan emas, mengikuti §3 untuk tiap bahasan, dan **hanya** menyentuh berkas bahasannya + `syarah/tokoh-tambahan/NN-PAKET.json` (tokoh barunya). Tidak mengedit `tokoh.json`, `PROGRES.md`, `sumber/`, alat, atau dokumen aturan. Melaporkan istilah baku baru, salah ketik sumber, dan hal yang ragu ke orkestrator.
4. **Tahap C (orkestrator)**: koreksi sumber bila perlu (tanpa `--paksa`) → `python3 gabung_tokoh.py` → `cek_mutu.py N --lengkap` = 0 untuk tiap bab (perbaiki `[SVG ULANG]` dan `[BOILERPLATE]` di perbatasan paket) → `build.py` (tiap file jilid < 10 MB) → **audit acak minimal 5 bahasan** dari paket berbeda dibandingkan acuan emas, tulis ulang yang di bawah standar → perbarui `PROGRES.md`.
5. **Git**: commit per bab begitu bab itu lulus `--lengkap`, lalu push ke `main`. Bila sub-agen punya workspace sendiri, ia commit hanya berkas paketnya lalu `git pull --rebase && git push`.
