"""Step b of the footnote accent sweep: contact sheets of EVERY aligned
Mosíah/Mosiah and Versículo(s)/Versiculo(s) in the footnotes.

Crops each word from the page image (Tesseract character boxes from
workspace/tess_fn_hocr/), groups them by the transcription's reading
(accented vs plain), and tiles them into labeled grid sheets so the odd
one out stands out.

Usage: py workspace/fn_iword_sheets.py OUTDIR [--per 48]
Writes OUTDIR/<group>_NN.png and OUTDIR/index.txt (sheet, cell -> page, note, word).
"""
import sys, os, re, difflib
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'workspace'))
import three_way_ocr as tw
import fn_accent_sweep2 as fs

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
per = int(sys.argv[sys.argv.index('--per') + 1]) if '--per' in sys.argv else 48
body, foot = tw.load_body_pages(), tw.load_foot()
groups = {}
ONLY = os.environ.get('ONLY', '').split(',') if os.environ.get('ONLY') else None
for bp in range(1, 632):
    fp = bp + tw.OFFSET
    if bp not in body or not fs.RULE.get(fp):
        continue
    nums = [int(n) for n in re.findall(r'\[(\d+)\]', '\n'.join(body[bp]))]
    T = []
    for n in nums:
        for w in re.findall(tw.WORD, foot.get(n, '')):
            k = re.sub(r'[^a-z]', '', fs.sa(w))
            if k in fs.KEYS:
                T.append((w, k, n))
    if not any(fs.cls(k) in ('mosiah', 'versiculo') for _, k, _ in T):
        continue
    H = fs.hocr_words(fp)
    if not H:
        continue
    I = [(t, ch, fs.key_of(t)) for t, ch in fs.merge_hyphens(H)]
    I = [x for x in I if x[2]]
    sm = difflib.SequenceMatcher(None, [fs.cls(k) for _, k, _ in T], [fs.cls(k) for _, _, k in I], autojunk=False)
    img = None
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            continue
        for d in range(i2 - i1):
            w, k, n = T[i1 + d]
            if fs.cls(k) not in ('mosiah', 'versiculo'):
                continue
            _, ch, _ = I[j1 + d]
            if img is None:
                img = Image.open(os.path.join(ROOT, 'pages_1920', f'page_{fp:04d}.png')).convert('L')
            xs = [c[1] for c in ch] + [c[3] for c in ch]; ys = [c[2] for c in ch] + [c[4] for c in ch]
            crop = img.crop((min(xs) - 6, min(ys) - 22, max(xs) + 6, max(ys) + 6))
            g = ('mosiah' if k == 'mosiah' else 'versic') + ('_ACC' if 'í' in w else '_PLAIN')
            (ONLY is None or g in ONLY) and groups.setdefault(g, []).append((bp, n, w, crop))

try:
    font = ImageFont.truetype('arial.ttf', 15)
except Exception:
    font = None
CW = int(os.environ.get('CW', 300)); CH = int(os.environ.get('CH', 92)); COLS = int(os.environ.get('COLS', 4)); MAXSC = float(os.environ.get('MAXSC', 2.5))
idx = []
for g, items in sorted(groups.items()):
    for s in range(0, len(items), per):
        chunk = items[s:s + per]
        rows = (len(chunk) + COLS - 1) // COLS
        sheet = Image.new('L', (CW * COLS, CH * rows), 255)
        dr = ImageDraw.Draw(sheet)
        name = f'{g}_{s // per + 1:02d}.png'
        for i, (bp, n, w, c) in enumerate(chunk):
            sc = min((CW - 8) / c.width, (CH - 22) / c.height, MAXSC)
            c2 = c.resize((max(1, int(c.width * sc)), max(1, int(c.height * sc))), Image.LANCZOS)
            x, y = (i % COLS) * CW, (i // COLS) * CH
            sheet.paste(c2, (x + 4, y + 20))
            dr.text((x + 4, y + 2), f'{i + 1}. p{bp} n{n}', fill=0, font=font)
            dr.rectangle((x, y, x + CW - 1, y + CH - 1), outline=180)
            idx.append(f'{name}\t{i + 1}\tp{bp}\t{n}\t{w}')
        sheet.save(os.path.join(out, name))
open(os.path.join(out, 'index.txt'), 'w', encoding='utf-8').write('\n'.join(idx) + '\n')
for g, items in sorted(groups.items()):
    print(g, len(items), 'sheets', (len(items) + per - 1) // per)
