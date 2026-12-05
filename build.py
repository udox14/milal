#!/usr/bin/env python3
"""Gabungkan kerangka (data.json) + syarah (syarah/…) menjadi HTML pembaca.

Pakai:
  python3 build.py            -> validasi + tulis semua jilid ke dist/ + perbarui ringkasan PROGRES.md
  python3 build.py 7          -> hanya jilid yang memuat Bab 7
  python3 build.py --cek      -> validasi saja

Susunan syarah:
  syarah/buku.json            -> pengantar buku (biografi asy-Syahrastani, kedudukan kitab, metode, cara baca) + peta seluruh kitab
  syarah/tokoh.json           -> {"kunci": {"ar": "…", "w": "w. 131 H", "ket": "…"}} untuk popup tokoh <b class="tkh" data-t="kunci">
  syarah/07/bab.json          -> isian halaman pembuka bab: kn, id, intro, kartu, pohon, banding, ks, hd, catatan
  syarah/07/07-003.json       -> isian satu halaman (PANDUAN §4)
Jilid: jilid.json = [{"nama", "file", "dari", "sampai"}] (nomor bab).
"""
import json, os, re, sys, glob, datetime, copy

ROOT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)

UNIT_FIELDS = {'id', 'title', 'jn', 'mt', 'tr', 'rk', 'mf', 'mfn', 'ex', 'pp', 'ah', 'tk', 'kr', 'is', 'nt', 'catatan'}
MAB_FIELDS = {'kn', 'id', 'intro', 'kartu', 'pohon', 'banding', 'ks', 'hd', 'catatan'}
HTML_FIELDS = {'mt', 'tr', 'rk', 'mf', 'ex', 'pp', 'ah', 'kr', 'is', 'nt', 'intro', 'kartu', 'pohon', 'banding', 'ks'}
JENIS = {'firqah', 'tokoh', 'masalah', 'munazharah', 'bayan'}
VOID = {'br', 'img', 'hr', 'rect', 'path', 'circle', 'line', 'ellipse', 'polygon', 'polyline', 'use', 'stop'}
FN = re.compile(r'<sup class="fn">(\d+)</sup>')


def tag_balance(h):
    st, errs = [], []
    for m in re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>', h):
        close, name, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID or selfc: continue
        if not close: st.append(name)
        elif st and st[-1] == name: st.pop()
        else:
            errs.append('</%s> tak berpasangan' % name)
            if name in st:
                while st and st[-1] != name: errs.append('<%s> tak ditutup' % st.pop())
                st.pop()
    return (errs + ['<%s> tak ditutup' % t for t in st])[:5]


def load():
    J = json.load(open(P('data.json'), encoding='utf-8'))
    MB = J['BAB']
    U = {u['id']: (m, u) for m in MB for u in m['u']}
    return J, MB, U


def jload(f, errors, name):
    try:
        return json.load(open(f, encoding='utf-8'))
    except Exception as e:
        errors.append('%s: JSON rusak (%s)' % (name, e)); return None


def merge(J, MB, U):
    errors, warns, done_units = [], [], []
    BK = jload(P('syarah', 'buku.json'), errors, 'buku.json') if os.path.exists(P('syarah', 'buku.json')) else {}
    TK = jload(P('syarah', 'tokoh.json'), errors, 'tokoh.json') if os.path.exists(P('syarah', 'tokoh.json')) else {}
    for g in sorted(glob.glob(P('syarah', 'tokoh-tambahan', '*.json'))):
        X = jload(g, errors, 'tokoh-tambahan/' + os.path.basename(g)) or {}
        for k, v in X.items():
            if TK is not None: TK.setdefault(k, v)
    for d in sorted(glob.glob(P('syarah', '[0-9][0-9]'))):
        kn = int(os.path.basename(d))
        if kn >= len(MB): errors.append('syarah/%s: bab tidak ada' % os.path.basename(d)); continue
        m = MB[kn]
        mf = os.path.join(d, 'bab.json')
        if os.path.exists(mf):
            S = jload(mf, errors, '%02d/bab.json' % kn)
            if S is not None:
                if S.get('kn') != kn: errors.append('%02d/bab.json: "kn" harus %d' % (kn, kn))
                for f in S:
                    if f not in MAB_FIELDS: errors.append('%02d/bab.json: isian tidak dikenal "%s"' % (kn, f))
                for f in ('intro', 'kartu', 'pohon', 'banding', 'ks'):
                    if S.get(f):
                        e = tag_balance(S[f])
                        if e: errors.append('%02d/bab.json %s: %s' % (kn, f, '; '.join(e)))
                        m[f] = S[f]
                if S.get('id'): m['id'] = S['id']
                for hi, txt in (S.get('hd') or {}).items():
                    try: m['heads'][int(hi)]['id'] = txt
                    except (ValueError, IndexError): errors.append('%02d/bab.json hd: indeks %s tidak ada' % (kn, hi))
        for f in sorted(glob.glob(os.path.join(d, '[0-9][0-9]-[0-9][0-9][0-9].json'))):
            name = '%02d/%s' % (kn, os.path.basename(f)); uid = os.path.basename(f)[:-5]
            S = jload(f, errors, name)
            if S is None: continue
            if uid not in U or U[uid][0] is not m: errors.append('%s: halaman %s tidak ada di bab %d' % (name, uid, kn)); continue
            if S.get('id') != uid: errors.append('%s: "id" harus "%s"' % (name, uid)); continue
            u = U[uid][1]; bad = False
            for fk, v in S.items():
                if fk not in UNIT_FIELDS: errors.append('%s: isian tidak dikenal "%s"' % (name, fk)); bad = True; continue
                if fk in HTML_FIELDS and isinstance(v, str):
                    e = tag_balance(v)
                    if e: errors.append('%s %s: %s' % (name, fk, '; '.join(e))); bad = True
            if bad: continue
            if S.get('jn') and S['jn'] not in JENIS: errors.append('%s jn: harus salah satu %s' % (name, sorted(JENIS))); continue
            if S.get('tk') is not None and not isinstance(S['tk'], list): errors.append('%s tk: harus daftar' % name); continue
            for fk, v in S.items():
                if fk in ('id', 'catatan'): continue
                u[fk] = v
            if not S.get('tr'): warns.append('%s: belum ada terjemah (tr)' % name)
            done_units.append(uid)
    return errors, warns, done_units, BK or {}, TK or {}


