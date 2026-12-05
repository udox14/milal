#!/usr/bin/env python3
"""Pustaka bersama untuk ambil.py, cari.py, cek_mutu.py, build.py. Tidak dijalankan langsung."""
import json, os, re, difflib, collections
try:
    import sys; sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)

# ------------------------------------------------------------------ kerangka
_J = None
def data():
    global _J
    if _J is None:
        _J = json.load(open(P('data.json'), encoding='utf-8'))
    return _J

def bab():
    return data()['BAB']

def bagian():
    return data()['BAGIAN']

def units():
    """{uid: (bab, halaman)}"""
    return {u['id']: (m, u) for m in bab() for u in m['u']}

def order():
    return [u['id'] for m in bab() for u in m['u']]

def plain(h):
    h = re.sub(r'<sup class="fn">(\d+)</sup>', r' [\1]', h or '')
    h = re.sub(r'<p class="sh">(.*?)</p>', r'\n  ### \1\n  ', h)
    h = re.sub(r'</p>\s*<p[^>]*>', '\n  ', h)
    return re.sub(r'<[^>]+>', '', h).strip()

def text_len(h):
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip())

# ------------------------------------------------------------------ normalisasi Arab
DIAC = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭـ]')
WORD = re.compile(r'[ء-يٱً-ٰٟۖ-ۭـ]+')

