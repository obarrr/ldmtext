"""Item 4a: pick the accent-variant occurrences worth an image check.

Groups words by accent-stripped form (see item4_variants.py).  A form is
"real" if it is in pyspellchecker's Spanish list or occurs >= 2 times in
workspace/reference_corpora (Reina-Valera 1909 NT, full RV OCR, Quijote).
For every group with 2+ forms, each NON-majority form that is not real and
whose exact spelling is not already in errors in 1920.txt or permitted
words.txt is a candidate; all its occurrences are listed.  Groups where
every form is real (como/cómo, concluyo/concluyó, ...) are listed
separately as counts only.

Usage: py workspace/item4_candidates.py -> workspace/item4_candidates.txt
"""
import re, os, unicodedata
from collections import defaultdict, Counter
from spellchecker import SpellChecker

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")


def strip(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def norm(w):
    return strip(w.lower().replace('ñ', '\0')).replace('\0', 'ñ')


spell = set(SpellChecker(language='es').word_frequency.dictionary)
corp = Counter()
cdir = os.path.join(ROOT, 'workspace', 'reference_corpora')
for f in os.listdir(cdir):
    corp.update(w.lower() for w in WORD.findall(open(os.path.join(cdir, f), encoding='utf-8', errors='ignore').read()))
real = lambda w: w in spell or corp[w] >= 2

logtxt = open(os.path.join(ROOT, 'errors in 1920.txt'), encoding='utf-8').read().lower()
logged = set(WORD.findall(logtxt))
permitted = {l.strip().lower() for l in open(os.path.join(ROOT, 'permitted words.txt'), encoding='utf-8')}

occ = defaultdict(list)
page = None
for n, ln in enumerate(open(os.path.join(ROOT, 'librodm.txt'), encoding='utf-8'), 1):
    if ln.startswith('Notas'):
        break
    m = re.match(r'^Página (\S+)$', ln.strip())
    if m:
        page = m.group(1); continue
    for w in WORD.findall(re.sub(r'\[\d+\]', '', ln)):
        occ[(norm(w), w.lower())].append(f'body p.{page} l.{n}: {ln.rstrip()[:100]}')
fpage = {}
for n, ln in enumerate(open(os.path.join(ROOT, 'librodm_foot.txt'), encoding='utf-8'), 1):
    for w in WORD.findall(ln):
        occ[(norm(w), w.lower())].append(f'foot l.{n}: {ln.rstrip()[:100]}')

groups = defaultdict(dict)
for (k, f), lst in occ.items():
    groups[k][f] = lst
cands, skipped_logged, both_real = [], [], []
for k in sorted(groups):
    forms = groups[k]
    if len(forms) < 2:
        continue
    ranked = sorted(forms.items(), key=lambda kv: -len(kv[1]))
    head = ', '.join(f'{f} {len(v)}' for f, v in ranked)
    flagged = False
    for f, v in ranked[1:]:
        if real(f):
            continue
        if f in logged or f in permitted:
            skipped_logged.append(f'{f} ({len(v)}) [{head}]')
            continue
        flagged = True
        cands.append(f'## {f} ({len(v)}) -- group: {head}')
        cands += ['   ' + x for x in v]
    if not flagged and all(real(f) for f in forms):
        both_real.append(head)

with open(os.path.join(ROOT, 'workspace', 'item4_candidates.txt'), 'w', encoding='utf-8', newline='\n') as o:
    o.write(f'# CANDIDATES (minority form not a known word, not logged/permitted): {sum(1 for c in cands if c.startswith("##"))}\n')
    o.write('\n'.join(cands) + '\n\n')
    o.write(f'# minority non-word already in log or permitted words: {len(skipped_logged)}\n' + '\n'.join(skipped_logged) + '\n\n')
    o.write(f'# all forms real words (not checked by frequency): {len(both_real)}\n' + '\n'.join(both_real) + '\n')
print(sum(1 for c in cands if c.startswith('##')), 'candidate forms,', len(skipped_logged), 'already logged,', len(both_real), 'all-real groups')
