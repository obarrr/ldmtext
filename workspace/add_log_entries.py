"""Add single error entries to `errors in 1920.txt` and errores_1920_revision.xlsx
(used by the `language-read` skill). Entries come from a UTF-8 TSV file with the
columns:
  libro  cap  vers  pag1920  fuente1886  lectura1920  correcta  tipo  contexto1920  nota
`nota` is the 1886 reading plus verdict and notes, written as it should appear
after 'imprime ' (end it with '; '). `tipo` is one of the workbook's J values
(letra(s), tilde, palabra(s)/gramática, puntuación/espacio, otro).
Each entry goes into the log after the last same-book entry whose reference is
<= its own (continuation lines skipped), and into the workbook in book order;
column A renumbered, column O and Familias column A shifted, validations,
autofilter and Leyenda ranges extended. Back up both files and check for a
LibreOffice lock file BEFORE running with --write.
Usage: py workspace/add_log_entries.py <entries.tsv> <hallazgo> [--write]
  <hallazgo>: short Spanish phrase for how it was found, e.g.
  "en la lectura completa de lenguaje (workspace/language_read.md, lote 1)"
"""
import re, sys, csv, unicodedata, openpyxl, datetime
TODAY = datetime.date.today().isoformat()
from copy import copy

WRITE = '--write' in sys.argv
args = [a for a in sys.argv[1:] if a != '--write']
TSV, HOW = args[0], args[1]
LOG = 'errors in 1920.txt'
ORDER = ['1 Nefi', '2 Nefi', 'Jacob', 'Enós', 'Jarom', 'Omni', 'Palabras de Mormón', 'Mosíah', 'Alma', 'Helamán',
         'III Nefi', 'IV Nefi', 'Mormón', 'Éther', 'Moroni']
ALIAS = {'1 nefi': '1 Nefi', 'i nefi': '1 Nefi', '2 nefi': '2 Nefi', 'ii nefi': '2 Nefi', 'jacob': 'Jacob', 'enos': 'Enós',
         'jarom': 'Jarom', 'omni': 'Omni', 'palabras de mormon': 'Palabras de Mormón', 'mosiah': 'Mosíah', 'alma': 'Alma',
         'helaman': 'Helamán', 'iii nefi': 'III Nefi', '3 nefi': 'III Nefi', 'iv nefi': 'IV Nefi', '4 nefi': 'IV Nefi',
         'mormon': 'Mormón', 'ether': 'Éther', 'moroni': 'Moroni'}
def st(s): return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
REF = re.compile(r'^(1 Nefi|I Nefi|2 Nefi|II Nefi|III Nefi|3 Nefi|IV Nefi|4 Nefi|Jacob|En[oó]s|Jarom|Omni|Palabras de Morm[oó]n|'
                 r'Mos[ií]ah|Alma|Helam[aá]n|Morm[oó]n|[EÉ]ther|Moroni) (\d+)(?::(\d+))?')
key = lambda b, c, v: (ORDER.index(b), c or 0, v or 0)

S = []
with open(TSV, encoding='utf-8') as f:
    for r in csv.reader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
        if not r or r[0].startswith('#') or r[0] == 'libro':
            continue
        b, c, v, p20, src, mis, cor, typ, ctx, note = r
        S.append((b, int(c), int(v), int(p20), src, mis, cor, typ, ctx, note))

lines = open(LOG, 'rb').read().decode('utf-8').split('\n')
refs = []
for i, ln in enumerate(lines):
    m = REF.match(ln)
    if m and not ln.startswith('FAMILIA'):
        refs.append((i, key(ALIAS[st(m.group(1)).lower()], int(m.group(2)), int(m.group(3) or 0))))
new_log, texts = {}, []
for b, c, v, p20, src, mis, cor, typ, ctx, note in S:
    k = key(b, c, v)
    same = [(i, kk) for i, kk in refs if kk[0] == k[0]]
    before = [i for i, kk in same if kk <= k]
    if before:
        j = before[-1] + 1
        while j < len(lines) and not (REF.match(lines[j]) or re.match(r'^(Footnote|FAMILIA|Indice|Testimonios)', lines[j])):
            j += 1
        pos = j
    else:
        pos = same[0][0]
    text = (f'{b} {c}:{v} {mis} ({cor}) (1920 imprime "{ctx}", página {p20} (pages_1920/page_{p20 + 22:04d}.png), '
            f'confirmado en la imagen; 1886 en este lugar ({src}) imprime {note}'
            f'hallado {TODAY} {HOW} y registrado por decisión del editor; '
            f'-> _cleaned: "{cor}"; preservado como se imprime en librodm_transcribed)')
    new_log.setdefault(pos, []).append(text); texts.append(text)
    print(f'{b} {c}:{v} -> before old log line {pos + 1}: {lines[pos][:50]!r}')
out, old2new = [], {}
for i, ln in enumerate(lines):
    for t in new_log.get(i, []):
        out.append(t)
    old2new[i + 1] = len(out) + 1
    out.append(ln)
line_of = {t: out.index(t) + 1 for t in texts}
print('log lines', len(lines), '->', len(out))

wb = openpyxl.load_workbook('errores_1920_revision.xlsx')
ws = wb['Errores']; last = ws.max_row
data = [[c.value for c in ws[r]] for r in range(2, last + 1)]
for d in data:
    if isinstance(d[14], int):
        d[14] = old2new[d[14]]
BI = {b: i for i, b in enumerate(['Preliminares'] + ORDER)}
def rk(d):
    return (BI.get(d[1], 99), d[2] if isinstance(d[2], int) else 0, d[3] if isinstance(d[3], int) else 0)
for (b, c, v, p20, src, mis, cor, typ, ctx, note), t in zip(S, texts):
    k86 = note.split(' -- ')[0].split(' (')[0].strip().rstrip(';')
    n = [None, b, c, v, str(p20), 'texto', None, mis, cor, typ, f'{k86} en 1886', None,
         f'-> _cleaned: "{cor}"', None, line_of[t], None, None, None, None, None, t]
    pos = next((i for i, d in enumerate(data) if rk(d) > rk(n)), len(data))
    data.insert(pos, n)
    print(f'  row {pos + 2}: {b} {c}:{v} {mis}')
for i, d in enumerate(data):
    d[0] = i + 1
nlast = len(data) + 1
print('rows', last - 1, '->', len(data), '; last row', nlast)
if WRITE:
    tmpl = [copy(ws.cell(row=last, column=c)._style) for c in range(1, 22)]
    for r, d in enumerate(data, start=2):
        for c in range(1, 22):
            cell = ws.cell(row=r, column=c)
            cell.value = d[c - 1]          # explicit: ws.cell(value=None) would NOT clear a cell
            if r > last:
                cell._style = copy(tmpl[c - 1])
    for dv in ws.data_validations.dataValidation:
        col = str(dv.sqref)[0]
        dv.sqref = openpyxl.worksheet.cell_range.MultiCellRange(f'{col}2:{col}{nlast}')
    ws.auto_filter.ref = f'A1:U{nlast}'
    for row in wb['Leyenda'].iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and cell.value.startswith('=') and str(last) in cell.value:
                cell.value = cell.value.replace(str(last), str(nlast))
    wf = wb['Familias']
    for r in range(2, wf.max_row + 1):
        a = wf.cell(row=r, column=1).value
        if isinstance(a, int) and a in old2new and old2new[a] != a:
            wf.cell(row=r, column=1).value = old2new[a]
    wb.save('errores_1920_revision.xlsx')
    open(LOG, 'wb').write('\n'.join(out).encode('utf-8'))
    print('written')
