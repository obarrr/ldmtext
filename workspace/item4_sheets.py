"""Item 4: contact sheets of every occurrence of given word forms.

Usage: py workspace/item4_sheets.py OUTDIR form1 form2 ... [--per N]
Each form is matched exactly (case-insensitive, accent-sensitive) in the
body of librodm.txt and in librodm_foot.txt (Block 1; the page comes from
the [n] marker in the body).  Each cell: the word with neighbours, cropped
from the 400dpi page via Tesseract word boxes, and beside it the first
same-page word whose accent-stripped form matches but whose spelling
differs (the other variant), if any.  Writes sheet_NN.png + index.txt.
"""
import os, re, sys, csv, unicodedata
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")
args = [a for a in sys.argv[1:] if not a.startswith('--')]
per = int(sys.argv[sys.argv.index('--per') + 1]) if '--per' in sys.argv else 8
if '--per' in sys.argv:
    args.remove(str(per))
out, forms = args[0], [f.lower() for f in args[1:]]
os.makedirs(out, exist_ok=True)


def k(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.replace('ñ', '\0')) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^\w\0]', '', s).lower()


def ka(s):  # accent-sensitive, punctuation stripped
    return re.sub(r'[^\wáéíóúüñÁÉÍÓÚÜÑ]', '', s).lower()


body = open(os.path.join(ROOT, 'librodm.txt'), encoding='utf-8').read().split('\n')
note_page, occ, page = {}, [], None
for n, ln in enumerate(body, 1):
    if ln.startswith('Notas'):
        break
    m = re.match(r'^Página (\d+)$', ln.strip())
    if m:
        page = int(m.group(1)); continue
    if m is None and re.match(r'^Página ', ln.strip()):
        page = None; continue
    for x in re.findall(r'\[(\d+)\]', ln):
        note_page[int(x)] = page
    words = WORD.findall(re.sub(r'\[\d+\]', '', ln))
    for i, w in enumerate(words):
        if w.lower() in forms and page:
            occ.append((w, page, words[i - 1] if i else None, words[i + 1] if i + 1 < len(words) else None, f'body l.{n}'))
cur = None
for n, ln in enumerate(open(os.path.join(ROOT, 'librodm_foot.txt'), encoding='utf-8').read().split('\n'), 1):
    m = re.match(r'^\S+, (\d+): ', ln)
    if m:
        cur = int(m.group(1))
    words = WORD.findall(ln)
    for i, w in enumerate(words):
        if w.lower() in forms and cur in note_page and note_page[cur]:
            occ.append((w, note_page[cur], words[i - 1] if i else None, words[i + 1] if i + 1 < len(words) else None, f'foot l.{n}'))

_tsv = {}


def rows_of(fp):
    if fp not in _tsv:
        p = os.path.join(ROOT, 'workspace', 'tess_1920', f'page_{fp:04d}.tsv')
        _tsv[fp] = [r for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)
                    if r['level'] == '5' and r['text'] and r['text'].strip()] if os.path.exists(p) else []
    return _tsv[fp]


def crop(im, sel, scale=2):
    x0 = min(int(s['left']) for s in sel) - 8; x1 = max(int(s['left']) + int(s['width']) for s in sel) + 8
    y0 = min(int(s['top']) for s in sel) - 24; y1 = max(int(s['top']) + int(s['height']) for s in sel) + 12
    c = im.crop((x0, y0, x1, y1))
    return c.resize((c.width * scale, c.height * scale), Image.LANCZOS)


cells, index = [], []
for w, bp, prev, nxt, where in occ:
    fp = bp + 22
    rows = rows_of(fp)
    best, bs = None, -1
    for i, r in enumerate(rows):
        if k(r['text'])[:3] != k(w)[:3]:
            continue
        s = (prev is not None and i > 0 and k(rows[i - 1]['text']).endswith(k(prev))) + \
            (nxt is not None and i + 1 < len(rows) and k(rows[i + 1]['text']).startswith(k(nxt)[:3]))
        s += k(r['text']).startswith(k(w))
        if s > bs:
            best, bs = i, s
    if best is None:
        index.append(f'NOBOX {w} p.{bp} {where}'); continue
    r = rows[best]
    im = Image.open(os.path.join(ROOT, 'pages_1920', f'page_{fp:04d}.png')).convert('L')
    sel = [s for s in rows[max(0, best - 1):best + 2] if s['block_num'] == r['block_num'] and s['line_num'] == r['line_num']]
    ref = next((s for s in rows if k(s['text']) == k(w) and ka(s['text']) != ka(w) and s is not r), None)
    cells.append((crop(im, sel), crop(im, [ref]) if ref else None,
                  f'{len(cells) + 1}. p.{bp} {w} ({prev} _ {nxt}) {where}  ref: {ref["text"] if ref else "-"}'))
    index.append(f'{len(cells):>3} p.{bp} {w} ({prev} _ {nxt}) {where} match={bs} ref={ref["text"] if ref else "-"}')

CW, TW = 1700, 1180
for s0 in range(0, len(cells), per):
    chunk = cells[s0:s0 + per]
    hs = [max(t.height, rf.height if rf else 0) + 26 for t, rf, _ in chunk]
    sheet = Image.new('L', (CW, sum(hs) + 10), 255); d = ImageDraw.Draw(sheet); y = 5
    for (t, rf, cap), h in zip(chunk, hs):
        d.text((6, y), cap, fill=0)
        sheet.paste(t if t.width <= TW else t.crop((0, 0, TW, t.height)), (6, y + 16))
        if rf:
            sheet.paste(rf, (TW + 30, y + 16))
        d.line((0, y + h - 3, CW, y + h - 3), fill=180); y += h
    sheet.save(os.path.join(out, f'sheet_{s0 // per + 1:02d}.png'))
open(os.path.join(out, 'index.txt'), 'w', encoding='utf-8').write('\n'.join(index) + '\n')
print(len(cells), 'cells,', (len(cells) + per - 1) // per, 'sheets;', sum(1 for x in index if x.startswith('NOBOX')), 'not placed')
