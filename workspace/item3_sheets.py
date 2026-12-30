"""Item 3: contact sheets for every accent/punctuation entry in errors in 1920.txt.

Each cell: the logged word with one word either side (cropped from the
400dpi page image via Tesseract word boxes), and beside it the nearest
same-page word that carries the mark in question (the accented vowel, or
the punctuation mark) as a known-good comparison.

Usage: py workspace/item3_sheets.py OUTDIR [--per N] [--scale S]
Writes OUTDIR/sheet_NN.png and OUTDIR/index.txt (cell -> log entry).
"""
import os, sys, csv, re, unicodedata
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from log_ocr_evidence import load_pages, parse_log, find, OFFSET
from three_way_ocr import ROOT, strip_accents

out = sys.argv[1]
per = int(sys.argv[sys.argv.index('--per') + 1]) if '--per' in sys.argv else 8
scale = int(sys.argv[sys.argv.index('--scale') + 1]) if '--scale' in sys.argv else 2
os.makedirs(out, exist_ok=True)


def k(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^\w]', '', s).lower()


_tsv = {}


def tsv(fp):
    if fp not in _tsv:
        p = os.path.join(ROOT, 'workspace', 'tess_1920', f'page_{fp:04d}.tsv')
        if not os.path.exists(p):
            _tsv[fp] = []
            return _tsv[fp]
        _tsv[fp] = [r for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)
                    if r['level'] == '5' and r['text'] and r['text'].strip()]
    return _tsv[fp]


def mark_char(M, C, kind):
    """The character whose presence/absence is at issue."""
    m, c = ' '.join(M), ' '.join(C)
    if kind == 'accent':
        for a, b in zip(m, c):
            if a != b:
                return b if b != strip_accents(b) else a
    else:
        sm = [ch for ch in m if not ch.isalnum() and ch != ' ']
        sc = [ch for ch in c if not ch.isalnum() and ch != ' ']
        for ch in sm + sc:
            if sm.count(ch) != sc.count(ch):
                return ch
    return None


def words_around(T, i, step, n=3):
    out, j = [], i + step
    while 0 <= j < len(T) and len(out) < n:
        if re.match(r'\w', T[j]):
            out.append(T[j])
        j += step
    return out


def locate(rows, T, i, M):
    """Best Tesseract row for the logged word: up to 3 words of context each side."""
    first = next((t for t in M if re.match(r'\w', t)), M[0])
    nwords = sum(1 for t in M if re.match(r'\w', t))
    prev = words_around(T, i, -1)
    nxt = words_around(T, i + len(M) - 1, +1)
    kf = k(first)
    cands = [n for n, r in enumerate(rows) if k(r['text']) and k(r['text'])[:3] == kf[:3]]
    best, bs = None, -1
    for n in cands:
        s = 0
        for d, w in enumerate(prev, 1):
            if n - d >= 0 and k(rows[n - d]['text']) == k(w):
                s += 1
        for d, w in enumerate(nxt):
            m = n + nwords + d
            if m < len(rows) and k(rows[m]['text'])[:3] == k(w)[:3]:
                s += 1
        if s > bs:
            best, bs = n, s
    return best, bs


def crop(im, sel, pad=8):
    x0 = min(int(s['left']) for s in sel) - pad
    x1 = max(int(s['left']) + int(s['width']) for s in sel) + pad
    y0 = min(int(s['top']) for s in sel) - 24
    y1 = max(int(s['top']) + int(s['height']) for s in sel) + 12
    c = im.crop((x0, y0, x1, y1))
    return c.resize((c.width * scale, c.height * scale), Image.LANCZOS)


pages = load_pages()
cells, index = [], []
for n, ln, ref, M, C, kind in parse_log():
    hit = None
    for bp, (T, L) in pages.items():
        h = find(T, L, M, ref)
        if h:
            hit = (bp, h[0]); break
    label = f'l.{n} {ln[:70]}'
    if not hit:
        index.append(f'NOTFOUND  {label}'); continue
    bp, i = hit
    T, L = pages[bp]
    fp = bp + OFFSET
    rows = tsv(fp)
    w, score = locate(rows, T, i, M)
    if w is None:
        index.append(f'NOBOX     {label}'); continue
    r = rows[w]
    sel = [s for s in rows[max(0, w - 1):w + len(M) + 1]
           if s['block_num'] == r['block_num'] and s['line_num'] == r['line_num']]
    im = Image.open(os.path.join(ROOT, 'pages_1920', f'page_{fp:04d}.png')).convert('L')
    tgt = crop(im, sel)
    ch = mark_char(M, C, kind)
    ref_img, ref_txt = None, ''
    if ch:
        ty = int(r['top'])
        pool = [s for s in rows if s is not r and ch in s['text']
                and (kind == 'accent' or s['text'].endswith(ch))]
        if pool:
            s = min(pool, key=lambda s: abs(int(s['top']) - ty))
            ref_img, ref_txt = crop(im, [s]), s['text']
    cells.append((len(cells) + 1, tgt, ref_img, f'{len(cells) + 1}. p.{bp} {" ".join(M)}  [ref {ch!r}: {ref_txt}]'))
    index.append(f'{len(cells):>4} p.{bp:<3} {kind:6} match={score} logged {" ".join(M)!r} -> {" ".join(C)!r} | {label}')

CW, TW = 1700, 1180   # sheet width; max target width (ref goes to the right of it)
for s0 in range(0, len(cells), per):
    chunk = cells[s0:s0 + per]
    hs = [max(t.height, rf.height if rf else 0) + 26 for _, t, rf, _ in chunk]
    sheet = Image.new('L', (CW, sum(hs) + 10), 255)
    d = ImageDraw.Draw(sheet)
    y = 5
    for (num, t, rf, cap), h in zip(chunk, hs):
        d.text((6, y), cap, fill=0)
        t2 = t if t.width <= TW else t.crop((0, 0, TW, t.height))
        sheet.paste(t2, (6, y + 16))
        if rf:
            sheet.paste(rf, (TW + 30, y + 16))
        d.line((0, y + h - 3, CW, y + h - 3), fill=180)
        y += h
    sheet.save(os.path.join(out, f'sheet_{s0 // per + 1:02d}.png'))
open(os.path.join(out, 'index.txt'), 'w', encoding='utf-8').write('\n'.join(index) + '\n')
print(len(cells), 'cells,', (len(cells) + per - 1) // per, 'sheets;',
      sum(1 for x in index if x.startswith(('NOTFOUND', 'NOBOX'))), 'not placed')
