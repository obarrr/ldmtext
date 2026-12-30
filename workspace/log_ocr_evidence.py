"""Item 3 helper: OCR evidence for accent/punctuation entries in errors in 1920.txt.

For each single (non-FAMILIA) log entry of the form
    <Book> C:V <misprint> (<correction>) ...      or
    Footnote <Book> <key>, NNNN <misprint> (<correction>) ...
whose misprint and correction differ only by accents or punctuation, finds
the misprint in the transcription (inside that verse / footnote) and reports
how Google OCR and Tesseract read the same tokens (alignment reused from
three_way_ocr.py).  Verdicts:
    SUPPORT   both OCRs read the misprint exactly
    CONFLICT  at least one OCR reads the correction (the "fixed" form)
    OTHER     OCRs read something else / not aligned
    NOTFOUND  misprint not located in the transcription at that verse

Usage:  py workspace/log_ocr_evidence.py            -> workspace/log_ocr_evidence.txt
"""
import re, os, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from three_way_ocr import tokens, clean_ocr, align, load_foot, strip_accents, key, ROOT

OFFSET = 22
# body line where each book starts (book header lines in librodm.txt)
BOOK_STARTS = [(640, '1N'), (3167, '2N'), (6246, 'JAC'), (7173, 'ENO'), (7289, 'JAR'),
               (7368, 'OMN'), (7500, 'PDM'), (7591, 'MOS'), (10780, 'ALM'), (19445, 'HEL'),
               (21550, '3N'), (24518, '4N'), (24732, 'MRM'), (25729, 'ETH'), (27392, 'MRO')]
BOOK_RE = (r'(1 Nefi|I Nefi|2 Nefi|II Nefi|III Nefi|3 Nefi|IV Nefi|4 Nefi|Jacob|En[oó]s|Jarom|Omni|'
           r'Palabras de Morm[oó]n|Mos[ií]ah|Alma|Helam[aá]n|Morm[oó]n|[EÉ]ther|Moroni)')
BOOK_KEY = {'1 nefi': '1N', 'i nefi': '1N', '2 nefi': '2N', 'ii nefi': '2N', 'iii nefi': '3N',
            '3 nefi': '3N', 'iv nefi': '4N', '4 nefi': '4N', 'jacob': 'JAC', 'enos': 'ENO',
            'jarom': 'JAR', 'omni': 'OMN', 'palabras de mormon': 'PDM', 'mosiah': 'MOS',
            'alma': 'ALM', 'helaman': 'HEL', 'mormon': 'MRM', 'ether': 'ETH', 'moroni': 'MRO'}


def book_of_line(n):
    b = None
    for start, k in BOOK_STARTS:
        if n >= start:
            b = k
    return b


def load_pages():
    """page -> (tokens, labels); label = (book, chap, verse) for body, ('F', num) for footnotes."""
    lines = open(os.path.join(ROOT, 'librodm.txt'), encoding='utf-8').read().split('\n')
    foot = load_foot()
    pages, order = {}, []
    cur, chap, verse, prev_book = None, 0, 0, None
    toks, labs, nums = [], [], []

    def flush():
        if cur is None:
            return
        for n in nums:
            ft = tokens(foot.get(n, ''))
            toks.extend(ft); labs.extend([('F', n)] * len(ft))
        pages[cur] = (list(toks), list(labs))

    for i, ln in enumerate(lines, 1):
        if ln.startswith('Notas'):
            break
        m = re.match(r'^Página (\d+)$', ln)
        if m:
            flush()
            cur = int(m.group(1)); toks.clear(); labs.clear(); nums.clear()
            continue
        if cur is None:
            continue
        b = book_of_line(i)
        if b != prev_book:
            chap, verse, prev_book = 0, 0, b
        mc = re.match(r'^CAP\S*\s+(\d+)', ln)
        if mc:
            chap, verse = int(mc.group(1)), 0
        mv = re.match(r'^(\d+)\.?\s+\S', ln)
        if mv and not mc:
            verse = int(mv.group(1))
        nums.extend(int(n) for n in re.findall(r'\[(\d+)\]', ln))
        t = tokens(re.sub(r'\[\d+\]', '', ln))
        toks.extend(t); labs.extend([(b, chap, verse)] * len(t))
    flush()
    return pages


