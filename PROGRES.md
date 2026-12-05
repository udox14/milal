# PROGRES Syarah *al-Milal wan-Nihal*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-05 08:15 WIB_

- Halaman berterjemah: **78 / 238** · bersyarah: **78**
- Takhrij riwayat tercatat: 58 · bab.json selesai: B00, B01, B02, B03, B04, B05, B06, B07
- File syarah halaman per bab: B00: 12, B01: 3, B02: 14, B03: 2, B04: 11, B05: 9, B06: 3, B07: 24
<!-- OTOMATIS:SELESAI -->

## Status Proyek: **JILID 1 TUNTAS (Bab 0–7 + `buku.json`, 78/238 bahasan) · siap lanjut Jilid 2 (Bab 8–22)**

1. **Tahap 0 (2026-12-05):** repo `udox14/milal` disiapkan dari pipeline Manahil yang disesuaikan.
   - Matan: OpenITI `0548Shahrastani.MilalWaNihal.Shamela0011812-ara1` (edisi al-Wakil, 3 jilid) → `sumber/parse.py` → **34 bab, 238 halaman**, rata-rata ±2.700 huruf/halaman.
   - Pembanding: Maqalat al-Islamiyyin (ed. Ritter), al-Farq bayna al-Firaq, al-Fishal (OpenITI). Peta padanan per bab di `sumber/banding-peta.json`.
   - Alat: `ambil.py`, `cari.py` (termasuk `cari.py milal` untuk rujuk silang), `cek_mutu.py` (AMBANG **DIKUNCI v1.0**), `build.py`, template + tema Zamrud Tinta + Kunyit, 3 jilid.
