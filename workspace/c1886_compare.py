"""Collate the 1886 Libro de Mormón (embedded OCR text, workspace/text_1886/)
against librodm_transcribed.txt (1920), whole book, body text only.

Both texts are reduced to a character stream with all whitespace removed
(1886 OCR drops spaces constantly), verse numbers, chapter headings, page
markers and footnote markers stripped, 1886 line-break hyphens rejoined.
Alignment: unique 24-char anchors (case/accent-folded) chained by longest
increasing subsequence, then difflib between anchors. Every difference is
widened to whole 1920 words and classified:
  puntuacion  letters identical, only punctuation differs
  mayuscula   differs only in capitalisation
  tilde       differs only in accents
  letra       one 1920 word, edit distance <= 2 (spelling / OCR noise)
  palabra     anything else (wording)
Output: workspace/c1886/diffs.tsv and workspace/c1886/summary.txt
Usage: py workspace/c1886_compare.py
"""
import re, os, csv, difflib, unicodedata, bisect, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'workspace', 'c1886')
os.makedirs(OUT, exist_ok=True)

BOOKS = {'1 Nephi': '1 Nefi', '2 Nephi': '2 Nefi', 'Jacob': 'Jacob', 'Enos': 'Enós',
         'Jarom': 'Jarom', 'Omni': 'Omni', 'Words of Mormon': 'Palabras de Mormón',
         'Mosiah': 'Mosíah', 'Alma': 'Alma', 'Helaman': 'Helamán', '3 Nephi': 'III Nefi',
         '4 Nephi': 'IV Nefi', 'Mormon': 'Mormón', 'Ether': 'Éther', 'Moroni': 'Moroni'}


def fold(c):
    d = unicodedata.normalize('NFD', c)
    return (d[0] if d else c).lower()


# ---------------- 1920 ----------------
def load_1920():
    lines = open(os.path.join(ROOT, 'librodm_transcribed.txt'), encoding='utf-8').read().split('\n')
    start = lines.index('Página 1')
    end = lines.index('Notas')
    chars, loc = [], []          # loc per char: (book, chap, verse, page)
    words_txt = []               # original text with spaces, for display
    orig_idx = []                # nospace idx -> index into words_txt string
    text = []
    page, verse = 1, 0
    order = list(BOOKS.values())
    b_i, book, chap = -1, '', 0
    first_heading = True
    for ln in lines[start:end]:
        m = re.match(r'^Página (\d+)$', ln)
        if m:
            page = int(m.group(1)); continue
        if re.match(r'^[A-ZÁÉÍÓÚ ,.]*(LIBRO|PALABRAS)[A-ZÁÉÍÓÚ ,.]*$', ln):
            if first_heading:
                first_heading = False
            else:
                b_i += 1
                book, chap, verse = order[b_i], 1, 0
            continue
        m = re.match(r'^CAP[IÍ]?TULO\s+(\d+)', ln)
        if m:
            chap, verse = int(m.group(1)), 0
            continue
        ln = re.sub(r'\[\d+\]', '', ln)
        m = re.match(r'^(\d+)\.\s', ln)
        if m:
            verse = int(m.group(1)); ln = ln[m.end():]
        if not ln.strip():
            continue
        for c in ln + ' ':
            if c.isspace():
                text.append(' ')
                continue
            orig_idx.append(len(text))
            text.append(c)
            chars.append(c)
            loc.append((book, chap, verse, page))
    return ''.join(chars), loc, ''.join(text), orig_idx


# ---------------- 1886 ----------------
HDR = re.compile(r'^(\d{1,3}\s.*|.*\s\d{1,3}\.?)$')
VNUM = re.compile(r'^[0-9IlOoSs]{1,3}\s?\.\s*')


