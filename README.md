# al-Milal wan-Nihal — buku digital beranotasi

Matan asy-Syahrastani (ed. al-Wakil) dengan terjemah utuh dan penjelasan per firqah/tokoh: peta posisi, tanggapan Ahlussunnah, catatan tahqiq, dan pembanding Maqalat al-Islamiyyin, al-Farq bayna al-Firaq, serta al-Fishal. Untuk pembaca Maktabah/Kitabuna.

Mulai di sini: **`AGENTS.md` → `PANDUAN.md` → `PROGRES.md`**. Eksekusi per jilid dengan banyak agen: **`PROMPT-JILID.md`**.

```
python3 ambil.py --daftar          # peta seluruh kitab (34 bab)
python3 ambil.py 2 --banding       # peta Bab 2 + padanan
python3 ambil.py 02-002 --banding  # bahan satu halaman
python3 cari.py farq "الواصلية"    # cari di kitab pembanding
python3 cari.py ayat 3:19          # ayat rasm Utsmani + terjemah
python3 cek_mutu.py 02-002         # gerbang mutu
python3 build.py 2                 # tulis dist/*.html
```
Hanya butuh Python 3.9+ (tanpa paket tambahan).
