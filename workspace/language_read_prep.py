"""Prepare one batch of the full manual language read (skill `language-read`).

Prints the body text of librodm.txt verse by verse, starting at a chapter,
up to the chapter boundary where the batch passes --chars characters. Under
each verse it lists:
  [log]  rows of errores_1920_revision.xlsx at that verse (already logged:
         do not raise again), with the log line number
  [1886] 1886-1920 wording differences ("palabra" class) from
         workspace/c1886/diffs.tsv (1886 text is OCR: expect noise)
Footnote markers [NNNN] are removed; line-break hyphens are rejoined.
Verse 0 = the book/chapter preface text before verse 1.

Output: workspace/lr/batch_<Book>_<ch>.txt; prints the next start chapter.
Usage: py workspace/language_read_prep.py "1 Nefi" 1 [--chars 65000]
"""
import re, os, sys, csv, collections, unicodedata
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ['1 Nefi', '2 Nefi', 'Jacob', 'Enós', 'Jarom', 'Omni', 'Palabras de Mormón', 'Mosíah', 'Alma',
         'Helamán', 'III Nefi', 'IV Nefi', 'Mormón', 'Éther', 'Moroni']


def fold(s):
    s = unicodedata.normalize('NFD', s)
    return re.sub(r'[\W\d_]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn')).lower()


def load_verses():
    lines = open(os.path.join(ROOT, 'librodm.txt'), encoding='utf-8').read().split('\n')
    start, end = lines.index('Página 1'), lines.index('Notas')
    verses = collections.OrderedDict()   # (book, chap, verse) -> [page, text]
    page, b_i, book, chap, verse, first = 1, -1, '', 0, 0, True
    for ln in lines[start:end]:
        m = re.match(r'^Página (\d+)$', ln)
        if m:
            page = int(m.group(1)); continue
        if re.match(r'^[A-ZÁÉÍÓÚ ,.]*(LIBRO|PALABRAS)[A-ZÁÉÍÓÚ ,.]*$', ln):
            if first:
                first = False
            else:
                b_i += 1; book, chap, verse = ORDER[b_i], 1, 0
            continue
        m = re.match(r'^CAP[IÍ]?TULO\s+(\d+)', ln)
        if m:
            chap, verse = int(m.group(1)), 0; continue
        ln = re.sub(r'\[\d+\]', '', ln).strip()
        m = re.match(r'^(\d+)\.\s', ln)
        if m:
            verse = int(m.group(1)); ln = ln[m.end():]
        if not ln or not book:
            continue
        k = (book, chap, verse)
        if k not in verses:
            verses[k] = [page, '']
        t = verses[k][1]
        if t.endswith('-') and ln[:1].islower():
            verses[k][1] = t[:-1] + ln
        else:
            verses[k][1] = (t + ' ' + ln).strip()
    return verses


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    book, chap = args[0], int(args[1])
    limit = 65000
    if '--chars' in sys.argv:
        limit = int(sys.argv[sys.argv.index('--chars') + 1])
    verses = load_verses()
    chapters = list(dict.fromkeys((b, c) for b, c, v in verses))
    i0 = chapters.index((book, chap))
    batch, size = [], 0
    for bc in chapters[i0:]:
        n = sum(len(t) for (b, c, v), (p, t) in verses.items() if (b, c) == bc)
        if batch and size + n > limit:
            break
        batch.append(bc); size += n
    nxt = chapters[i0 + len(batch)] if i0 + len(batch) < len(chapters) else None

    logged = collections.defaultdict(list)
    ws = openpyxl.load_workbook(os.path.join(ROOT, 'errores_1920_revision.xlsx'), read_only=True)['Errores']
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[1] and isinstance(r[2], int):
            fam = f' [familia: {r[11]}]' if r[11] else ''
            logged[(r[1], r[2], r[3] if isinstance(r[3], int) else 0)].append(
                f'{r[7]} -> {r[8]} (fila {r[0] + 1}, log {r[14]}){fam}')
    d86 = collections.defaultdict(list)
    with open(os.path.join(ROOT, 'workspace', 'c1886', 'diffs.tsv'), encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            a, b = fold(r['1920']), fold(r['1886_ocr'])
            if a == b or (a, b) in (('o', '6'), ('y', 'v')) or re.fullmatch(r'\d+', b or 'x'):
                continue      # OCR noise: same letters once spaces/accents/punctuation folded
            if r['clase'] in ('palabra', 'bloque'):
                d86[(r['libro'], int(r['cap']), int(r['vers']))].append(f'1920 «{r["1920"]}» / 1886 «{r["1886_ocr"]}»')

    os.makedirs(os.path.join(ROOT, 'workspace', 'lr'), exist_ok=True)
    out_path = os.path.join(ROOT, 'workspace', 'lr', f'batch_{book.replace(" ", "_")}_{chap}.txt')
    with open(out_path, 'w', encoding='utf-8') as out:
        cur = None
        for (b, c, v), (p, t) in verses.items():
            if (b, c) not in batch:
                continue
            if (b, c) != cur:
                cur = (b, c); out.write(f'\n===== {b} {c} =====\n')
            out.write(f'{v}. (p.{p}) {t}\n')
            for x in logged.get((b, c, v), []):
                out.write(f'      [log]  {x}\n')
            for x in d86.get((b, c, v), []):
                out.write(f'      [1886] {x}\n')
    first, last = batch[0], batch[-1]
    print(f'batch: {first[0]} {first[1]} .. {last[0]} {last[1]} ({len(batch)} chapters, {size} chars)')
    print(f'file: {os.path.relpath(out_path, ROOT)}')
    print(f'next start: {nxt[0]} {nxt[1]}' if nxt else 'next start: (end of book)')


if __name__ == '__main__':
    main()
