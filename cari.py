#!/usr/bin/env python3
"""Cari di sumber pembanding dan Al-Qur'an. Semua kutipan Arab di syarah WAJIB diambil dari keluaran alat ini.

  python3 cari.py ayat 2:281                 -> teks ayat (rasm Utsmani) + terjemah Kemenag; boleh rentang 2:281-282
  python3 cari.py quran "واتقوا يوما ترجعون" -> tebak rujukan ayat dari potongan teks
  python3 cari.py maqalat "واصل بن عطاء"    -> baris Maqalat al-Islamiyyin yang memuat frasa (tanpa harakat), dengan halaman
  python3 cari.py farq "الواصلية"            -> sama, untuk al-Farq bayna al-Firaq
  python3 cari.py fisal "المعتزلة"           -> sama, untuk al-Fishal (Ibnu Hazm)
  python3 cari.py milal "الواصلية"           -> sama, untuk matan al-Milal sendiri (cari rujuk silang antar-bab)
  python3 cari.py farq --baris 1451..1600    -> tampilkan isi baris (bersih), dengan penanda ‹akhir hlm. j/h›
  python3 cari.py farq --bab                 -> daftar semua judul + nomor baris
  python3 cari.py cek farq "teks kutipan"    -> uji kutipan: rasio kecocokan + halaman (sebelum dipasang di figure.dalil)

Kutipan dari kitab pembanding ditulis:
  <figure class="dalil"><p class="dq" lang="ar">…</p><figcaption>"…terjemah…"</figcaption><cite>al-Farq bayna al-Firaq, 1/114</cite></figure>
Ayat di syarah ditulis: <span class="ay" data-r="2:281">﴿…teks dari cari.py ayat…﴾</span>
"""
import re, sys, signal
if hasattr(signal, 'SIGPIPE'): signal.signal(signal.SIGPIPE, signal.SIG_DFL)
import alat

a = sys.argv[1:]
if not a:
    print(__doc__); sys.exit()
cmd = a[0]
if cmd == 'ayat' and len(a) > 1:
    keys = alat.ayat_ref_parse(a[1])
    Q = alat.quran()
    if not keys or not all(k in Q['ayat'] for k in keys):
        print('Rujukan tidak sah:', a[1]); sys.exit(1)
    for k in keys:
        s, n = k.split(':')
        print('QS. %s (%s) %s' % (alat.surah_name(s), Q['surah'][int(s) - 1]['ar'], k))
        print('  AR: %s' % Q['ayat'][k])
        print('  ID: %s' % Q['id'][k])
    print('\nTempel di syarah: <span class="ay" data-r="%s">﴿%s﴾</span>' % (a[1], ' '.join(Q['ayat'][k] for k in keys)))
elif cmd == 'quran' and len(a) > 1:
    for r, k in alat.cari_ayat(' '.join(a[1:]), 8):
        print('%3.0f%%  %-8s %s  %s' % (r * 100, k, alat.surah_name(k.split(':')[0]), alat.quran()['ayat'][k][:90]))
elif cmd == 'milal' and len(a) > 1:
    q = alat.words(' '.join(a[1:]))
    n = 0
    for m in alat.bab():
        for u in m['u']:
            if ' '.join(q) in ' '.join(alat.words(u['mt'])):
                print('%s  B%02d %s · hlm. %s' % (u['id'], m['kn'], m['id'], u['pg'])); n += 1
    if not n: print('Tidak ditemukan.')
elif cmd == 'cek' and len(a) > 2 and a[1] in alat.BANDING:
    r, pages = alat.cocok_kutipan(a[1], ' '.join(a[2:]))
    print('rasio %.2f · halaman %s · %s' % (r, ', '.join(pages) or '-', 'LULUS (>= 0.90)' if r >= 0.9 else 'GAGAL: ambil persis dari cari.py --baris'))
elif cmd in alat.BANDING:
    B = alat.banding(cmd)
    if '--bab' in a:
        for i, t in B['H']:
            print('%6d  hlm %-7s %s' % (i, B['PG'][i], t[:90]))
        sys.exit()
    if '--baris' in a:
        m = re.fullmatch(r'(\d+)\.\.(\d+)', a[a.index('--baris') + 1])
        x, y = int(m.group(1)), int(m.group(2))
        if y - x > 400: print('Maksimal 400 baris sekali ambil.'); y = x + 400
        if x < B['cfg']['mulai']: print('(baris < %d adalah header: tidak boleh dikutip)' % B['cfg']['mulai'])
        print('%s — %s, baris %d..%d' % (B['cfg']['nama'], B['cfg']['pengarang'], x, y))
        for i in range(x, min(y, len(B['L']))):
            t = B['L'][i]
            if t.startswith('#META'): continue
            t = re.sub(r'PageV\d+P\d+', lambda mm: ' ‹akhir hlm. %s›' % B['PG'][i], alat.bersih(t)).strip()
            if t: print('%6d  %s' % (i, t))
        sys.exit()
    q = alat.words(' '.join(x for x in a[1:] if not x.startswith('--')))
    if not q: print('Frasa kosong'); sys.exit(1)
    n = 0
    for i, l in enumerate(B['L']):
        if B['bad'](i): continue
        w = alat.words(l)
        s = ' '.join(w); qq = ' '.join(q)
        if qq in s:
            print('%6d  hlm %-7s %s' % (i, B['PG'][i], alat.bersih(l)[:150])); n += 1
            if n >= 60: print('… (60 pertama)'); break
    if not n: print('Tidak ditemukan. Coba frasa lebih pendek/tanpa alif lam.')
else:
    print(__doc__)
