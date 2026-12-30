"""Item 5b: score OCR preprocessing variants on 1879 footnote blocks against
hand transcriptions (ground truth typed from the page images).

Score = similarity of the digit/separator skeleton (numbers with ':' '-' ','
kept) and of the note-label/see-letter sequence, per page."""
import os, re, subprocess, difflib, itertools
import numpy as np
from PIL import Image, ImageFilter, ImageOps

T = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
TRUTH = {
    116: "d, I. Nep. 11:13-34. e, I. Nep. 10:12. 19:13, 14. 22:5. II. Nep. 10:6. f, I. Nep. 10:14. 19:15-17. "
         "II. Nep. 6:11, 14. 10:7-9. 25:18. 26:12. 30:7. III. Nep. 5:26. 20:30. Mor. 3:21. 5:14. g, see f, II. Nep. 2. "
         "h, II. Nep. 6:14. 21:11. 29:1. Jacob 6:2. i, I. Nep. 14:7. I. Nep. 22:8. II. Nep. 27:26. 29:1. III. Nep. 21:9. "
         "28:31-33. Mor. 8:34. j, I. Nep. 13:34, 35, 39, 40. II. Nep. 27:6-26. III. Nep. 16:4. Mor. 8:14-16, 25-34. "
         "k, I. Nep. 13:39-42. II. Nep. 25:16-18. 26:12. Mor. 3:21. 5:12-15. l, see b, I. Nep. 10. m, see b.",
    247: "p, see h, Omni 1. q, see b, II. Nep. 5. r, Zarahemla. s, see m. t, see g. u, see g.",
    289: "c, vers. 9-11. Alma 9:18. 25:2. d, Alma 49:12-15. e, see g, Mos. 26. f, vers. 3, 4. g, see g, Alma 2. "
         "h, ver. 7. Alma 17:1. 22:27. 43:22, 24, 25, 42. 56:14. 57:22. 58:1, 13, 25-28, 39. 59:6. i, see g, Alma 2. "
         "j, vers. 3, 4. k, ver. 5. l, see g, Alma 2. m, see h. n, vers. 3-6. o, ver. 3. p, vers. 2, 3. Alma 9:18. q, Alma 9:4, 5.",
}


def skel_nums(t):
    t = t.replace('—', '-').replace('–', '-')
    t = re.sub(r'\b(?:I{1,3}V?|IV|[1lIiun]{1,3}|m|ut|mn|wnt|nn|mm|ul|m1)\s*\.\s*(?=[A-Z])', ' ', t)
    return re.findall(r'\d+|[:\-,]', re.sub(r'(?<=\d)\s*([:\-,])\s*(?=\d)', r'\1', t))


def skel_letters(t):
    return re.findall(r'(?:^|[.\s])([a-z2]{1,2}),\s', ' ' + t) + re.findall(r'see\s+(\d?\s?[a-z])', t)


def score(truth, ocr):
    a, b = skel_nums(truth), skel_nums(ocr)
    s1 = difflib.SequenceMatcher(None, a, b).ratio()
    a, b = skel_letters(truth), skel_letters(ocr)
    s2 = difflib.SequenceMatcher(None, a, b).ratio()
    return round(s1, 3), round(s2, 3)


def crop(p):
    im = Image.open(f'pages_1879/page_{p:04d}.png').convert('L')
    import sys
    sys.argv = ['x', '0', '0']
    ns = {'__file__': 'workspace/item5b_ocr1879.py'}
    exec(open('workspace/item5b_ocr1879.py', encoding='utf-8').read().split('for fp in range')[0], ns)
    y = ns['rule_y'](np.asarray(im)) or int(im.height * 0.8)
    return im.crop((0, y + 4, im.width, im.height))


def variants(c):
    for scale in (1, 2, 3):
        base = c.resize((c.width * scale, c.height * scale), Image.LANCZOS) if scale > 1 else c
        yield f's{scale} gray', base
        for th in (110, 140, 170, 200):
            yield f's{scale} th{th}', base.point(lambda v, th=th: 255 if v > th else 0)
        yield f's{scale} thicken', base.filter(ImageFilter.MinFilter(3)) if scale > 1 else base
        yield f's{scale} thin', base.filter(ImageFilter.MaxFilter(3)) if scale > 1 else base


os.makedirs('workspace/fn1879/test', exist_ok=True)
crops = {p: crop(p) for p in TRUTH}
rows = []
for name in [n for n, _ in variants(crops[116])]:
    tot = []
    for psm in ('6',):
        res = {}
        for p, c in crops.items():
            img = dict(variants(c))[name]
            f = f'workspace/fn1879/test/{p}.png'; img.save(f)
            out = subprocess.run([T, f, '-', '-l', 'eng', '--psm', psm], capture_output=True, text=True, encoding='utf-8').stdout
            res[p] = score(TRUTH[p], out)
        n = sum(v[0] for v in res.values()) / len(res); l = sum(v[1] for v in res.values()) / len(res)
        rows.append((round(n, 3), round(l, 3), name, psm, res))
for r in sorted(rows, key=lambda r: -(r[0] + r[1])):
    print(r)
