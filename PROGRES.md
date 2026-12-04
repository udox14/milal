# PROGRES Syarah *al-Milal wan-Nihal*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-05 06:18 WIB_

- Halaman berterjemah: **0 / 238** · bersyarah: **0**
- Takhrij riwayat tercatat: 0 · bab.json selesai: -
- File syarah halaman per bab: (belum ada)
<!-- OTOMATIS:SELESAI -->

## Status Proyek: **Tahap 0 selesai (alat & sumber siap) · menunggu sampel**

1. **Tahap 0 (2026-12-05):** repo `udox14/milal` disiapkan dari pipeline Manahil yang disesuaikan.
   - Matan: OpenITI `0548Shahrastani.MilalWaNihal.Shamela0011812-ara1` (edisi al-Wakil, 3 jilid) → `sumber/parse.py` → **34 bab, 238 halaman**, rata-rata ±2.700 huruf/halaman.
   - Pembanding: Maqalat al-Islamiyyin (ed. Ritter), al-Farq bayna al-Firaq, al-Fishal (OpenITI). Peta padanan per bab di `sumber/banding-peta.json`.
   - Alat: `ambil.py`, `cari.py` (termasuk `cari.py milal` untuk rujuk silang), `cek_mutu.py` (AMBANG **DRAF v0.1**), `build.py`, template + tema Zamrud Tinta + Kunyit, 3 jilid.
2. **Berikutnya: SAMPEL** → `syarah/buku.json` boleh menyusul; sampel = `syarah/02/bab.json` (Mu'tazilah: intro, kartu, pohon, banding, ks, ls, hd) + `syarah/02/02-002.json` (**Washiliyah**, L=4.101, `!kr`). Lulus `cek_mutu.py 2` dan `cek_mutu.py 02-002` → 0, build, lalu minta persetujuan Udox. Setelah disetujui: kunci PANDUAN v1.0 dan AMBANG.

## Rencana urutan pengerjaan
Bab 2–8 (firqah Islam, Jilid 1) → Bab 0–1 (muqaddimah) → Bab 9–18 (Ahlul Kitab, Majusi, Shabi'ah) → Bab 19–25 (filsuf) → Bab 26–33 (Arab, India). Bisa diubah Udox.

## Posisi terakhir
- Belum ada halaman bersyarah.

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

## Tokoh di `syarah/tokoh.json`
- (belum ada)

## Catatan antar-chat
- Edisi al-Wakil di OpenITI memuat beberapa salah ketik (mis. "تفقصيل", "تالى", "الأسلام"). Perbaiki lewat `sumber/koreksi.json` → `ganti` hanya bila mengubah makna/terjemah; catat di `kr` bila relevan.
- Judul bab dan penomoran sub-bagian (الفصل الأول، 1- …) berasal dari edisi al-Wakil, bukan dari asy-Syahrastani.
