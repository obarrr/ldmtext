"""Tesseract-only punctuation gaps: marks Tesseract reads that the transcription
lacks (Google not required to agree -- it drops colons and accents). Footnote
markers are kept in the transcription as a placeholder token so a superscript
misread as a mark aligns with its marker instead of looking like a gap.
Output: workspace/word_gap/punct_tess.tsv (page, mark, context, line top in the
Tesseract TSV for cropping). Usage: py workspace/punct_gap_review.py
"""
import os, sys, re, csv, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import three_way_ocr as tw

ROOT = tw.ROOT
def realword(w): return re.search(r'[A-Za-zÁÉÍÓÚáéíóúÑñü0-9]', w) is not None
rows = []
body = tw.load_body_pages()
for bp in range(1, 632):
    fp = bp + 22
    sp = os.path.join(ROOT, 'workspace', 'tess_1920', f'page_{fp:04d}.txt')
    if bp not in body or not os.path.exists(sp):
        continue
    T = tw.tokens(re.sub(r'\[\d+\]', ' zzfn ', '\n'.join(body[bp])))
    S = tw.tokens(tw.clean_ocr(open(sp, encoding='utf-8').read()))
    sm = difflib.SequenceMatcher(None, [tw.key(t) for t in T], [tw.key(t) for t in S], autojunk=False)
    ops = sm.get_opcodes()
    for n, (tag, i1, i2, j1, j2) in enumerate(ops):
        if tag != 'insert' or not (0 < n < len(ops) - 1) or ops[n-1][0] != 'equal' or ops[n+1][0] != 'equal':
            continue
        ws = S[j1:j2]
        if j2 - j1 > 2 or any(realword(w) for w in ws) or set(ws) <= {'-'}:
            continue
        if 'zzfn' in (T[i1 - 1], T[i1] if i1 < len(T) else ''):
            continue
        ctx = ' '.join(t for t in T[max(0, i1 - 6):i1] if t != 'zzfn') + ' [[' + ' '.join(ws) + ']] ' + \
              ' '.join(t for t in T[i1:i1 + 6] if t != 'zzfn')
        rows.append([bp, ' '.join(ws), ctx, ' '.join(S[max(0, j1 - 2):j2 + 2])])
with open(os.path.join(ROOT, 'workspace', 'word_gap', 'punct_tess.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['pag', 'marca', 'contexto', 'tess']); w.writerows(rows)
from collections import Counter
print(Counter(r[1] for r in rows).most_common(12)); print('total', len(rows))