def stats(MB):
    A = [u for m in MB for u in m['u']]
    return {'halaman': len(A), 'terjemah': sum(1 for u in A if u.get('tr')), 'syarah': sum(1 for u in A if u.get('ex')),
            'takhrij_riwayat': sum(len(u.get('tk') or []) for u in A),
            'bab_bersyarah': sorted({int(u['id'][:2]) for u in A if u.get('ex')}),
            'bab_json': sorted(m['kn'] for m in MB if m.get('intro'))}


def js(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def slim(m):
    m = copy.deepcopy(m)
    for u in m['u']:
        for k in ('len', 'sig', 'ay', 'hd', 'fn'): u.pop(k, None)
    return m


def render(J, sub, BK, TK, title):
    tpl = open(P('template.html'), encoding='utf-8').read()
    style = open(P('style.css'), encoding='utf-8').read()
    used = set(re.findall(r'data-t=\\?"([^"\\]+)', js(sub) + js(BK)))
    out = (tpl.replace('{{STYLE}}', style).replace('{{BAGIAN}}', js(J['BAGIAN'])).replace('{{BAB}}', js([slim(m) for m in sub]))
           .replace('{{BUKU}}', js(BK)).replace('{{TOKOH}}', js({k: v for k, v in TK.items() if k in used})))
    out = out.replace("<title>al-Milal wan-Nihal</title>", "<title>al-Milal wan-Nihal · %s</title>" % title, 1)
    out = out.replace("<p class=\"brand-lat\">al-Milal wan-Nihal</p>", "<p class=\"brand-lat\">al-Milal wan-Nihal · %s</p>" % title, 1)
    return out


def update_progres(st, done_units):
    f = P('PROGRES.md')
    if not os.path.exists(f): return
    t = open(f, encoding='utf-8').read()
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%Y-%m-%d %H:%M WIB')
    per = {}
    for uid in done_units: per.setdefault(uid[:2], []).append(uid)
    lines = ', '.join('B%s: %d' % (k, len(v)) for k, v in sorted(per.items())) or '(belum ada)'
    block = ('<!-- OTOMATIS:MULAI -->\n_Diperbarui build.py, %s_\n\n'
             '- Halaman berterjemah: **%d / %d** · bersyarah: **%d**\n'
             '- Takhrij riwayat tercatat: %d · bab.json selesai: %s\n'
             '- File syarah halaman per bab: %s\n<!-- OTOMATIS:SELESAI -->') % (
        now, st['terjemah'], st['halaman'], st['syarah'], st['takhrij_riwayat'], ', '.join('B%02d' % x for x in st['bab_json']) or '-', lines)
    t = re.sub(r'<!-- OTOMATIS:MULAI -->.*?<!-- OTOMATIS:SELESAI -->', block, t, flags=re.S)
    open(f, 'w', encoding='utf-8').write(t)


def main():
    cek = '--cek' in sys.argv
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    J, MB, U = load()
    errors, warns, done_units, BK, TK = merge(J, MB, U)
    st = stats(MB)
    for w in warns[:20]: print('PERINGATAN', w)
    if len(warns) > 20: print('PERINGATAN … dan %d lainnya' % (len(warns) - 20))
    for e in errors: print('GALAT', e)
    print('Ringkasan:', json.dumps(st, ensure_ascii=False))
    if errors: print('Build dibatalkan: perbaiki galat di atas.'); sys.exit(1)
    if cek: print('Cek OK.'); return
    os.makedirs(P('dist'), exist_ok=True)
    for j in json.load(open(P('jilid.json'), encoding='utf-8')):
        if only and not any(j['dari'] <= n <= j['sampai'] for n in only): continue
        sub = [m for m in MB if j['dari'] <= m['kn'] <= j['sampai']]
        html = render(J, sub, BK, TK, j['nama'])
        open(P('dist', j['file']), 'w', encoding='utf-8').write(html)
        mb = len(html.encode('utf-8')) / 1e6
        print('Tulis dist/%s  %.2f MB%s' % (j['file'], mb, '  <-- MENDEKATI 10 MB (batas Kitabuna): pecah jilid di jilid.json' if mb > 9 else ''))
    update_progres(st, done_units)


if __name__ == '__main__':
    main()
