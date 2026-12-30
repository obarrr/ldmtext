"""Item 5a part 2: does each resolved cross-reference land on a fitting note?

For every Block 2 "Véase N" (citing note C -> target note T) decide FIT if
  - T's text cites C's verse (same book, chapter, verse inside a listed
    verse or range), or C and T share any "Book ch:v" citation, or
  - the words just after C's and T's superscripts in the body share a
    content word (stem of >= 5 letters).
Everything else is listed for reading, with both notes and both anchors.
Output: workspace/item5_fit.txt
"""
import os, re, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'workspace'))
os.chdir(ROOT)
import generate_block2 as g
from log_ocr_evidence import book_of_line

NAMES = {'1N': 'I Nefi', '2N': 'II Nefi', 'JAC': 'Jacob', 'ENO': 'Enós', 'JAR': 'Jarom', 'OMN': 'Omni',
         'PDM': 'Palabras de Mormón', 'MOS': 'Mosíah', 'ALM': 'Alma', 'HEL': 'Helamán', '3N': 'III Nefi',
         '4N': 'IV Nefi', 'MRM': 'Mormón', 'ETH': 'Éther', 'MRO': 'Moroni'}


def k(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()


def bookkey(name):
    t = k(name).replace('.', '').strip()
    t = re.sub(r'^(1|i) nefi', 'i nefi', t); t = re.sub(r'^(2|ii) nefi', 'ii nefi', t)
    t = re.sub(r'^(3|iii) nefi', 'iii nefi', t); t = re.sub(r'^(4|iv) nefi', 'iv nefi', t)
    return t


CIT = re.compile(r'((?:I{1,3}V?|IV|[1-4])?\s*[A-ZÁÉÍÓÚ][a-záéíóú]+(?: de Morm[oó]n)?)\s+(\d+):([\d,\- ]+)')


def citations(text, ctx=None):
    """set of (bookkey, chap, verse) from 'Book ch:v,v-v; ch:v' chains;
    'Versículo(s) 5,8-9' counts as the note's own chapter (ctx)."""
    out = set(); book = None
    for seg in re.split(r';', text):
        seg = seg.strip()
        mv = re.match(r'^Vers[ií]c[uú]los?\s+([\d,\- ]+)', seg)
        if mv and ctx:
            for part in mv.group(1).replace(' ', '').split(','):
                if '-' in part:
                    a, b = part.split('-', 1)
                    if a.isdigit() and b.isdigit():
                        out.update((ctx[0], ctx[1], v) for v in range(int(a), int(b) + 1))
                elif part.isdigit():
                    out.add((ctx[0], ctx[1], int(part)))
            continue
        m = CIT.search(seg)
        if m:
            book = bookkey(m.group(1)); chap = int(m.group(2)); vs = m.group(3)
        else:
            m2 = re.match(r'^(\d+):([\d,\- ]+)', seg)
            if not (m2 and book):
                continue
            chap = int(m2.group(1)); vs = m2.group(2)
        for part in vs.replace(' ', '').split(','):
            if '-' in part:
                a, b = part.split('-', 1)
                if a.isdigit() and b.isdigit():
                    for v in range(int(a), int(b) + 1):
                        out.add((book, chap, v))
            elif part.isdigit():
                out.add((book, chap, int(part)))
    return out


# verse + following words of every superscript in the body
L = open(g.MASTER, encoding='utf-8').read().split('\n')
end = next(i for i, l in enumerate(L) if l.startswith('Notas'))
where, anchor = {}, {}
chap = verse = 0; prev = None
for n in range(end):
    ln = L[n]
    b = book_of_line(n + 1)
    if b != prev:
        chap = verse = 0; prev = b
    mc = re.match(r'^CAP\S*\s+(\d+)', ln)
    if mc:
        chap, verse = int(mc.group(1)), 0
    mv = re.match(r'^(\d+)\.?\s+\S', ln)
    if mv and not mc:
        verse = int(mv.group(1))
    for m in re.finditer(r'\[(\d+)\]', ln):
        s = int(m.group(1))
        where[s] = (bookkey(NAMES.get(b, '')), chap, verse)
        after = re.sub(r'\[\d+\]', '', ln[m.end():] + ' ' + (L[n + 1] if n + 1 < end else ''))
        anchor[s] = ' '.join(after.split()[:4])

index = g.FootIndex(g.FOOT_MASTER)
text1 = {seq: t for seq, _, _, _, t in index.entries_in_order}
start = end + 1
b2, cur = {}, None
for l in L[start:]:
    m = re.match(r'^(\d+): (.*)$', l)
    if m:
        cur = int(m.group(1)); b2[cur] = m.group(2)
    elif cur is not None and l.strip() and not g.is_header_line(l.strip()):
        b2[cur] += ' ' + l.strip()

STOP = {'sobre', 'entre', 'hacia', 'desde', 'hasta', 'según', 'porque', 'cuando', 'donde', 'aquel', 'aquellos',
        'estos', 'estas', 'todos', 'todas', 'había', 'habían', 'fueron', 'serán', 'vuestros', 'nuestros'}


def stems(s):
    return {k(w)[:5] for w in re.findall(r'[A-Za-zÁÉÍÓÚáéíóúñÑ]{5,}', s) if k(w) not in STOP}


fit, unfit = 0, []
for c, t2 in sorted(b2.items()):
    for m in re.finditer(r'(?:[Vv][ée]a?s[eé]|[Tt]ambién)\s+((?:\d+(?:\s*,?\s*(?:y\s+)?)?)+)', t2):
        for t in map(int, re.findall(r'\d+', m.group(1))):
            if t not in text1 or c not in where:
                continue
            ok = False
            tc = citations(text1[t], where.get(t)); cc = citations(text1[c], where.get(c))
            if where[c] in tc or where.get(t) in cc or (tc & cc):
                ok = True
            if stems(anchor.get(c, '')) & stems(anchor.get(t, '')):
                ok = True
            if ok:
                fit += 1
            else:
                unfit.append(f'{c} -> {t}\n   C {where[c]} "{anchor.get(c)}" | {text1[c][:110]}\n'
                             f'   T {where.get(t)} "{anchor.get(t)}" | {text1[t][:110]}')
open('workspace/item5_fit.txt', 'w', encoding='utf-8', newline='\n').write(
    f'# FIT {fit}; to read {len(unfit)}\n\n' + '\n'.join(unfit) + '\n')
print('fit', fit, 'to read', len(unfit))