def is_accent_or_punct(M, C):
    if M == C:
        return None
    if len(M) == len(C) and all(key(a) == key(b) for a, b in zip(M, C)):
        return 'accent'
    words = lambda X: [key(t) for t in X if re.match(r'\w', t)]
    if words(M) == words(C):
        return 'punct'
    return None


def parse_log():
    out = []
    for n, ln in enumerate(open(os.path.join(ROOT, 'errors in 1920.txt'), encoding='utf-8'), 1):
        ln = ln.rstrip('\n')
        if ln.startswith('FAMILIA'):
            continue
        m = re.match(r'^Footnote ' + BOOK_RE + r' (\S+?),? (\d{1,4})[:,]? (.+?) \(([^()]+)\)', ln)
        if m:
            ref = ('F', int(m.group(3)))
            mis, cor = m.group(4), m.group(5)
        else:
            m = re.match(r'^' + BOOK_RE + r' (\d+):(\d+)(?:[-,]\d+)? (.+?) \(([^()]+)\)', ln)
            if not m:
                continue
            bk = BOOK_KEY[strip_accents(m.group(1)).lower()]
            ref = (bk, int(m.group(2)), int(m.group(3)))
            mis, cor = m.group(4), m.group(5)
        mis = re.sub(r'\s+\d+x$', '', mis).strip('"“”\' ')
        cor = cor.strip('"“”\' ')
        M, C = tokens(mis), tokens(cor)
        kind = is_accent_or_punct(M, C)
        if kind:
            out.append((n, ln, ref, M, C, kind))
    return out


def find(T, L, M, ref):
    """indices of M in T where every token's label matches ref (verse tolerance +-1)."""
    hits = []
    for i in range(len(T) - len(M) + 1):
        if T[i:i + len(M)] != M:
            continue
        lab = L[i]
        if ref[0] == 'F':
            ok = lab == ref
        else:
            ok = lab[0] == ref[0] and lab[1] == ref[1] and abs(lab[2] - ref[2]) <= 1
        if ok:
            hits.append(i)
    return hits


def main():
    pages = load_pages()
    cache = {}

    def ocr(bp):
        if bp not in cache:
            fp = bp + OFFSET
            T, L = pages[bp]
            G = tokens(clean_ocr(open(os.path.join(ROOT, 'google_text_1920', f'page_{fp:04d}.txt'), encoding='utf-8').read()))
            S = tokens(clean_ocr(open(os.path.join(ROOT, 'workspace', 'tess_1920', f'page_{fp:04d}.txt'), encoding='utf-8').read()))
            cache[bp] = (G, S, align(T, G), align(T, S))
        return cache[bp]

    res = {'SUPPORT': [], 'CONFLICT': [], 'OTHER': [], 'NOTFOUND': []}
    for n, ln, ref, M, C, kind in parse_log():
        found = None
        for bp, (T, L) in pages.items():
            h = find(T, L, M, ref)
            if h:
                found = (bp, h[0]); break
        if not found:
            res['NOTFOUND'].append(f'l.{n} [{kind}] {ln[:150]}')
            continue
        bp, i = found
        T, L = pages[bp]
        G, S, mg, ms = ocr(bp)
        span = range(i, i + len(M))
        g = [G[mg[j]] if j in mg else '?' for j in span]
        s = [S[ms[j]] if j in ms else '?' for j in span]
        if g == M and s == M:
            v = 'SUPPORT'
        elif g == C or s == C:
            v = 'CONFLICT'
        else:
            v = 'OTHER'
        ctx = ' '.join(T[max(0, i - 5):i]) + ' [' + ' '.join(M) + '] ' + ' '.join(T[i + len(M):i + len(M) + 5])
        res[v].append(f'l.{n} p.{bp} (file {bp + OFFSET}) [{kind}] logged {" ".join(M)!r} -> {" ".join(C)!r}; '
                      f'Google {" ".join(g)!r}; Tess {" ".join(s)!r}\n      {ctx}\n      {ln[:160]}')
    outp = os.path.join(ROOT, 'workspace', 'log_ocr_evidence.txt')
    with open(outp, 'w', encoding='utf-8', newline='\n') as f:
        for v in ('CONFLICT', 'OTHER', 'NOTFOUND', 'SUPPORT'):
            f.write(f'# {v}: {len(res[v])}\n')
            for r in res[v]:
                f.write(r + '\n')
            f.write('\n')
    print({k: len(v) for k, v in res.items()}, '->', outp)


if __name__ == '__main__':
    main()
