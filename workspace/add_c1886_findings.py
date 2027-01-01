"""Add the 2026-12-30 findings of the 1886-1920 collation to `errors in 1920.txt`
and errores_1920_revision.xlsx (18 single errors; existential-"haber" family:
22 new instances appended to the FAMILIA entry, plus workbook rows for every
verse of that family that had none). Usage: py workspace/add_c1886_findings.py [--write]
"""
import re, sys, csv, unicodedata, openpyxl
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

# (book, ch, v, page1920, png1886, 1920 reading, correct, type, 1920 context, 1886 reading)
S = [
 ('2 Nefi', 28, 6, 119, 135, 'mi preceptos', 'mi precepto', 'palabra(s)/gramática', 'He aquí, escuchad mi preceptos', 'escuchad mi precepto'),
 ('2 Nefi', 31, 19, 127, 143, 'y poder haber confiado', 'y por haber confiado', 'palabra(s)/gramática', 'una fe inmoble en Él, y poder haber confiado en los méritos', 'y por haber confiado'),
 ('Jacob', 1, 15, 131, 147, 'de segundo rey', 'del segundo rey', 'palabra(s)/gramática', 'bajo el reinado de segundo rey', 'bajo el reinado del segundo rey'),
 ('Jacob', 5, 68, 146, 161, 'la ramas', 'las ramas', 'palabra(s)/gramática', 'Y la ramas del árbol natural ingertaré', 'Y las ramas del árbol natural'),
 ('Omni', 1, 13, 157, 173, 'al través de desierto', 'al través del desierto', 'palabra(s)/gramática', 'llevados por el poder de su brazo al través de desierto', 'al traves del desierto'),
 ('Mosíah', 4, 11, 172, 188, 'humilidad', 'humildad', 'letra(s)', 'abismo de la humilidad', 'en el abismo de la humildad'),
 ('Mosíah', 9, 5, 184, 199, 'cuidad', 'ciudad', 'letra(s)', 'mis hombres á la cuidad para ver al rey', 'á la ciudad para ver al rey'),
 ('Mosíah', 20, 17, 209, 225, 'esta pueblo', 'este pueblo', 'palabra(s)/gramática', 'y no busques más á esta pueblo', 'no busques más á este pueblo'),
 ('Mosíah', 28, 12, 230, 245, 'acera', 'acerca', 'letra(s)', 'muy deseoso de saber acera de aquella gente', 'deseoso de saber acerca de aquella gente'),
 ('Alma', 3, 6, 243, 257, 'sobra', 'sobre', 'letra(s)', 'la marca puesta sobra sus padres', 'la marca puesta sobre sus padres'),
 ('Alma', 13, 18, 277, 292, 'practicado de fe', 'practicado la fe', 'palabra(s)/gramática', 'Mas Melquisedek habiendo practicado de fe ardientemente', 'habiendo practicado la fé ardientemente'),
 ('Alma', 13, 22, 278, 292, 'alegras', 'alegres', 'letra(s)', 'y Él suena estas alegras nuevas', 'Él suena estas alegres nuevas'),
 ('Alma', 13, 23, 278, 292, 'alegras', 'alegres', 'letra(s)', 'se nos han sido declaradas estas alegras nuevas', 'declaradas estas alegres nuevas'),
 ('Alma', 31, 38, 333, 348, 'á menos que no fueron absortas', 'á menos que no fueren absortas', 'palabra(s)/gramática', 'ninguna clase de aflicciones, á menos que no fueron absortas en el gozo de Cristo', 'á ménos que no fueren absortas'),
 ('Alma', 33, 18, 339, 353, 'acera', 'acerca', 'letra(s)', 'que hayan hablado acera del Hijo de Dios', 'hablado acerca del Hijo de Dios'),
 ('Alma', 34, 7, 340, 354, 'os has recordado', 'os ha recordado', 'palabra(s)/gramática', 'y también os has recordado á Moisés', 'y tambien os ha recordado á Moisés'),
 ('Alma', 42, 23, 363, 377, 'así en como', 'así es como', 'palabra(s)/gramática', 'y así en como son restaurados á su presencia', 'y así es como son restaurados'),
 ('Éther', 5, 4, 587, 601, 'demonstrado', 'demostrado', 'letra(s)', 'en la que será demonstrado el poder de Dios', 'demostrado el poder de Dios'),
]
# existential haber: (book, ch, v, page1920, 1920 form(s), singular, context, new_to_log)
F = [
 ('2 Nefi', 26, 3, 112, 'habrán', 'habrá', 'habrán señales', 0), ('2 Nefi', 28, 7, 119, 'habrán', 'habrá', 'y habrán muchos que dirán', 1),
 ('2 Nefi', 28, 8, 119, 'habrán', 'habrá', 'Y habrán también muchos que dirán', 1), ('2 Nefi', 28, 9, 119, 'habrán', 'habrá', 'muchos habrán que', 0),
 ('2 Nefi', 29, 1, 121, 'habrán', 'habrá', 'que habrán muchos en aquel día', 1), ('2 Nefi', 30, 3, 123, 'habrán', 'habrá', 'habrán muchos que crean', 1),
 ('Enós', 1, 22, 154, 'habían', 'había', 'Y habían muchos profetas entre nosotros', 1),
 ('Omni', 1, 27, 159, 'habían', 'había', 'porque habían muchos que deseaban poseer la tierra', 1),
 ('Palabras de Mormón', 1, 17, 161, 'habían', 'había', 'Y habían muchos Santos hombres', 0),
 ('Mosíah', 18, 21, 204, 'debían haber', 'debía haber', 'no debían haber contenciones', 1),
 ('Mosíah', 25, 3, 220, 'habían (2x)', 'había (2x)', 'Y no habían tantos del pueblo de Nefi ... como habían de los Lamanitas', 2),
 ('Mosíah', 25, 22, 222, 'habían', 'había', 'á pesar de que habían muchas iglesias', 1), ('Mosíah', 25, 23, 222, 'habían', 'había', 'las iglesias que habían', 0),
 ('Mosíah', 26, 1, 222, 'habían', 'había', 'que habían muchos de entre la mocedad', 1), ('Mosíah', 26, 9, 223, 'habían', 'había', 'habían muchos testigos en contra de ellos', 1),
 ('Alma', 1, 16, 237, 'habían', 'había', 'porque habían muchos que amaban las vanidades', 1), ('Alma', 4, 9, 245, 'habían', 'había', 'habían envidias', 0),
 ('Alma', 10, 13, 265, 'habían', 'había', 'algunos habían entre ellos', 0), ('Alma', 17, 15, 288, 'habían', 'había', 'y habían muchos de ellos que adoraban ídolos', 1),
 ('Alma', 19, 25, 297, 'habían', 'había', 'que habían muchos entre ellos que dijeron', 1), ('Alma', 19, 27, 297, 'habían', 'había', 'habían algunos que decían', 0),
 ('Alma', 19, 32, 297, 'habían', 'había', 'Mas habían muchos entre ellos que no quisieron oir', 1), ('Alma', 19, 35, 298, 'hubieron', 'hubo', 'que hubieron muchos que creyeron', 1),
 ('Alma', 22, 29, 306, 'habían', 'había', 'Y también habían muchos Lamanitas', 1), ('Alma', 24, 24, 312, 'habían', 'había', 'y habían muchos que se sentían adoloridos', 1),
 ('Alma', 45, 21, 373, 'habían habido', 'había habido', 'disensiones y disturbios que habían habido entre el pueblo', 1),
 ('Alma', 46, 35, 377, 'hubieron', 'hubo', 'muy pocos hubieron que', 0), ('Alma', 46, 39, 377, 'hubieron', 'hubo', 'que hubieron muchos que murieron creyendo', 1),
 ('Alma', 46, 40, 377, 'hubieron', 'hubo', 'hubieron algunos que murieron', 0), ('Alma', 46, 41, 378, 'hubieron', 'hubo', 'Mas hubieron muchos que murieron de vejez', 1),
 ('Alma', 50, 21, 389, 'habían', 'había', 'abominaciones que habían entre ellos', 0),
 ('Helamán', 5, 49, 448, 'habían', 'había', 'habían allí unas trescientas almas', 0), ('Helamán', 6, 11, 450, 'habían', 'había', 'habían también hábiles operarios', 0),
 ('Helamán', 8, 7, 456, 'habían', 'había', 'habían algunos que clamaban', 0), ('Helamán', 9, 39, 462, 'hubieron', 'hubo', 'hubieron algunos de los Nefitas', 0),
 ('Helamán', 9, 40, 462, 'habían', 'había', 'habían algunos entre el pueblo', 0), ('Helamán', 12, 25, 469, 'habrán', 'habrá', 'habrán algunos', 0),
 ('Helamán', 14, 23, 475, 'habrán (2x)', 'habrá (2x)', 'habrán grandes tempestades; y habrán muchas montañas', 0),
 ('III Nefi', 1, 24, 483, 'hubieron', 'hubo', 'no hubieron ningunas contenciones', 0), ('III Nefi', 6, 10, 495, 'hubieron', 'hubo', 'hubieron algunos que', 0),
 ('III Nefi', 6, 12, 495, 'habían', 'había', 'porque habían muchos que eran ignorantes', 0), ('III Nefi', 6, 23, 497, 'hubieron', 'hubo', 'Ahora hubieron muchos de los que habían testificado', 0),
 ('III Nefi', 8, 23, 502, 'habían', 'había', 'habían grandes lamentaciones', 0), ('III Nefi', 15, 2, 517, 'habían', 'había', 'habían algunos entre ellos', 0),
 ('III Nefi', 18, 13, 524, 'hayan', 'haya', 'todos los que hayan entre vosotros', 0), ('III Nefi', 20, 24, 531, 'hubieron', 'hubo', 'los profetas que hubieron desde Samuel', 0),
 ('IV Nefi', 1, 15, 551, 'habían', 'había', 'no habían contenciones', 0), ('IV Nefi', 1, 16, 551, 'habían', 'había', 'no habían envidias', 0),
 ('IV Nefi', 1, 17, 551, 'habían', 'había', 'no habían entre ellos ni ladrones', 0),
 ('Mormón', 8, 31, 571, 'habrán (3x)', 'habrá (3x)', 'habrán grandes corrupciones ... habrán asesinatos ... habrán muchos que dirán', 0),
 ('Éther', 9, 19, 596, 'habían', 'había', 'habían elefantes', 0),
]
assert len(F) == 51 and sum(f[7] for f in F) == 22, (len(F), sum(f[7] for f in F))
key = lambda b, c, v: (ORDER.index(b), c or 0, v or 0)

