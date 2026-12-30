"""Item 6: draw a random sample of body-text lines and build blind crops.

Picks N random body lines (book pages 1-631; verse text and chapter
summaries, not headers or "Página" markers, at least 25 characters), finds
each on its page image by matching it against the Tesseract line boxes,
and writes:
  workspace/item6/sheet_NN.png   numbered line crops, 10 per sheet
  workspace/item6/key.tsv        id, page, librodm line, transcription  (DO NOT READ while reading)
  workspace/item6/readings.tsv   to be filled in: id <TAB> what the image says
Usage: py workspace/item6_sample.py [N] [SEED]
"""
import os, re, sys, csv, random, difflib, unicodedata
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1920
OUT = 'workspace/item6'
os.makedirs(OUT, exist_ok=True)


def k(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', s.lower())


L = open('librodm.txt', encoding='utf-8').read().split('\n')
end = next(i for i, l in enumerate(L) if l.startswith('Notas'))
cands, page = [], None
for n in range(end):
    m = re.match(r'^Página (\d+)$', L[n].strip())
    if m:
        page = int(m.group(1)); continue
    if page is None or re.match(r'^Página ', L[n]):
        continue
    t = re.sub(r'\[\d+\]', '', L[n]).strip()
    if len(t) < 25 or t.isupper() or t.startswith('CAP'):
        continue
    cands.append((page, n + 1, t))
random.seed(SEED)
pool = random.sample(cands, min(len(cands), N * 2))

lines_cache = {}


def tess_lines(fp):
    if fp not in lines_cache:
        rows = [r for r in csv.DictReader(open(f'workspace/tess_1920/page_{fp:04d}.tsv', encoding='utf-8'),
                                          delimiter='\t', quoting=csv.QUOTE_NONE) if r['level'] == '5' and r['text'] and r['text'].strip()]
        groups = {}
        for r in rows:
            groups.setdefault((r['block_num'], r['par_num'], r['line_num']), []).append(r)
        out = []
        for g in groups.values():
            x0 = min(int(r['left']) for r in g); x1 = max(int(r['left']) + int(r['width']) for r in g)
            y0 = min(int(r['top']) for r in g); y1 = max(int(r['top']) + int(r['height']) for r in g)
            out.append((' '.join(r['text'] for r in g), (x0, y0, x1, y1)))
        lines_cache[fp] = out
    return lines_cache[fp]


picked = []
for page, ln, t in pool:
    fp = page + 22
    best, bs = None, 0
    for txt, box in tess_lines(fp):
        s = difflib.SequenceMatcher(None, k(t), k(txt)).ratio()
        if s > bs:
            best, bs = box, s
    if bs >= 0.75:
        picked.append((page, ln, t, best))
    if len(picked) == N:
        break
picked.sort(key=lambda p: p[1])

with open(f'{OUT}/key.tsv', 'w', encoding='utf-8', newline='\n') as f:
    for i, (page, ln, t, box) in enumerate(picked, 1):
        f.write(f'{i}\t{page}\t{ln}\t{t}\n')
with open(f'{OUT}/readings.tsv', 'w', encoding='utf-8', newline='\n') as f:
    for i in range(1, len(picked) + 1):
        f.write(f'{i}\t\n')
crops = []
for i, (page, ln, t, (x0, y0, x1, y1)) in enumerate(picked, 1):
    im = Image.open(f'pages_1920/page_{page + 22:04d}.png').convert('L')
    c = im.crop((max(0, x0 - 40), y0 - 22, min(im.width, x1 + 40), y1 + 14))
    crops.append((i, c))
for s in range(0, len(crops), 10):
    chunk = crops[s:s + 10]
    W = max(c.width for _, c in chunk) + 60
    H = sum(c.height + 12 for _, c in chunk)
    o = Image.new('L', (W, H), 255); d = ImageDraw.Draw(o); y = 0
    for i, c in chunk:
        d.text((4, y + c.height // 2 - 6), str(i), fill=0)
        o.paste(c, (50, y)); y += c.height + 12
    o.save(f'{OUT}/sheet_{s // 10 + 1:02d}.png')
print(len(picked), 'lines,', (len(picked) + 9) // 10, 'sheets')
