# PROGRES Syarah *al-Milal wan-Nihal*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-05 11:03 WIB_

- Halaman berterjemah: **238 / 238** · bersyarah: **238**
- Takhrij riwayat tercatat: 86 · bab.json selesai: B00, B01, B02, B03, B04, B05, B06, B07, B08, B09, B10, B11, B12, B13, B14, B15, B16, B17, B18, B19, B20, B21, B22, B23, B24, B25, B26, B27, B28, B29, B30, B31, B32, B33
- File syarah halaman per bab: B00: 12, B01: 3, B02: 14, B03: 2, B04: 11, B05: 9, B06: 3, B07: 24, B08: 4, B09: 1, B10: 5, B11: 4, B12: 2, B13: 5, B14: 6, B15: 1, B16: 21, B17: 3, B18: 2, B19: 1, B20: 18, B21: 11, B22: 18, B23: 7, B24: 14, B25: 19, B26: 2, B27: 2, B28: 4, B29: 3, B30: 2, B31: 1, B32: 2, B33: 2
<!-- OTOMATIS:SELESAI -->

## Status Proyek: **SELESAI 100% — SELURUH KITAB TUNTAS (Jilid 1–3 · Bab 0–33 + `buku.json` · 238/238 bahasan)**

1. **Tahap 0 (2026-12-05):** repo `udox14/milal` disiapkan dari pipeline Manahil yang disesuaikan.
   - Matan: OpenITI `0548Shahrastani.MilalWaNihal.Shamela0011812-ara1` (edisi al-Wakil, 3 jilid) → `sumber/parse.py` → **34 bab, 238 halaman**, rata-rata ±2.700 huruf/halaman.
   - Pembanding: Maqalat al-Islamiyyin (ed. Ritter), al-Farq bayna al-Firaq, al-Fishal (OpenITI). Peta padanan per bab di `sumber/banding-peta.json`.
   - Alat: `ambil.py`, `cari.py` (termasuk `cari.py milal` untuk rujuk silang), `cek_mutu.py` (AMBANG **DIKUNCI v1.0**), `build.py`, template + tema Zamrud Tinta + Kunyit, 3 jilid.
