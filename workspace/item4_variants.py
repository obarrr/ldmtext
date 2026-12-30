"""Item 4a: words that occur in two (or more) spellings differing only by accents.

Scans the body of librodm.txt (front matter, headings, italic summaries and
verses) and librodm_foot.txt (Block 1).  Words are compared case-folded;
groups are keyed on the accent-stripped form.  For each group with more than
one accent form, prints every form with its count, and lists the locations
(book page, line) of the minority form(s).

Usage: py workspace/item4_variants.py [--max-minority N] > workspace/item4_variants.txt
"""
import re, os, sys, unicodedata
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")
maxmin = int(sys.argv[sys.argv.index('--max-minority') + 1]) if '--max-minority' in sys.argv else 10**9


def strip(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def norm(w):
    # ñ is a letter, not an accent: keep it distinct from n
    return strip(w.lower().replace('ñ', '\0')).replace('\0', 'ñ')


occ = defaultdict(list)          # (key, form) -> [(src, page, lineno, line)]
page = None
for n, ln in enumerate(open(os.path.join(ROOT, 'librodm.txt'), encoding='utf-8'), 1):
    if ln.startswith('Notas'):
        break
    m = re.match(r'^Página (\S+)$', ln.strip())
    if m:
        page = m.group(1); continue
    for w in WORD.findall(re.sub(r'\[\d+\]', '', ln)):
        occ[(norm(w), w.lower())].append(('body', page, n, ln.rstrip()))
for n, ln in enumerate(open(os.path.join(ROOT, 'librodm_foot.txt'), encoding='utf-8'), 1):
    for w in WORD.findall(ln):
        occ[(norm(w), w.lower())].append(('foot', None, n, ln.rstrip()))

groups = defaultdict(dict)
for (k, f), lst in occ.items():
    groups[k][f] = lst
out = []
for k in sorted(groups):
    forms = groups[k]
    if len(forms) < 2:
        continue
    ranked = sorted(forms.items(), key=lambda kv: -len(kv[1]))
    minority = sum(len(v) for _, v in ranked[1:])
    if minority > maxmin:
        continue
    out.append(f'## {k}: ' + ', '.join(f'{f} {len(v)}' for f, v in ranked))
    for f, v in ranked[1:]:
        for src, p, n, ln in v:
            out.append(f'   {f:<14} {src} p.{p} l.{n}: {ln[:110]}')
print('\n'.join(out))
print(f'\n{sum(1 for l in out if l.startswith("##"))} groups', file=sys.stderr)
