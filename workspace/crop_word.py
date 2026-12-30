"""Crop a word (found by Tesseract TSV) with its neighbours, for visual checks.
Usage: py workspace/crop_word.py BOOK_PAGE TESS_WORD NEXT_WORD OUT.png [scale]
Finds TESS_WORD immediately followed by NEXT_WORD on the page and crops
the text line from 3 words before to 3 words after, scaled up."""
import sys, csv
from PIL import Image
bp, w, nxt, out = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
scale = int(sys.argv[5]) if len(sys.argv) > 5 else 3
fp = bp + 22
rows = [r for r in csv.DictReader(open(f'workspace/tess_1920/page_{fp:04d}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['level'] == '5']
for i, r in enumerate(rows):
    if r['text'] == w and i + 1 < len(rows) and rows[i + 1]['text'].startswith(nxt):
        sel = rows[max(0, i - 3):i + 4]
        sel = [s for s in sel if s['line_num'] == r['line_num'] and s['block_num'] == r['block_num']]
        x0 = min(int(s['left']) for s in sel) - 10; x1 = max(int(s['left']) + int(s['width']) for s in sel) + 10
        y0 = min(int(s['top']) for s in sel) - 25; y1 = max(int(s['top']) + int(s['height']) for s in sel) + 15
        im = Image.open(f'pages_1920/page_{fp:04d}.png').convert('L').crop((x0, y0, x1, y1))
        im.resize((im.width * scale, im.height * scale), Image.LANCZOS).save(out)
        print('ok', out); break
else:
    print('not found')