def load_1886():
    chars, page_of, text, orig_idx = [], [], [], []
    for p in range(19, 645):
        t = open(os.path.join(ROOT, 'workspace', 'text_1886', f'page_{p:04d}.txt'), encoding='utf-8').read()
        ls = t.split('\n')
        if ls and HDR.match(ls[0].strip()) and len(ls[0]) < 50 and ('CAP' in ls[0].upper() or re.search(r'[A-Z]{4}', ls[0])):
            ls = ls[1:]
        buf = []
        for ln in ls:
            s = ln.strip()
            if re.match(r'^CAP[IÍ1l]TULO', s, re.I):
                continue
            s = VNUM.sub('', s)
            if p == 644 and 'Amen' in s:
                s = s[:s.index('Amen') + 5]
                buf.append(s); break
            buf.append(s)
        # rejoin hyphenated breaks
        joined = ''
        for s in buf:
            if joined.endswith('-') and s[:1].islower():
                joined = joined[:-1] + s
            else:
                joined += ('\n' if joined else '') + s
        for c in joined + ' ':
            if c.isspace():
                text.append(' '); continue
            orig_idx.append(len(text))
            text.append(c); chars.append(c); page_of.append(p)
    return ''.join(chars), page_of, ''.join(text), orig_idx


# ---------------- alignment ----------------
def anchors(ka, kb, k=24):
    def uniq(s):
        cnt = collections.Counter(s[i:i + k] for i in range(len(s) - k + 1))
        return {s[i:i + k]: i for i in range(len(s) - k + 1) if cnt[s[i:i + k]] == 1}
    ua, ub = uniq(ka), uniq(kb)
    pairs = sorted((ua[g], ub[g]) for g in ua.keys() & ub.keys())
    # LIS on b
    tails, tails_i, prev = [], [], [-1] * len(pairs)
    for i, (_, b) in enumerate(pairs):
        j = bisect.bisect_left(tails, b)
        if j == len(tails):
            tails.append(b); tails_i.append(i)
        else:
            tails[j] = b; tails_i[j] = i
        prev[i] = tails_i[j - 1] if j else -1
    out, i = [], tails_i[-1] if tails_i else -1
    while i >= 0:
        out.append(pairs[i]); i = prev[i]
    return out[::-1]


def align(A, B):
    ka = ''.join(fold(c) for c in A)
    kb = ''.join(fold(c) for c in B)
    anc = anchors(ka, kb)
    # turn anchors into matched runs (diagonals)
    match = {}  # a index -> b index
    for a, b in anc:
        for t in range(24):
            match[a + t] = b + t
    # fill gaps with difflib on folded keys
    ma = sorted(match)
    runs = []
    pa, pb = 0, 0
    for a in ma + [len(A)]:
        b = match.get(a, len(B))
        if a > pa and b >= pb and (a - pa) < 20000 and (b - pb) < 20000:
            sm = difflib.SequenceMatcher(None, ka[pa:a], kb[pb:b], autojunk=False)
            for bl in sm.get_matching_blocks():
                for t in range(bl.size):
                    match.setdefault(pa + bl.a + t, pb + bl.b + t)
        if a < len(A):
            pa, pb = a + 1, b + 1
    return match


