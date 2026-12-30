"""Item 5b step 2: compare 1920 Block 1 notes with the 1879 Pratt notes (OCR).

Both sides are reduced to a token stream per book:
  numbers   every digit group (chapter, verse, range ends), except the
            roman book ordinal OCR turns into digits before "Nep."
  see:X     a cross-reference target ("see b", "see 2f" / "Véase b", "2b")
Words, book names and punctuation are dropped.  The streams are aligned with
difflib per book; each 1920 note that has a token inside a non-equal block is
reported with the 1879 tokens opposite it and the raw 1879 OCR line.

Usage: py workspace/item5b_compare.py [OCRDIR ...]   (default workspace/fn1879)
       several OCR dirs = several OCR passes; a note is reported only if it
       disagrees with EVERY pass.
Output: workspace/item5b_diffs.txt
"""
import os, re, sys, csv, difflib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); os.chdir(ROOT)
import generate_block2 as g

dirs = sys.argv[1:] or ['workspace/fn1879']

# ---- 1920 notes, grouped by book (order of librodm_foot.txt) ----
index = g.FootIndex(g.FOOT_MASTER)
books = [hdr for _, _, hdr in index.book_section_tokens]
KEY = {}  # book_id -> chapter_map name
MAPNAME = ['1 Nephi', '2 Nephi', 'Jacob', 'Enos', 'Jarom', 'Omni', 'Words of Mormon', 'Mosiah', 'Alma',
           'Helaman', '3 Nephi', '4 Nephi', 'Mormon', 'Ether', 'Moroni']

SEE1920 = re.compile(r'\b(?:[Vv][ée]a?s[eé]|[Tt]ambién(?: [Vv][ée]ase)?)\s+((?:\d?[a-z](?:\s*,?\s*(?:y\s+)?)?)+)(?=[,.;\s]|$)')
SEE1879 = re.compile(r'\b[sS][eo][eo]\s+(\d?\s?[a-zA-Z¢é])(?=[,.;\s]|$)')


CONF = str.maketrans('35', '86')   # the 1879 type's 3/8 and 5/6 are indistinguishable to OCR
# italic-letter classes OCR confuses in the 1879 notes; b and d stay distinct
LCLASS = {}
for grp in ['hk', 'ijlz1', 'ceo¢é', 'gqy', 'nmu', 'ft', 'b6']:
    for ch in grp:
        LCLASS[ch] = grp[0]


def lnorm(code):
    return ''.join(LCLASS.get(ch, ch) if not ch.isdigit() or ch == '6' else ch for ch in code)


def nums(s):
    return [n.translate(CONF) for n in re.findall(r'\d+', s)]


def toks1920(text):
    out = []
    pos = 0
    for m in SEE1920.finditer(text):
        out += nums(text[pos:m.start()])
        for code in g.parse_letters(m.group(1)):
            out.append('see:' + lnorm(code.replace(' ', '')))
        pos = m.end()
    out += nums(text[pos:])
    return out


def toks1879(text):
    text = re.sub(r'\S{1,4}\s*(?=Nep\b)', ' ', text)      # roman ordinal before Nep., however OCR'd
    out, pos = [], 0
    for m in SEE1879.finditer(text):
        out += nums(text[pos:m.start()])
        c = m.group(1).replace(' ', '').replace('¢', 'c').replace('é', 'e').lower()
        out.append('see:' + lnorm(c))
        pos = m.end()
    out += nums(text[pos:])
    return out


notes = {}   # book_id -> [(seq, label, tokens)]
for seq, bid, chap, code, text in index.entries_in_order:
    notes.setdefault(bid, []).append((seq, f'{books[bid]} {chap}{code} ({seq})', toks1920(text), text))

# ---- 1879 pages per book ----
cmap = list(csv.DictReader(open('chapter_map.csv', encoding='utf-8')))
first = {}
for r in cmap:
    if r['chapter'] == '1' and r['book'] not in first:
        first[r['book']] = int(r['page_1879'])
order = [b for b in MAPNAME if b in first]
ranges = {}
for i, b in enumerate(order):
    end = first[order[i + 1]] if i + 1 < len(order) else 640
    ranges[b] = (first[b], end)


def ocr_stream(d, b):
    lo, hi = ranges[b]
    tks, raw = [], []
    for p in range(lo, hi + 1):
        f = os.path.join(d, f'page_{p:04d}.txt')
        if os.path.exists(f):
            t = open(f, encoding='utf-8', errors='replace').read()
            raw.append((p, t))
            for x in toks1879(t):
                tks.append((x, p))
    return tks, raw


report = []
total_flag = 0
for bid, lst in notes.items():
    bname = MAPNAME[bid] if bid < len(MAPNAME) else None
    if bname not in ranges:
        continue
    a, owner = [], []
    for seq, label, tk, text in lst:
        for x in tk:
            a.append(x); owner.append(seq)
    flagged_per_pass = []
    detail = {}
    for d in dirs:
        bt, raw = ocr_stream(d, bname)
        b = [x for x, _ in bt]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        fl = set()
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                continue
            seqs = set(owner[i1:i2]) if i2 > i1 else {owner[min(i1, len(owner) - 1)]}
            for s in seqs:
                fl.add(s)
                detail.setdefault(s, []).append(f'{d}: 1920 {a[i1:i2]} vs 1879 {b[j1:j2]} (p.{bt[j1][1] if j1 < len(bt) else "?"})')
        flagged_per_pass.append(fl)
    flagged = set.intersection(*flagged_per_pass) if flagged_per_pass else set()
    total_flag += len(flagged)
    report.append(f'## {books[bid]}: {len(lst)} notes, {len(flagged)} flagged')
    for seq, label, tk, text in lst:
        if seq in flagged:
            report.append(f'{label}: {text[:120]}')
            report += ['     ' + x for x in detail[seq][:4]]
open('workspace/item5b_diffs.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(report) + '\n')
print('flagged', total_flag)
