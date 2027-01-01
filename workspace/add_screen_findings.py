"""Add the 2026-12-30 findings of the automated language screening
(workspace/screen_report.md) to `errors in 1920.txt` and errores_1920_revision.xlsx:
12 new single entries, plus own entries for 6 instances that were only mentioned
inside other entries; corrects the "Alma 6:1" reference in the Alma 48:7 entry.
Usage: py workspace/add_screen_findings.py [--write]
"""
import re, sys, unicodedata, openpyxl
from copy import copy
WRITE = '--write' in sys.argv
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
TRANS = ('la transcripción tenía "tambien" (tilde omitida); corregida en librodm.txt 2026-12-30 para reflejar la imagen; '
         'librodm_transcribed.txt se recopiará al terminar esta revisión; ')
SH = 'ERROR COMPARTIDO CON 1886 (no exculpa: concordancia agramatical en toda época); '
PRE = ' (ortografía anterior a la reforma; la tilde que falta en 1920 es error de 1920); '
# (book, ch, v, page1920, 1886 source, 1920 reading, correct, type, 1920 context, 1886 reading + verdict/notes)
S = [
 ('1 Nefi', 9, 1, 17, 'pages_1886/page_0036.png, imagen', 'esta planchas', 'estas planchas', 'palabra(s)/gramática',
  'que no se han podido escribir sobre esta planchas.', '"escribir sobre esta planchas" -- ' + SH),
 ('2 Nefi', 18, 6, 97, 'pages_1886/page_0114.png, imagen', 'los aguas', 'las aguas', 'palabra(s)/gramática',
  'Por cuanto que este pueblo desecha los aguas de Siloé', '"desecha los aguas de Shiloah" -- ' + SH + 'Isaías 8:6 en Reina-Valera: "las aguas de Siloé"; '),
 ('Jarom', 1, 3, 155, 'pages_1886/page_0170.png, imagen', 'su oídos', 'sus oídos', 'palabra(s)/gramática',
  'la sordera de su oídos, y la ceguera de sus mentes', '"la sordera de su oidos" -- ' + SH),
 ('Mosíah', 2, 8, 164, 'pages_1886/page_0180.png, texto OCR', 'tambíen', 'también', 'tilde',
  'para que pudieran recibirlas tambíen.', '"tambien"' + PRE + 'tilde sobre la "i" en vez de la "e", como Mosiah 25:4 y Éther 1:37; ' + TRANS),
 ('Alma', 5, 47, 251, 'pages_1886/page_0266.png, texto OCR', 'tambíen', 'también', 'tilde',
  'que es tambíen por las manifestaciones del Espíritu', '"tambien"' + PRE + 'tilde sobre la "i" en vez de la "e", como Mosiah 25:4 y Éther 1:37; ' + TRANS),
 ('Alma', 11, 46, 270, 'pages_1886/page_0285.png, imagen', 'tambíen', 'también', 'tilde',
  'y Zeezrom empezó tambíen á temblar', '"Zeezrom empezó á temblar mucho más" (1886 redacta distinto, sin "también") -- ERROR EXCLUSIVO DE 1920; '
  'tilde sobre la "i" en vez de la "e", como Mosiah 25:4 y Éther 1:37; la transcripción ya era correcta; '),
 ('Alma', 11, 3, 267, 'pages_1886/page_0282.png, imagen', 'segun', 'según', 'tilde',
  'el Juez recibía por su sueldo segun su tiempo', '"segun el tiempo"' + PRE + '1920 cambia "el" por "su"; '),
 ('Alma', 12, 8, 271, 'pages_1886/page_0286.png, imagen', 'segun', 'según', 'tilde',
  'para sel juzgados segun fueren sus obras', '"segun fueren sus obras"' + PRE + 'el mismo versículo tiene "sel" (entrada Alma 12:8 para sel); '),
 ('Alma', 12, 23, 273, 'pages_1886/page_0288.png, texto OCR', 'digoos', 'dígoos', 'tilde',
  'Y ahora, he aquí, digoos, que si hubiese sido posible', '"dígoos" -- ERROR EXCLUSIVO DE 1920; misma forma que Mosiah 29:13 digoos; '),
 ('Alma', 23, 10, 308, 'pages_1886/page_0322.png, imagen', 'pais', 'país', 'tilde',
  'Y también el pueblo Lamanita del pais de Middoni', '"pais"' + PRE),
 ('Alma', 37, 47, 352, 'pages_1886/page_0367.png, texto OCR', 'sobrío', 'sobrio', 'tilde',
  'y declárales la palabra, y sé sobrío. Adiós, hijo mío.', '"sobrio" -- 1920 añade la tilde; "sobrio" es diptongo (DLE solo "sobrio"); '
  'la tilde marcaría un hiato so-brí-o; 1920 escribe "sobrío" las 2 veces que aparece la palabra (Alma 37:47 y 38:15): grafía coherente '
  'pero sin respaldo, registrada según la norma de registrarlo todo (el editor decide en _cleaned); '),
 ('Alma', 38, 15, 354, 'pages_1886/page_0368.png, texto OCR', 'sobrío', 'sobrio', 'tilde',
  'Sé sobrío. Adiós, hijo mío.', '"sobrio" -- véase Alma 37:47 sobrío; '),
 # instances already mentioned inside other entries, now with their own entry
 ('2 Nefi', 9, 40, 83, 'pages_1886/page_0100.png', 'mios', 'míos', 'tilde',
  'Oh, amados hermanos mios, escuchad mis palabras.', '"mios"' + PRE + 'ya descrito en la entrada de Moroni 7:27 mios, que lo daba sin fila propia; '),
 ('Mosíah', 28, 15, 230, 'pages_1886/page_0245.png', 'Séñor', 'Señor', 'tilde',
  'conservadas por mano del Séñor', '"Señor" -- ERROR EXCLUSIVO DE 1920; ya descrito en la entrada de Alma 13:16 Sénor, que lo daba sin fila propia; '),
 ('Alma', 4, 1, 245, 'pages_1886/page_0259.png', 'sucedío', 'sucedió', 'tilde',
  'Ahora sucedío que en el año sexto del gobierno de los Jueces', '"sucedió" -- ERROR EXCLUSIVO DE 1920; ya descrito en la entrada de Alma 48:7 sucedío '
  'bajo la referencia errónea "Alma 6:1" (corregida 2026-12-30), sin fila propia; '),
 ('Alma', 31, 11, 331, 'pages_1886/page_0344.png', 'Séñor', 'Señor', 'tilde',
  'habían pervertido las vías del Séñor', '"Señor" -- ERROR EXCLUSIVO DE 1920; ya descrito en la entrada de Alma 13:16 Sénor, que lo daba sin fila propia; '),
 ('III Nefi', 12, 24, 512, 'pages_1886/page_0526.png', 'corazon', 'corazón', 'tilde',
  'venid á mí con firme resolución del corazon', '"corazon"' + PRE + 'ya descrito en la entrada de Helamán 7:14 corazon, sin fila propia; '),
 ('III Nefi', 12, 28, 512, 'pages_1886/page_0527.png', 'corazon', 'corazón', 'tilde',
  'ha cometido ya adulterio en su corazon.', '"corazon"' + PRE + 'ya descrito en la entrada de Helamán 7:14 corazon, sin fila propia; '),
]
key = lambda b, c, v: (ORDER.index(b), c or 0, v or 0)

