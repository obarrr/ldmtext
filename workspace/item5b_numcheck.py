"""Item 5b: per-note check of citation numbers against the 1879 OCR.

For each 1920 Block 1 note, its citation digits (book names, words and
separators dropped; 3=8 and 5=6 folded, as the 1879 type defeats OCR there)
form one string.  The 1879 footnote OCR of the pages that chapter spans
(from chapter_map.csv, plus one page either side) is reduced the same way,
with roman book ordinals removed.  The note passes if its digit string
occurs there with at most one edit per 8 digits (minimum 1).  Notes with
fewer than 2 digits are skipped (nothing to compare).
Output: workspace/item5b_numcheck.txt
"""
import os, re, sys, csv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); os.chdir(ROOT)
import generate_block2 as g

MAPNAME = ['1 Nephi', '2 Nephi', 'Jacob', 'Enos', 'Jarom', 'Omni', 'Words of Mormon', 'Mosiah', 'Alma',
           'Helaman', '3 Nephi', '4 Nephi', 'Mormon', 'Ether', 'Moroni']
FOLD = str.maketrans('35', '86')
ROMAN_BEFORE_BOOK = re.compile(r'\b(?:[IVXivxlmnu1]{1,4})\s*\.\s*(?=[A-Z][a-z])')


def digits1920(text):
    text = re.sub(r'\b[IV]{1,3}\s+(?=[A-ZÁÉÍÓÚ])', ' ', text)        # roman book ordinals
    return ''.join(re.findall(r'\d', text)).translate(FOLD)


def digits1879(text):
    text = ROMAN_BEFORE_BOOK.sub(' ', text)
    return ''.join(re.findall(r'\d', text)).translate(FOLD)


def fuzzy_in(p, t, k):
    """True if p occurs in t with <= k edits (Sellers' approximate substring)."""
    m = len(p)
    prev = list(range(m + 1))
    best = prev[m]
    for ch in t:
        cur = [0]
        for i in range(1, m + 1):
            cur.append(min(prev[i] + 1, cur[i - 1] + 1, prev[i - 1] + (p[i - 1] != ch)))
        if cur[m] <= k:
            return True
        prev = cur
    return False


cmap = list(csv.DictReader(open('chapter_map.csv', encoding='utf-8')))
page_of = {(r['book'], int(r['chapter'])): int(r['page_1879']) for r in cmap}
ocr = {}
for p in range(9, 641):
    f = f'workspace/fn1879/page_{p:04d}.txt'
    if os.path.exists(f):
        ocr[p] = digits1879(open(f, encoding='utf-8', errors='replace').read())

index = g.FootIndex(g.FOOT_MASTER)
books = [h for _, _, h in index.book_section_tokens]
flag, checked, skipped = [], 0, 0
for seq, bid, chap, code, text in index.entries_in_order:
    d = digits1920(text)
    if len(d) < 2:
        skipped += 1; continue
    b = MAPNAME[bid]
    start = page_of.get((b, chap)) or page_of.get((b, max(1, chap - 1)))
    nxt = page_of.get((b, chap + 1)) or (start + 3 if start else None)
    if not start:
        skipped += 1; continue
    window = ''.join(ocr.get(p, '') for p in range(start - 1, nxt + 2))
    k = max(1, len(d) // 8)
    checked += 1
    if not fuzzy_in(d, window, k):
        flag.append(f'{books[bid]} {chap}{code} ({seq}) p.1879 {start}-{nxt}: {text[:130]}')
open('workspace/item5b_numcheck.txt', 'w', encoding='utf-8', newline='\n').write(
    f'# checked {checked}, skipped {skipped} (no digits / no page), flagged {len(flag)}\n' + '\n'.join(flag) + '\n')
print('checked', checked, 'skipped', skipped, 'flagged', len(flag))
