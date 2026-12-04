#!/usr/bin/env python3
"""Bangun ../data.json dari sumber/milal.txt (OpenITI, teks Syamilah edisi 'Abd al-'Aziz al-Wakil, Mu'assasat al-Halabi, 3 jilid).

  python3 sumber/parse.py           -> tulis data.json + sumber/laporan-parse.txt
  python3 sumber/parse.py --cek     -> hanya laporan, tidak menulis data.json
  python3 sumber/parse.py --paksa   -> tetap menulis walau halaman yang SUDAH disyarah bergeser (hanya atas izin Udox)

Langkah:
  1. Baca format OpenITI: "### |…" judul (jumlah | = tingkat), "# " paragraf baru, "~~" sambungan baris,
     "PageVxxPyyy" penanda yang MENUTUP halaman yyy jilid xx, "msNNN" penanda milestone (dibuang).
  2. Nomor rujukan catatan kaki muhaqqiq (al-Wakil) yang menempel di teks (contoh "والملل1،", "} 4") DIBUANG:
     isi catatan kaki muhaqqiq modern tidak ada di sumber dan memang tidak boleh dipakai (masih berhak cipta).
  3. Teks dibagi ke BAB menurut BAB_DEF (berdasarkan judul pembuka bab). Di dalam bab, setiap judul memulai segmen.
  4. Halaman (unit): segmen digabung sampai ±2.200 huruf (maks ±3.600). Penggabungan tidak melompati batas
     induk (segmen yang judulnya lebih tinggi tingkatnya dari judul pembuka halaman memulai halaman baru).
     Segmen raksasa dipecah di batas paragraf.

koreksi.json:
  {"ganti": [["teks salah", "teks benar"], ...],     -> koreksi salah ketik sumber (diterapkan sebelum apa pun)
   "pecah_sebelum": ["awal teks paragraf", ...],     -> paksa halaman baru dimulai di paragraf ini
   "gabung_sebelum": ["awal teks paragraf", ...]}    -> larang halaman baru dimulai di paragraf ini
"""
import json, os, re, sys, glob, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, 'milal.txt')
KOR = os.path.join(HERE, 'koreksi.json')
OUT = os.path.join(ROOT, 'data.json')
REP = os.path.join(HERE, 'laporan-parse.txt')

TARGET, MAXC, MINTAIL = 2200, 3600, 1000