# ---------- log ----------
lines = open(LOG, 'rb').read().decode('utf-8').split('\n')
refs = []
for i, ln in enumerate(lines):
    m = REF.match(ln)
    if m and not ln.startswith("FAMILIA"):
        refs.append((i, key(ALIAS[st(m.group(1)).lower()], int(m.group(2)), int(m.group(3) or 0))))
new_log = {}  # insert before index -> list of lines
for s in S:
    b, c, v, p20, p86, mis, cor, typ, ctx, r86 = s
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
            f'confirmado en la imagen; 1886 en este lugar (pages_1886/page_{p86:04d}.png) imprime "{r86}" -- ERROR EXCLUSIVO DE 1920; '
            f'hallado 2026-12-30 en el cotejo completo 1886-1920 (workspace/c1886_report.md) y registrado por decisión del editor; '
            f'-> _cleaned: "{cor}"; preservado como se imprime en librodm_transcribed)')
    new_log.setdefault(pos, []).append(text)
    print(f'{b} {c}:{v} -> before log line {pos + 1}: {lines[pos][:60]!r}')
fi = next(i for i, l in enumerate(lines) if l.startswith('FAMILIA "haber" existencial'))
add = '; '.join(f'{b} {c}:{v} ("{ctx}", pág. {p})' for b, c, v, p, mis, sg, ctx, nw in F if nw)
lines[fi] = lines[fi].rstrip() + (' AMPLIACIÓN (2026-12-30, cotejo completo 1886-1920, workspace/c1886_report.md): 21 versículos '
    '(22 apariciones) que no estaban en la lista, cada uno confirmado en las imágenes de 1920 y de 1886 (1886 imprime el '
    'singular en todos): ' + add + '. Mosíah 18:21 es la perífrasis "debían haber" (1886 "no debía haber contenciones"); '
    'Alma 45:21 es "habían habido" (1886 "había habido"). NUEVO TOTAL: 74 en el cuerpo.')
