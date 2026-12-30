"""Side-by-side crop: a target word vs reference words on the same page.
Usage: py workspace/accent_cmp.py BOOK_PAGE TARGET NEXT REF_PLAIN REF_ACCENT OUT.png
Target found as TARGET followed by NEXT (Tesseract TSV); refs = first TSV words
equal to REF_PLAIN / REF_ACCENT on the page (as read by Tesseract)."""
import sys, csv
from PIL import Image
bp, tgt, nxt, rp, ra, out = int(sys.argv[1]), *sys.argv[2:7]
fp = bp + 22
rows = [r for r in csv.DictReader(open(f'workspace/tess_1920/page_{fp:04d}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['level'] == '5']
def box(r, pad=12):
    x, y, w, h = int(r['left']), int(r['top']), int(r['width']), int(r['height'])
    return (x - pad, y - 30, x + w + pad, y + h + 10)
sel = []
for i, r in enumerate(rows):
    if r['text'] == tgt and i + 1 < len(rows) and rows[i + 1]['text'].startswith(nxt):
        sel.append(r); break
for ref in (rp, ra):
    for r in rows:
        if r['text'].strip('.,;:') == ref:
            sel.append(r); break
im = Image.open(f'pages_1920/page_{fp:04d}.png').convert('L')
crops = [im.crop(box(r)) for r in sel]
H = max(c.height for c in crops); W = sum(c.width for c in crops) + 40 * len(crops)
o = Image.new('L', (W, H), 255); x = 0
for c in crops: o.paste(c, (x, 0)); x += c.width + 40
o.resize((W * 4, H * 4), Image.LANCZOS).save(out)
print('crops:', [r['text'] for r in sel])