# (judul pembuka bab: awal teks judul, nama Indonesia, bagian, jenis bawaan)
BAB_DEF = [
    ('[مقدمات المؤلف]', 'Lima Muqaddimah', 0, 'bayan'),
    ('مذاهب أهل العلم من أرباب الديانات', 'Peta Besar Agama dan Aliran; Pengantar Kaum Muslimin', 0, 'bayan'),
    ('الفصل الأول: المعتزلة', "Mu'tazilah", 1, 'firqah'),
    ('الفصل الثاني: الجبرية', 'Jabriyah', 1, 'firqah'),
    ('الفصل الثالث: الصفاتية', 'Shifatiyah', 1, 'firqah'),
    ('الفصل الرابع: الخوارج', 'Khawarij', 1, 'firqah'),
    ('الفصل الخامس: المرجئة', "Murji'ah", 1, 'firqah'),
    ('الفصل السادس: الشيعة', 'Syiah', 1, 'firqah'),
    ('الفصل السابع: أهل الفروع', "Ahlul Furu': Ijtihad dan Para Mujtahid", 1, 'bayan'),
    ('الباب الثاني: أهل الكتاب', 'Pengantar Ahlul Kitab', 2, 'bayan'),
    ('الفصل الأول: اليهود خاصة', 'Yahudi', 2, 'firqah'),
    ('الفصل الثاني: النصارى', 'Nasrani', 2, 'firqah'),
    ('الباب الثالث: من له شبهة كتاب', 'Pengantar Pemilik Syubhat Kitab', 3, 'bayan'),
    ('الفصل الأول: المجوس', 'Majusi', 3, 'firqah'),
    ('الفصل الثاني: الثنوية', 'Tsanawiyah (Kaum Dualis)', 3, 'firqah'),
    ('الباب الرابع: أهل الأهواء والنحل', "Pengantar Ahlul Ahwa' dan Shabi'ah", 4, 'bayan'),
    ('الفصل الثاني: أصحاب الروحانيات', 'Ashhabur Ruhaniyyat dan Munazharah dengan Hunafa', 4, 'munazharah'),
    ('الفصل الثالث: أصحاب الهياكل والأشخاص', 'Ashhabul Hayakil dan Ashhabul Asykhash', 4, 'firqah'),
    ('الفصل الرابع: الحرنانية', 'Harnaniyah', 4, 'firqah'),
    ('الباب الخامس: الفلاسفة', 'Pengantar Para Filsuf', 5, 'bayan'),
    ('الفصل الأول: الحكماء السبعة', 'Tujuh Hakim Pilar Hikmah', 5, 'tokoh'),
    ('الفصل الثاني: الحكماء الأصول', 'Hukama Ushul dan Para Penyair-Hakim', 5, 'tokoh'),
    ('الفصل الثالث: متآخرو حكماء اليونان', 'Filsuf Yunani Belakangan: Aristoteles dan Penerusnya', 5, 'tokoh'),
    ('الفصل الرابع: المتأخرون في الإسلام', 'Filsuf Islam: Ibnu Sina tentang Mantiq', 5, 'masalah'),
    ('2- في الإلهيات', 'Ibnu Sina tentang Ilahiyat', 5, 'masalah'),
    ('3- في الطبيعيات', "Ibnu Sina tentang Thabi'iyat dan Jiwa", 5, 'masalah'),
    ('الباب الثالث: آراء العرب في الجاهلية', 'Pengantar Arab Jahiliyah', 6, 'bayan'),
    ('الفصل الأول: معطلة العرب', "Mu'aththilah Arab", 6, 'firqah'),
    ('الفصل الثاني: المحصلة من العرب', 'Muhashshilah Arab: Ilmu, Keyakinan, dan Tradisi', 6, 'bayan'),
    ('الباب الرابع: آراء الهند', 'Pengantar India dan Barahimah', 7, 'firqah'),
    ('الفصل الثاني: أصحاب الروحانيات', 'Ashhabur Ruhaniyyat India', 7, 'firqah'),
    ('الفصل الثالث: عبدة الكواكب', 'Penyembah Bintang', 7, 'firqah'),
    ('الفصل الرابع: عبدة الأصنام', 'Penyembah Berhala India', 7, 'firqah'),
    ('الفصل الخامس: حكماء الهند', 'Para Hakim India', 7, 'tokoh'),
]
BAGIAN = [
    {'n': 0, 'ar': 'المقدمات', 'id': 'Muqaddimah'},
    {'n': 1, 'ar': 'المسلمون', 'id': 'Bagian I · Kaum Muslimin'},
    {'n': 2, 'ar': 'أهل الكتاب', 'id': 'Bagian I · Ahlul Kitab'},
    {'n': 3, 'ar': 'من له شبهة كتاب', 'id': 'Bagian I · Pemilik Syubhat Kitab'},
    {'n': 4, 'ar': 'الصابئة', 'id': "Bagian II · Shabi'ah"},
    {'n': 5, 'ar': 'الفلاسفة', 'id': 'Bagian II · Para Filsuf'},
    {'n': 6, 'ar': 'العرب في الجاهلية', 'id': 'Bagian II · Arab Jahiliyah'},
    {'n': 7, 'ar': 'الهند', 'id': 'Bagian II · India'},
]
JN_RX = [('munazharah', r'مناظر|شبه'), ('tokoh', r'^\d+\s*-\s*(رأي|رأى|حكم)|حكم '), ('masalah', r'المسألة|المقالة|^\[?(الزمان|المكان)|أما الحركة|والسكون')]
HADITH = re.compile(r'عليه السلام\s*:|صلى الله عليه وسلم\s*:|قال رسول الله|قال النبي|في الخبر|الخبر عن النبي')

