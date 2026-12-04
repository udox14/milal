#!/usr/bin/env python3
"""Keluarkan bahan kerja dalam bentuk ringkas (JANGAN membaca data.json / sumber/*.txt / dist langsung).

Pakai:
  python3 ambil.py --daftar            -> 34 bab: bagian, jumlah halaman, halaman yang sudah disyarah, bab.json ada/tidak
  python3 ambil.py 7                   -> peta Bab 7: judul bertingkat + daftar halaman (id, hlm. cetak, L, tebakan jenis, ayat, riwayat)
  python3 ambil.py 07-003              -> satu halaman: jalur judul, matan polos, ayat dalam matan + rujukannya (otomatis),
                                          penanda riwayat, penanda catatan tahqiq yang diperketat
  python3 ambil.py 07-003 --html       -> sertakan HTML matan apa adanya (perlu bila menulis ulang mt berharakat)
  python3 ambil.py 07-003 --banding    -> sertakan rentang padanan di Maqalat / al-Farq / al-Fishal (isinya: cari.py)
  python3 ambil.py 07-003..07-005      -> beberapa halaman berurutan
"""
import re, sys, glob, os, signal
if hasattr(signal, 'SIGPIPE'): signal.signal(signal.SIGPIPE, signal.SIG_DFL)
import alat

M = alat.bab()
BG = alat.bagian()
U = alat.units()
ORDER = alat.order()
DONE = {os.path.basename(f)[:-5] for f in glob.glob(alat.P('syarah', '[0-9][0-9]', '[0-9][0-9]-[0-9][0-9][0-9].json'))}
MDONE = {int(os.path.basename(os.path.dirname(f))) for f in glob.glob(alat.P('syarah', '[0-9][0-9]', 'bab.json'))}


def path_of(m, hp):
    if hp is None: return []
    out = [m['heads'][hp]]; lv = out[0]['lv']
    for i in range(hp - 1, -1, -1):
        if lv <= 1: break
        if m['heads'][i]['lv'] < lv: out.insert(0, m['heads'][i]); lv = m['heads'][i]['lv']
    return out


def show_banding(m):
    pb = alat.banding_bab(m['kn'])
    print('-' * 72 + '\n  PADANAN DI KITAB PEMBANDING (isi: python3 cari.py <kitab> --baris A..B, maks 400 baris sekali):')
    if not pb: print('  (bab ini tidak punya padanan: tanpa kutipan pembanding wajib)')
    for key, rs in pb.items():
        B = alat.banding(key)
        for a, b, ket in rs:
            print('  %s [baris %d..%d, hlm %s–%s] %s' % (key, a, b, B['PG'][a], B['PG'][b - 1], ket))
            for i, t in B['H']:
                if a < i < b: print('      · %d %s' % (i, t[:70]))


def show_unit(uid, html=False, band=False):
    m, u = U[uid]
    print('=' * 72)
    print('[%s] B%02d %s · hlm. %s · L=%d huruf · jenis (tebakan): %s · %d ayat · %d paragraf riwayat%s' % (
        uid, m['kn'], m['id'], u['pg'], u['len'], u['jn'], u['ay'], u['hd'],
        '  · (file syarah sudah ada)' if uid in DONE else ''))
    for h in path_of(m, u['hp']):
        print('  %s# %s' % ('  ' * (h['lv'] - 1), h['ar']))
    kr = alat.kritis(u)
    if kr:
        print('  !! CATATAN TAHQIQ DIPERKETAT (kr >= 700 huruf, bahas hal ini) — kata kunci: %s' % '، '.join(kr))
    print('-' * 72)
    print('  ' + alat.plain(u['mt']))
    ays = re.findall(r'<span class="q">﴿(.*?)﴾</span>', u['mt'])
    if ays:
        print('-' * 72 + '\n  AYAT DALAM MATAN (rujukan tebakan otomatis; pakai untuk "QS. s:a" di terjemah):')
        seen = set()
        for a in ays:
            a = re.sub(r'<[^>]+>', '', a)
            if a in seen: continue
            seen.add(a)
            c = alat.cari_ayat(a, 2)
            ref = ', '.join('%s %s (%.0f%%)' % (alat.surah_name(r.split(':')[0]), r, x * 100) for x, r in c) or '?'
            print('  - %s… -> %s' % (' '.join(a.split()[:6]), ref))
    if html:
        print('-' * 72 + '\n  HTML: ' + u['mt'])
    if band:
        show_banding(m)


args = [a for a in sys.argv[1:] if not a.startswith('--')]
if '--daftar' in sys.argv:
    last = None
    for m in M:
        if m['bg'] != last:
            print('— %s (%s)' % (BG[m['bg']]['id'], BG[m['bg']]['ar'])); last = m['bg']
        d = sum(1 for u in m['u'] if u['id'] in DONE)
        print('%3d  %3d hlm  %s%s %-50s %s' % (m['kn'], len(m['u']), ('✓%-3d' % d) if d else '    ', ' B' if m['kn'] in MDONE else '  ',
              m['id'][:50], m['ar'][:45]))
    sys.exit()
if not args:
    print(__doc__); sys.exit()
a = args[0]
if re.fullmatch(r'\d+', a):
    m = M[int(a)]
    print('BAB %d · %s · %s · %d halaman · %s · jenis bab: %s%s' % (m['kn'], m['id'], m['ar'], len(m['u']), BG[m['bg']]['id'], m['jb'],
          ' · bab.json ada' if m['kn'] in MDONE else ''))
    by = {}
    for u in m['u']: by.setdefault(u['hp'], []).append(u)
    def ulist(us):
        for u in us:
            print('      %s%s  hlm.%-11s %5d h  %-10s %2d ay %2d rw %s %s' % (u['id'], '✓' if u['id'] in DONE else ' ', u['pg'], u['len'],
                  u['jn'], u['ay'], u['hd'], '!kr' if alat.kritis(u) else '   ', u['tar'][:40]))
    ulist(by.get(None, []))
    for h in m['heads']:
        print('  %s[%d] %s' % ('  ' * (h['lv'] - 1), h['i'], h['ar'][:90]))
        ulist(by.get(h['i'], []))
    if '--banding' in sys.argv: show_banding(m)
    sys.exit()
mm = re.fullmatch(r'(\d\d-\d\d\d)(?:\.\.(\d\d-\d\d\d))?', a)
if not mm or mm.group(1) not in U:
    print('Halaman tidak dikenal: %s (bentuk: 07-003 atau 07-003..07-005)' % a); sys.exit(1)
i0 = ORDER.index(mm.group(1)); i1 = ORDER.index(mm.group(2)) if mm.group(2) else i0
for uid in ORDER[i0:i1 + 1]:
    show_unit(uid, '--html' in sys.argv, '--banding' in sys.argv)