def nw(w, alif=True):
    """normalisasi satu kata: tanpa harakat/tanda mushaf, hamzah & alif disatukan, ى=ي, ة=ه.
    alif=False membuang alif sama sekali (untuk membandingkan rasm Utsmani dengan imla'i)."""
    w = DIAC.sub('', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    w = w.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    w = re.sub(r'[^ء-ي]', '', w)
    if not alif:
        w = w.replace('ا', '').replace('و', '').replace('ي', '')
    return w

def words(t, alif=True):
    return [x for x in (nw(m, alif) for m in WORD.findall(t or '')) if x]

# ------------------------------------------------------------------ Al-Qur'an (sumber/quran.json, rasm Utsmani QuranEnc + terjemah Kemenag)
_Q = None
def quran():
    global _Q
    if _Q is None:
        _Q = json.load(open(P('sumber', 'quran.json'), encoding='utf-8'))
        _Q['_w'] = {k: words(v, False) for k, v in _Q['ayat'].items()}
    return _Q

def ayat_ref_ok(ref):
    return ref in quran()['ayat']

def ayat_ref_parse(r):
    """'2:281' atau '2:281-282' -> daftar kunci"""
    m = re.fullmatch(r'(\d{1,3}):(\d{1,3})(?:-(\d{1,3}))?', r.strip())
    if not m: return []
    s, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
    return ['%d:%d' % (s, i) for i in range(a, b + 1)]

def ayat_match(text, ref):
    """Rasio kata kutipan yang cocok berurutan dengan ayat (rangkaian ayat) pada ref. 0..1"""
    keys = ayat_ref_parse(ref)
    if not keys or not all(k in quran()['ayat'] for k in keys): return -1
    src = [w for k in keys for w in quran()['_w'][k]]
    qw = words(text, False)
    if not qw: return 0
    sm = difflib.SequenceMatcher(None, qw, src, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(qw)

def cari_ayat(text, n=5):
    """Cari ayat yang paling cocok dengan potongan teks (imla'i/Utsmani). -> [(rasio, ref)]"""
    Q = quran(); qw = words(text, False)
    if len(qw) < 2: return []
    first = qw[:3]
    res = []
    for k, aw in Q['_w'].items():
        if not any(w in aw for w in first): continue
        sm = difflib.SequenceMatcher(None, qw, aw, autojunk=False)
        r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
        if r >= 0.6: res.append((r, k))
    res.sort(key=lambda x: (-x[0], [int(z) for z in x[1].split(':')]))
    return res[:n]

def surah_name(n):
    s = quran()['surah'][int(n) - 1]
    return s['lat']

# ------------------------------------------------------------------ kitab pembanding (OpenITI, teks Syamilah)
# 'mulai' = baris pertama yang boleh diindeks/dikutip (sesudah header OpenITI). Ketiga edisi tidak memuat pengantar
# muhaqqiq modern di berkasnya; bila kelak ditemukan, naikkan 'mulai' atau tambahkan rentang di 'larang'.
BANDING = {
    'maqalat': dict(file='maqalat.txt', nama="Maqalat al-Islamiyyin", pengarang="Abul Hasan al-Asy'ari (w. 324 H)", mulai=38, larang=[],
                    cite=re.compile(r"Maqalat")),
    'farq': dict(file='farq.txt', nama="al-Farq bayna al-Firaq", pengarang="'Abdul Qahir al-Baghdadi (w. 429 H)", mulai=38, larang=[],
                 cite=re.compile(r"Farq")),
    'fisal': dict(file='fisal.txt', nama="al-Fishal fi al-Milal wa al-Ahwa' wa an-Nihal", pengarang="Ibnu Hazm (w. 456 H)", mulai=38, larang=[],
                  cite=re.compile(r"Fishal")),
}
_B = {}
def banding(key):
    """-> dict(L=lines, PG=[halaman per baris 'j/h'], W=[kata], LN=[baris per kata], G=4-gram index, H=[(baris, judul)])"""
    if key in _B: return _B[key]
    cfg = BANDING[key]
    L = open(P('sumber', cfg['file']), encoding='utf-8').read().split('\n')
    # PageVxxPyyy menutup halaman yyy: baris sebelum penanda = halaman itu
    PG = [''] * len(L); marks = []
    for i, l in enumerate(L):
        for m in re.finditer(r'PageV(\d+)P(\d+)', l):
            marks.append((i, '%d/%d' % (int(m.group(1)), int(m.group(2)))))
    j = 0
    for i in range(len(L)):
        while j < len(marks) and marks[j][0] < i: j += 1
        PG[i] = marks[j][1] if j < len(marks) else ''
    bad = lambda i: i < cfg['mulai'] or any(a <= i < b for a, b in cfg['larang'])
    W, LN = [], []
    for i, l in enumerate(L):
        if bad(i) or l.startswith('#META'): continue
        for m in WORD.findall(re.sub(r'PageV\d+P\d+|\bms\d+\b', ' ', l)):
            x = nw(m)
            if x: W.append(x); LN.append(i)
    G = collections.defaultdict(list)
    for i in range(len(W) - 4): G[tuple(W[i:i + 4])].append(i)
    H = [(i, re.sub(r'\s*\bms\d+\b\s*', ' ', l[6:]).strip()) for i, l in enumerate(L) if l.startswith('### |') and not bad(i) and l[6:].strip()]
    _B[key] = dict(L=L, PG=PG, W=W, LN=LN, G=G, H=H, cfg=cfg, bad=bad)
    return _B[key]

def bersih(l):
    l = re.sub(r'^(~~|# |###\s*[|$]+\s*)', '', l)
    l = re.sub(r'\s*\bms\d+\b\s*', ' ', l)
    return l

def cocok_kutipan(key, q):
    """Cocokkan kutipan Arab ke sumber pembanding. -> (rasio, [halaman])"""
    B = banding(key)
    qw = words(q)
    if len(qw) < 4: return 0, []
    best, seen = (0, None), set()
    for off in range(0, len(qw) - 3):
        for p in B['G'].get(tuple(qw[off:off + 4]), [])[:400]:
            s = max(0, p - off)
            if s in seen: continue
            seen.add(s)
            sm = difflib.SequenceMatcher(None, qw, B['W'][s:s + len(qw) + 3], autojunk=False)
            r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
            if r > best[0]: best = (r, s)
        if best[0] >= 0.98: break
    if best[1] is None: return 0, []
    s = best[1]
    pages = sorted({B['PG'][B['LN'][i]] for i in range(s, min(len(B['LN']), s + len(qw))) if B['PG'][B['LN'][i]]},
                   key=lambda x: tuple(int(z) for z in x.split('/')))
    return best[0], pages

def peta_banding():
    f = P('sumber', 'banding-peta.json')
    return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}

def banding_bab(kn):
    """-> {key: [(dari, sampai, ket), ...]} untuk bab kn"""
    return {k: [tuple(x) for x in v] for k, v in peta_banding().get('%02d' % kn, {}).items() if k in BANDING}

# ------------------------------------------------------------------ tokoh
def tokoh():
    """syarah/tokoh.json + syarah/tokoh-tambahan/*.json (berkas tambahan per bab, dipakai saat banyak agen bekerja paralel;
    digabung ke tokoh.json dengan `python3 gabung_tokoh.py`). Kunci yang sudah ada di tokoh.json tidak ditimpa."""
    import glob
    f = P('syarah', 'tokoh.json')
    T = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    for g in sorted(glob.glob(P('syarah', 'tokoh-tambahan', '*.json'))):
        try:
            for k, v in json.load(open(g, encoding='utf-8')).items():
                T.setdefault(k, v)
        except Exception:
            pass
    return T

# ------------------------------------------------------------------ penanda catatan tahqiq yang diperketat
# Catatan tahqiq (kr) wajib di SETIAP halaman. Bila matan memuat kata kunci di bawah, kr harus lebih panjang dan
# menyentuh hal yang ditandai: firqah yang masih hidup (nisbah harus dicek dengan sumber firqah itu sendiri),
# hadits iftiraq, vonis/takfir, dan tokoh yang dinisbahi pendapat yang diperselisihkan.
KRITIS_RX = re.compile(r'الإباضية|الزيدية|الإمامية|الاثنا عشرية|الإسماعيلية|النصيرية|الدروز|الأشعرية|الأشعري|الكرامية|المشبهة|'
                       r'أصحاب الحديث|الحنابلة|السلف|ثلاث وسبعين|الناجية|تكفير|يكفرون|كفروا|الرافضة|الحشوية|الباطنية|هلكى')

def kritis(u):
    return sorted(set(KRITIS_RX.findall(re.sub(r'<[^>]+>', '', u['mt']))))
