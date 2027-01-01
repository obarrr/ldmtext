"""Whole-book check for words MISSING from (or ADDED to) the transcription.

workspace/three_way_ocr.py aligned only 1:1 tokens, so insertions/deletions
were never flagged (found 2026-12-30: 1 Nefi 10:2 "tenido, y también" -- the
"y" is in the print and in Tesseract, but Google dropped it and so did the
transcription). This script reuses that script's tokenizer and cleaning and
reports, per body page (footnotes excluded):
  MISSING  Tesseract has 1-3 word(s) at a spot where the transcription has
           none (the transcription's neighbours on both sides match)
  EXTRA    the transcription has 1-3 word(s) that neither Tesseract nor
           Google has at that spot
For each hit it says whether Google agrees with Tesseract (strong) or with
the transcription. Output: workspace/word_gap/hits.tsv
With --punct: reports instead punctuation marks missing from the
transcription where BOTH Tesseract and Google have the same mark at that
spot (output workspace/word_gap/punct.tsv).
Usage: py workspace/word_gap_check.py [first_page last_page] [--punct]
"""
import os, sys, re, csv, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import three_way_ocr as tw

ROOT = tw.ROOT
OUT = os.path.join(ROOT, 'workspace', 'word_gap')
os.makedirs(OUT, exist_ok=True)


def realword(w):
    return re.search(r'[A-Za-zÁÉÍÓÚáéíóúÑñü]', w) is not None


def gaps(T, O):
    """Yield (kind, i_in_T, words) for 1-3 word insertions/deletions with equal neighbours."""
    sm = difflib.SequenceMatcher(None, [tw.key(t) for t in T], [tw.key(t) for t in O], autojunk=False)
    ops = sm.get_opcodes()
    for n, (tag, i1, i2, j1, j2) in enumerate(ops):
        if not (0 < n < len(ops) - 1 and ops[n - 1][0] == 'equal' and ops[n + 1][0] == 'equal'):
            continue
        if tag == 'insert' and 1 <= j2 - j1 <= 3:
            yield 'MISSING', i1, O[j1:j2]
        elif tag == 'delete' and 1 <= i2 - i1 <= 3:
            yield 'EXTRA', i1, T[i1:i2]


def main():
    body = tw.load_body_pages()
    PUNCT = '--punct' in sys.argv
    nums = [x for x in sys.argv[1:] if x.isdigit()]
    a = int(nums[0]) if len(nums) == 2 else 1
    b = int(nums[1]) if len(nums) == 2 else 631
    rows = []
    for bp in range(a, b + 1):
        fp = bp + tw.OFFSET
        gpath = os.path.join(ROOT, 'google_text_1920', f'page_{fp:04d}.txt')
        spath = os.path.join(ROOT, 'workspace', 'tess_1920', f'page_{fp:04d}.txt')
        if bp not in body or not os.path.exists(gpath) or not os.path.exists(spath):
            continue
        T = tw.tokens(re.sub(r'\[\d+\]', '', '\n'.join(body[bp])))
        G = tw.tokens(tw.clean_ocr(open(gpath, encoding='utf-8').read()))
        S = tw.tokens(tw.clean_ocr(open(spath, encoding='utf-8').read()))
        gset_missing = {(i, tuple(tw.key(w) for w in ws)) for k, i, ws in gaps(T, G) if k == 'MISSING'}
        g_extra = {i for k, i, ws in gaps(T, G) if k == 'EXTRA'}
        if PUNCT:
            for kind, i, ws in gaps(T, S):
                if kind == 'MISSING' and not any(realword(w) for w in ws) and \
                        (i, tuple(tw.key(w) for w in ws)) in gset_missing:
                    ctx = ' '.join(T[max(0, i - 7):i]) + ' [[' + ' '.join(ws) + ']] ' + ' '.join(T[i:i + 6])
                    rows.append([bp, 'MISSING', ' '.join(ws), 'Google también', ctx])
            continue
        for kind, i, ws in gaps(T, S):
            if not any(realword(w) for w in ws):
                continue
            ctx = ' '.join(T[max(0, i - 6):i]) + ' [[' + ' '.join(ws if kind == 'MISSING' else ws) + ']] ' + \
                  ' '.join(T[i + (0 if kind == 'MISSING' else len(ws)):][:6])
            if kind == 'MISSING':
                google = 'Google también' if (i, tuple(tw.key(w) for w in ws)) in gset_missing else 'Google no'
            else:
                google = 'Google tampoco' if i in g_extra else 'Google sí la tiene'
                if google == 'Google sí la tiene':
                    continue          # Google agrees with the transcription: Tesseract dropped it
            rows.append([bp, kind, ' '.join(ws), google, ctx])
    fname = 'punct.tsv' if PUNCT else 'hits.tsv'
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t')
        w.writerow(['pag', 'tipo', 'palabras', 'google', 'contexto'])
        w.writerows(rows)
    from collections import Counter
    print(Counter((r[1], r[3]) for r in rows))
    print('hits:', len(rows), '->', os.path.relpath(os.path.join(OUT, fname), ROOT))


if __name__ == '__main__':
    main()
