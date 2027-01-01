"""Triage workspace/c1886/diffs.tsv (from c1886_compare.py).
For every letra/palabra/bloque/mayuscula difference decide:
  logged      a row of errores_1920_revision.xlsx (same book, chapter,
              verse +-1) shares a word with the 1920 reading
  ortografia  1886 uses the older spelling 1920 modernised (g>j, tras>trans,
              ph>f, Joseph>José ...): a deliberate 1920 change
  ocr         the 1886 OCR differs only by a known OCR confusion (6/ó, v/y ...)
  candidato   everything else -- to be checked against both images
Output: workspace/c1886/triage.tsv, workspace/c1886/candidatos.tsv, counts on stdout.
"""
import csv, os, re, unicodedata, collections, openpyxl
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'workspace', 'c1886')


def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


def words(s):
    return [w for w in re.findall(r'\w+', fold(s)) if len(w) > 1 or w in 'yoae']


wb = openpyxl.load_workbook(os.path.join(ROOT, 'errores_1920_revision.xlsx'), read_only=True)
log = collections.defaultdict(list)
for r in wb['Errores'].iter_rows(min_row=2, values_only=True):
    try:
        ch = int(r[2]); vs = [int(x) for x in re.findall(r'\d+', str(r[3]))] or [0]
    except (TypeError, ValueError):
        continue
    for v in vs:
        log[(r[1], ch)].append((v, set(words(str(r[7] or ''))), r[0]))
    # rows whose entry text also cites other verses ("... ; 2 Nefi 30:18 demonstradas")
    full = str(r[20] or '') + ' ' + str(r[7] or '')
    for m in re.finditer(r'(\d+):(\d+)', full):
        near = full[m.end():m.end() + 50]
        log[(r[1], int(m.group(1)))].append((int(m.group(2)), set(words(near.split('(')[0])), r[0]))

OLD = [('ge', 'je'), ('gi', 'ji'), ('je', 'ge'), ('ji', 'gi'), ('veintey', 'veinti'), ('treintay', 'treinta y '),
       ('administr', 'ministr'), ('afuera', 'fuera'), ('es', 'ex'), ('x', 's'), ('ex', 'es'), ('ò', 'o'), ('tras', 'trans'), ('ph', 'f'), ('ch', 'qu'), ('ch', 'c'), ('x', 'j'),
       ('zz', 'z'), ('th', 't'), ('ff', 'f'), ('ss', 's'), ('nn', 'n'), ('mm', 'm'), ('ll', 'l')]
NAMES = {'joseph': 'jose', 'ahaz': 'acaz', 'uzziah': 'ozias', 'remalia': 'romelias',
         'melchisedek': 'melquisedek', 'ephraim': 'efraim'}
OCR = [('6', 'o'), ('v', 'y'), ('у', 'y'), ('i', 'l'), ('1', 'l'), ('rn', 'm'), ('ii', 'u'), ('c', 'e'),
       ('o', 'a'), ('h', 'b'), ('t', 'f'), ('s', 'a'), ('n', 'u'), ('cl', 'd'), ('li', 'h'), ('0', 'o')]


def clean(x):
    x = re.sub(r'CAP\.?\s*[IVXLC]+\.?\]?.*?\d+\.?', ' ', x)      # running heads caught mid-page
    x = re.sub(r'\[CAP\.?\s*[IVXLC]+\.?', ' ', x)
    x = re.sub(r'(?<![\w])([0-9]{1,3}|[IlO1o]{1,2}[0-9]?|io|II|6I)\b\.?', ' ', x)  # verse numbers
    return x


def modernised(a, b):
    a, b = re.sub(r'\W', '', fold(a)), re.sub(r'\W', '', fold(b))
    for o, n in OLD:
        b = b.replace(o, n) if False else b
    for o, n in NAMES.items():
        b = b.replace(o, n)
    if a == b:
        return True
    for o, n in OLD:
        if b.replace(o, n) == a:
            return True
    # two rules together (e.g. Ejipcios: j>g plus accent)
    for o, n in OLD:
        for o2, n2 in OLD:
            if b.replace(o, n).replace(o2, n2) == a:
                return True
    return False


def ocr_noise(a, b):
    a, b = re.sub(r'\s', '', fold(a)), re.sub(r'\s', '', fold(b))
    a, b = re.sub(r'[^\w]', '', a), re.sub(r'[^\w]', '', b)
    for x, y in OCR:
        if b.replace(x, y) == a or b.replace(y, x) == a:
            return True
    return False


rows = list(csv.reader(open(os.path.join(D, 'diffs.tsv'), encoding='utf-8'), delimiter='\t'))
hdr, rows = rows[0], rows[1:]
out = []
for r in rows:
    book, ch, v, cls, a, b = r[0], int(r[1]), int(r[2]), r[5], r[6], r[7]
    if cls in ('tilde', 'puntuacion'):
        tri = cls
    else:
        if ocr_noise(a, b):
            out.append(r + ['ocr']); continue
        a, b = clean(a), clean(b)
        aw = set(words(a))
        if re.sub(r'\W', '', fold(a)) == re.sub(r'\W', '', fold(b)):
            out.append(r + ['ruido']); continue
        hit = [n for (lv, lw, n) in log.get((book, ch), []) if abs(lv - v) <= 1 and aw & lw]
        if hit:
            tri = 'logged'
        elif modernised(a, b):
            tri = 'ortografia'
        elif ocr_noise(a, b):
            tri = 'ocr'
        else:
            tri = 'candidato'
    out.append(r + [tri])
with open(os.path.join(D, 'triage.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(hdr + ['triage']); w.writerows(out)
with open(os.path.join(D, 'candidatos.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(hdr)
    w.writerows(r[:-1] for r in out if r[-1] == 'candidato')
c = collections.Counter((r[5], r[-1]) for r in out)
for k, v in sorted(c.items()):
    print(k, v)
print('candidatos:', sum(1 for r in out if r[-1] == 'candidato'))
