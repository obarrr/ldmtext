"""Item 7: blind random sample of FOOTNOTES and FRONT MATTER (complements item 6,
which sampled body lines only).

Footnotes: picks N random book pages (1-631) that carry footnotes, crops each
page's whole footnote block (below the horizontal rule) from pages_1920/, and
writes the Block 1 entries whose body marker falls on that page to the key.
Front matter: picks M random lines (>= 15 chars) of pages i-xiv, locates them
on the image via the Tesseract line boxes (file page = roman + 8), and builds
numbered crop sheets like item 6.

Writes (key files must NOT be read while reading the images):
  workspace/item7/fn_PPP.png       footnote block of book page PPP
  workspace/item7/fm_sheet_NN.png  front-matter line crops, 10 per sheet
  workspace/item7/key_fn.tsv       page, label, transcription   (DO NOT READ)
  workspace/item7/key_fm.tsv       id, roman page, line, text   (DO NOT READ)
  workspace/item7/pages.txt        the sampled pages (safe to read)
Usage: py workspace/item7_sample.py [N_PAGES] [M_FM_LINES] [SEED]
"""
import os, re, sys, csv, random, difflib, unicodedata
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
M = int(sys.argv[2]) if len(sys.argv) > 2 else 40
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1920
OUT = 'workspace/item7'
os.makedirs(OUT, exist_ok=True)
random.seed(SEED)

ROMAN = {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'v': 5, 'vi': 6, 'vii': 7, 'viii': 8,
         'ix': 9, 'x': 10, 'xi': 11, 'xii': 12, 'xiii': 13, 'xiv': 14}

L = open('librodm.txt', encoding='utf-8').read().split('\n')
notas = next(i for i, l in enumerate(L) if l.startswith('Notas'))

# ---------- footnotes ----------
marker_page, page = {}, None
for n in range(notas):
    m = re.match(r'^Página (\d+)$', L[n].strip())
    if m:
        page = int(m.group(1)); continue
    if page:
        for num in re.findall(r'\[(\d+)\]', L[n]):
            marker_page[int(num)] = page

entries, cur = [], None
for line in open('librodm_foot.txt', encoding='utf-8').read().split('\n'):
    m = re.match(r'^(\d+)(?:-(2))?([a-z]), (\d+): ?(.*)$', line)
    if m:
        cur = [('2' if m.group(2) else '') + m.group(3), int(m.group(4)), m.group(5)]
        entries.append(cur)
    elif cur and line.strip() and not line.isupper():
        cur[2] += ' ' + line.strip()
    else:
        cur = None
by_page = {}
for label, num, text in entries:
    p = marker_page.get(num)
    if p:
        by_page.setdefault(p, []).append((num, label, text))
pages = sorted(random.sample(sorted(by_page), N))


def footnote_crop(fp):
    im = Image.open(f'pages_1920/page_{fp:04d}.png').convert('L')
    a = np.array(im) < 128
    h, w = a.shape
    top = None
    for y in range(int(h * 0.3), h):
        d = np.diff(np.concatenate(([0], a[y].astype(int), [0])))
        s, e = np.where(d == 1)[0], np.where(d == -1)[0]
        if len(s) and (e - s).max() > w * 0.4:
            top = y + 4
            break
    if top is None:
        top = int(h * 0.75)
    sub = a[top:]
    rows = np.where(sub.sum(1) > 2)[0]
    cols = np.where(sub.sum(0) > 2)[0]
    y1 = top + rows.max() + 12 if len(rows) else h
    x0, x1 = (max(0, cols.min() - 12), min(w, cols.max() + 12)) if len(cols) else (0, w)
    return im.crop((x0, top, x1, min(h, y1)))


with open(f'{OUT}/key_fn.tsv', 'w', encoding='utf-8', newline='\n') as f:
    for p in pages:
        for num, label, text in sorted(by_page[p]):
            f.write(f'{p}\t{label}\t{text}\n')
        c = footnote_crop(p + 22)
        c = c.resize((int(c.width * 1.5), int(c.height * 1.5)), Image.LANCZOS)
        c.save(f'{OUT}/fn_{p:03d}.png')
open(f'{OUT}/pages.txt', 'w', encoding='utf-8', newline='\n').write(
    '\n'.join(f'{p}\t{len(by_page[p])} notes' for p in pages) + '\n')


# ---------- front matter ----------
def k(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', s.lower())


fm_end = next(i for i, l in enumerate(L) if re.match(r'^Página 1$', l.strip()))
cands, rp = [], None
for n in range(fm_end):
    m = re.match(r'^Página ([ivx]+)$', L[n].strip())
    if m:
        rp = m.group(1); continue
    t = L[n].strip()
    if rp and len(t) >= 15:
        cands.append((rp, n + 1, t))


def tess_lines(fp):
    rows = [r for r in csv.DictReader(open(f'workspace/tess_1920/page_{fp:04d}.tsv', encoding='utf-8'),
                                      delimiter='\t', quoting=csv.QUOTE_NONE)
            if r['level'] == '5' and r['text'] and r['text'].strip()]
    groups = {}
    for r in rows:
        groups.setdefault((r['block_num'], r['par_num'], r['line_num']), []).append(r)
    out = []
    for g in groups.values():
        x0 = min(int(r['left']) for r in g); x1 = max(int(r['left']) + int(r['width']) for r in g)
        y0 = min(int(r['top']) for r in g); y1 = max(int(r['top']) + int(r['height']) for r in g)
        out.append((' '.join(r['text'] for r in g), (x0, y0, x1, y1)))
    return out


picked = []
for rp, ln, t in random.sample(cands, len(cands)):
    fp = ROMAN[rp] + 8
    best, bs = None, 0
    for txt, box in tess_lines(fp):
        s = difflib.SequenceMatcher(None, k(t), k(txt)).ratio()
        if s > bs:
            best, bs = box, s
    if bs >= 0.75:
        picked.append((rp, ln, t, best, fp))
    if len(picked) == M:
        break
picked.sort(key=lambda p: p[1])
with open(f'{OUT}/key_fm.tsv', 'w', encoding='utf-8', newline='\n') as f:
    for i, (rp, ln, t, box, fp) in enumerate(picked, 1):
        f.write(f'{i}\t{rp}\t{ln}\t{t}\n')
crops = []
for i, (rp, ln, t, (x0, y0, x1, y1), fp) in enumerate(picked, 1):
    im = Image.open(f'pages_1920/page_{fp:04d}.png').convert('L')
    crops.append((i, im.crop((max(0, x0 - 40), y0 - 22, min(im.width, x1 + 40), y1 + 14))))
for s in range(0, len(crops), 10):
    chunk = crops[s:s + 10]
    W = max(c.width for _, c in chunk) + 60
    H = sum(c.height + 12 for _, c in chunk)
    o = Image.new('L', (W, H), 255); d = ImageDraw.Draw(o); y = 0
    for i, c in chunk:
        d.text((4, y + c.height // 2 - 6), str(i), fill=0)
        o.paste(c, (50, y)); y += c.height + 12
    o.save(f'{OUT}/fm_sheet_{s // 10 + 1:02d}.png')
nfn = sum(len(by_page[p]) for p in pages)
print(f'footnotes: {len(pages)} pages, {nfn} notes; front matter: {len(picked)} lines, '
      f'{(len(picked) + 9) // 10} sheets (of {len(cands)} candidate lines)')
