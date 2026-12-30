"""Item 5b step 1: OCR the footnote block of each 1879 page (Tesseract, English).

The footnote block sits below a long horizontal rule near the bottom of the
page.  Finds the lowest row band in the lower 60% of the page whose dark
pixels span > 55% of the text width, crops everything below it, and runs
Tesseract (eng, psm 6).  A short centred rule inside the block (chapter
break) is left in the crop; the parser handles it.

Usage: py workspace/item5b_ocr1879.py FIRST LAST   (1879 file pages)
Output: workspace/fn1879/page_NNNN.txt  (+ .png crop)
"""
import os, sys, subprocess
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'workspace', 'fn1879')
os.makedirs(OUT, exist_ok=True)
TESS = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


def rule_y(a):
    """Highest long, thin horizontal rule in the lower 40% of the page
    (dark across > 45% of the width, with white space just above it)."""
    h, w = a.shape
    dark = a < 128
    best = None
    for y in range(int(h * 0.60), h - 5):
        row = dark[y]
        if row.mean() < 0.25:
            continue
        # longest unbroken dark run: a rule is one line, text has gaps
        d = np.diff(np.concatenate(([0], row.astype(np.int8), [0])))
        starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
        runs = ends - starts
        # an unbroken rule, or a worn/broken one: long runs on average (letter strokes are short)
        thin = dark[max(0, y - 7)].mean() < 0.12 and dark[min(h - 1, y + 7)].mean() < 0.12
        if thin and len(runs) and (runs.max() > 0.30 * w or (runs.mean() > 14 and row.mean() > 0.2)):
            return y          # highest rule in the lower 40%: the footnote rule
    return best


for fp in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    src = os.path.join(ROOT, 'pages_1879', f'page_{fp:04d}.png')
    if not os.path.exists(src):
        continue
    im = Image.open(src).convert('L')
    a = np.asarray(im)
    y = rule_y(a)
    dst = os.path.join(OUT, f'page_{fp:04d}')
    if y is None:
        y = int(im.height * 0.80)     # no rule found: take the bottom fifth
    crop = im.crop((0, y + 4, im.width, im.height))
    crop = crop.resize((crop.width * 2, crop.height * 2), Image.LANCZOS).point(lambda v: 255 if v > 170 else 0)
    crop.save(dst + '.png')
    subprocess.run([TESS, dst + '.png', dst, '-l', 'eng', '--psm', '6', 'txt', 'tsv'], capture_output=True)
    print(fp, y, flush=True)