out, old2new = [], {}
for i, ln in enumerate(lines):
    for t in new_log.get(i, []):
        out.append(t)
    old2new[i + 1] = len(out) + 1
    out.append(ln)
newline_of = {}
for i, ln in enumerate(out):
    for s in S:
        if ln.startswith(f'{s[0]} {s[1]}:{s[2]} {s[5]} ('):
            newline_of[(s[0], s[1], s[2], s[5])] = i + 1
print('log lines', len(lines), '->', len(out), '; family line', fi + 1, '->', old2new[fi + 1])

# ---------- workbook ----------
wb = openpyxl.load_workbook('errores_1920_revision.xlsx')
ws = wb['Errores']
last = ws.max_row
data = [[c.value for c in ws[r]] for r in range(2, last + 1)]
for d in data:
    if isinstance(d[14], int):
        d[14] = old2new[d[14]]
famM = next(d[12] for d in data if d[11] == '"haber" existencial en plural' and d[12])
have = {(d[1], d[2], d[3]) for d in data if d[11] == '"haber" existencial en plural'}
new = []
for s in S:
    b, c, v, p20, p86, mis, cor, typ, ctx, r86 = s
    new.append([None, b, c, v, str(p20), 'texto', None, mis, cor, typ, f'"{r86}" en 1886 (imagen cotejada)', None,
                f'-> _cleaned: "{cor}"', None, newline_of[(b, c, v, mis)], None, None, None, None, None,
                out[newline_of[(b, c, v, mis)] - 1]])