def main():
    A, locA, textA, oA = load_1920()
    B, pageB, textB, oB = load_1886()
    match = align(A, B)
    # a-index -> b-index for matched; diff positions = unmatched a chars, unmatched b chars,
    # or matched chars whose raw form differs
    ai = sorted(match)
    bset = set(match.values())
    bad_a = [False] * len(A)
    for i in range(len(A)):
        j = match.get(i)
        if j is None or A[i] != B[j]:
            bad_a[i] = True
    # b chars inserted between matched a chars -> mark the a char after
    bs = sorted(match.items())
    for (a1, b1), (a2, b2) in zip(bs, bs[1:]):
        if b2 > b1 + 1:
            if a2 == a1 + 1:  # pure insertion in 1886
                bad_a[a1] = True
                bad_a[a2] = True
    # word spans in textA
    starts = [m.start() for m in re.finditer(r'\S+', textA)]
    ends = [m.end() for m in re.finditer(r'\S+', textA)]
    # nospace idx -> word number
    word_of = []
    w = 0
    for i, oi in enumerate(oA):
        while ends[w] <= oi:
            w += 1
        word_of.append(w)
    word_first = {}
    for i, wn in enumerate(word_of):
        word_first.setdefault(wn, i)
    nwords = len(starts)
    bad_words = sorted({word_of[i] for i in range(len(A)) if bad_a[i]})
    # group adjacent bad words
    groups = []
    for wn in bad_words:
        if groups and wn <= groups[-1][1] + 1:
            groups[-1][1] = wn
        else:
            groups.append([wn, wn])

    def a_range(w1, w2):
        s = word_first[w1]
        e = word_first[w2 + 1] if w2 + 1 in word_first else len(A)
        return s, e

    def b_for(s, e):
        # last matched before s, first matched at/after e
        bs_ = None
        for i in range(s - 1, max(-1, s - 200), -1):
            if i in match and not bad_a[i]:
                bs_ = match[i] + 1; break
        be = None
        for i in range(e, min(len(A), e + 200)):
            if i in match and not bad_a[i]:
                be = match[i]; break
        if bs_ is None or be is None or be < bs_:
            return None
        return bs_, be

    rows = []
    for w1, w2 in groups:
        s, e = a_range(w1, w2)
        a_txt = textA[starts[w1]:ends[w2]]
        r = b_for(s, e)
        if r is None:
            b_txt, bpage = '?', ''
        else:
            bs_, be = r
            b_txt = textB[oB[bs_]:oB[be - 1] + 1] if be > bs_ else ''
            bpage = pageB[bs_] if bs_ < len(pageB) else ''
        an, bn = a_txt.replace(' ', ''), b_txt.replace(' ', '')
        def letters(x): return re.sub(r'[^\w]', '', x)
        if letters(an) == letters(bn):
            cls = 'puntuacion'
        elif letters(an).lower() == letters(bn).lower():
            cls = 'mayuscula'
        elif ''.join(fold(c) for c in letters(an)) == ''.join(fold(c) for c in letters(bn)):
            cls = 'tilde'
        elif len(an) > 60 or len(bn) > 60:
            cls = 'bloque'
        elif w1 == w2 and difflib.SequenceMatcher(None, letters(an), letters(bn)).ratio() >= 0.75:
            cls = 'letra'
        else:
            cls = 'palabra'
        book, chap, verse, page = locA[s]
        ctx = textA[max(0, starts[w1] - 40):ends[w2] + 40].replace('\t', ' ')
        rows.append([book, chap, verse, page, bpage, cls, a_txt, b_txt, ctx])
    with open(os.path.join(OUT, 'diffs.tsv'), 'w', encoding='utf-8', newline='') as f:
        wr = csv.writer(f, delimiter='\t')
        wr.writerow(['libro', 'cap', 'vers', 'pag1920', 'pag1886_png', 'clase', '1920', '1886_ocr', 'contexto_1920'])
        wr.writerows(rows)
    cnt = collections.Counter(r[5] for r in rows)
    with open(os.path.join(OUT, 'summary.txt'), 'w', encoding='utf-8') as f:
        f.write(f'1920 chars (no spaces): {len(A)}  1886 chars: {len(B)}  matched: {len(match)}\n')
        f.write(f'difference units: {len(rows)}\n')
        for k, v in cnt.most_common():
            f.write(f'  {k}: {v}\n')
        for k in ['tilde', 'letra', 'palabra', 'puntuacion', 'mayuscula']:
            pc = collections.Counter((r[6], r[7]) for r in rows if r[5] == k)
            f.write(f'\n== {k}: {len(pc)} distinct pairs; top 60\n')
            for (a, b), v in pc.most_common(60):
                f.write(f'  {v:5d}  {a!r} <- 1886 {b!r}\n')
    print(open(os.path.join(OUT, 'summary.txt'), encoding='utf-8').read()[:600])


if __name__ == '__main__':
    main()
