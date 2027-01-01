"""2026-12-30: log Alma 13:27 "no demoráis" (after log line 457, Alma 13:26) and
mark 14 of the 18 screening rows P "no informa". Usage: py workspace/add_alma13_27.py [--write]"""
import sys, openpyxl
from copy import copy
WRITE = '--write' in sys.argv
LOG = 'errors in 1920.txt'
lines = open(LOG, 'rb').read().decode('utf-8').split('\n')
assert lines[456].startswith('Alma 13:26 vienda') and lines[457].startswith('Alma 14:')
entry = ('Alma 13:27 no demoráis (no demoréis) (1920 imprime "deseo desde lo más íntimo de mi corazón ... que escuchéis mis palabras, '
         'y desechéis vuestros pecados, y no demoráis el día de vuestro arrepentimiento", página 278 (pages_1920/page_0300.png), '
         'confirmado en la imagen; indicativo donde hace falta subjuntivo: los tres verbos dependen de "deseo ... que" y los dos primeros '
         'están en subjuntivo; 1886 en este lugar (pages_1886/page_0293.png, imagen) imprime "y no pospongais el dia de vuestro '
         'arrepentimiento" (subjuntivo) -- ERROR EXCLUSIVO DE 1920: 1920 cambia el verbo y yerra el modo; la misma frase en Alma 34:33 '
         'sí dice "que no demoréis el día"; hallado 2026-12-30 al revisar "deferido" (Helamán 13:38) y registrado por decisión del '
         'editor; -> _cleaned: "no demoréis"; preservado como se imprime en librodm_transcribed)')
out = lines[:457] + [entry] + lines[457:]
NEWLINE = 458
shift = lambda n: n + 1 if n >= 458 else n
wb = openpyxl.load_workbook('errores_1920_revision.xlsx')
ws = wb['Errores']; last = ws.max_row
data = [[c.value for c in ws[r]] for r in range(2, last + 1)]
for d in data:
    if isinstance(d[14], int): d[14] = shift(d[14])
NI = {('Mosíah', 2, 8), ('Alma', 5, 47), ('Alma', 11, 46), ('Alma', 11, 3), ('Alma', 12, 8), ('Alma', 12, 23), ('Alma', 23, 10),
      ('Alma', 38, 15), ('2 Nefi', 9, 40), ('Mosíah', 28, 15), ('Alma', 4, 1), ('Alma', 31, 11), ('III Nefi', 12, 24), ('III Nefi', 12, 28)}
marked = 0
for d in data:
    if (d[1], d[2], d[3]) in NI and d[20] and 'cribado automático' in d[20]:
        assert d[15] is None
        d[15] = 'no informa'
        d[16] = ('no consultado: Alma 37:47 decide la grafía' if (d[1], d[2], d[3]) == ('Alma', 38, 15)
                 else 'no consultado: errata con una sola corrección posible')
        marked += 1
assert marked == 14, marked
row = [None, 'Alma', 13, 27, '278', 'texto', None, 'no demoráis', 'no demoréis', 'palabra(s)/gramática', '"no pospongais" en 1886', None,
       '-> _cleaned: "no demoréis"', None, NEWLINE, None, None, None, None, None, entry]
# insert after the last Alma 13 row with verse <= 27
idx = max(i for i, d in enumerate(data) if d[1] == 'Alma' and d[2] == 13 and isinstance(d[3], int) and d[3] <= 27)
data.insert(idx + 1, row)
for i, d in enumerate(data): d[0] = i + 1
nlast = len(data) + 1
print('inserted after', data[idx][1:4], data[idx][7], '; next', data[idx + 2][1:4], '; rows', len(data), 'last', nlast)
if WRITE:
    tmpl = [copy(ws.cell(row=last, column=c)._style) for c in range(1, 22)]
    for r, d in enumerate(data, start=2):
        for c in range(1, 22):
            cell = ws.cell(row=r, column=c); cell.value = d[c - 1]
            if r > last: cell._style = copy(tmpl[c - 1])
    for dv in ws.data_validations.dataValidation:
        col = str(dv.sqref)[0]
        dv.sqref = openpyxl.worksheet.cell_range.MultiCellRange(f'{col}2:{col}{nlast}')
    ws.auto_filter.ref = f'A1:U{nlast}'
    for rw in wb['Leyenda'].iter_rows():
        for cell in rw:
            if isinstance(cell.value, str) and cell.value.startswith('=') and str(last) in cell.value:
                cell.value = cell.value.replace(str(last), str(nlast))
    wf = wb['Familias']
    for r in range(2, wf.max_row + 1):
        a = wf.cell(row=r, column=1).value
        if isinstance(a, int) and shift(a) != a: wf.cell(row=r, column=1).value = shift(a)
    wb.save('errores_1920_revision.xlsx')
    open(LOG, 'wb').write('\n'.join(out).encode('utf-8'))
    print('written')