AR = 'ء-يٱـ'
FNREF = re.compile(r'(?<=[%s}\]\)،.:؛!؟"»])(\s?)(\d{1,2})(?![\d\-"])' % AR)


def load_kor():
    k = json.load(open(KOR, encoding='utf-8')) if os.path.exists(KOR) else {}
    for f in ('ganti', 'pecah_sebelum', 'gabung_sebelum'):
        k.setdefault(f, [])
    return k


def clean(t, rep=None):
    t = re.sub(r'\s*\bms\d+\b\s*', ' ', t)
    if rep is not None:
        for m in FNREF.finditer(t):
            if m.group(1): rep.append('FN-SPASI dibuang: …%s⟨%s⟩%s…' % (t[max(0, m.start() - 25):m.start()], m.group(2), t[m.end():m.end() + 10]))
    t = FNREF.sub('', t)
    return re.sub(r'\s+', ' ', t).strip()


def read(kor, rep):
    raw = open(SRC, encoding='utf-8').read()
    for a, b in kor['ganti']:
        if a not in raw: rep.append('KOREKSI tidak ditemukan: %s' % a)
        raw = raw.replace(a, b)
    L = raw.split('\n')
    start = next(i for i, l in enumerate(L) if l.startswith('#META#Header#End#')) + 1
    items, marks, cur = [], [], None   # items: dict(kind='h'|'p', lv, t, m0, m1)
    for l in L[start:]:
        s = l.rstrip()
        if not s.strip(): continue
        pieces = re.split(r'(PageV\d+P\d+)', s)
        if s.startswith('### '):
            m = re.match(r'### (\|+)\s*(.*)$', s)
            lv = len(m.group(1)); txt = re.sub(r'PageV\d+P\d+', '', m.group(2))
            for pm in re.findall(r'PageV(\d+)P(\d+)', s): marks.append('%d/%d' % (int(pm[0]), int(pm[1])))
            cur = {'kind': 'h', 'lv': lv, 't': txt, 'm0': len(marks), 'm1': len(marks)}
            items.append(cur); cur = None
            continue
        if s.startswith('# '):
            body = s[2:]
            if re.fullmatch(r'\s*PageV\d+P\d+\s*', body):
                pm = re.search(r'PageV(\d+)P(\d+)', body); marks.append('%d/%d' % (int(pm.group(1)), int(pm.group(2)))); continue
            cur = {'kind': 'p', 'lv': 0, 't': '', 'm0': len(marks), 'm1': len(marks)}
            items.append(cur)
            s = body
        elif s.startswith('~~'):
            s = s[2:]
            if cur is None:
                cur = {'kind': 'p', 'lv': 0, 't': '', 'm0': len(marks), 'm1': len(marks)}; items.append(cur)
        for pc in re.split(r'(PageV\d+P\d+)', s):
            pm = re.fullmatch(r'PageV(\d+)P(\d+)', pc)
            if pm:
                marks.append('%d/%d' % (int(pm.group(1)), int(pm.group(2))))
            elif pc.strip() and cur is not None:
                cur['t'] += ' ' + pc
                cur['m1'] = len(marks)
    pg = lambda i: marks[i] if i < len(marks) else marks[-1]
    for it in items:
        it['t'] = clean(it['t'], rep if it['kind'] == 'p' else None) if it['kind'] == 'p' else clean(it['t'])
        it['pg'] = sorted({pg(it['m0']), pg(it['m1'])}, key=lambda x: tuple(int(z) for z in x.split('/')))
    out = []
    for it in items:
        if it['kind'] == 'p' and len(it['t']) > PMAX:
            out += pecah_paragraf(it)
        elif it['t'] or it['kind'] == 'h':
            out.append(it)
    return out


PMAX = 2600