2. **SAMPEL DISETUJUI & PANDUAN DIKUNCI v1.0 (2026-12-05):** `syarah/02/bab.json` (Mu'tazilah) + `syarah/02/02-002.json` (Washiliyah) lulus `cek_mutu.py 2` → 0; build Jilid 1 OK. Ini **acuan emas** untuk semua halaman berikutnya.
3. **JILID 1 TUNTAS (2026-12-05):** `syarah/buku.json` + seluruh Bab 0–7 (`bab.json` 8 bab + 78 bahasan; 77 baru + 1 sampel `02-002`) selesai ditulis secara paralel, digabung tokohnya (315 tokoh di `syarah/tokoh.json`), lulus `cek_mutu.py buku` dan `cek_mutu.py N --lengkap` = **0 issues** untuk semua Bab 0–7, lulus `build.py` tanpa GALAT (`dist/Milal-01-Firqah-Islam.html` = 3,83 MB), dan diaudit acak pada 6 bahasan lintas paket (`00-004`, `02-013`, `04-008`, `05-008`, `06-002`, `07-020`) + `buku.json`.

## Rencana urutan pengerjaan
- **Jilid 1 (Bab 0–7 + `buku.json`)**: **SELESAI** (78 bahasan).
- **Jilid 2 (Bab 8–22)**: berikutnya (Ahlul Furu', Ahlul Kitab, Majusi, Tsanawiyah, Shabi'ah, Filsuf Yunani).
- **Jilid 3 (Bab 23–33)**: Ibnu Sina, Arab Jahiliyah, India.

## Keputusan sesudah sampel (2026-12-05)
- Kata "halaman" dilarang di teks pembaca (pakai bahasan/pembahasan/uraian).
- Halaman pembuka bab **tanpa latihan soal**.
- `is` hanya faedah + analogi; semua kekeliruan lazim masuk `nt`.
- Eksekusi paralel: tokoh baru ditulis ke `syarah/tokoh-tambahan/BB-PAKET.json`, digabung di akhir dengan `gabung_tokoh.py`.

## Posisi terakhir
- **Jilid 1 tuntas 100%:** `buku.json` ✓ · Bab 0 (12/12) ✓ · Bab 1 (3/3) ✓ · Bab 2 (14/14) ✓ · Bab 3 (2/2) ✓ · Bab 4 (11/11) ✓ · Bab 5 (9/9) ✓ · Bab 6 (3/3) ✓ · Bab 7 (24/24) ✓.
- Berikutnya: Jilid 2 dimulai dari Bab 8 (Ahlul Furu': Ijtihad dan Para Mujtahid).

## Istilah baku (bertambah)
| Istilah | Ejaan di buku | Catatan |
|---|---|---|
| المعتزلة | Mu'tazilah | |
| الجبرية | Jabriyah | *al-Jabriyah al-khalishah* (murni), *al-mutawassithah* (pertengahan) |
| الصفاتية | Shifatiyah | |
| الخوارج | Khawarij | Muhakkimah Ula, Azariqah, Najadat 'Adziriyah, Baihasiyah, 'Ajaridah, Tsa'alibah, Ibadhiyah, Shufriyah Ziyadiyah |
| المرجئة | Murji'ah | Yunusiyah, 'Ubaidiyah, Ghassaniyah, Tsaubaniyah, Taumaniyah, Shalihiyah; bedakan dari *Murji'atus Sunnah* |
| الشيعة | Syiah | Kaisaniyah, Zaidiyah, Imamiyah (Itsna 'Asyariyah), Ghaliyah, Isma'iliyah; komunitas modern 'Alawiyah (*'Alawiyyun*) |
| أهل السنة والجماعة | Ahlussunnah wal Jama'ah | |
| المنزلة بين المنزلتين | *al-manzilah bainal manzilatain* | |
| الأصول الخمسة | *al-ushul al-khamsah* (lima pokok) | |
| أصحاب الجمل / صفين | Ashhabul Jamal / Ashhab Shiffin | |
| الاعتبار، الحال، العالمية | *i'tibar*, *hal* (jamak *ahwal*), *'alimiyyah* | |
| الكسب | *kasb* | jawaban Ahlussunnah atas qadar |
| ترتيب حسابي | *tartib hisabi* | susunan berhitung tujuh tingkatan (Muqaddimah V) |
| الفرقة الناجية | *al-firqah an-najiyah* | golongan yang selamat |
| الغلو / التقصير | *ghuluw* / *taqshir* | sikap berlebihan / meremehkan |
| التعطيل / التشبيه / التجسيم | *ta'thil* / *tasybih* / *tajsim* | peniadaan sifat / penyerupaan / penjasmanian |
| الصلاح والأصلح واللطف | *shalah*, *ashlah*, dan *luthf* | kaidah keadilan Mu'tazilah |
| التولد / الاستطاعة | *tawallud* / *istitha'ah* | perbuatan berantai / daya berbuat |
| الكمون والظهور / الطفرة / الصرفة | *kumun–zhuhur* / *ath-thafrah* / *ash-sharfah* | istilah khas an-Nazhzham |
| الكلام النفسي / الصفات الخبرية | *kalam nafsi* / sifat *khabariyah* | bab Shifatiyah & Asy'ariyah |
| التفويض / التأويل / التكوين | *tafwidh* / *ta'wil* / *takwin* | sikap sifat khabariyah & sifat ke-8 Maturidiyah |
| الحشوية / الكلابية | Hasyawiyah / Kullabiyah | |
| الإرجاء / تحت المشيئة | *irja'* / *tahta al-masyi'ah* | bab Murji'ah |
| كفر النعمة / كفر الملة | *kufr ni'mah* / *kufr millah* | pembedaan istilah Ibadhiyah |
| القعدة / الولاية والبراءة | *qa'adah* / *walayah* dan *bara'ah* | bab Khawarij |
| البداء / الغيبة / الرجعة / التقية | *bada'* / *ghaibah* / *raj'ah* / *taqiyyah* | istilah utama bab Syiah |
| الحلول / التناسخ / الإباحة | *hulul* / *tanasukh* / *ibahah* | istilah ghulat historis |
| الهشامية / الهاشمية | Hisyamiyah / Hasyimiyah | bedakan pengikut dua Hisyam (atau Hisyam al-Fuwathi) dari Hasyimiyah Kaisaniyah |
| الباطنية / التعليمية / الدعوة الجديدة | Bathiniyah / Ta'limiyah / Dakwah Baru | Isma'iliyah & *al-Fushul al-Arba'ah* |

## Tokoh di `syarah/tokoh.json`
Total **315 tokoh** (26 awal + 289 baru dari Jilid 1 yang digabung via `gabung_tokoh.py`, seluruhnya lulus `cek_mutu.py buku`). Daftar lengkap tersimpan urut abjad di `syarah/tokoh.json`.

## Catatan antar-chat & Hal yang Perlu Keputusan Pemilik
1. **Koreksi sumber digital (`sumber/koreksi.json`):** 56 salah ketik sumber yang aman (tidak menggeser `sig` 400 huruf pertama) telah ditambahkan ke `sumber/koreksi.json` dan `sumber/parse.py` berhasil tanpa `--paksa` (total 61 entri `ganti`).
2. **Sisa salah ketik sumber yang memerlukan keputusan pemilik (`--paksa` atau penyelarasan lintas baris `~~` di `sumber/milal.txt`):**
   - **5 salah ketik di 400 huruf pertama (`sig`) bahasan yang sudah disyarah** (ditunda karena `parse.py` menolak tanpa `--paksa`; semuanya sudah diterjemahkan sesuai makna benar dan dicatat lengkap di `kr`):
     1) `02-001`: `إذ كان الذي به متفقا عليه` → `إذ كان الذم به متفقا عليه`
     2) `02-009`: `والتفكير والتضليل` → `والتكفير والتضليل`
     3) `02-014`: `في كون سمعيا بصيرا` → `في كونه سميعا بصيرا`
     4) `07-016`: `عاند الحسن` → `عاند الحس`
     5) `07-019`: `أبي جعفر الأحوال` → `أبي جعفر الأحول`
   - **Salah ketik penting yang terpotong penanda baris `~~` di `sumber/milal.txt`** (belum diganti di `koreksi.json` karena melintasi baris OpenITI; sudah diterjemahkan benar dan dijelaskan di `kr`):
     - `01-002`: `ولكن واحدة منها` (seharusnya `ولكل`)
     - `02-005`: `وكان يصبح: أحرقوا دارها` (seharusnya `يصيح`)
     - `02-006`: `لا يخرج من الإيمان إلا بمجرد ارتكاب الكبيرة` (membalik makna — seharusnya tanpa `إلا`)
     - `02-012`: `وهو عدل لا يجور، ويريد المعاصي` (membalik makna — seharusnya `ولا يريد المعاصي`)
     - `05-001`: `أن يعبث عبد الله بن عباس` (seharusnya `يبعث`)
     - `05-007`: judul `"ه" الكرمية` (seharusnya `المكرمية`, Mukramiyah — sudah diterjemahkan `"e. Mukramiyah (Karmiyah)"` di `hd`)
     - `05-008`: `لا يخلف الله تعالى شيئا` (seharusnya `لا يخلق`)
     - `06-002`: `وما جاز في العقل تكره` (seharusnya `تركه`)
     - `07-015`: `فقد سقط عند التكليف` (seharusnya `عنه`)
     - `07-018`: judul `"ح" الهاشمية` / `أصحاب الهاشمين` (seharusnya `الهشامية` / `الهشامين` — sudah diterjemahkan `"h. Hisyamiyah (Pengikut Dua Hisyam)"` di `hd`)
   - Juga di `sumber/koreksi.json` bawaan masih ada 1 entri lama yang tidak ditemukan oleh `parse.py` (`فقال إن الباري تالى حكيم` karena terpecah baris `~~` di `milal.txt`); dibiarkan tidak dihapus tanpa izin pemilik.
