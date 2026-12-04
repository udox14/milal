#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gerbang mutu syarah al-Milal wan-Nihal. Wajib lulus (TOTAL ISSUES: 0) sebelum build.py.

  python3 cek_mutu.py 02-002              -> satu halaman
  python3 cek_mutu.py 02-002..02-005      -> rentang halaman
  python3 cek_mutu.py 2                   -> semua file halaman yang ADA di Bab 2 + bab.json + keragaman SVG
  python3 cek_mutu.py 2 --lengkap         -> sama, dan semua halaman Bab 2 wajib sudah ada filenya
  python3 cek_mutu.py buku                -> syarah/buku.json (pengantar buku) + syarah/tokoh.json

SETIAP HALAMAN WAJIB LENGKAP (keputusan Udox): matan + terjemah utuh, ringkasan, kosakata, penjelasan mendalam
dengan minimal satu SVG, peta posisi, tanggapan Ahlussunnah dengan dalil, catatan tahqiq, pelajaran, miskonsepsi.
Kedalaman TANPA tier: ambang dihitung dari L (panjang matan halaman) dan jenis (jn):
firqah / tokoh / masalah / munazharah / bayan. Angka di AMBANG (DRAF sampai sampel disetujui Udox).

Memeriksa:
  1. Isian wajib; terjemah utuh (rasio panjang), pasangan paragraf 1-ke-1
  2. Kedalaman: prosa ex di luar <svg>, <h4> bernomor, SVG wajib di setiap halaman
  3. Peta posisi (pp), tanggapan Ahlussunnah (ah) + dalil, catatan tahqiq (kr; diperketat bila ada penanda)
  4. Komponen wajib per jenis: tokoh bertanda (firqah/tokoh), .qayd/.qiyas (masalah), .syubhat (munazharah), .cards (bayan)
  5. Takhrij riwayat (tk): jumlah & kode derajat
  6. Ayat di syarah (<span class="ay" data-r="s:a">) cocok dengan sumber/quran.json
  7. Kutipan Arab <figure class="dalil"> hanya dari Maqalat / al-Farq / al-Fishal (sumber/), cocok >= 90% & halaman ±1
  8. SVG: kelas resmi, tanpa #hex, tanpa teks keluar kotak; data-bentuk dari KATALOG; tidak kotak-kotak monoton;
     keragaman bentuk per bab (alur <= 20%, satu bentuk <= 35%, tidak sama berturut-turut)
  9. Tokoh (<b class="tkh" data-t="…">) terdaftar di syarah/tokoh.json
 10. Gaya: tanpa jargon akademis, tanpa kata "unit"/kode internal, ejaan baku, anti-boilerplate