def pecah_paragraf(it):
    """Paragraf sangat panjang dipecah di akhir kalimat (titik/tanda tanya) terdekat dari tengah; kata tidak berubah."""
    t = it['t']
    if len(t) <= PMAX: return [it]
    mid = len(t) // 2
    cands = [m.end() for m in re.finditer(r'[.؟!:]["»]?\s', t)]
    if not cands: return [it]
    cut = min(cands, key=lambda c: abs(c - mid))
    if cut < 400 or len(t) - cut < 400: return [it]
    a = dict(it, t=t[:cut].strip()); b = dict(it, t=t[cut:].strip())
    return pecah_paragraf(a) + pecah_paragraf(b)


def to_html(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = re.sub(r'\{\s*([^{}]+?)\s*\}', lambda m: '<span class="q">﴿%s﴾</span>' % m.group(1).strip(), t)
    return t


def guess_jn(title, default):
    for jn, rx in JN_RX:
        if re.search(rx, title or ''): return jn
    return default


def bagi(items, rep):
    """-> daftar bab: dict(def, base_lv, ps=[items])"""
    starts = []
    j = 0
    for i, it in enumerate(items):
        if j < len(BAB_DEF) and it['kind'] == 'h' and it['t'].startswith(BAB_DEF[j][0]):
            starts.append(i); j += 1
    if j != len(BAB_DEF):
        rep.append('GALAT: judul bab tidak ditemukan: %s' % BAB_DEF[j][0]); return None
    babs = []
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else len(items)
        babs.append({'def': BAB_DEF[k], 'head': items[s], 'ps': items[s + 1:e]})
    return babs


def halaman(bab, kor):
    ps = bab['ps']
    segs, cur = [], []
    for p in ps:
        force = p['kind'] == 'p' and any(p['t'].startswith(x) for x in kor['pecah_sebelum'])
        if (p['kind'] == 'h' or force) and cur:
            segs.append(cur); cur = []
        cur.append(p)
    if cur: segs.append(cur)
    ln = lambda g: sum(len(p['t']) for p in g if p['kind'] == 'p')
    lvl = lambda s: s[0]['lv'] if s[0]['kind'] == 'h' else 99
    groups, acc, g, glv = [], 0, [], 99
    for s in segs:
        nojoin = s[0]['kind'] == 'p' and any(s[0]['t'].startswith(x) for x in kor['gabung_sebelum'])
        naik = lvl(s) < glv and acc >= 1200   # masuk induk baru: jangan digabung (kecuali halaman masih nyaris kosong)
        if g and not nojoin and (naik or acc >= TARGET or (acc + ln(s) > MAXC and acc >= MINTAIL)):
            groups.append(g); g, acc = [], 0
        if not g: glv = lvl(s)
        g += s; acc += ln(s)
    if g:
        if groups and acc < MINTAIL and lvl(g) >= glv and ln(groups[-1]) + acc <= MAXC * 1.2: groups[-1] += g
        else: groups.append(g)
    out = []
    for g in groups:
        if ln(g) <= MAXC * 1.2:
            out.append(g); continue
        part, a = [], 0
        for p in g:
            part.append(p); a += len(p['t']) if p['kind'] == 'p' else 0
            if a >= TARGET * 1.15:
                out.append(part); part, a = [], 0
        if part:
            if a < MINTAIL and out: out[-1] += part
            else: out.append(part)
    return [g for g in out if ln(g) > 0]


def main():
    kor = load_kor(); rep = []
    items = read(kor, rep)
    babs = bagi(items, rep)
    if babs is None:
        open(REP, 'w', encoding='utf-8').write('\n'.join(rep) + '\n'); print('\n'.join(rep)); sys.exit(1)
    J = {'meta': {'kitab': 'الملل والنحل', 'penulis': 'أبو الفتح محمد بن عبد الكريم الشهرستاني (ت 548هـ)',
                  'cetakan': "Mu'assasat al-Halabi, tahqiq 'Abd al-'Aziz al-Wakil, 3 jilid (teks Syamilah via OpenITI; catatan kaki muhaqqiq tidak dipakai)"},
         'BAGIAN': BAGIAN, 'BAB': []}
    tot = 0
    for kn, b in enumerate(babs):
        d = b['def']; base = b['head']['lv']
        B = {'kn': kn, 'bg': d[2], 'jb': d[3], 'ar': b['head']['t'].strip(), 'id': d[1], 'heads': [], 'u': []}
        hidx = {}
        for p in b['ps']:
            if p['kind'] == 'h' and p['t'].strip():
                hidx[id(p)] = len(B['heads'])
                B['heads'].append({'i': len(B['heads']), 'lv': max(1, p['lv'] - base), 'ar': p['t'].strip().rstrip(':')})
        lasth = None
        for ui, g in enumerate(halaman(b, kor), 1):
            html, hp = [], None
            for p in g:
                if p['kind'] == 'h':
                    if id(p) not in hidx: continue
                    if hp is None: hp = hidx[id(p)]
                    lasth = hidx[id(p)]
                    B['heads'][hidx[id(p)]]['u'] = '%02d-%03d' % (kn, ui)
                    html.append('<p class="sh">%s</p>' % to_html(p['t'].rstrip(':')))
                else:
                    html.append('<p>%s</p>' % to_html(p['t']))
            if hp is None: hp = lasth
            pt = ' '.join(p['t'] for p in g if p['kind'] == 'p')
            pgs = sorted({x for p in g for x in p['pg']}, key=lambda x: tuple(int(z) for z in x.split('/')))
            first = next((p['t'] for p in g if p['kind'] == 'p'), pt)
            title = next((p['t'] for p in g if p['kind'] == 'h'), B['heads'][hp]['ar'] if hp is not None else '')
            uid = '%02d-%03d' % (kn, ui)
            B['u'].append({'id': uid, 'hp': hp, 'pg': (pgs[0] + ('–' + pgs[-1] if pgs[-1] != pgs[0] else '')) if pgs else '',
                           'mt': ''.join(html), 'fn': [], 'len': len(re.sub(r'\s+', ' ', pt)),
                           'jn': guess_jn(title, d[3]), 'ay': pt.count('{'), 'hd': sum(1 for p in g if p['kind'] == 'p' and HADITH.search(p['t'])),
                           'tar': ' '.join(first.split()[:7]), 'sig': hashlib.md5(pt[:400].encode()).hexdigest()[:10]})
        tot += len(B['u'])
        J['BAB'].append(B)
        Ls = [u['len'] for u in B['u']]
        rep.append('B%02d %-52s %3d hlm %3d judul  L %5d–%5d  hlm cetak %s' % (kn, d[1][:52], len(B['u']), len(B['heads']),
                   min(Ls), max(Ls), B['u'][0]['pg'].split('–')[0]))
    allL = [u['len'] for B in J['BAB'] for u in B['u']]
    rep.insert(0, 'Total: %d bab, %d halaman, %d huruf matan (rata-rata %d/halaman)' % (len(J['BAB']), tot, sum(allL), sum(allL) // max(1, tot)))
    if os.path.exists(OUT):
        old = json.load(open(OUT, encoding='utf-8'))
        oldsig = {u['id']: u['sig'] for m in old['BAB'] for u in m['u']}
        newsig = {u['id']: u['sig'] for m in J['BAB'] for u in m['u']}
        done = [os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT, 'syarah', '[0-9][0-9]', '[0-9][0-9]-[0-9][0-9][0-9].json'))]
        moved = [x for x in done if oldsig.get(x) != newsig.get(x)]
        if moved:
            rep.append('BERGESER (sudah disyarah): ' + ', '.join(sorted(moved)))
            if '--paksa' not in sys.argv and '--cek' not in sys.argv:
                open(REP, 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
                print('DITOLAK: %d halaman yang sudah disyarah akan bergeser (%s). Perbaiki koreksi.json atau --paksa atas izin Udox.'
                      % (len(moved), ', '.join(sorted(moved)[:8])))
                sys.exit(1)
    open(REP, 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
    if '--cek' not in sys.argv:
        json.dump(J, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('\n'.join(r for r in rep if not r.startswith('FN-SPASI')))
    print('(%d nomor catatan kaki berspasi dibuang; lihat laporan-parse.txt)' % sum(1 for r in rep if r.startswith('FN-SPASI')))


if __name__ == '__main__':
    main()
