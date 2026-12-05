# PROGRES Syarah *al-Milal wan-Nihal*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-05 09:58 WIB_

- Halaman berterjemah: **180 / 238** · bersyarah: **180**
- Takhrij riwayat tercatat: 73 · bab.json selesai: B00, B01, B02, B03, B04, B05, B06, B07, B08, B09, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22
- File syarah halaman per bab: B00: 12, B01: 3, B02: 14, B03: 2, B04: 11, B05: 9, B06: 3, B07: 24, B08: 4, B09: 1, B10: 5, B11: 4, B12: 2, B13: 5, B14: 6, B15: 1, B16: 21, B17: 3, B18: 2, B19: 1, B20: 18, B21: 11, B22: 18
<!-- OTOMATIS:SELESAI -->

## Status Proyek: **JILID 1 & 2 TUNTAS (Bab 0–22 + `buku.json`, 180/238 bahasan) · siap lanjut Jilid 3 (Bab 23–33)**

1. **Tahap 0 (2026-12-05):** repo `udox14/milal` disiapkan dari pipeline Manahil yang disesuaikan.
   - Matan: OpenITI `0548Shahrastani.MilalWaNihal.Shamela0011812-ara1` (edisi al-Wakil, 3 jilid) → `sumber/parse.py` → **34 bab, 238 halaman**, rata-rata ±2.700 huruf/halaman.
   - Pembanding: Maqalat al-Islamiyyin (ed. Ritter), al-Farq bayna al-Firaq, al-Fishal (OpenITI). Peta padanan per bab di `sumber/banding-peta.json`.
   - Alat: `ambil.py`, `cari.py` (termasuk `cari.py milal` untuk rujuk silang), `cek_mutu.py` (AMBANG **DIKUNCI v1.0**), `build.py`, template + tema Zamrud Tinta + Kunyit, 3 jilid.
