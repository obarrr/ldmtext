"""Item 5b: for each note flagged by item5b_numcheck.py, show the closest
1879 OCR passage (best approximate match of its digit string) and its page."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from item5b_numcheck import digits1920, ROMAN_BEFORE_BOOK, FOLD, page_of, MAPNAME, index, books

pages = {}
for p in range(9, 641):
    f = f'workspace/fn1879/page_{p:04d}.txt'
    if os.path.exists(f):
        raw = open(f, encoding='utf-8', errors='replace').read().replace('\n', ' ')
        t = ROMAN_BEFORE_BOOK.sub(lambda m: ' ' * len(m.group(0)), raw)
        pos = [i for i, c in enumerate(t) if c.isdigit()]
        pages[p] = (raw, ''.join(t[i] for i in pos).translate(FOLD), pos)


def best(pat, txt):
    m = len(pat); prev = list(range(m + 1)); bd, be = m, 0
    for j, ch in enumerate(txt):
        cur = [0]
        for i in range(1, m + 1):
            cur.append(min(prev[i] + 1, cur[i - 1] + 1, prev[i - 1] + (pat[i - 1] != ch)))
        if cur[m] < bd:
            bd, be = cur[m], j
        prev = cur
    return bd, be


flagged = {int(m.group(1)) for m in re.finditer(r'\((\d+)\) p\.1879', open('workspace/item5b_numcheck.txt', encoding='utf-8').read())}
out = []
for seq, bid, chap, code, text in index.entries_in_order:
    if seq not in flagged:
        continue
    d = digits1920(text); b = MAPNAME[bid]
    start = page_of.get((b, chap)) or page_of.get((b, max(1, chap - 1)))
    nxt = page_of.get((b, chap + 1)) or start + 3
    cands = []
    for p in range(start - 1, nxt + 2):
        if p in pages:
            bd, be = best(d, pages[p][1])
            cands.append((bd, p, be))
    bd, p, be = min(cands)
    raw, dg, pos = pages[p]
    s = pos[max(0, be - len(d) + 1)]; e = pos[be]
    snip = raw[max(0, s - 25):e + 15]
    out.append(f'{books[bid]} {chap}{code} ({seq}) [{bd} edits, 1879 p.{p}]\n   1920: {text[:150]}\n   1879: {snip}')
open('workspace/item5b_numshow.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out))
