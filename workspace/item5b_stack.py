"""Stack trimmed 1879 footnote-block crops (from workspace/fn1879) into one image.
Usage: py workspace/item5b_stack.py OUT.png PAGE [PAGE ...]"""
import sys
import numpy as np
from PIL import Image, ImageDraw

out, pages = sys.argv[1], [int(p) for p in sys.argv[2:]]
ims = []
for p in pages:
    im = Image.open(f'workspace/fn1879/page_{p:04d}.png').convert('L')
    a = np.asarray(im)
    rows = np.where((a < 128).sum(axis=1) > 3)[0]; cols = np.where((a < 128).sum(axis=0) > 3)[0]
    c = im.crop((cols.min(), rows.min(), cols.max(), rows.max()))
    c = c.resize((c.width // 2, c.height // 2))
    lab = Image.new('L', (c.width, 30), 255); ImageDraw.Draw(lab).text((5, 5), f'1879 p.{p}', fill=0)
    ims += [lab, c]
W = max(i.width for i in ims); H = sum(i.height + 6 for i in ims)
o = Image.new('L', (W, H), 255); y = 0
for i in ims:
    o.paste(i, (0, y)); y += i.height + 6
o.save(out)
