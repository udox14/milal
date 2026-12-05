# PROGRES Syarah *al-Milal wan-Nihal*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-05 07:02 WIB_

- Halaman berterjemah: **1 / 238** · bersyarah: **1**
- Takhrij riwayat tercatat: 1 · bab.json selesai: B02
- File syarah halaman per bab: B02: 1
<!-- OTOMATIS:SELESAI -->

## Status Proyek: **PANDUAN v1.0 DIKUNCI · eksekusi per jilid (didelegasikan ke Gemini, lihat `PROMPT-JILID.md`)**

1. **Tahap 0 (2026-12-05):** repo `udox14/milal` disiapkan dari pipeline Manahil yang disesuaikan.
   - Matan: OpenITI `0548Shahrastani.MilalWaNihal.Shamela0011812-ara1` (edisi al-Wakil, 3 jilid) → `sumber/parse.py` → **34 bab, 238 halaman**, rata-rata ±2.700 huruf/halaman.
   - Pembanding: Maqalat al-Islamiyyin (ed. Ritter), al-Farq bayna al-Firaq, al-Fishal (OpenITI). Peta padanan per bab di `sumber/banding-peta.json`.
   - Alat: `ambil.py`, `cari.py` (termasuk `cari.py milal` untuk rujuk silang), `cek_mutu.py` (AMBANG **DRAF v0.1**), `build.py`, template + tema Zamrud Tinta + Kunyit, 3 jilid.
2. **SAMPEL DISETUJUI & PANDUAN DIKUNCI v1.0 (2026-12-05):** `syarah/02/bab.json` (Mu'tazilah) + `syarah/02/02-002.json` (Washiliyah) lulus `cek_mutu.py 2` → 0; build Jilid 1 OK. Ini **acuan emas** untuk semua halaman berikutnya: tiru struktur, kedalaman, nada, dan cara memakai kitab pembanding. Koreksi sumber pertama dicatat di `sumber/koreksi.json` (Abul Husain al-Bashri, باقة بقل, dll.).
3. ~~Berikutnya: SAMPEL~~ → `syarah/buku.json` boleh menyusul; sampel = `syarah/02/bab.json` (Mu'tazilah: intro, kartu, pohon, banding, ks, hd) + `syarah/02/02-002.json` (**Washiliyah**, L=4.101, `!kr`). Lulus `cek_mutu.py 2` dan `cek_mutu.py 02-002` → 0, build, lalu minta persetujuan Udox. Setelah disetujui: kunci PANDUAN v1.0 dan AMBANG.

## Rencana urutan pengerjaan
Bab 2–8 (firqah Islam, Jilid 1) → Bab 0–1 (muqaddimah) → Bab 9–18 (Ahlul Kitab, Majusi, Shabi'ah) → Bab 19–25 (filsuf) → Bab 26–33 (Arab, India). Bisa diubah Udox.

## Keputusan sesudah sampel (2026-12-05)
- Kata "halaman" dilarang di teks pembaca (pakai bahasan/pembahasan/uraian).
- Halaman pembuka bab **tanpa latihan soal**.
- `is` hanya faedah + analogi; semua kekeliruan lazim masuk `nt`.
- Eksekusi paralel: tokoh baru ditulis ke `syarah/tokoh-tambahan/BB.json` (satu berkas per bab), digabung di akhir dengan `gabung_tokoh.py`.

## Posisi terakhir
- Bab 2: `bab.json` ✓, `02-002` ✓ (sampel). Berikutnya setelah disetujui: `02-001` (ajaran bersama Mu'tazilah), lalu `02-003` dst.

## Istilah baku (bertambah)
| Istilah | Ejaan di buku | Catatan |
|---|---|---|
| المعتزلة | Mu'tazilah | |
| الجبرية | Jabriyah | |
| الصفاتية | Shifatiyah | |
| الخوارج | Khawarij | |
| المرجئة | Murji'ah | |
| الشيعة | Syiah | |
| أهل السنة والجماعة | Ahlussunnah wal Jama'ah | |
| المنزلة بين المنزلتين | *al-manzilah bainal manzilatain* | |
| الأصول الخمسة | *al-ushul al-khamsah* (lima pokok) | |
| أصحاب الجمل / صفين | Ashhabul Jamal / Ashhab Shiffin | |
| الاعتبار، الحال، العالمية | *i'tibar*, *hal* (jamak *ahwal*), *'alimiyyah* | |
| الكسب | *kasb* | jawaban Ahlussunnah atas qadar |

## Tokoh di `syarah/tokoh.json`
asy-Syahrastani, Washil bin 'Atha', al-Hasan al-Bashri, 'Amr bin 'Ubaid, Ma'bad al-Juhani, Ghailan ad-Dimasyqi, 'Abdul Malik bin Marwan, Hisyam bin 'Abdul Malik, Abu Ja'far al-Manshur, Idris bin 'Abdullah, Abul Hudzail al-'Allaf, an-Nazhzham, Abu 'Ali al-Jubba'i, Abu Hasyim al-Jubba'i, Abul Husain al-Bashri, al-Ka'bi, al-Qadhi 'Abdul Jabbar, Bisyr bin al-Mu'tamir, al-Jahizh, al-Ma'mun, al-Asy'ari, Abu Manshur al-Maturidi, al-Baghdadi, Ibnu Hazm, az-Zamakhsyari, Qatadah.

## Catatan antar-chat
- Edisi al-Wakil di OpenITI memuat beberapa salah ketik (mis. "تفقصيل", "تالى", "الأسلام"). Perbaiki lewat `sumber/koreksi.json` → `ganti` hanya bila mengubah makna/terjemah; catat di `kr` bila relevan.
- Judul bab dan penomoran sub-bagian (الفصل الأول، 1- …) berasal dari edisi al-Wakil, bukan dari asy-Syahrastani.
