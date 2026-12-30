"""Item 5a: audit Block 2 cross-references against Block 1.

Each Block 1 entry and its Block 2 entry are split at ";" into segments.
In a Block 1 segment, a cross-reference is "Véase|también <letters>[, Book
Chapter]" (any accent/case variant of Véase; chapter may be a roman "I").
The numbers in the paired Block 2 segment must be, in order, the notes
with those letters in that book and chapter (no book = the citing
chapter).  Reports
  BAD        a number that is not the cited letter in the cited chapter
  COUNT      the segment has a different number of letters and numbers
  NOPARSE    a segment the parser could not read (checked by hand)
  SEGMENTS   entries whose Block 1/Block 2 segment counts differ
Output: workspace/item5_xref.txt
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import generate_block2 as g

ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5}
KW = r'(?:[Vv][ée]a?s[eé]|[Tt]ambién(?: [Vv][ée]ase)?)'
REF1 = re.compile(KW + r'\s+(?P<letters>(?:\d*[a-z](?:\s*,?\s*(?:y\s+)?)?)+?)'
                  r'(?:,\s*(?P<book>[IV]*\s*[A-Za-zÁÉÍÓÚáéíóú][A-Za-zÁÉÍÓÚáéíóú ]*?)\s+(?P<chap>\d+|[IV]+)\b(?::[\d,\- ]+)?)?\s*\.?\s*$')
NUMS = re.compile(KW + r'\s+((?:\d+(?:\s*,?\s*(?:y\s+)?)?)+)')

index = g.FootIndex(g.FOOT_MASTER)
lines = open(g.MASTER, encoding='utf-8').read().split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('Notas')) + 1
block2, cur = {}, None
for l in lines[start:]:
    m = re.match(r'^(\d+): (.*)$', l)
    if m:
        cur = int(m.group(1)); block2[cur] = m.group(2)
    elif cur is not None and l.strip() and not g.is_header_line(l.strip()):
        block2[cur] += ' ' + l.strip()
books = {bid: hdr for bid, _, hdr in index.book_section_tokens}
key_of = {}
for seq, bid, chap, code, text in index.entries_in_order:
    key_of[seq] = (bid, chap, code)


def label(seq):
    bid, chap, code = key_of[seq]
    return f'{books[bid]} {chap}{"-" if len(code) > 1 and code[0].isdigit() else ""}{code} ({seq})'


out = {'BAD': [], 'COUNT': [], 'NOPARSE': [], 'SEGMENTS': []}
nchecked = 0
for seq, bid, chap, code, text in index.entries_in_order:
    b2 = block2[seq]
    s1 = [s.strip() for s in re.split(r';', text)]
    s2 = [s.strip() for s in re.split(r';', b2)]
    if not re.search(KW + r'\s+\d*[a-z]\b', text):
        continue
    if len(s1) != len(s2):
        out['SEGMENTS'].append(f'{label(seq)}\n   B1: {text}\n   B2: {b2}')
        continue
    for a, b in zip(s1, s2):
        # a segment may hold a sentence before the reference: keep the part from the keyword on
        mk = re.search(KW + r'\s+\d*[a-z](?:\b|,)', a)
        if not mk:
            continue
        frag = a[mk.start():]
        m = REF1.match(frag)
        if not m:
            out['NOPARSE'].append(f'{label(seq)}: "{frag}"  ||  B2: "{b}"'); continue
        letters = g.parse_letters(m.group('letters'))
        if m.group('book'):
            tb = index.find_book_id(m.group('book'))
            ch = m.group('chap'); ch = ROMAN.get(ch, None) if not ch.isdigit() else int(ch)
        else:
            tb, ch = bid, chap
        mn = NUMS.search(b)
        nums = [int(x) for x in re.findall(r'\d+', mn.group(1))] if mn else []
        if len(nums) != len(letters):
            out['COUNT'].append(f'{label(seq)}: B1 "{frag}" -> B2 "{b}"'); continue
        for L, n in zip(letters, nums):
            nchecked += 1
            want = index.by_book_chapter_code.get((tb, ch, L))
            if want != n:
                got = label(n) if n in key_of else f'{n} (no such note)'
                out['BAD'].append(f'{label(seq)}: "{frag}" -> B2 {n} = {got}; '
                                  f'expected {label(want) if want else "NO SUCH NOTE ("+str(L)+" in "+str(books.get(tb))+" "+str(ch)+")"}')
with open('workspace/item5_xref.txt', 'w', encoding='utf-8', newline='\n') as f:
    f.write(f'# letter->number pairs checked: {nchecked}\n\n')
    for k, v in out.items():
        f.write(f'# {k}: {len(v)}\n' + '\n'.join(v) + '\n\n')
print('checked', nchecked, {k: len(v) for k, v in out.items()})