2. **SAMPEL DISETUJUI & PANDUAN DIKUNCI v1.0 (2026-12-05):** `syarah/02/bab.json` (Mu'tazilah) + `syarah/02/02-002.json` (Washiliyah) lulus `cek_mutu.py 2` → 0; build Jilid 1 OK. Ini **acuan emas** untuk semua halaman berikutnya.
3. **JILID 1 TUNTAS (2026-12-05):** `syarah/buku.json` + seluruh Bab 0–7 (`bab.json` 8 bab + 78 bahasan; 77 baru + 1 sampel `02-002`, 100% berharakat Opsi B) selesai ditulis secara paralel, tokoh digabung dan diseragamkan (**300 tokoh unik** di `syarah/tokoh.json`), seluruh 78 koreksi sumber diterapkan (`parse.py --paksa`), lulus `cek_mutu.py buku` dan `cek_mutu.py N --lengkap` = **0 issues** untuk semua Bab 0–7, lulus `build.py` tanpa GALAT (`dist/Milal-01-Firqah-Islam.html` = 3,84 MB), dan diaudit acak pada 6 bahasan lintas paket (`00-004`, `02-013`, `04-008`, `05-008`, `06-002`, `07-020`) + `buku.json`.
4. **JILID 2 TUNTAS (2026-12-05):** seluruh Bab 8–22 (`bab.json` 15 bab + **102 bahasan**, 100% bermatan `mt` berharakat Opsi B, 0 `[SVG ULANG]`, 0 `[SVG ALUR]`, 0 `[SVG SERAGAM]`, 0 boilerplate lintas bab) selesai ditulis secara paralel, tokoh digabung dan diseragamkan (**461 tokoh unik** di `syarah/tokoh.json`; +161 unik baru setelah penyeragaman 9 kunci duplikat/ejaan dan 29 rujukan `data-t` di 16 berkas), **166 koreksi sumber OpenITI baru** diterapkan (total 244 entri di `sumber/koreksi.json` + penguncian batas `08-003` di `pecah_sebelum`, termasuk penyeragaman `عاذيمون`→`غاذيمون` di 8 tempat Bab 15–18 dan pelengkapan verbatim `17-003` dari edisi cetak tahqiq Muhammad Sayyid Kailani; `parse.py --paksa` tanpa pergeseran batas halaman dan 0 peringatan `tidak ditemukan`, 166/166 disinkronkan ke `mt`), lulus `cek_mutu.py buku` dan `cek_mutu.py N --lengkap` = **0 issues** untuk seluruh Bab 0–22, lulus `build.py` tanpa GALAT (`dist/Milal-02-Ahlul-Kitab-dan-Yunani.html` = **4,57 MB**), serta diaudit acak pada **7 bahasan lintas paket** (`08-002`, `10-003`, `12-001`, `13-004`, `16-011`, `20-009`, `22-002`, dan `22-015` — mencakup kelima jenis `bayan`, `firqah`, `munazharah`, `tokoh`, `masalah`).
5. **JILID 3 TUNTAS (2026-12-05) — PROYEK SELESAI 100%:** seluruh Bab 23–33 (`bab.json` 11 bab + **58 bahasan**, 100% bermatan `mt` berharakat Opsi B, 0 `[SVG ULANG]`, 0 `[SVG ALUR]`, 0 `[SVG SERAGAM]`, 0 boilerplate) selesai ditulis secara paralel (Tahap A 6 sub-agen + Tahap B 16 paket dalam 3 gelombang), tokoh digabung dan diseragamkan (**535 tokoh unik** di `syarah/tokoh.json`; +74 unik baru setelah penyeragaman `at-Taftazani` → `Sa'duddin at-Taftazani` pada 4 rujukan di 3 berkas Bab 25), **144 koreksi sumber OpenITI baru** diterapkan (total **388 entri** di `sumber/koreksi.json`, termasuk yang melintasi batas baris `\n~~`, `msNNN`, dan `PageV03P003`; `parse.py --paksa` menghasilkan 0 peringatan `tidak ditemukan`, tetap 34 bab / 238 halaman, 0 pergeseran batas paragraf, dan 144/144 disinkronkan ke `mt` + redaksi `kr`/`tr`), lulus `cek_mutu.py buku` dan `cek_mutu.py N --lengkap` = **0 issues** untuk **seluruh 34 bab (Bab 0–33)**, lulus `build.py` tanpa GALAT (`dist/Milal-01-Firqah-Islam.html` = **3,84 MB**, `dist/Milal-02-Ahlul-Kitab-dan-Yunani.html` = **4,57 MB**, `dist/Milal-03-Ibnu-Sina-Arab-India.html` = **2,73 MB**), serta diaudit acak pada **7 bahasan lintas paket** (`23-004`, `24-006`, `25-018`, `27-002`, `28-003`, `29-001`, `33-002` — mencakup Ibnu Sina, Arab Jahiliyah, dan India serta kelima jenis `masalah`, `munazharah`, `bayan`, `firqah`, `tokoh`).

## Rencana urutan pengerjaan
- **Jilid 1 (Bab 0–7 + `buku.json`)**: **SELESAI** (78 bahasan).
- **Jilid 2 (Bab 8–22)**: **SELESAI** (102 bahasan: Ahlul Furu', Ahlul Kitab, Majusi, Tsanawiyah, Shabi'ah, Filsuf Yunani).
- **Jilid 3 (Bab 23–33)**: **SELESAI** (58 bahasan: Ibnu Sina, Arab Jahiliyah, India).

## Keputusan sesudah sampel (2026-12-05)
- Kata "halaman" dilarang di teks pembaca (pakai bahasan/pembahasan/uraian).
- Halaman pembuka bab **tanpa latihan soal**.
- `is` hanya faedah + analogi; semua kekeliruan lazim masuk `nt`.
- Eksekusi paralel: tokoh baru ditulis ke `syarah/tokoh-tambahan/BB-PAKET.json`, digabung di akhir dengan `gabung_tokoh.py`.
- Semua bahasan wajib menyertakan `mt` berharakat Opsi B (100% seragam); salah ketik sumber OpenITI yang mengubah makna diperbaiki di `sumber/koreksi.json` + `parse.py --paksa` selama jumlah bab/halaman dan batas antar-halaman tetap utuh.

## Posisi terakhir
- **Jilid 1 tuntas 100%:** `buku.json` ✓ · Bab 0 (12/12) ✓ · Bab 1 (3/3) ✓ · Bab 2 (14/14) ✓ · Bab 3 (2/2) ✓ · Bab 4 (11/11) ✓ · Bab 5 (9/9) ✓ · Bab 6 (3/3) ✓ · Bab 7 (24/24) ✓.
- **Jilid 2 tuntas 100%:** Bab 8 (4/4) ✓ · Bab 9 (1/1) ✓ · Bab 10 (5/5) ✓ · Bab 11 (4/4) ✓ · Bab 12 (2/2) ✓ · Bab 13 (5/5) ✓ · Bab 14 (6/6) ✓ · Bab 15 (1/1) ✓ · Bab 16 (21/21) ✓ · Bab 17 (3/3) ✓ · Bab 18 (2/2) ✓ · Bab 19 (1/1) ✓ · Bab 20 (18/18) ✓ · Bab 21 (11/11) ✓ · Bab 22 (18/18) ✓.
- **Jilid 3 tuntas 100%:** Bab 23 (7/7) ✓ · Bab 24 (14/14) ✓ · Bab 25 (19/19) ✓ · Bab 26 (2/2) ✓ · Bab 27 (2/2) ✓ · Bab 28 (4/4) ✓ · Bab 29 (3/3) ✓ · Bab 30 (2/2) ✓ · Bab 31 (1/1) ✓ · Bab 32 (2/2) ✓ · Bab 33 (2/2) ✓.
- **Status akhir:** **238 / 238 bahasan (100%)** dan **34 / 34 `bab.json`** + `buku.json` tuntas.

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
| واجب الوجود / الفيض / المفارقات / العقل الفعال | *Wajibul Wujud* / *faidh* / *mufaraqat* / *al-'Aql al-Fa''al* | Bab 22 & 24–25; *bil-quwwah* & *bil-fi'l*, *ibtida' zamani* vs *ibtida' 'illi*, *tanzih salbi*, *asy-Syaikh al-Yunani* (Plotinus), kitab *Utsulujia* |
| التصور والتصديق / الكليات الخمس / القياس والبرهان | *tashawwur* & *tashdiq* / *kulliyat khams* / *qiyas* & *burhan* | Bab 23 (Mantiq Ibnu Sina); *muthabaqah–tadhammun–iltizam*, *qadhiyyah hamliyyah–syarthiyyah*, *tanaqudh*, *'aks*, *qiyas iqtirani–istitsna'i–khulf*, *mushadarah 'alal mathlub*, *istiqra'*, *tamtsil*, *hadd–rasm*, *al-maqulat al-'asyr*, *'ilal arba'* |
| ممكن الوجود / عقل وعاقل ومعقول / العناية / المعاد | *mumkinul wujud* / *'aql–'aqil–ma'qul* / *'inayah azaliyah* / *ma'ad ruhani–jasmani* | Bab 24 (Ilahiyat Ibnu Sina); *tasykik*, *huduts dzati* vs *zamani*, *juz'iyat* vs *kulli*, *sifat salbi–idhafi*, *ijab bidz-dzat* vs *Fa'il Mukhtar*, *al-wahid la yashduru 'anhu illa wahid*, *Wahib ash-Shuwar*, *khariq lil-'adah* |
| الطبيعيات / الجوهر الفرد / الحواس الباطنة / الحدس | *ath-thabi'iyat* / *jauhar fard* / lima indra batin / *hads* | Bab 25 (Thabi'iyat & Jiwa Ibnu Sina); *harakah*, *sukun*, *zaman*, *makan–khala'*, *istihalah*, *atsar 'ulwiyyah*, *al-hiss al-musytarak*, *khayal*, *mutakhayyilah*, *wahmiyyah*, *hafizhah*, *'aql hayulani–bil-malakah–bil-fi'l–mustafad*, *al-quwwah al-qudsiyyah*, *muhakah* |
| معطلة العرب / محصلة العرب / البيت العتيق | Mu'aththilah Arab / Muhashshilah Arab / Baitul 'Atiq | Bab 26–28; *ba'ts al-ajsam* vs *ba'ts ar-rusul*, *hamah*, *anwa'*, *kahanah*, *qiyafah*, *baliyyah–waliyyah*, *dhaizan*, *muqassamah*, *dzat rayah*, *nasi'*, *thaharat al-fithrah* |
| البراهمة / أصحاب البددة / الفكرة والوهم / التناسخ | Barahimah / Ashhabul Badadah / Ashhabul Fikrah wal-Wahm / Ashhabut Tanasukh | Bab 29; *Baraham*, *al-Budd*, *Syakmin* (*Sakyamuni*), *al-Budis'iyyah* (*Bodhisattva*), *al-Bikrintiniyyah* (*Nirgrantha*), *samsara* |
| أصحاب الروحانيات وعبدة الكواكب والأصنام من الهند | Basnawiyah / Bahudiyah / Kabiliyah / Bahaduniyah / Dinaikitiyah / Candrakiniyah / Mahakaliyah / Barkasahikiyah / Dahkiniyah / Jalahkiyah / Aknawathiriyah | Bab 30–32; disertai catatan tahqiq *tashhif* nama-nama Sanskerta (*Vaishnava*, *Kapalika*, *Adityabhakta*, *Candrabhakta*, *Mahakala*, *Vrksha-bhakti*, *Durga*/*Dakini*, *Jala-bhakti*, *Agnihotri*) |
| حكماء الهند / قلانوس / برخمنين | Para Hakim India / Qalanus / Barakhmanin | Bab 33 (penutup kitab); *gymnosophist* (pertapa Brahmana), *amanah an-naql* |

## Tokoh di `syarah/tokoh.json`
Total **535 tokoh unik** (300 dari Jilid 1 + 161 unik Jilid 2 + 74 unik Jilid 3; pada Jilid 3, 75 entri digabung dari 19 berkas `tokoh-tambahan/`, lalu 1 kunci duplikat `at-Taftazani` diseragamkan ke `Sa'duddin at-Taftazani` beserta 4 rujukan `data-t` di `25-017`..`25-019`; seluruh 535 tokoh lulus `cek_mutu.py buku`). Daftar lengkap tersimpan urut abjad di `syarah/tokoh.json`.

## Catatan antar-chat
1. **Koreksi sumber digital (`sumber/koreksi.json`):**
   - Jilid 1: **78 koreksi** diterapkan dan disinkronkan ke `mt`.
   - Jilid 2: **166 koreksi baru** (total 244 entri + penguncian batas `08-003` di `pecah_sebelum`), 100% disinkronkan ke `mt`.
   - Jilid 3: **144 koreksi baru** salah ketik OpenITI yang mengubah makna (total **388 entri** di `sumber/koreksi.json`), termasuk yang melintasi batas baris `\n~~`, `msNNN` (`ms310`, `ms342`), dan `PageV03P003` (di antaranya: `فضية`→`قضية`, `المحولات`→`المحمولات`, `الشطح`→`السطح`, `مقابل النتيجة الأخرى`→`مقابل المقدمة الأخرى`, `ما هو منقسم`→`ما هو غير منقسم`, `كالمرور`→`كالممرور`, `فعلي كلي`→`عقلي كلي`, `تتأذى`→`تتأدى`, `بالبدع`→`بالمبدع`, `المعلومات`→`المعلولات`, `حسما`→`جسما`, `الصندين`→`الضدين`, `ير مكوكبة`→`غير مكوكبة`, `القوة المحصنة`→`القوة المحضة`, `الشرعة`→`السرعة`, `مقتضيا`→`منقضيا`, `يقل الزيادة`→`يقبل الزيادة`, `يلوم`→`يلزم`, `العشي`→`العشب`, `يجامرها`→`يجاورها`, `الثقيلة`→`الصقيلة`, `يهيج البرد`→`يهيج الريح`, `قلبه`→`قبله`, `بالرؤية`→`بالروية`, `محزونة`→`مخزونة`, `يحرز`→`يجوز`, `فالفعل الفعال`→`فالعقل الفعال`, `انحناس`→`انحباس`, `جنات الحق`→`جناب الحق`, `البوت`→`البيوت`, `والملك هو الدهر`→`والمهلك هو الدهر`, `المقربين`→`القرابين`, `وضاءت بورك`→`وضاءت بنورك`, `فعلتهم`→`مجلتهم`, `كأكلها`→`كلكلها`, `فصي`→`قصي`, `الناني`→`الكناني`, `الهيمية`→`البهيمية`, `دودن`→`ودون`, `يستعبد`→`يستبعد`, `البروبية`→`الربوبية`, `المكتوبة`→`المتكونة`, `الإسادة`→`الإساءة`, `جوهرا نفيا`→`جوهرا نفيسا`, `عن اليقين`→`عن الباقين`, `وهداية كريمة`→`وهدايا كريمة`, `بالجواز`→`بالجوار`). Seluruh 144 koreksi diterapkan (`python3 sumber/parse.py --paksa`, 0 peringatan `tidak ditemukan`, tetap 34 bab / 238 halaman, 0 pergeseran batas paragraf) dan 144/144 disinkronkan ke `mt` serta diselaraskan redaksinya di `kr`/`tr`.
2. **Harakat Opsi B (`mt`):** **238 / 238 bahasan Jilid 1–3 (100%)** seragam memuat `mt` berharakat Opsi B dan seluruhnya lulus `cek_mutu.py N --lengkap` = 0.
3. **Catatan tekstual & hal yang perlu keputusan pemilik (bila diinginkan di revisi mendatang):**
   - **Jilid 1 & 2 (sudah dicatat / diputuskan pemilik):** `00-010` p5 (`قدم العالم` vs `قدم الكلام`); `14-003` (12 *ruhaniyyin* namun 13 nama Persia); `15-001`..`18-002` (`عاذيمون`→`غاذيمون` sudah diseragamkan); `17-003` p4 (sudah dilengkapi verbatim dari edisi Kailani); `16-002` p7, `20-006` p5, `22-006` (dipertahankan); `20-004`, `21-002`/`21-004`, `21-010` (dicatat di `kr`).
   - **Jilid 3 (dipertahankan setia pada teks sumber & diterangkan tuntas di `kr`, siap diputuskan pemilik bila ingin dilengkapi dari edisi cetak Kailani/Cureton):**
     - `25-006` (`ومقابلاتها الخلف واليسار والسفل محدودان بطرفي البعد` — dugaan gugur frasa `والفوق والسفل` karena *saqth*, belum ditambah karena belum dicek verbatim cetak al-Wakil).
     - `25-012` (`وهي قوة مرتبة في التجويف، ونسبة الحافظة` — kata `المؤخر من الدماغ` terpotong dibanding *an-Najat*).
     - `25-013` (penamaan dua jenjang tengah akal *bil-fi'l* dan *bil-malakah* tertukar dalam ringkasan *al-Milal* dibanding urutan baku *an-Najat*/*asy-Syifa'* — dipertahankan sesuai teks asy-Syahrastani dan dijelaskan di `kr`).
     - `26-001` (`عمرو بن لحي بن غالوثة` — *tashhif* klasik dari `حارثة` dalam kitab nasab).
     - `29-001` (`وإن انحسرتم بحجته` dan potongan peralihan kalimat `من ساوى خبره ﴿قالت لهم رسلهم...﴾` — diduga *lacuna* sebelum kutipan QS. 14:11; tidak dikarang dan diterangkan di `kr`).
     - `30-002` (`قلادة من أعظم ما يكون ... متسور منها بسوار` — dugaan *tashhif* dari `عظام الموتى` dan `بزينته`, dipertahankan dan diulas di `kr`).
     - `31-001` (`على شكل عجل` — *tashhif* klasik dari `عجلة` = kereta beroda), `32-001` (`اختر` = *tashhif* klasik dari kota Ujjain), serta `33-001` (`وإذا لم يلبسه` / `في بدنها` — varian naskah klasik).
4. Judul bab dan penomoran sub-bagian (`الفصل الأول، 1- …`) berasal dari edisi al-Wakil, bukan dari asy-Syahrastani.




