"""Stack crops from a folder into numbered contact sheets (N per sheet)."""
import sys, os
from PIL import Image, ImageDraw
d, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10
fs = sorted(f for f in os.listdir(d) if f.endswith('.png'))
for s in range(0, len(fs), n):
    ims = []
    for f in fs[s:s + n]:
        im = Image.open(os.path.join(d, f)).convert('L')
        if im.width > 900: im = im.resize((900, int(im.height * 900 / im.width)))
        lab = Image.new('L', (900, 22), 255); ImageDraw.Draw(lab).text((3, 4), f, fill=0)
        ims += [lab, im]
    H = sum(i.height for i in ims); o = Image.new('L', (900, H), 255); y = 0
    for i in ims: o.paste(i, (0, y)); y += i.height
    o.save(f'{out}_{s // n + 1:02d}.png'); print(f'{out}_{s // n + 1:02d}.png', len(fs[s:s + n]))
