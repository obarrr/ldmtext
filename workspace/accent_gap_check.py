"""Accents the print (per Tesseract) has but the transcription lacks, on á/é/ó/ú
(Tesseract misreads the plain i-dot as an accent, so í is skipped). Words aligned
1:1 whose accent-folded forms match. Output: workspace/word_gap/accent_tess.tsv
Usage: py workspace/accent_gap_check.py
"""
import os, sys, re, csv, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import three_way_ocr as tw
ROOT = tw.ROOT; rows = []
body = tw.load_body_pages()
for bp in range(1, 632):
    fp = bp + 22
    sp = os.path.join(ROOT, 'workspace', 'tess_1920', f'page_{fp:04d}.txt')
    gp = os.path.join(ROOT, 'google_text_1920', f'page_{fp:04d}.txt')
    if bp not in body or not os.path.exists(sp): continue
    T = tw.tokens(re.sub(r'\[\d+\]', '', '\n'.join(body[bp])))
    S = tw.tokens(tw.clean_ocr(open(sp, encoding='utf-8').read()))
    G = tw.tokens(tw.clean_ocr(open(gp, encoding='utf-8').read()))
    ms, mg = tw.align(T, S), tw.align(T, G)
    for i, t in enumerate(T):
        if i not in ms: continue
        s = S[ms[i]]
        if tw.key(s) != tw.key(t) or s == t or len(s) != len(t): continue
        extra = [c for a, c in zip(t, s) if a != c and c in 'áéóúÁÉÓÚ' and tw.strip_accents(c) == a]
        if not extra: continue
        g = G[mg[i]] if i in mg else ''
        ctx = ' '.join(T[max(0, i - 5):i]) + ' [[' + t + ' -> ' + s + ']] ' + ' '.join(T[i + 1:i + 5])
        rows.append([bp, t, s, 'Google=' + g, ctx])
with open(os.path.join(ROOT, 'workspace', 'word_gap', 'accent_tess.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['pag', 'transcr', 'tess', 'google', 'contexto']); w.writerows(rows)
from collections import Counter
print(Counter((r[1], r[2]) for r in rows).most_common(25)); print('total', len(rows))
