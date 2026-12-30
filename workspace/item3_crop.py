"""Item 3 crops: a logged word in its line, plus known-good comparison words.

Usage: py workspace/item3_crop.py BOOK_PAGE TARGET NEXT OUT.png [REF ...] [--scale N]
TARGET/NEXT are matched against Tesseract TSV words ignoring accents, case and
punctuation (so a Tesseract misread of the accent still matches).  The top row
is the target with two words either side; each REF (matched with its accents,
first occurrence on the page) is pasted below as a same-page comparison.
"""
import sys, csv, re, unicodedata
from PIL import Image, ImageDraw

args = [a for a in sys.argv[1:] if not a.startswith('--')]
scale, nth = 3, 1
if '--scale' in sys.argv:
    scale = int(sys.argv[sys.argv.index('--scale') + 1]); args.remove(str(scale))
if '--nth' in sys.argv:  # use the Nth TARGET NEXT match on the page
    nth = int(sys.argv[sys.argv.index('--nth') + 1]); args.remove(str(nth))
below = 0
if '--below' in sys.argv:  # also show N more lines below, full line width
    below = int(sys.argv[sys.argv.index('--below') + 1]); args.remove(str(below))
bp, tgt, nxt, out, refs = int(args[0]), args[1], args[2], args[3], args[4:]
fp = bp + 22


def k(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^\w]', '', s).lower()


rows = [r for r in csv.DictReader(open(f'workspace/tess_1920/page_{fp:04d}.tsv', encoding='utf-8'),
                                  delimiter='\t', quoting=csv.QUOTE_NONE) if r['level'] == '5' and r['text'].strip()]
im = Image.open(f'pages_1920/page_{fp:04d}.png').convert('L')


def box(sel, pad=10):
    x0 = min(int(s['left']) for s in sel) - pad
    x1 = max(int(s['left']) + int(s['width']) for s in sel) + pad
    y0 = min(int(s['top']) for s in sel) - 28
    y1 = max(int(s['top']) + int(s['height']) for s in sel) + 14
    return im.crop((x0, y0, x1, y1))


crops, labels = [], []
for i, r in enumerate(rows):
    if k(r['text']).startswith(k(tgt)) and i + 1 < len(rows) and k(rows[i + 1]['text']).startswith(k(nxt)):
        nth -= 1
        if nth:
            continue
        sel = [s for s in rows[max(0, i - 2):i + 3] if s['line_num'] == r['line_num'] and s['block_num'] == r['block_num']]
        if below:
            same = [s for s in rows if s['block_num'] == r['block_num'] and s['par_num'] == r['par_num']]
            x0 = min(int(s['left']) for s in same) - 10
            x1 = max(int(s['left']) + int(s['width']) for s in same) + 10
            y0 = int(r['top']) - 28
            y1 = int(r['top']) + int(r['height']) * (1 + 2 * below) + 20
            crops.append(im.crop((x0, y0, x1, y1)))
        else:
            crops.append(box(sel))
        labels.append('target: ' + ' '.join(s['text'] for s in sel))
        break
else:
    sys.exit('target not found')
for ref in refs:
    for r in rows:
        if r['text'].strip('.,;:¿?¡!()') == ref:
            crops.append(box([r])); labels.append('ref: ' + r['text']); break
    else:
        labels.append('ref NOT FOUND: ' + ref)
W = max(c.width for c in crops) * scale + 20
H = sum(c.height * scale + 30 for c in crops)
o = Image.new('L', (W, H), 255); d = ImageDraw.Draw(o); y = 0
for c, lab in zip(crops, [l for l in labels if 'NOT FOUND' not in l]):
    d.text((5, y + 2), lab, fill=0); y += 18
    o.paste(c.resize((c.width * scale, c.height * scale), Image.LANCZOS), (10, y)); y += c.height * scale + 12
o.save(out)
print('\n'.join(labels))