"""
import json, math, pathlib, re, sys, xml.etree.ElementTree as ET
import alat

ROOT = pathlib.Path(__file__).resolve().parent
SY = ROOT / "syarah"

# ------------------------------------------------------------------ AMBANG (DRAF v0.1 — 2026-12-05, dikunci setelah sampel disetujui Udox)
AMBANG = {
    #               ex: rasio x L, min, plafon | h4 dasar + L/per | nt .kr min | is min, rasio | ah min, rasio
    "firqah":     dict(ex_r=0.90, ex_min=2400, ex_cap=12000, h4_base=3, h4_per=1800, kr_nt=1, is_min=500, is_r=0.10, ah_min=700, ah_r=0.25),
    "tokoh":      dict(ex_r=0.90, ex_min=2400, ex_cap=12000, h4_base=3, h4_per=1800, kr_nt=1, is_min=500, is_r=0.10, ah_min=700, ah_r=0.25),
    "masalah":    dict(ex_r=1.00, ex_min=2600, ex_cap=13000, h4_base=3, h4_per=1600, kr_nt=1, is_min=500, is_r=0.10, ah_min=800, ah_r=0.30),
    "munazharah": dict(ex_r=1.00, ex_min=2600, ex_cap=13000, h4_base=3, h4_per=1800, kr_nt=2, is_min=600, is_r=0.12, ah_min=700, ah_r=0.25),
    "bayan":      dict(ex_r=0.85, ex_min=2300, ex_cap=12000, h4_base=3, h4_per=2000, kr_nt=1, is_min=500, is_r=0.10, ah_min=600, ah_r=0.20),
}
TR_RATIO = 0.95
RK_LI = (3, 6)
MF_ROWS = lambda L: max(4, min(12, round(L / 800)))
PP_ROWS = lambda L: max(3, min(8, round(L / 900)))
KR_MIN, KR_KRITIS = 400, 700
DERAJAT = {'sh', 'hs', 'df', 'mw', 'la', 'mq', 'mqt', 'tq'}
TK_NEED = lambda hd: 0 if hd == 0 else max(1, math.ceil(hd / 2))
Q_BANDING = lambda L: 1 if L >= 3500 else 0     # minimal kutipan pembanding per halaman (bila bab punya padanan)
KATALOG = {'lingkaran', 'radial', 'timeline', 'peta', 'pohon', 'timbangan', 'tangga', 'venn', 'spektrum', 'matriks',
           'jembatan', 'gunung', 'sungai', 'siklus', 'naskah', 'perisai', 'piramida', 'gelombang', 'simpul', 'kartu',
           'kosmos', 'cermin', 'alur'}
POHON_BAB = {'pohon', 'sungai', 'radial', 'simpul', 'timeline', 'peta', 'kosmos'}
ALUR_MAX, SATU_MAX = 0.20, 0.35
JARGON = re.compile(r'\b(epistemolog\w*|ontolog\w*|eksistensial\w*|pedagogi\w*|retori(s|ka)\w*|dialekti\w*|hermeneuti\w*|'
                    r'diskursus|paradigma\w*|konstruk\w*|thought experiment|kooptasi|narasi besar|wacana kritis|heresiograf\w*|doksograf\w*)\b', re.I)
CODE_RX = re.compile(r'\b\d{2}-\d{3}\b|\bunit\b|\bhalaman\b', re.I)
EJAAN = [(re.compile(r'\btobat\b', re.I), 'taubat'), (re.compile(r'\bAl-?Quran\b|\bAlquran\b|\bal-Quran\b'), "Al-Qur'an")]
READER_FIELDS = ('title', 'tr', 'rk', 'mf', 'ex', 'pp', 'ah', 'kr', 'is', 'nt', 'intro', 'kartu', 'banding', 'ks', 'ls')
PP_HDR = '<div class="tbl pp"><table><tr><th>Masalah</th><th>Pendapat yang dibahas</th><th>Ahlussunnah</th><th>Keterangan</th></tr>'
KARTU_DT = ('Tokoh', 'Masa', 'Wilayah', 'Status kini')

# ------------------------------------------------------------------ data
M = alat.bab()
U = alat.units()
ORDER = alat.order()
CSS = (ROOT / "style.css").read_text(encoding="utf-8")
VALID_SV = set(re.findall(r"\.(sv-[a-zA-Z0-9_-]+)", CSS))
TEXT_FILL_OK = {"sv-t", "sv-s", "sv-n", "sv-ar", "sv-acc-t", "sv-bad-t", "sv-q-t", "sv-gold-t"}
VOID = {'br', 'img', 'hr', 'rect', 'path', 'circle', 'line', 'ellipse', 'polygon', 'polyline', 'use', 'stop'}
FN = re.compile(r'<sup class="fn">(\d+)</sup>')
DIAC = re.compile(r'[ً-ٰٟـ]')
TOKOH = alat.tokoh()


def tag_balance(h):
    st, errs = [], []
    for m in re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>', h):
        close, name, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID or selfc: continue
        if not close: st.append(name)
        elif st and st[-1] == name: st.pop()
        else:
            errs.append('</%s>' % name)
            if name in st:
                while st and st[-1] != name: errs.append('<%s>' % st.pop())
                st.pop()
    return errs + ['<%s>' % t for t in st]


text_len = alat.text_len

# ------------------------------------------------------------------ SVG (dari proyek Riyadh/Ihya)
def svg_text_box(text, cls, el, tx, ty, anchor):
    t = re.sub(r"<[^>]+>", "", text or "")
    st_low = (el.attrib.get("style", "") or "").lower()
    m_fs = re.search(r"font-size\s*:\s*([\d.]+)\s*px", st_low)
    c = (cls or "").split()
    if m_fs: fs = float(m_fs.group(1))
    elif "sv-ar" in c: fs = 22.0
    elif "sv-t" in c: fs = 15.5
    elif "sv-s" in c or "sv-cn" in c: fs = 13.0
    elif "sv-n" in c: fs = 12.0
    else: fs = 13.0
    is_ar = "sv-ar" in c
    is_bold = ("sv-t" in c) or (el.attrib.get("font-weight", "") in ("600", "700", "bold"))
    extra_ls = (0.0 if re.search(r"letter-spacing\s*:\s*0", st_low) else 0.06 * fs) if "sv-n" in c else 0.0
    base = DIAC.sub("", t)
    w = 0.0
    if is_ar:
        for ch in base:
            if ch == " ": w += fs * 0.28
            elif ch in "اأإآرذدزوةء": w += fs * 0.38
            elif ch in "سشصض": w += fs * 0.70
            elif "؀" <= ch <= "ۿ": w += fs * 0.50
            else: w += fs * 0.55
    else:
        sc = 0.57 * (1.06 if is_bold else 1.0)
        for ch in base:
            if ch in " ilI1.,:;!'|()[]·-–": w += fs * sc * 0.52 + extra_ls
            elif ch in "MWm@—": w += fs * sc * 1.42 + extra_ls
            elif ch == "ﷺ": w += fs * 1.15
            elif "؀" <= ch <= "ۿ": w += fs * 0.52
            else: w += fs * sc + extra_ls
    if anchor == "middle": x0, x1 = tx - w / 2.0, tx + w / 2.0
    elif anchor == "end": x0, x1 = tx - w, tx
    else: x0, x1 = tx, tx + w
    asc = fs * (0.72 if is_ar else 0.76); desc = fs * (0.30 if is_ar else 0.24)
    return x0, x1, ty - asc, ty + desc, w

def check_svg(raw, where):
    out = []
    if re.search(r"#[0-9a-fA-F]{3,6}\b", raw): out.append("[HEX COLOR] %s" % where)
    try: root = ET.fromstring(raw)
    except Exception as e: return out + ["[SVG XML ERR] %s: %s" % (where, e)]
    vb = [float(x) for x in root.attrib.get("viewBox", "0 0 540 200").split()]
    vx, vy, vw, vh = vb
    shapes, texts = [], []
    def walk(el, dx=0.0, dy=0.0):
        m_tr = re.search(r"translate\(\s*([-\d.]+)\s*[,\s]\s*([-\d.]+)\s*\)", el.attrib.get("transform", ""))
        if m_tr: dx += float(m_tr.group(1)); dy += float(m_tr.group(2))
        tag = el.tag.split("}")[-1]; cs = el.attrib.get("class", "").split()
        for c in cs:
            if c not in VALID_SV: out.append("[UNKNOWN SVG CLS] %s: <%s class='%s'>" % (where, tag, c))
        if tag in ("rect", "circle", "ellipse", "path", "polygon", "line", "polyline"):
            if "sv-ar" in cs: out.append("[SHAPE SV-AR] %s" % where)
            if not cs and not ({"fill", "stroke", "style"} & set(el.attrib)): out.append("[SHAPE NO STYLE] %s <%s>" % (where, tag))
        if tag == "rect":
            rw, rh = float(el.attrib.get("width", 0)), float(el.attrib.get("height", 0))
            if rw >= 16 and rh >= 12 and not (rw >= vw * 0.96 and rh >= vh * 0.90):
                shapes.append(("rect", rw * rh, (float(el.attrib.get("x", 0)) + dx, float(el.attrib.get("y", 0)) + dy, rw, rh)))
        elif tag == "circle":
            r = float(el.attrib.get("r", 0))
            if r >= 12: shapes.append(("circle", math.pi * r * r, (float(el.attrib.get("cx", 0)) + dx, float(el.attrib.get("cy", 0)) + dy, r)))
        elif tag == "ellipse":
            rx, ry = float(el.attrib.get("rx", 0)), float(el.attrib.get("ry", 0))
            if rx >= 16 and ry >= 10: shapes.append(("ellipse", math.pi * rx * ry, (float(el.attrib.get("cx", 0)) + dx, float(el.attrib.get("cy", 0)) + dy, rx, ry)))
        elif tag == "text":
            if not (set(cs) & TEXT_FILL_OK) and not ({"fill", "style"} & set(el.attrib)): out.append("[TEXT NO FILL] %s" % where)
            s = "".join(el.itertext()).strip()
            if s: texts.append((s, el.attrib.get("class", ""), el, float(el.attrib.get("x", 0)) + dx, float(el.attrib.get("y", 0)) + dy, el.attrib.get("text-anchor", "start")))
        for ch in el: walk(ch, dx, dy)
    walk(root)
    boxes = []
    for s, cls, el, tx, ty, an in texts:
        x0, x1, y0, y1, ew = svg_text_box(s, cls, el, tx, ty, an)
        boxes.append((s, x0, x1, y0, y1))
        if x0 < vx + 1 or x1 > vx + vw - 1 or y0 < vy - 2 or y1 > vy + vh + 2:
            out.append("[TEXT OOB] %s: '%s'" % (where, s[:30]))
        enc = []
        for kind, area, p in shapes:
            if kind == "rect" and p[0] <= tx <= p[0] + p[2] and p[1] <= ty <= p[1] + p[3]: enc.append((area, kind, p))
            elif kind == "circle" and (tx - p[0]) ** 2 + (ty - p[1]) ** 2 <= p[2] ** 2: enc.append((area, kind, p))
            elif kind == "ellipse" and ((tx - p[0]) / p[2]) ** 2 + ((ty - p[1]) / p[3]) ** 2 <= 1: enc.append((area, kind, p))
        if enc:
            enc.sort(key=lambda z: z[0]); _, kind, p = enc[0]; ym = (y0 + y1) / 2
            if kind == "rect" and (x0 < p[0] + 3 or x1 > p[0] + p[2] - 3):
                out.append("[RECT OVERFLOW] %s: '%s'" % (where, s[:30]))
            elif kind == "circle" and max(math.hypot(x - p[0], y - p[1]) for x in (x0, x1) for y in (y0, ym, y1)) > p[2] - 2:
                out.append("[CIRCLE OVERFLOW] %s: '%s'" % (where, s[:30]))
            elif kind == "ellipse" and max(((x - p[0]) / p[2]) ** 2 + ((y - p[1]) / p[3]) ** 2 for x in (x0, x1) for y in (y0, ym, y1)) > 0.96:
                out.append("[ELLIPSE OVERFLOW] %s: '%s'" % (where, s[:30]))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if min(a[2], b[2]) - max(a[1], b[1]) > 3 and min(a[4], b[4]) - max(a[3], b[3]) > 3:
                out.append("[TEXT OVERLAP] %s: '%s' x '%s'" % (where, a[0][:20], b[0][:20]))
    return out



def svg_bentuk(raw, where):
    """-> (bentuk, [issues])"""
    out = []
    m = re.search(r'<svg\b[^>]*\bdata-bentuk="([^"]+)"', raw)
    b = m.group(1) if m else None
    if not b: out.append('[SVG BENTUK] %s: <svg> wajib data-bentuk="…" dari KATALOG' % where)
    elif b not in KATALOG: out.append('[SVG BENTUK] %s: "%s" tidak ada di KATALOG %s' % (where, b, sorted(KATALOG)))
    rect = len(re.findall(r'<rect\b', raw))
    curve = len(re.findall(r'<(circle|ellipse|path|polygon|polyline)\b', raw))
    if curve == 0: out.append('[SVG KAKU] %s: tidak ada circle/ellipse/path/polygon sama sekali' % where)
    if b not in ('matriks', 'kartu') and rect >= 4 and rect / max(1, rect + curve) >= 0.75:
        out.append('[SVG KOTAK] %s: %d rect dari %d bentuk — kotak-kotak monoton, pakai bentuk lain' % (where, rect, rect + curve))
    return b, out


def bentuk_list(h):
    """daftar bentuk visual (urutan muncul): SVG bertanda data-bentuk + .flow HTML dihitung 'alur'"""
    res = []
    for m in re.finditer(r'<svg\b[^>]*>|<div class="flow"', h or ''):
        if m.group(0).startswith('<svg'):
            b = re.search(r'data-bentuk="([^"]+)"', m.group(0))
            res.append(b.group(1) if b else '?')
        else:
            res.append('alur')
    return res


SEEN = {}


def gaya(uid, S, bad):
    for f in READER_FIELDS:
        v = S.get(f)
        if not isinstance(v, str): continue
        t = re.sub(r'<svg\b.*?</svg>', lambda m: ' '.join(re.findall(r'>([^<]+)<', m.group(0))), v, flags=re.S)
        t = re.sub(r'<[^>]+>', ' ', t)
        j = JARGON.search(t)
        if j: bad('JARGON', '%s: "%s" — pakai bahasa sehari-hari' % (f, j.group(0)))
        c = CODE_RX.search(t)
        if c: bad('KODE INTERNAL', '%s: "%s" — jangan sebut kode/"unit"/"halaman"; pakai "bahasan", "pembahasan", "uraian", atau nama firqahnya' % (f, c.group(0)))
        for rx, ok in EJAAN[:2]:
            e = rx.search(t)
            if e: bad('EJAAN', '%s: "%s" -> %s' % (f, e.group(0), ok))


def cek_ayat(uid, f, h, bad):
    for m in re.finditer(r'<span class="ay" data-r="([^"]+)">(.*?)</span>', h, re.S):
        r = alat.ayat_match(re.sub(r'<[^>]+>', '', m.group(2)), m.group(1))
        if r < 0: bad('AYAT REF', '%s: data-r="%s" tidak sah' % (f, m.group(1)))
        elif r < 0.9: bad('AYAT MISMATCH', '%s: %s rasio %.2f — salin dari cari.py ayat %s' % (f, m.group(1), r, m.group(1)))
    if re.search(r'﴿', re.sub(r'<span class="ay"[^>]*>.*?</span>', '', h, flags=re.S)):
        bad('AYAT TANPA REF', '%s: ayat ﴿…﴾ di syarah wajib <span class="ay" data-r="s:a">' % f)
    for pm in re.finditer(r'<p(?:\s+class="([^"]*)")?[^>]*>(.*?)</p>', h, re.S):
        if pm.group(1) == 'ayb': continue
        for am in re.finditer(r'<span class="ay" data-r="([^"]+)">(.*?)</span>', pm.group(2), re.S):
            if len(alat.words(re.sub(r'<[^>]+>', '', am.group(2)))) >= 5:
                bad('AYAT INLINE', '%s: ayat %s (>= 5 kata) wajib baris tersendiri <p class="ayb">' % (f, am.group(1)))


def cek_tokoh(f, h, bad):
    for k in re.findall(r'<b class="tkh" data-t="([^"]+)">', h):
        if k not in TOKOH: bad('TOKOH', '%s: "%s" belum ada di syarah/tokoh.json' % (f, k))


def cek_svg_all(uid, S, bad, iss):
    for f, h in S.items():
        if not isinstance(h, str): continue
        for sm in re.finditer(r'<svg\b.*?</svg>', h, re.S):
            iss += check_svg(sm.group(0), '%s.%s' % (uid, f))
            _, e = svg_bentuk(sm.group(0), '%s.%s' % (uid, f))
            iss += e





def cek_dalil(uid, f, h, bad):
    n = 0
    for m in re.finditer(r'<figure class="dalil"><p class="dq" lang="ar">(.*?)</p><figcaption>.*?</figcaption><cite>(.*?)</cite></figure>', h, re.S):
        n += 1
        q, cite = m.group(1), m.group(2)
        key = next((k for k, c in alat.BANDING.items() if c['cite'].search(cite)), None)
        if not key: bad('QUOTE SRC', '%s: kotak kutipan hanya dari Maqalat / al-Farq / al-Fishal (sumber/): cite=%s' % (f, cite)); continue
        r, pages = alat.cocok_kutipan(key, q)
        if r < 0.9: bad('QUOTE MISMATCH', '%s %s rasio %.2f: %s' % (f, key, r, re.sub(r'\s+', ' ', q)[:60])); continue
        cp = re.findall(r'(\d+)/(\d+)', cite)
        okp = any(p.split('/')[0] == c[0] and abs(int(p.split('/')[1]) - int(c[1])) <= 1 for c in cp for p in pages)
        if not cp or not okp: bad('PAGE MISMATCH', '%s cite=%s, ditemukan di %s' % (f, cite, pages[:3]))
    if re.search(r'<figure class="dalil"', h) and n != h.count('<figure class="dalil"'):
        bad('QUOTE FORMAT', '%s: format figure.dalil harus persis seperti PANDUAN §9' % f)
    return n


def cek_pp(pp, L, bad):
    if not pp.startswith(PP_HDR): bad('PP HDR', 'peta posisi harus diawali %s' % PP_HDR); return
    trs = [t for t in re.findall(r'<tr[^>]*>(.*?)</tr>', pp, re.S) if '<td' in t]
    if len(trs) < PP_ROWS(L): bad('PP DEPTH', '%d baris < %d' % (len(trs), PP_ROWS(L)))
    tot = 0
    for i, t in enumerate(trs, 1):
        tds = re.findall(r'<td[^>]*>(.*?)</td>', t, re.S)
        if len(tds) != 4: bad('PP COL', 'baris %d: %d kolom (harus 4)' % (i, len(tds))); continue
        if any(alat.text_len(x) < 3 for x in tds): bad('PP KOSONG', 'baris %d ada sel kosong' % i)
        tot += sum(alat.text_len(x) for x in tds[1:])
    if trs and tot / len(trs) < 90: bad('PP TIPIS', 'rata-rata isi kolom 2–4 per baris %d < 90 huruf' % (tot / len(trs)))


def check_unit(uid, S):
    m, u = U[uid]
    iss = []
    def bad(code, msg=''): iss.append('[%s] %s%s' % (code, uid, (': ' + msg) if msg else ''))
    raw = json.dumps(S, ensure_ascii=False)
    L = u['len']
    jn = S.get('jn') or u['jn']
    A = AMBANG.get(jn)
    if not A: bad('JN ERR', '%s (pilih %s)' % (jn, '/'.join(AMBANG))); return iss, {}
    for f in ('title', 'tr', 'rk', 'mf', 'mfn', 'ex', 'pp', 'ah', 'kr', 'is', 'nt'):
        if not S.get(f): bad('FIELD MISSING', f)
    for f, v in S.items():
        if isinstance(v, str):
            tb = tag_balance(v)
            if tb: bad('HTML ERR', '%s %s' % (f, tb[:4]))
    if '<a href="#' in raw: bad('LINK ERR', 'jangan pakai <a href="#...">')
    if S.get('title') and not (2 <= len(S['title'].split()) <= 9): bad('TITLE', '2–9 kata')
    gaya(uid, S, bad)
    # matan (opsional ditulis ulang berharakat): ayat, sub-judul, dan kata wajib tetap
    if S.get('mt'):
        if S['mt'].count('<span class="q">') != u['mt'].count('<span class="q">'): bad('MT AYAT', 'jumlah <span class="q"> berubah')
        if S['mt'].count('<p class="sh">') != u['mt'].count('<p class="sh">'): bad('MT SH', 'jumlah sub-judul <p class="sh"> berubah')
        if abs(len(alat.words(S['mt'])) - len(alat.words(u['mt']))) > max(3, 0.01 * len(alat.words(u['mt']))):
            bad('MT TEKS', 'jumlah kata matan berubah (hanya harakat & pemecahan paragraf yang boleh)')
    eff_mt = S.get('mt') or u['mt']
    # terjemah
    tr = S.get('tr', '')
    if tr:
        tl = alat.text_len(tr)
        if tl < TR_RATIO * L: bad('TR SHORT', 'terjemah %d huruf < %.2f x matan %d (harus utuh)' % (tl, TR_RATIO, L))
        mt_ps = re.findall(r'<p\b[^>]*>.*?</p>', eff_mt, re.S)
        tr_ps = re.findall(r'<p\b[^>]*>.*?</p>', tr, re.S)
        if len(mt_ps) != len(tr_ps): bad('PAIR COUNT', 'jumlah <p> tr (%d) != matan (%d) — harus 1-ke-1' % (len(tr_ps), len(mt_ps)))
        else:
            for i, (a, b) in enumerate(zip(mt_ps, tr_ps), 1):
                if a.startswith('<p class="sh">') != b.startswith('<p class="sh">'):
                    bad('PAIR SH', 'paragraf %d: sub-judul matan harus berpasangan dengan <p class="sh"> di tr' % i); break
        if eff_mt.count('<span class="q">') and len(re.findall(r'QS\.\s*\d+:\d+', tr)) < 1: bad('TR QS', 'ayat di terjemah diberi rujukan (QS. 2:281)')
    # ringkasan
    rk = S.get('rk', '')
    if rk:
        if not rk.startswith('<ol class="rk">'): bad('RK FORMAT', 'harus <ol class="rk"><li>…</li></ol>')
        n = len(re.findall(r'<li\b', rk))
        if not (RK_LI[0] <= n <= RK_LI[1]): bad('RK COUNT', '%d butir (harus %d–%d)' % (n, *RK_LI))
    # kosakata
    mf = S.get('mf', '')
    if mf:
        if '<thead' in mf or '<tbody' in mf: bad('MF THEAD')
        if not mf.startswith('<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>'): bad('MF HDR', 'header harus Lafaz|Arti|Keterangan')
        trs = [t for t in re.findall(r'<tr[^>]*>(.*?)</tr>', mf, re.S) if '<td' in t]
        if S.get('mfn') != len(trs): bad('MFN ERR', 'mfn=%s baris=%d' % (S.get('mfn'), len(trs)))
        if len(trs) < MF_ROWS(L): bad('MF DEPTH', '%d baris < %d' % (len(trs), MF_ROWS(L)))
        sr, ket = 0, []
        for i, t in enumerate(trs, 1):
            tds = re.findall(r'<td[^>]*>(.*?)</td>', t, re.S)
            if len(tds) != 3: bad('MF COL', 'baris %d: %d kolom' % (i, len(tds))); continue
            sr += 'class="sr"' in tds[0]
            if 'class="lf"' not in tds[0]: bad('MF LF', 'baris %d tanpa <span class="lf">' % i)
            kl = alat.text_len(tds[2]); ket.append(kl)
            if kl < 40: bad('MF KET SHORT', 'baris %d: %d huruf' % (i, kl))
        if trs and sr / len(trs) < 0.8: bad('MF SR LOW', 'tashrif/bentuk %d/%d baris (< 80%%)' % (sr, len(trs)))
        if ket and sum(ket) / len(ket) < 75: bad('MF KET AVG', 'rata-rata %d < 75' % (sum(ket) / len(ket)))
    # penjelasan
    ex = S.get('ex', '')
    prose = alat.text_len(re.sub(r'<svg\b.*?</svg>', '', ex, flags=re.S))
    need = min(A['ex_cap'], max(A['ex_min'], int(A['ex_r'] * L)))
    if ex and prose < need: bad('EX SHORT', 'prosa %d < %d (jenis %s, L=%d)' % (prose, need, jn, L))
    h4 = re.findall(r'<h4>(\d+)\.\s', ex)
    need_h4 = A['h4_base'] + L // A['h4_per']
    if ex and len(h4) < need_h4: bad('H4 LOW', '%d subjudul bernomor < %d' % (len(h4), need_h4))
    if h4 and [int(x) for x in h4] != list(range(1, len(h4) + 1)): bad('H4 NUM', 'nomor <h4> harus 1, 2, 3, …')
    nviz = len(re.findall(r'<figure class="viz">\s*<p class="vt">[^<]*</p>\s*<svg', ex))
    if ex and nviz < 1: bad('NO VIZ', 'setiap halaman wajib minimal satu <figure class="viz"> berisi <svg> di penjelasan')
    # komponen wajib per jenis
    if jn in ('firqah', 'tokoh') and '<b class="tkh"' not in ex: bad('NO TOKOH', 'jenis %s: tokoh utama wajib ditandai <b class="tkh" data-t="…">' % jn)
    if jn == 'masalah' and 'class="qayd"' not in ex and 'class="qiyas"' not in ex:
        bad('NO QAYD/QIYAS', 'jenis masalah wajib bedah istilah <div class="qayd"> atau susunan dalil <div class="qiyas">')
    if jn == 'munazharah':
        have = ex.count('<div class="syubhat">')
        if have < 1: bad('SYUBHAT', 'jenis munazharah wajib minimal satu kartu <div class="syubhat">')
    for c in re.findall(r'<div class="syubhat">(.*?)</div><!--/syubhat-->', ex, re.S):
        for part in ('sy-q', 'sy-src', 'sy-a', 'sy-ajar'):
            if 'class="%s"' % part not in c: bad('SYUBHAT PART', 'kartu syubhat tanpa .%s' % part)
    if ex.count('<div class="syubhat">') != ex.count('</div><!--/syubhat-->'): bad('SYUBHAT FORMAT', 'tutup kartu dengan </div><!--/syubhat-->')
    # peta posisi
    if S.get('pp'): cek_pp(S['pp'], L, bad)
    # tanggapan Ahlussunnah
    ah = S.get('ah', '')
    if ah:
        need_ah = min(3000, max(A['ah_min'], int(A['ah_r'] * L)))
        if alat.text_len(ah) < need_ah: bad('AH SHORT', '%d < %d' % (alat.text_len(ah), need_ah))
        if not re.search(r'<span class="ay" data-r=|<figure class="dalil"|<div class="hujjah"', ah):
            bad('AH DALIL', 'tanggapan Ahlussunnah wajib memuat dalil: ayat <span class="ay">, kutipan <figure class="dalil">, atau <div class="hujjah">')
    # catatan tahqiq
    kw = alat.kritis(u)
    need_kr = KR_KRITIS if kw else KR_MIN
    if alat.text_len(S.get('kr', '')) < need_kr:
        bad('KR SHORT', 'catatan tahqiq %d < %d%s' % (alat.text_len(S.get('kr', '')), need_kr, (' (penanda: %s)' % '، '.join(kw[:4])) if kw else ''))
    # pelajaran
    is_ = S.get('is', '')
    need_is = max(A['is_min'], int(A['is_r'] * L))
    if is_ and alat.text_len(is_) < need_is: bad('IS SHORT', '%d < %d' % (alat.text_len(is_), need_is))
    if is_ and jn == 'bayan' and 'class="cards"' not in is_: bad('IS CARDS', 'jenis bayan wajib .cards')
    # miskonsepsi
    nt = S.get('nt', '')
    if 'class="nb nb-k"' not in nt or nt.count('class="kr"') < A['kr_nt']:
        bad('NT WEAK', 'butuh <section class="nb nb-k"> dengan >= %d .kr' % A['kr_nt'])
    # takhrij riwayat
    tk = S.get('tk') or []
    if not isinstance(tk, list): bad('TK FORMAT', 'tk = daftar [{"r","s","d"}]'); tk = []
    for i, t in enumerate(tk, 1):
        if not isinstance(t, dict) or not t.get('r') or not t.get('s') or t.get('d') not in DERAJAT:
            bad('TK ITEM', 'butir %d: wajib r (riwayat), s (sumber), d (%s)' % (i, '/'.join(sorted(DERAJAT))))
    if len(tk) < TK_NEED(u['hd']): bad('TK LOW', '%d takhrij < %d (matan memuat %d paragraf riwayat)' % (len(tk), TK_NEED(u['hd']), u['hd']))
    # ayat, kutipan pembanding, tokoh, svg
    nq = 0
    for f in ('ex', 'pp', 'ah', 'kr', 'is', 'nt', 'rk'):
        h = S.get(f)
        if not isinstance(h, str): continue
        cek_ayat(uid, f, h, bad)
        nq += cek_dalil(uid, f, h, bad)
        cek_tokoh(f, h, bad)
    if alat.banding_bab(m['kn']) and nq < Q_BANDING(L): bad('BANDING LOW', '%d kutipan pembanding < %d' % (nq, Q_BANDING(L)))
    cek_svg_all(uid, S, bad, iss)
    # anti-boilerplate
    for p in re.findall(r'<p>(.*?)</p>', ex + is_ + nt + ah + S.get('kr', ''), re.S):
        t = re.sub(r'\s+', ' ', p).strip()
        if len(t) > 130:
            if t in SEEN and SEEN[t] != uid: bad('BOILERPLATE', 'sama dengan %s: %s' % (SEEN[t], t[:60]))
            else: SEEN[t] = uid
    return iss, {'jn': jn, 'L': L, 'ex': prose, 'need': need, 'q': nq, 'viz': nviz}


def check_bab(kn, lengkap):
    iss = []
    f = SY / ('%02d' % kn) / 'bab.json'
    m = M[kn]
    if not f.exists(): return ['[BAB MISSING] %02d/bab.json' % kn]
    S = json.loads(f.read_text(encoding='utf-8'))
    def bad(code, msg=''): iss.append('[%s] %02d/bab.json%s' % (code, kn, (': ' + msg) if msg else ''))
    if S.get('kn') != kn: bad('KN')
    for k in S:
        if k not in ('kn', 'id', 'intro', 'kartu', 'pohon', 'banding', 'ks', 'ls', 'hd', 'catatan'): bad('FIELD', 'isian tidak dikenal "%s"' % k)
    gaya('bab', {k: S.get(k) for k in ('intro', 'kartu', 'banding', 'ks', 'ls')}, bad)
    if not S.get('id') or len(S['id']) < 4: bad('ID', 'judul Indonesia bab')
    intro = S.get('intro', '')
    pm = re.search(r'<div class="peta">(.*?)</div>\s*$', intro, re.S)
    if not pm: bad('PETA ERR', 'intro harus ditutup <div class="peta">')
    elif '<b>' not in pm.group(1) or '<small>' not in pm.group(1): bad('PETA FORMAT', '.peta memakai <div class="cNs"><b>…</b><small>…</small></div>')
    if alat.text_len(intro) < 1500: bad('INTRO SHORT', '%d < 1500' % alat.text_len(intro))
    if m['jb'] != 'bayan':
        k = S.get('kartu', '')
        if not k.startswith('<div class="kartu-firqah">'): bad('KARTU', 'bab jenis %s wajib kartu identitas <div class="kartu-firqah">' % m['jb'])
        for dt in KARTU_DT:
            if '<dt>%s</dt>' % dt not in k: bad('KARTU DT', 'kartu wajib baris <dt>%s</dt>' % dt)
    p = S.get('pohon', '')
    pv = re.search(r'<figure class="viz">\s*<p class="vt">[^<]*</p>\s*<svg\b[^>]*data-bentuk="([^"]+)"', p)
    if not pv: bad('POHON', 'pohon cabang bab wajib <figure class="viz"> berisi <svg data-bentuk=…>')
    elif pv.group(1) not in POHON_BAB: bad('POHON BENTUK', '"%s": pakai salah satu %s' % (pv.group(1), sorted(POHON_BAB)))
    pb = alat.banding_bab(kn)
    bd = S.get('banding', '')
    if pb:
        if alat.text_len(bd) < 800: bad('BANDING SHORT', '%d < 800' % alat.text_len(bd))
        for key in pb:
            if not re.search(r'<cite>[^<]*%s' % alat.BANDING[key]['cite'].pattern, bd): bad('BANDING %s' % key.upper(), 'minimal 1 kutipan %s' % alat.BANDING[key]['nama'])
    ks = S.get('ks', '')
    if not ks.startswith('<ol class="ksl">') or not (4 <= ks.count('<li') <= 8): bad('KS', 'ks = <ol class="ksl"> 4–8 butir')
    ls = S.get('ls', '')
    n = ls.count('<li')
    if not ls.startswith('<ol class="ls">') or n < 5: bad('LATIHAN', 'ls = <ol class="ls"> minimal 5 soal (ada %d)' % n)
    if n and ls.count('<details') < n: bad('LATIHAN KUNCI', 'tiap soal wajib <details><summary>Kunci</summary>…</details>')
    hd = S.get('hd') or {}
    miss = [str(h['i']) for h in m['heads'] if str(h['i']) not in hd]
    if miss: bad('HD MISSING', 'terjemah judul belum ada untuk indeks %s' % ','.join(miss[:20]))
    for fk in ('intro', 'kartu', 'pohon', 'banding', 'ks', 'ls'):
        h = S.get(fk, '')
        tb = tag_balance(h)
        if tb: bad('HTML ERR', '%s %s' % (fk, tb[:4]))
        lam = lambda c, msg='': iss.append('[%s] %02d/bab.json: %s' % (c, kn, msg))
        cek_ayat('B%02d' % kn, fk, h, lam)
        cek_dalil('B%02d' % kn, fk, h, lam)
        cek_tokoh(fk, h, lam)
        for sm in re.finditer(r'<svg\b.*?</svg>', h, re.S):
            iss += check_svg(sm.group(0), 'B%02d.%s' % (kn, fk))
            iss += svg_bentuk(sm.group(0), 'B%02d.%s' % (kn, fk))[1]
    if lengkap:
        have = {p.stem for p in (SY / ('%02d' % kn)).glob('[0-9][0-9]-[0-9][0-9][0-9].json')}
        miss = [u['id'] for u in m['u'] if u['id'] not in have]
        if miss: iss.append('[HALAMAN MISSING] %02d: %d halaman belum ada: %s' % (kn, len(miss), ', '.join(miss[:15])))
    return iss


def keragaman(kn):
    """Keragaman bentuk visual seluruh file yang ada di satu bab (bab.json dulu, lalu urut halaman)."""
    seq = []
    f = SY / ('%02d' % kn) / 'bab.json'
    if f.exists():
        S = json.loads(f.read_text(encoding='utf-8'))
        seq += [('bab', b) for b in bentuk_list(S.get('pohon', '') + S.get('intro', ''))]
    for u in M[kn]['u']:
        f = SY / ('%02d' % kn) / (u['id'] + '.json')
        if f.exists():
            S = json.loads(f.read_text(encoding='utf-8'))
            seq += [(u['id'], b) for b in bentuk_list(''.join(v for v in S.values() if isinstance(v, str)))]
    iss = []
    for (a, x), (b, y) in zip(seq, seq[1:]):
        if x == y and x != '?': iss.append('[SVG ULANG] B%02d: bentuk "%s" dipakai berturut-turut (%s -> %s)' % (kn, x, a, b))
    n = len(seq)
    if n >= 5:
        al = sum(1 for _, b in seq if b == 'alur')
        if al / n > ALUR_MAX: iss.append('[SVG ALUR] B%02d: %d dari %d visual berbentuk alur/flowchart (> %.0f%%)' % (kn, al, n, ALUR_MAX * 100))
    if n >= 6:
        from collections import Counter
        for b, c in Counter(b for _, b in seq).items():
            if c / n > SATU_MAX: iss.append('[SVG SERAGAM] B%02d: bentuk "%s" %d dari %d visual (> %.0f%%)' % (kn, b, c, n, SATU_MAX * 100))
    return iss, seq


def check_buku():
    iss = []
    f = SY / 'buku.json'
    if not f.exists(): return ['[BUKU MISSING] syarah/buku.json']
    S = json.loads(f.read_text(encoding='utf-8'))
    if alat.text_len(S.get('pengantar', '')) < 3000:
        iss.append('[BUKU] pengantar < 3000 huruf (biografi asy-Syahrastani, kedudukan kitab, metode beliau, sikap buku ini, cara membaca)')
    if not re.search(r'<svg\b[^>]*data-bentuk=', S.get('peta', '')): iss.append('[BUKU] peta seluruh kitab wajib <svg data-bentuk=…>')
    for fk in ('pengantar', 'peta'):
        tb = tag_balance(S.get(fk, ''))
        if tb: iss.append('[BUKU HTML] %s %s' % (fk, tb[:4]))
        for sm in re.finditer(r'<svg\b.*?</svg>', S.get(fk, ''), re.S):
            iss += check_svg(sm.group(0), 'buku.' + fk) + svg_bentuk(sm.group(0), 'buku.' + fk)[1]
    for k, v in TOKOH.items():
        if not isinstance(v, dict) or not v.get('ar') or not v.get('w') or alat.text_len(v.get('ket', '')) < 60:
            iss.append('[TOKOH] "%s": wajib ar (nama Arab), w (wafat, mis. "w. 131 H"), ket >= 60 huruf' % k)
    return iss


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args: print(__doc__); sys.exit(0)
    a = args[0]
    total = 0
    if a == 'buku':
        for x in check_buku(): print('  ' + x); total += 1
        print('\nSUMMARY buku: TOTAL ISSUES: %d' % total); sys.exit(1 if total else 0)
    uids, babs = [], []
    if re.fullmatch(r'\d+', a):
        kn = int(a); babs = [kn]
        uids = [p.stem for p in sorted((SY / ('%02d' % kn)).glob('[0-9][0-9]-[0-9][0-9][0-9].json'))]
    else:
        mm = re.fullmatch(r'(\d\d-\d\d\d)(?:\.\.(\d\d-\d\d\d))?', a)
        if not mm or mm.group(1) not in U: print('Argumen tidak dikenal:', a); sys.exit(2)
        i0 = ORDER.index(mm.group(1)); i1 = ORDER.index(mm.group(2)) if mm.group(2) else i0
        uids = ORDER[i0:i1 + 1]
    for kn in babs:
        for x in check_bab(kn, '--lengkap' in sys.argv): print('  ' + x); total += 1
    for uid in uids:
        f = SY / uid[:2] / (uid + '.json')
        if not f.exists(): print('  [MISSING FILE] syarah/%s/%s.json' % (uid[:2], uid)); total += 1; continue
        try: S = json.loads(f.read_text(encoding='utf-8'))
        except Exception as e: print('  [JSON ERR] %s: %s' % (uid, e)); total += 1; continue
        if S.get('id') != uid: print('  [ID ERR] %s: "id" harus "%s"' % (uid, uid)); total += 1; continue
        iss, info = check_unit(uid, S)
        for x in iss: print('  ' + x)
        total += len(iss)
        if info:
            print('%s: %-10s L=%5d ex=%5d/%5d q=%d viz=%d | %d issues' % (uid, info['jn'], info['L'], info['ex'], info['need'], info['q'], info['viz'], len(iss)))
    for kn in sorted({int(x[:2]) for x in uids} | set(babs)):
        iss, seq = keragaman(kn)
        for x in iss: print('  ' + x)
        total += len(iss)
        if seq: print('B%02d bentuk visual: %s' % (kn, ' · '.join(b for _, b in seq)))
    print('\nSUMMARY %s (%d halaman): TOTAL ISSUES: %d' % (a, len(uids), total))
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
