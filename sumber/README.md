# Sumber

| File | Isi | Asal |
|---|---|---|
| `milal.txt` | Matan *al-Milal wan-Nihal*, asy-Syahrastani, edisi 'Abdul 'Aziz al-Wakil (Mu'assasat al-Halabi), 3 jilid. Judul `### |` (jumlah `|` = tingkat), penanda `PageVxxPyyy` (menutup halaman). Isi catatan kaki muhaqqiq tidak ada; nomor rujukannya dibuang oleh parse.py | OpenITI `0548Shahrastani.MilalWaNihal.Shamela0011812-ara1` |
| `maqalat.txt` | *Maqalat al-Islamiyyin*, al-Asy'ari, ed. Hellmut Ritter, Wiesbaden, cet. 3 1400 H/1980 | OpenITI `0324Ashcari.MaqalatIslamiyyin.Shamela0037614-ara1` |
| `farq.txt` | *al-Farq bayna al-Firaq*, 'Abdul Qahir al-Baghdadi, Dar al-Afaq al-Jadidah, Beirut 1977 | OpenITI `0429IbnTahirBaghdadi.FarqBaynaFiraq.Shamela0006520-ara1` |
| `fisal.txt` | *al-Fishal fi al-Milal wa al-Ahwa' wa an-Nihal*, Ibnu Hazm, Maktabah al-Khanji, Kairo, 5 jilid | OpenITI `0456IbnHazm.FisalFiMilal.Shamela0006521-ara1` |
| `quran.json` | Teks Al-Qur'an rasm Utsmani (QuranEnc) + terjemah Kemenag per ayat, nama surah | paket npm `quran-json` 3.1.2 (CC BY-SA 4.0) |
| `banding-peta.json` | peta bab → rentang baris (0-based) padanan di tiga kitab pembanding | disusun 2026-12-05, boleh diperhalus |
| `parse.py` | membangun `../data.json` dari `milal.txt` + `koreksi.json`, menulis `laporan-parse.txt` | |
| `koreksi.json` | koreksi manual: `ganti` (salah ketik), `pecah_sebelum`, `gabung_sebelum` | |
| `laporan-parse.txt` | hasil parse terakhir: halaman per bab, nomor catatan kaki berspasi yang dibuang | |

Ketiga kitab pembanding di berkas ini tidak memuat pengantar muhaqqiq modern; baris header OpenITI (< 38) tidak diindeks. Bila kelak ditemukan bagian modern, tambahkan rentangnya di `larang` pada `alat.BANDING`.

Menjalankan ulang (hanya bila sumber/koreksi berubah):
```
python3 sumber/parse.py        # menolak bila halaman yang sudah disyarah bergeser; --paksa hanya atas izin Udox
python3 build.py --cek
```
Lisensi korpus OpenITI: CC BY-NC-SA 4.0 (teks asalnya dari al-Maktabah asy-Syamilah).
