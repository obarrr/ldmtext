"""2026-12-30: log Helamán 13:38 "deferido" (after log line 876) with the CORDE note,
and record the editor's 1946 readings for 5 rows. Usage: py workspace/add_helaman13_38.py [--write]"""
import sys, openpyxl
from copy import copy
WRITE = '--write' in sys.argv
LOG = 'errors in 1920.txt'
lines = open(LOG, 'rb').read().decode('utf-8').split('\n')
assert lines[875].startswith('Helamán 13:28 vuestro plata') and lines[876].startswith('Helamán 13:39')
entry = ('Helamán 13:38 deferido (diferido) (1920 imprime "vuestros días de probación pasaron; habéis deferido el día de vuestra '
         'salvación hasta aquél en que ya fué enteramente demasiado tarde", página 473 (pages_1920/page_0495.png), confirmado en la imagen; 1886 en este '
         'lugar (pages_1886/page_0488.png, imagen) imprime igualmente "habeis deferido el dia de vuestra salvacion" -- ERROR COMPARTIDO '
         'CON 1886; inglés "ye have procrastinated the day of your salvation"; "deferir" = adherirse al dictamen de otro / comunicar '
         'jurisdicción (DLE), no "aplazar", que es "diferir"; CORDE (consulta del editor, 2026-12-30): de 22 casos de "deferido" solo 2 '
         'significan "aplazar", ambos antiguos (Cortes de Valladolid 1523; Sandoval, Historia de Carlos V, c. 1604-1618), confusión de '
         'los dos verbos que también se da a la inversa ("diferido" por el "deferido" jurídico en escrituras notariales del s. XVII); '
         'ningún caso posterior a c. 1618 tiene ese sentido; 1920 traduce "procrastinate" con "demorar" en Alma 13:27, 34:33 y 34:35; '
         'registrado por decisión del editor; -> _cleaned: "diferido" (decisión del editor: la intención de los traductores de 1886 y '
         'del editor de 1920); preservado como se imprime en librodm_transcribed)')
out = lines[:876] + [entry] + lines[876:]
NEWLINE = 877
shift = lambda n: n + 1 if n >= 877 else n
wb = openpyxl.load_workbook('errores_1920_revision.xlsx')
ws = wb['Errores']; last = ws.max_row
data = [[c.value for c in ws[r]] for r in range(2, last + 1)]
for d in data:
    if isinstance(d[14], int): d[14] = shift(d[14])
R46 = {('1 Nefi', 9, 1, 'esta planchas'): 'sobre estas planchas', ('2 Nefi', 18, 6, 'los aguas'): 'las aguas',
       ('Jarom', 1, 3, 'su oídos'): 'y la sordera de sus oídos', ('Alma', 13, 27, 'no demoráis'): 'y no demoréis el día',
       ('Alma', 37, 47, 'sobrío'): 'y sé sobrio'}
n = 0
for d in data:
    k = (d[1], d[2], d[3], d[7])
    if k in R46 and d[15] is None:
        d[15] = 'corregido'; d[16] = R46[k]; n += 1
assert n == 5, n
row = [None, 'Helamán', 13, 38, '473', 'texto', None, 'deferido', 'diferido', 'palabra(s)/gramática', '"deferido" en 1886 (imagen cotejada)',
       None, '-> _cleaned: "diferido"', None, NEWLINE, None, None, 'corregir', None,
       'editor 2026-12-30: corregir con "diferido" (intención de los traductores de 1886 y del editor de 1920); CORDE: "deferido" = '
       '"aplazar" solo en 1523 y c. 1610', entry]
idx = max(i for i, d in enumerate(data) if d[1] == 'Helamán' and d[2] == 13 and isinstance(d[3], int) and d[3] <= 38)
data.insert(idx + 1, row)
for i, d in enumerate(data): d[0] = i + 1
nlast = len(data) + 1
print('after', data[idx][1:4], data[idx][7], '; next', data[idx + 2][1:4], data[idx + 2][7], '; row', idx + 3, '; rows', len(data))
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
