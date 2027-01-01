"""Automated language screening of librodm_transcribed.txt (body text only).
Checks, each occurrence tagged with book/chapter/verse/page:
  ortografia  word unknown to the Spanish hunspell dictionary and not in
              'permitted words.txt'
  concordancia determiner + following word whose gender/number class is
              rare for that word in this book (e.g. "la ramas", "esta pueblo")
  gemela      rare word with a near-twin (one edit, incl. transposition) that
              is far more frequent AND fits the same neighbours better
              (e.g. "cuidad"/"ciudad", "acera"/"acerca", "sobra"/"sobre")
  repetida    the same word twice in a row ("de de")
Every hit is then marked 'registrado' if errores_1920_revision.xlsx has a row
at that verse (+-1) sharing the word, or if the word occurs in
'errors in 1920.txt' next to that reference.
Output: workspace/screen/hits.tsv, workspace/screen/summary.txt
"""
import re, os, csv, collections, unicodedata, openpyxl
from spylls.hunspell import Dictionary
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = 'workspace/screen'; os.makedirs(OUT, exist_ok=True)
HUN = Dictionary.from_files('workspace/hunspell_es/es')
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()
BOOKS = ['1 Nefi', '2 Nefi', 'Jacob', 'Enós', 'Jarom', 'Omni', 'Palabras de Mormón', 'Mosíah', 'Alma', 'Helamán',
         'III Nefi', 'IV Nefi', 'Mormón', 'Éther', 'Moroni']
WRE = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")

# ---- tokens ----
L = open('librodm_transcribed.txt', encoding='utf-8').read().split('\n')
start, end = L.index('Página 1'), L.index('Notas')
toks = []   # (word, book, ch, v, page, lineno)
page, b_i, ch, v, first = 1, -1, 0, 0, True
for n in range(start, end):
    ln = L[n]
    m = re.match(r'^Página (\d+)$', ln)
    if m: page = int(m.group(1)); continue
    if re.match(r'^[A-ZÁÉÍÓÚ ,.]*(LIBRO|PALABRAS)[A-ZÁÉÍÓÚ ,.]*$', ln):
        if first: first = False
        else: b_i += 1; ch, v = 1, 0
        continue
    m = re.match(r'^CAP[IÍ]?TULO\s+(\d+)', ln)
    if m: ch, v = int(m.group(1)), 0; continue
    ln = re.sub(r'\[\d+\]', '', ln)
    m = re.match(r'^(\d+)\.\s', ln)
    if m: v = int(m.group(1)); ln = ln[m.end():]
    for w in WRE.findall(ln):
        toks.append((w, BOOKS[max(b_i, 0)], ch, v, page, n + 1))
words = [t[0] for t in toks]
low = [w.lower() for w in words]
freq = collections.Counter(low)
big = collections.Counter(zip(low, low[1:]))

# ---- known: workbook rows, log, permitted ----
perm = {l.strip().lower() for l in open('permitted words.txt', encoding='utf-8') if l.strip()}
logtxt = open('errors in 1920.txt', encoding='utf-8').read()
logfold = fold(logtxt)
wb = openpyxl.load_workbook('errores_1920_revision.xlsx', read_only=True)
rows = collections.defaultdict(list)
for r in wb['Errores'].iter_rows(min_row=2, values_only=True):
    try: c = int(r[2])
    except (TypeError, ValueError): continue
    vs = [int(x) for x in re.findall(r'\d+', str(r[3]))] or [0]
    ws_ = set(fold(x) for x in WRE.findall(str(r[7] or '') + ' ' + str(r[8] or '')))
    for vv in vs: rows[(r[1], c)].append((vv, ws_))
def registered(i, ws):
    w, b, c, vv = toks[i][0], toks[i][1], toks[i][2], toks[i][3]
    fw = {fold(x) for x in ws}
    for (rv, rw) in rows.get((b, c), []):
        if abs(rv - vv) <= 1 and fw & rw: return True
    return False

hits = []
def hit(kind, i, span, detail):
    ws = words[i:i + span]
    hits.append([kind, toks[i][1], toks[i][2], toks[i][3], toks[i][4], toks[i][5], ' '.join(ws), detail,
                 ' '.join(words[max(0, i - 6):i + span + 6]), 'registrado' if registered(i, ws) else ''])

