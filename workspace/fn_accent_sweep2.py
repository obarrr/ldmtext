"""Footnote accent-variant sweep, v2 (plan item 2).

Uses Tesseract character boxes from the footnote block of each page
(workspace/tess_fn_hocr/fn_NNNN.hocr, made from crops below the footnote
rule) to locate the target vowel in each Mosíah/Véase/Versículo(s)/Éther/
Éxodo word, then measures the ink above the lowercase letters (or above
the other capitals, for É) in that vowel's column on the page image.
Aligns image words with the transcription's Block 1 words for that page
and reports disagreements.

Usage: py workspace/fn_accent_sweep2.py FIRST LAST [--crops] [--stats]
"""
import sys, os, re, json, difflib, unicodedata, html
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'workspace'))
import three_way_ocr as tw

KEYS = {'mosiah': 3, 'vease': 1, 'versiculo': 4, 'versiculos': 4, 'ether': 0, 'exodo': 0}
ACC = {'mosiah': 'Mosíah', 'vease': 'Véase', 'versiculo': 'Versículo', 'versiculos': 'Versículos',
       'ether': 'Éther', 'exodo': 'Éxodo'}
HD = os.path.join(ROOT, 'workspace', 'tess_fn_hocr')
RULE = {int(k): v for k, v in json.load(open(os.path.join(HD, 'rule_y.json'))).items()}