for b, c, v, p, mis, sg, ctx, nw in F:
    if (b, c, v) in have:
        continue
    new.append([None, b, c, v, str(p), 'texto', None, mis, sg, 'familia', f'1886 "{sg}" (cotejo 2026-12-30)',
                '"haber" existencial en plural', famM, None, old2new[fi + 1], None, None, None, None, None, None])
print('new rows', len(new))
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
            if isinstance(cell.value, str) and '2190' in cell.value and cell.value.startswith('='):
                cell.value = cell.value.replace('2190', str(nlast))
    wf = wb['Familias']
    for r in range(2, wf.max_row + 1):
        nm = wf.cell(row=r, column=2).value
        hit = [i + 1 for i, l in enumerate(out) if l.startswith('FAMILIA') and nm and (nm in l[:120])]
        if hit and wf.cell(row=r, column=1).value != hit[0]:
            print('Familias', nm, wf.cell(row=r, column=1).value, '->', hit[0])
            wf.cell(row=r, column=1, value=hit[0])
    for r in range(2, nlast + 1):
        nm = ws.cell(row=r, column=12).value
        if nm:
            pass
    wb.save('errores_1920_revision.xlsx')
    open(LOG, 'wb').write('\n'.join(out).encode('utf-8'))
    print('written; rows', len(data), 'last row', nlast)