2. **SAMPEL DISETUJUI & PANDUAN DIKUNCI v1.0 (2026-12-05):** `syarah/02/bab.json` (Mu'tazilah) + `syarah/02/02-002.json` (Washiliyah) lulus `cek_mutu.py 2` → 0; build Jilid 1 OK. Ini **acuan emas** untuk semua halaman berikutnya.
3. **JILID 1 TUNTAS (2026-12-05):** `syarah/buku.json` + seluruh Bab 0–7 (`bab.json` 8 bab + 78 bahasan; 77 baru + 1 sampel `02-002`, 100% berharakat Opsi B) selesai ditulis secara paralel, tokoh digabung dan diseragamkan (**300 tokoh unik** di `syarah/tokoh.json`), seluruh 78 koreksi sumber diterapkan (`parse.py --paksa`), lulus `cek_mutu.py buku` dan `cek_mutu.py N --lengkap` = **0 issues** untuk semua Bab 0–7, lulus `build.py` tanpa GALAT (`dist/Milal-01-Firqah-Islam.html` = 3,84 MB), dan diaudit acak pada 6 bahasan lintas paket (`00-004`, `02-013`, `04-008`, `05-008`, `06-002`, `07-020`) + `buku.json`.
4. **JILID 2 TUNTAS (2026-12-05):** seluruh Bab 8–22 (`bab.json` 15 bab + **102 bahasan**, 100% bermatan `mt` berharakat Opsi B, 0 `[SVG ULANG]`, 0 `[SVG ALUR]`, 0 `[SVG SERAGAM]`, 0 boilerplate lintas bab) selesai ditulis secara paralel, tokoh digabung dan diseragamkan (**461 tokoh unik** di `syarah/tokoh.json`; +161 unik baru setelah penyeragaman 9 kunci duplikat/ejaan dan 29 rujukan `data-t` di 16 berkas), **166 koreksi sumber OpenITI baru** diterapkan (total 244 entri di `sumber/koreksi.json` + penguncian batas `08-003` di `pecah_sebelum`, termasuk penyeragaman `عاذيمون`→`غاذيمون` di 8 tempat Bab 15–18 dan pelengkapan verbatim `17-003` dari edisi cetak tahqiq Muhammad Sayyid Kailani; `parse.py --paksa` tanpa pergeseran batas halaman dan 0 peringatan `tidak ditemukan`, 166/166 disinkronkan ke `mt`), lulus `cek_mutu.py buku` dan `cek_mutu.py N --lengkap` = **0 issues** untuk seluruh Bab 0–22, lulus `build.py` tanpa GALAT (`dist/Milal-02-Ahlul-Kitab-dan-Yunani.html` = **4,57 MB**), serta diaudit acak pada **7 bahasan lintas paket** (`08-002`, `10-003`, `12-001`, `13-004`, `16-011`, `20-009`, `22-002`, dan `22-015` — mencakup kelima jenis `bayan`, `firqah`, `munazharah`, `tokoh`, `masalah`).

## Rencana urutan pengerjaan
- **Jilid 1 (Bab 0–7 + `buku.json`)**: **SELESAI** (78 bahasan).
- **Jilid 2 (Bab 8–22)**: **SELESAI** (102 bahasan: Ahlul Furu', Ahlul Kitab, Majusi, Tsanawiyah, Shabi'ah, Filsuf Yunani).
- **Jilid 3 (Bab 23–33)**: berikutnya (58 bahasan: Ibnu Sina, Arab Jahiliyah, India).

## Keputusan sesudah sampel (2026-12-05)
- Kata "halaman" dilarang di teks pembaca (pakai bahasan/pembahasan/uraian).
- Halaman pembuka bab **tanpa latihan soal**.
- `is` hanya faedah + analogi; semua kekeliruan lazim masuk `nt`.
- Eksekusi paralel: tokoh baru ditulis ke `syarah/tokoh-tambahan/BB-PAKET.json`, digabung di akhir dengan `gabung_tokoh.py`.
- Semua bahasan wajib menyertakan `mt` berharakat Opsi B (100% seragam); salah ketik sumber OpenITI yang mengubah makna diperbaiki di `sumber/koreksi.json` + `parse.py --paksa` selama jumlah bab/halaman dan batas antar-halaman tetap utuh.

## Posisi terakhir
- **Jilid 1 tuntas 100%:** `buku.json` ✓ · Bab 0 (12/12) ✓ · Bab 1 (3/3) ✓ · Bab 2 (14/14) ✓ · Bab 3 (2/2) ✓ · Bab 4 (11/11) ✓ · Bab 5 (9/9) ✓ · Bab 6 (3/3) ✓ · Bab 7 (24/24) ✓.
- **Jilid 2 tuntas 100%:** Bab 8 (4/4) ✓ · Bab 9 (1/1) ✓ · Bab 10 (5/5) ✓ · Bab 11 (4/4) ✓ · Bab 12 (2/2) ✓ · Bab 13 (5/5) ✓ · Bab 14 (6/6) ✓ · Bab 15 (1/1) ✓ · Bab 16 (21/21) ✓ · Bab 17 (3/3) ✓ · Bab 18 (2/2) ✓ · Bab 19 (1/1) ✓ · Bab 20 (18/18) ✓ · Bab 21 (11/11) ✓ · Bab 22 (18/18) ✓.
- Berikutnya: Jilid 3 dimulai dari Bab 23 (Filsuf Islam: Ibnu Sina tentang Mantiq).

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
| أهل الفروع / أصحاب الحديث / أصحاب الرأي | Ahlul Furu' / Ashhabul Hadits / Ashhabur Ra'yi | Bab 8; disertai *tashwib* (*mushawwibah*) vs *takhthi'ah* (*mukhaththi'ah*) |
| أهل الكتاب / شبهة كتاب | Ahlul Kitab / *syubhat kitab* | Bab 9–14; *kitab muhaqqaq*, *naskh*, *tahrif*, *millah hanifiyah* |
| العنانية / العيسوية / المقاربة / اليوذعانية / السامرة | 'Ananiyah / 'Isawiyah / Maqaribah / Yudz'aniyah / Samirah | Bab 10; Rabaniyyun vs Qarra'un (Qarra'in), Dustaniyah (Alfaniyah), Kustaniyah |
| الملكانية / النسطورية / اليعقوبية | Malkaniyah / Nasthuriyah / Ya'qubiyah | Bab 11; *aqanim* (*uqnum*), *lahut*, *nasut*, *tatslits*, *Iliyaniyah* |
| المجوس / الكيومرثية / الزروانية / الزرداشتية | Majusi / Kayumartsiyah / Zurwaniyah / Zaradusytiyah | Bab 13; *Yazdan* & *Ahriman*, *imtizaj* & *khalash*, *zamzamah*, *Zend Avesta*, *Mubadz Mubadzan* |
| الثنوية / المانوية / المزدكية / الديصانية / المرقيونية | Tsanawiyah / Manawiyah / Mazdakiyah / Daishaniyah / Marqiyuniyah | Bab 14; *al-mizaj*, *al-khalash*, *buyut an-niran* |
| الصابئة / الحنفاء / أصحاب الروحانيات | Shabi'ah / Hunafa' / Ashhabur Ruhaniyyat | Bab 15–18; Ashhabul Hayakil, Ashhabul Asykhash, Harnaniyah, *al-akwar wal-adwar*, *tadhadd* & *tarattub* |
| أساطين الحكمة / الحكماء الأصول / المشاؤون / أهل المظال | Tujuh Hakim Pilar Hikmah / Hukama Ushul / kaum Peripatetik / Ahlul Mizhall (kaum Stoa) | Bab 19–22; *asathin al-hikmah*, *misykat an-nubuwwah*, *hayula*, *usthuqussat*, *al-mutsul al-Aflathuniyyah*, *ar-ruba'iyyah* (*tetractys*) |
| واجب الوجود / الفيض / المفارقات / العقل الفعال | *Wajibul Wujud* / *faidh* / *mufaraqat* / *al-'Aql al-Fa''al* | Bab 22; *bil-quwwah* & *bil-fi'l*, *ibtida' zamani* vs *ibtida' 'illi*, *tanzih salbi*, *asy-Syaikh al-Yunani* (Plotinus), kitab *Utsulujia* |

## Tokoh di `syarah/tokoh.json`
Total **461 tokoh unik** (300 dari Jilid 1 + 169 tambahan Jilid 2, lalu 8 kunci duplikat diseragamkan dan `Ibnu al-Kalbi` → `Ibnul Kalbi` diselaraskan: `'Adzimun` → `Agathodaimon`, `Aleksander Agung` → `Iskandar Agung`, `Ibnu an-Nadim` → `Ibnun Nadim`, `Plutarch` → `Plutarkhos`, `Ptolemeus` → `Ptolemaios`, `Raja Gusytasb` → `Gusytasb`, `Sa'id bin al-Musayyab` → `Sa'id bin al-Musayyib`, `Theophrastus` → `Theophrastos`, dengan 29 rujukan `data-t` di 16 berkas diselaraskan; ejaan filsuf Yunani baku sesuai PANDUAN §4; seluruhnya lulus `cek_mutu.py buku`). Daftar lengkap tersimpan urut abjad di `syarah/tokoh.json`.

## Catatan antar-chat
1. **Koreksi sumber digital (`sumber/koreksi.json`):**
   - Jilid 1: **78 koreksi** diterapkan dan disinkronkan ke `mt`.
   - Jilid 2: **166 koreksi baru** salah ketik OpenITI yang mengubah makna (total **244 entri** di `sumber/koreksi.json`), termasuk yang melintasi batas baris `\n~~` dan penanda `msNNN` (seperti `التفكير`→`التكفير`, `خطر`→`حظر`, `الأئمة`→`الأثمة`, `الأكمة`→`الأكمه`, `الصورة`→`السورة`, `العلم`→`العمل`, `شيئا`→`شيثا`, `حشيشية`→`حسية`, `بزلل الملك`→`نزول الملك`, `سنة وثلاثين ألف`→`ستة وثلاثين ألف`, `آلهة العلوم`→`آلة العلوم`, `لا تنال بالحكمة`→`لا تنال إلا بالحكمة`, `مذنبون`→`بدنيون`, `بحسم`→`بجسم`, `شبه برفلس`→`شبه برقلس`, `فمعلومها`→`فمعلولها`, penyeragaman `عاذيمون`→`غاذيمون` pada 8 tempat di Bab 15–18, serta pelengkapan verbatim kalimat terpotong `17-003` dari edisi cetak tahqiq Muhammad Sayyid Kailani), ditambah penguncian 1 batas paragraf (`pecah_sebelum`: `"واختلفوا في اللعن على حسب"` untuk `08-003`) agar jumlah bab (34), jumlah halaman (238), dan batas seluruh halaman 100% tidak bergeser. Seluruh 166 koreksi telah diterapkan (`python3 sumber/parse.py --paksa`, 0 `tidak ditemukan`) dan 100% disinkronkan ke `mt` terkait.
2. **Harakat Opsi B (`mt`):** **180 / 180 bahasan Jilid 1 & 2 (100%)** seragam memuat `mt` berharakat Opsi B dan seluruhnya lulus `cek_mutu.py N --lengkap` = 0.
3. **Catatan tekstual & keputusan pemilik:**
   - `00-010` p5: `ويناظرون المعتزلة في قدم العالم` (dugaan salah salin dari `قدم الكلام`).
   - `14-003`: menyebut 12 *ruhaniyyin*, tetapi daftar nama Persia tercetak berjumlah 13 nama.
   - `15-001`..`18-002` (**keputusan pemilik: diseragamkan**): seluruh 8 kemunculan `عاذيمون` telah diseragamkan menjadi `غاذيمون` (`Ghadzimun`) di `sumber/koreksi.json`, `data.json`, `mt`, serta teks syarah lintas Bab 15–18.
   - `17-003` p4 (**keputusan pemilik: dilengkapi dari sumber terverifikasi**): kalimat terpotong `فيالها من حيرة! إذ صار المصنوع!` telah dilengkapi verbatim sesuai edisi cetak *al-Milal wan-Nihal* tahqiq Muhammad Sayyid Kailani menjadi `فيالها من حيرة! إذ صار المصنوع بيديك معبودا لك، والصانع أشرف من المصنوع!`, disinkronkan ke `mt` dan `tr`, serta dicatat di `kr`.
   - `16-002` p7 (`والمضطر`), `20-006` p5 (`والتخييل`), dan `22-006` (Masalah 13 yang menyatu ke badan paragraf edisi al-Wakil) (**keputusan pemilik: dipertahankan**): seluruhnya dipertahankan dan diterangkan di `kr`.
   - `20-004` (`ببدعة الباري` vs varian `بإبداع الباري`), `21-002`/`21-004` (nama-nama Yunani-Suryani *tashhif* seperti `تيرس والقادميون`, `فليوخوس`, `تعليم كليس/كأيس`), dan `21-010` (`ويسأل` dibaca pasif–aktif `يُسْأَلُ`/`يَسْأَلُ` tanpa menambah `لا`) — seluruhnya dicatat tuntas di `kr`.
4. Judul bab dan penomoran sub-bagian (`الفصل الأول، 1- …`) berasal dari edisi al-Wakil, bukan dari asy-Syahrastani.