def sa(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


def key_of(word):
    k = re.sub(r'[^a-z]', '', sa(word))
    if k in KEYS:
        return k
    for kk in (k, k[1:], k[2:]):          # superscript letter(s) glued in front
        if kk in KEYS:
            return kk
    m = difflib.get_close_matches(k, list(KEYS), n=1, cutoff=0.65)
    if not m and len(k) > 3:
        m = difflib.get_close_matches(k[1:], list(KEYS), n=1, cutoff=0.7)
    return m[0] if m else None


def cls(k):
    return 'versiculo' if k.startswith('versiculo') else k


def merge_hyphens(H):
    out, i = [], 0
    while i < len(H):
        t, ch = H[i]
        if t.endswith('-') and i + 1 < len(H):
            t2, ch2 = H[i + 1]
            out.append((t[:-1] + t2, [c for c in ch if c[0] != '-'] + ch2)); i += 2
        else:
            out.append((t, ch)); i += 1
    return out


def hocr_words(fp):
    """[(text, [(char, x0,y0,x1,y1), ...])] in reading order, page coords."""
    p = os.path.join(HD, f'fn_{fp:04d}.hocr')
    if not os.path.exists(p):
        return None
    s = open(p, encoding='utf-8').read()
    dy = RULE[fp] + 2
    out = []
    for wm in re.finditer(r"<span class='ocrx_word'[^>]*>(.*?)</span>\s*</span>|<span class='ocrx_word'[^>]*>(.*?)</span>(?=\s*<span class='ocrx_word'|\s*</span>)", s, re.S):
        inner = wm.group(1) or wm.group(2) or ''
        chars = [(html.unescape(c), int(a), int(b) + dy, int(cc), int(d) + dy) for a, b, cc, d, c in
                 re.findall(r"x_bboxes (\d+) (\d+) (\d+) (\d+); x_conf [\d.]+'>([^<]*)<", inner)]
        if chars:
            out.append((''.join(c[0] for c in chars), chars))
    return out


def col_top(a, x0, x1, y0, y1):
    """Topmost dark row in columns x0..x1 within rows y0..y1 (or None)."""
    sub = a[y0:y1, x0:x1]
    rows = np.where(sub.any(1))[0]
    return y0 + int(rows[0]) if len(rows) else None


def measure(img, chars, k):
    """(area, height, width) of ink above the reference line in the vowel
    column. Character boxes give columns only; heights come from pixels."""
    letters = [c for c in chars if c[0].isalpha()]
    caps = [i for i, c in enumerate(letters) if c[0].isupper()]
    if not caps:
        return None
    letters = letters[caps[0]:]
    vi = KEYS[k]
    if len(letters) <= vi:
        return None
    a = np.asarray(img) < 128
    ly0 = int(np.median([c[2] for c in letters])); ly1 = int(np.median([c[4] for c in letters]))
    v = letters[vi]
    vx0, vx1 = v[1] + 1, v[3] - 1
    if vx1 <= vx0:
        return None
    if vi == 0:
        refs = [col_top(a, c[1] + 1, c[3] - 1, ly0 - 4, ly1) for c in letters[1:] if c[0] in 'thdlbk']
        refs = [r for r in refs if r is not None]
        if not refs:
            return None
        ref = int(np.median(refs))
        region = a[ref - 14:ref - 1, vx0:vx1]
    else:
        refs = [col_top(a, c[1] + 2, c[3] - 2, ly0 - 4, ly1) for c in letters if c[0] in 'aceosuvmnrz' and c is not v and c[3] - c[1] > 5]
        refs = [r for r in refs if r is not None]
        if not refs:
            return None
        ref = int(np.median(refs))
        region = a[ref - 14:ref - 1, vx0 - 1:vx1 + 1]
    ys, xs = np.where(region)
    if len(ys) == 0:
        return (0, 0, 0)
    return (int(len(ys)), int(ys.max() - ys.min() + 1), int(xs.max() - xs.min() + 1))


def decide(k, m):
    area, hh, ww = m
    if k in ('vease', 'ether', 'exodo'):
        return area >= 12
    return ww >= 9 or area >= 46     # i: acute is wider than the round dot


def main():
    first, last = int(sys.argv[1]), int(sys.argv[2])
    crops, stats = '--crops' in sys.argv, '--stats' in sys.argv
    body, foot = tw.load_body_pages(), tw.load_foot()
    cdir = os.path.join(ROOT, 'workspace', 'fn_accent_crops'); os.makedirs(cdir, exist_ok=True)
    out, S = [], []
    n_ok = n_bad = n_un = 0
    for bp in range(first, last + 1):
        fp = bp + tw.OFFSET
        if bp not in body:
            continue
        nums = [int(n) for n in re.findall(r'\[(\d+)\]', '\n'.join(body[bp]))]
        T = []
        for n in nums:
            for w in re.findall(tw.WORD, foot.get(n, '')):
                k = re.sub(r'[^a-z]', '', sa(w))
                if k in KEYS:
                    T.append((w, k, n))
        if not T:
            continue
        H = hocr_words(fp) if RULE.get(fp) else None
        if not H:
            for w, k, n in T:
                out.append(f'NOIMG p{bp} note {n}: {w}'); n_un += 1
            continue
        img = Image.open(os.path.join(ROOT, 'pages_1920', f'page_{fp:04d}.png')).convert('L')
        I = [(t, ch, key_of(t)) for t, ch in merge_hyphens(H)]
        I = [x for x in I if x[2]]
        sm = difflib.SequenceMatcher(None, [cls(k) for _, k, _ in T], [cls(k) for _, _, k in I], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != 'equal':
                for i in range(i1, i2):
                    out.append(f'UNALIGNED p{bp} note {T[i][2]}: {T[i][0]}'); n_un += 1
                continue
            for d in range(i2 - i1):
                w, k, n = T[i1 + d]
                text, chars, _ = I[j1 + d]
                m = measure(img, chars, k)
                trans_acc = (w == ACC[k])
                if m is None:
                    out.append(f'UNCLEAR p{bp} note {n}: {w} (ocr {text!r})'); n_un += 1
                    continue
                acc = decide(k, m)
                S.append((k, trans_acc, m))
                if acc == trans_acc:
                    n_ok += 1
                else:
                    n_bad += 1
                    out.append(f'MISMATCH p{bp} note {n}: transcription {w!r}, image {"ACCENT" if acc else "NO accent"} {m} (ocr {text!r})')
                    if crops:
                        xs = [c[1] for c in chars] + [c[3] for c in chars]; ys = [c[2] for c in chars] + [c[4] for c in chars]
                        c = img.crop((min(xs) - 70, min(ys) - 28, max(xs) + 70, max(ys) + 12))
                        c.resize((c.width * 3, c.height * 3), Image.LANCZOS).save(os.path.join(cdir, f'p{bp}_{n}_{k}.png'))
    out.append(f'\nagree {n_ok}  mismatch {n_bad}  unaligned/unclear {n_un}')
    dest = os.path.join(ROOT, 'workspace', f'fn_accent_{first}-{last}.txt')
    open(dest, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print(out[-1].strip()); print('written', dest)
    if stats:
        for k in KEYS:
            for ta in (True, False):
                v = sorted(m for kk, t, m in S if kk == k and t == ta)
                if v:
                    print(k, 'T-accent' if ta else 'T-plain', len(v), v[:6], '...', v[-6:])


if __name__ == '__main__':
    main()