lines = open(LOG, 'rb').read().decode('utf-8').split('\n')
# fix the wrong reference in the Alma 48:7 entry
i48 = next(i for i, l in enumerate(lines) if l.startswith('Alma 48:7 sucedío'))
old48 = lines[i48]
assert old48.count('Alma 6:1 "Ahora sucedío') == 1
lines[i48] = old48.replace('Alma 6:1 "Ahora sucedío', 'Alma 4:1 [referencia corregida 2026-12-30; antes decía por error "Alma 6:1"; '
                           'ahora con entrada propia] "Ahora sucedío')
refs = []
for i, ln in enumerate(lines):
    m = REF.match(ln)
    if m and not ln.startswith('FAMILIA'):
        refs.append((i, key(ALIAS[st(m.group(1)).lower()], int(m.group(2)), int(m.group(3) or 0))))
new_log = {}
for s in S:
    b, c, v, p20, src, mis, cor, typ, ctx, r86 = s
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
            f'confirmado en la imagen; 1886 en este lugar ({src}) imprime {r86}'
            f'hallado 2026-12-30 en el cribado automático de lenguaje (workspace/screen_report.md) y registrado por decisión del editor; '
            f'-> _cleaned: "{cor}"; preservado como se imprime en librodm_transcribed)')
    new_log.setdefault(pos, []).append(text)
    print(f'{b} {c}:{v} -> before old line {pos + 1}: {lines[pos][:50]!r}')
out, old2new = [], {}
for i, ln in enumerate(lines):
    for t in new_log.get(i, []):
        out.append(t)
    old2new[i + 1] = len(out) + 1
    out.append(ln)
newline_of = {}
for i, ln in enumerate(out):
    for s in S:
        if ln.startswith(f'{s[0]} {s[1]}:{s[2]} {s[5]} (') and 'cribado automático' in ln:
            newline_of[(s[0], s[1], s[2])] = i + 1
assert len(newline_of) == len(S)
print('log lines', len(lines), '->', len(out))

wb = openpyxl.load_workbook('errores_1920_revision.xlsx')
ws = wb['Errores']
last = ws.max_row
data = [[c.value for c in ws[r]] for r in range(2, last + 1)]
for d in data:
    if isinstance(d[14], int):
        d[14] = old2new[d[14]]
    if d[20] == old48:
        d[20] = lines[i48]; print('U updated for', d[1], d[2], d[3])
new = []
for s in S:
    b, c, v, p20, src, mis, cor, typ, ctx, r86 = s
    ln = newline_of[(b, c, v)]
    k86 = r86.split(' -- ')[0].split(' (')[0]
    new.append([None, b, c, v, str(p20), 'texto', None, mis, cor, typ, f'{k86} en 1886', None,
                f'-> _cleaned: "{cor}"', None, ln, None, None, None, None, None, out[ln - 1]])
BI = {b: i for i, b in enumerate(['Preliminares'] + ORDER)}
def rk(d):
    return (BI.get(d[1], 99), d[2] if isinstance(d[2], int) else 0, d[3] if isinstance(d[3], int) else 0)
for n in new:
    k = rk(n)
    pos = next((i for i, d in enumerate(data) if rk(d) > k), len(data))
    data.insert(pos, n)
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
    wl = wb['Leyenda']
    for row in wl.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and cell.value.startswith('=') and str(last) in cell.value:
                cell.value = cell.value.replace(str(last), str(nlast))
    wf = wb['Familias']
    for r in range(2, wf.max_row + 1):
        a = wf.cell(row=r, column=1).value
        if isinstance(a, int) and a in old2new and old2new[a] != a:
            print('Familias', wf.cell(row=r, column=2).value, a, '->', old2new[a])
            wf.cell(row=r, column=1).value = old2new[a]
    wb.save('errores_1920_revision.xlsx')
    open(LOG, 'wb').write('\n'.join(out).encode('utf-8'))
    print('written')