3. **Variasi ejaan kunci tokoh di `tokoh.json`:** karena kerja paralel, ada beberapa pasangan sinonim kunci yang merujuk tokoh yang sama (mis. `Abu Bakr ash-Shiddiq` & `Abu Bakar ash-Shiddiq`, `Ibnur Rawandi` & `Ibnu ar-Rawandi`, `an-Najjar` & `al-Husain bin Muhammad an-Najjar`, `Ibnu Karram` & `Muhammad bin Karram`, `al-Juwaini` & `Imamul Haramain al-Juwaini`, `Ahmad bin Hanbal` & `Imam Ahmad bin Hanbal`). Keduanya dipertahankan di `tokoh.json` agar semua popup berfungsi normal (0 error); bisa disatukan oleh pemilik jika diinginkan.
4. **Cakupan `mt` Opsi B:** 59 dari 78 bahasan Jilid 1 menyertakan `mt` berharakat Opsi B; 19 bahasan (`00-009..012`, `04-001..004`, `04-009..011`, `07-009..016`) memakai matan langsung dari `data.json` (opsional sesuai PANDUAN §4). Jika pemilik ingin 100% bahasan memakai `mt` berharakat Opsi B, 19 bahasan tersebut dapat ditambahkan kemudian.
5. **Ragu tekstual kecil:** pada `00-010` paragraf 5 tertulis `ويناظرون المعتزلة في قدم العالم` (secara historis Mu'tazilah menolak keqadiman alam; mungkin salah salin cetak dari `قدم الكلام` — sudah diberi keterangan di `kr` dan diterjemahkan setia pada teks).
6. Judul bab dan penomoran sub-bagian (`الفصل الأول، 1- …`) berasal dari edisi al-Wakil, bukan dari asy-Syahrastani.