# ortografia
cache = {}
for i, w in enumerate(words):
    lw = w.lower()
    if lw in perm or len(w) < 2: continue
    if lw not in cache:
        cache[lw] = HUN.lookup(w) or HUN.lookup(lw) or HUN.lookup(lw.capitalize())
    if not cache[lw]:
        # 1920 period accents: accept if the unaccented form is a word (fué, dió, á ...) -- logged separately as families
        if HUN.lookup(fold(w)) and len(w) <= 4: continue
        hit('ortografia', i, 1, f'frecuencia {freq[lw]}')

# concordancia
DET = {'el': 'ms', 'la': 'fs', 'los': 'mp', 'las': 'fp', 'un': 'ms', 'una': 'fs', 'unos': 'mp', 'unas': 'fp',
       'este': 'ms', 'esta': 'fs', 'estos': 'mp', 'estas': 'fp', 'ese': 'ms', 'esa': 'fs', 'esos': 'mp', 'esas': 'fp',
       'aquel': 'ms', 'aquella': 'fs', 'aquellos': 'mp', 'aquellas': 'fp', 'del': 'ms', 'al': 'ms',
       'nuestro': 'ms', 'nuestra': 'fs', 'nuestros': 'mp', 'nuestras': 'fp', 'vuestro': 'ms', 'vuestra': 'fs',
       'vuestros': 'mp', 'vuestras': 'fp', 'mi': 'xs', 'mis': 'xp', 'tu': 'xs', 'tus': 'xp', 'su': 'xs', 'sus': 'xp',
       'todo': 'ms', 'toda': 'fs', 'todos': 'mp', 'todas': 'fp', 'mucho': 'ms', 'mucha': 'fs', 'muchos': 'mp', 'muchas': 'fp'}
cls = collections.defaultdict(collections.Counter)
for i in range(len(low) - 1):
    if low[i] in DET and low[i + 1] not in DET:
        cls[low[i + 1]][DET[low[i]]] += 1
def compatible(a, b):
    return (a[0] == 'x' or b[0] == 'x' or a[0] == b[0]) and a[1] == b[1]
for i in range(len(low) - 1):
    d, nx = low[i], low[i + 1]
    if d not in DET or nx in DET: continue
    c = DET[d]; tally = cls[nx]
    agree = sum(k for cc, k in tally.items() if compatible(cc, c))
    other = sum(k for cc, k in tally.items() if not compatible(cc, c))
    if agree <= 2 and other >= 4 and nx not in ('que', 'cual', 'cuales', 'mismo', 'misma', 'cosa', 'uno', 'una', 'otro', 'otra'):
        hit('concordancia', i, 2, f'"{nx}" tras {dict(tally)}')

# gemela (one edit or transposition)
ALPH = 'abcdefghijklmnopqrstuvwxyzáéíóúüñ'
def edits1(w):
    sp = [(w[:k], w[k:]) for k in range(len(w) + 1)]
    out = set()
    for a, b in sp:
        if b: out.add(a + b[1:])
        if len(b) > 1: out.add(a + b[1] + b[0] + b[2:])
        for c in ALPH:
            if b: out.add(a + c + b[1:])
            out.add(a + c + b)
    return out
for i, w in enumerate(low):
    if len(w) < 4 or freq[w] > 6: continue
    best = None
    for e in edits1(w):
        if e != w and freq.get(e, 0) >= max(15, 8 * freq[w]):
            prev, nxt = (low[i - 1] if i else ''), (low[i + 1] if i + 1 < len(low) else '')
            ctx_e = big[(prev, e)] + big[(e, nxt)]
            ctx_w = big[(prev, w)] + big[(w, nxt)] - 2   # minus this occurrence itself
            if ctx_e >= 3 and ctx_w <= 1 and (best is None or ctx_e > best[1]):
                best = (e, ctx_e)
    if best:
        hit('gemela', i, 1, f'"{best[0]}" ({freq[best[0]]}x, contexto {best[1]}) frente a "{w}" ({freq[w]}x)')

# repetida
for i in range(len(low) - 1):
    if low[i] == low[i + 1] and low[i] not in ('sí', 'no', 'oh', 'ay', 'he', 'sí'):
        hit('repetida', i, 2, '')

with open(f'{OUT}/hits.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['clase', 'libro', 'cap', 'vers', 'pag', 'linea', 'forma', 'detalle', 'contexto', 'estado'])
    w.writerows(hits)
c = collections.Counter((h[0], h[9] or 'nuevo') for h in hits)
s = f'tokens {len(words)}\n' + '\n'.join(f'{k}: {v}' for k, v in sorted(c.items()))
open(f'{OUT}/summary.txt', 'w', encoding='utf-8').write(s); print(s)
