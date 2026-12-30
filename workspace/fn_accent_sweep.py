"""Footnote accent-variant sweep (plan item 2).

For each book page, takes the footnote words whose accent the 1920 print
sets inconsistently (Mosíah/Mosiah, Véase/Vease, Versículo(s)/Versiculo(s),
Éther/Ether, Éxodo/Exodo) from the transcription's Block 1 entries for that
page's footnotes, finds the same words in the footnote block of the page
image (Tesseract word boxes below the footnote rule), aligns the two
sequences, and measures whether the image has a mark over the vowel.

Usage: py workspace/fn_accent_sweep.py FIRST LAST [--crops]
Output: workspace/fn_accent_FIRST-LAST.txt (+ crops in workspace/fn_accent_crops/)
"""
import sys, os, re, csv, difflib, unicodedata
import numpy as np
from PIL import Image
from scipy import ndimage

THRESH_I = 999
STATS = []
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'workspace'))
import three_way_ocr as tw

def sa(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()

TARGETS = {'mosiah': (3, 6), 'vease': (1, 5), 'versiculo': (4, 9), 'versiculos': (4, 10),
           'ether': (0, 5), 'exodo': (0, 5)}   # (index of the vowel, letter count)
ACCENTED = {'mosiah': 'Mosíah', 'vease': 'Véase', 'versiculo': 'Versículo',
            'versiculos': 'Versículos', 'ether': 'Éther', 'exodo': 'Éxodo'}


def target_key(word):
    k = re.sub(r'[^a-z]', '', sa(word))
    if k in TARGETS:
        return k
    best = difflib.get_close_matches(k, list(TARGETS), n=1, cutoff=0.75)
    return best[0] if best else None


def rule_y(img):
    """y of the footnote rule: longest horizontal dark run in the lower 60%."""
    a = np.asarray(img) < 128
    h, w = a.shape
    best, by = 0, None
    for y in range(int(h * 0.4), h):
        row = a[y]
        # longest run of dark pixels
        d = np.diff(np.concatenate(([0], row.astype(np.int8), [0])))
        starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
        if len(starts):
            run = (ends - starts).max()
            if run > best:
                best, by = run, y
    return by if best > w * 0.5 else None


def vowel_mark(img, box, key):
    """Ink above the reference line in the target vowel's column.
    Returns (ok, area, height, width, n_letters)."""
    x, y, w, h = box
    a = np.asarray(img.crop((x - 4, y - 12, x + w + 4, y + h + 6))) < 128
    lab, n = ndimage.label(a)
    if n == 0:
        return (False, 0, 0, 0, 0)
    comps = []
    for i, sl in enumerate(ndimage.find_objects(lab)):
        ys, xs = sl
        comps.append((ys.start, ys.stop, xs.start, xs.stop, int((lab[sl] == i + 1).sum())))
    bottoms = sorted(c[1] for c in comps if c[4] > 40)
    if not bottoms:
        return (False, 0, 0, 0, 0)
    base = int(np.median(bottoms))
    letters = sorted([c for c in comps if abs(c[1] - base) <= 4 and c[4] > 25], key=lambda c: c[2])
    if not letters:
        return (False, 0, 0, 0, 0)
    tall = max(c[1] - c[0] for c in letters)
    caps = [i for i, c in enumerate(letters) if (c[1] - c[0]) >= tall * 0.8]
    start = caps[0] if caps else 0
    letters = letters[start:start + TARGETS[key][1]]
    idx, nl = TARGETS[key]
    if len(letters) != nl:
        return (False, -1, 0, 0, len(letters))
    v = letters[idx]
    if idx == 0:   # capital vowel: reference = top of the other tall letters
        others = [c[0] for c in letters[1:] if (c[1] - c[0]) >= tall * 0.8]
        ref = int(np.median(others)) if others else v[0] + 6
        ref = min(ref, v[0] + 8)
        region = a[:ref - 1, v[2]:v[3]]
    else:
        smalls = [c[0] for c in letters if (c[1] - c[0]) < tall * 0.8 and c is not v]
        ref = int(np.median(smalls)) if smalls else base - tall // 2
        region = a[:ref - 1, max(v[2] - 2, 0):v[3] + 2]
    ys, xs = np.where(region)
    if len(ys) == 0:
        return (True, 0, 0, 0, nl)
    return (True, int(len(ys)), int(ys.max() - ys.min() + 1), int(xs.max() - xs.min() + 1), nl)


def main():
    first, last = int(sys.argv[1]), int(sys.argv[2])
    crops = '--crops' in sys.argv
    body, foot = tw.load_body_pages(), tw.load_foot()
    cdir = os.path.join(ROOT, 'workspace', 'fn_accent_crops'); os.makedirs(cdir, exist_ok=True)
    out, n_ok, n_bad, n_unal = [], 0, 0, 0
    for bp in range(first, last + 1):
        fp = bp + tw.OFFSET
        if bp not in body:
            continue
        nums = [int(n) for n in re.findall(r'\[(\d+)\]', '\n'.join(body[bp]))]
        T = []
        for n in nums:
            for w in re.findall(tw.WORD, foot.get(n, '')):
                k = target_key(w) if sa(w)[:3] in ('mos', 'vea', 'ver', 'eth', 'exo') else None
                if k and sa(w) == k:
                    T.append((w, k, n))
        if not T:
            continue
        img = Image.open(os.path.join(ROOT, 'pages_1920', f'page_{fp:04d}.png')).convert('L')
        ry = rule_y(img)
        rows = [r for r in csv.DictReader(open(os.path.join(ROOT, 'workspace', 'tess_1920', f'page_{fp:04d}.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['level'] == '5' and r['text'].strip()]
        I = []
        for r in rows:
            if ry is None or int(r['top']) < ry:
                continue
            k = target_key(r['text'])
            if k:
                I.append((r, k))
        sm = difflib.SequenceMatcher(None, [k for _, k, _ in T], [k for _, k in I], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != 'equal':
                for i in range(i1, i2):
                    out.append(f'UNALIGNED p{bp} note {T[i][2]}: {T[i][0]}'); n_unal += 1
                continue
            for d in range(i2 - i1):
                tw_, k, num = T[i1 + d]; r, _ = I[j1 + d]
                box = (int(r['left']), int(r['top']), int(r['width']), int(r['height']))
                ok, area, hh, ww, nl = vowel_mark(img, box, k)
                big = (area, hh, ww) if ok else None
                if not ok:
                    out.append(f'UNCLEAR p{bp} note {num}: {tw_} (letters found {nl})'); n_unal += 1
                    if crops:
                        x, y, w, h = box
                        c = img.crop((x - 60, y - 25, x + w + 60, y + h + 10))
                        c.resize((c.width * 3, c.height * 3), Image.LANCZOS).save(os.path.join(cdir, f'U_p{bp}_{num}_{k}.png'))
                    STATS.append((k, None, None)); continue
                if k in ('vease', 'ether', 'exodo'):
                    acc = area >= 12
                else:
                    acc = hh > ww * 1.25 or area >= THRESH_I
                score = big
                trans_acc = tw_ != re.sub('[^A-Za-z]', '', sa(tw_)).capitalize() and tw_ == ACCENTED[k]
                STATS.append((k, trans_acc, big))
                if acc == trans_acc:
                    n_ok += 1
                else:
                    n_bad += 1
                    out.append(f'MISMATCH p{bp} note {num}: transcription {tw_!r}, image {"accent" if acc else "no accent"} (score {score})')
                    if crops:
                        x, y, w, h = box
                        c = img.crop((x - 60, y - 25, x + w + 60, y + h + 10))
                        c.resize((c.width * 3, c.height * 3), Image.LANCZOS).save(os.path.join(cdir, f'p{bp}_{num}_{k}.png'))
    out.append(f'\nagree {n_ok}  mismatch {n_bad}  unaligned {n_unal}')
    dest = os.path.join(ROOT, 'workspace', f'fn_accent_{first}-{last}.txt')
    open(dest, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print(out[-1].strip()); print('written', dest)
    if '--stats' in sys.argv:
        for k in ('mosiah', 'versiculo', 'versiculos', 'vease', 'ether', 'exodo'):
            for ta in (True, False):
                vals = [b for kk, t, b in STATS if kk == k and t == ta]
                print(k, 'accent' if ta else 'plain', len(vals), sorted([(v[0], v[1], v[2]) if v else None for v in vals], key=lambda z: (z is None, z))[:40])


if __name__ == '__main__':
    main()
