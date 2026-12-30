"""Stack line crops for a list of (book_page, tess_word, next_word_prefix, label).
Usage: py workspace/stack_crops.py OUT.png "bp|word|next|label" ...
Finds the word in workspace/tess_1920 TSV (word followed by next) and crops
its text line from 4 words before to 4 after; stacks crops vertically."""
import sys, csv, unicodedata
def k(x): return ''.join(c for c in unicodedata.normalize('NFD',x) if unicodedata.category(c)!='Mn').lower().strip('.,;:?"”')
from PIL import Image, ImageDraw
out = sys.argv[1]; crops = []
for spec in sys.argv[2:]:
    bp, w, nxt, label = spec.split('|'); fp = int(bp) + 22
    rows = [r for r in csv.DictReader(open(f'workspace/tess_1920/page_{fp:04d}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['level'] == '5']
    hit = None
    for i, r in enumerate(rows):
        if k(r['text']) == k(w) and (not nxt or (i + 1 < len(rows) and k(rows[i + 1]['text']).startswith(k(nxt)))):
            hit = i; break
    if hit is None:
        print('NOT FOUND', spec); continue
    r = rows[hit]
    sel = [s for s in rows[max(0, hit - 4):hit + 5] if s['line_num'] == r['line_num'] and s['block_num'] == r['block_num'] and s['par_num'] == r['par_num']]
    x0 = min(int(s['left']) for s in sel) - 8; x1 = max(int(s['left']) + int(s['width']) for s in sel) + 8
    y0 = min(int(s['top']) for s in sel) - 22; y1 = max(int(s['top']) + int(s['height']) for s in sel) + 10
    im = Image.open(f'pages_1920/page_{fp:04d}.png').convert('L').crop((x0, y0, x1, y1))
    im = im.resize((int(im.width * 2.5), int(im.height * 2.5)), Image.LANCZOS)
    lab = Image.new('L', (im.width, 34), 255); ImageDraw.Draw(lab).text((4, 4), label, fill=0)
    crops += [lab, im]
W = max(c.width for c in crops); H = sum(c.height for c in crops) + 10 * len(crops)
o = Image.new('L', (W, H), 255); y = 0
for c in crops: o.paste(c, (0, y)); y += c.height + 10
o.save(out); print('saved', out)
