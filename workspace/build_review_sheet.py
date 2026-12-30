"""Build errores_1920_revision.xlsx: every logged 1920 error, one row per
instance, in book order (front matter, 1 Nefi ... Moroni), with input columns
for the 1946 edition and for the Gutenberg (_cleaned) and modern decisions.

Sources: errors in 1920.txt (single entries; FAMILIA entries expanded into
their instances -- exact lists from the text files for the footnote-word
families, references extracted from the entry text for the others) and
librodm.txt / librodm_foot.txt for page numbers.
Rerunning keeps nothing: if the workbook already holds input, copy it out
first (or extend this script to merge).

Usage: py workspace/build_review_sheet.py [out.xlsx]
"""
import os, re, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'workspace'))
import generate_block2 as g
from log_ocr_evidence import book_of_line
from review_family_rules import rule_for
from spylls.hunspell import Dictionary
HUN = Dictionary.from_files(os.path.join(ROOT, 'workspace', 'hunspell_es', 'es'))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
clean = lambda v: ILLEGAL_CHARACTERS_RE.sub('', v) if isinstance(v, str) else v

OUT = sys.argv[1] if len(sys.argv) > 1 else 'errores_1920_revision.xlsx'
ORDER = ['FM', '1N', '2N', 'JAC', 'ENO', 'JAR', 'OMN', 'PDM', 'MOS', 'ALM', 'HEL', '3N', '4N', 'MRM', 'ETH', 'MRO']
NAME = {'FM': 'Preliminares', '1N': '1 Nefi', '2N': '2 Nefi', 'JAC': 'Jacob', 'ENO': 'Enós', 'JAR': 'Jarom',
        'OMN': 'Omni', 'PDM': 'Palabras de Mormón', 'MOS': 'Mosíah', 'ALM': 'Alma', 'HEL': 'Helamán',
        '3N': 'III Nefi', '4N': 'IV Nefi', 'MRM': 'Mormón', 'ETH': 'Éther', 'MRO': 'Moroni'}
BOOK_RE = (r'(1 Nefi|I Nefi|2 Nefi|II Nefi|III Nefi|3 Nefi|IV Nefi|4 Nefi|Jacob|En[oó]s|Jarom|Omni|'
           r'Palabras de Morm[oó]n|Mos[ií]ah|Alma|Helam[aá]n|Morm[oó]n|[EÉ]ther|Moroni)')
BKEY = {'1 nefi': '1N', 'i nefi': '1N', '2 nefi': '2N', 'ii nefi': '2N', 'iii nefi': '3N', '3 nefi': '3N',
        'iv nefi': '4N', '4 nefi': '4N', 'jacob': 'JAC', 'enos': 'ENO', 'jarom': 'JAR', 'omni': 'OMN',
        'palabras de mormon': 'PDM', 'mosiah': 'MOS', 'alma': 'ALM', 'helaman': 'HEL', 'mormon': 'MRM',
        'ether': 'ETH', 'moroni': 'MRO'}
ROMAN = {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'v': 5, 'vi': 6, 'vii': 7, 'viii': 8, 'ix': 9, 'x': 10,
         'xi': 11, 'xii': 12, 'xiii': 13, 'xiv': 14}


def strip(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def bkey(s):
    return BKEY[strip(s).lower()]


# ---------- page lookup from librodm.txt ----------
L = open('librodm.txt', encoding='utf-8').read().split('\n')
end = next(i for i, l in enumerate(L) if l.startswith('Notas'))
verse_page, chap_page, note_page, note_where, verse_text = {}, {}, {}, {}, {}
page = None; chap = verse = 0; prev = None
for n in range(end):
    ln = L[n]
    m = re.match(r'^Página (\S+)$', ln.strip())
    if m:
        page = m.group(1); continue
    b = book_of_line(n + 1)
    if b != prev:
        chap = verse = 0; prev = b
    mc = re.match(r'^CAP\S*\s+(\d+)', ln)
    if mc:
        chap, verse = int(mc.group(1)), 0
        chap_page.setdefault((b, chap), page)
    mv = re.match(r'^(\d+)\.?\s+\S', ln)
    if mv and not mc:
        verse = int(mv.group(1))
    verse_page.setdefault((b, chap, verse), page)
    verse_text[(b, chap, verse)] = verse_text.get((b, chap, verse), '') + ' ' + re.sub(r'\[\d+\]', '', ln)
    for x in re.findall(r'\[(\d+)\]', ln):
        note_page[int(x)] = page; note_where[int(x)] = (b, chap, verse)

index = g.FootIndex(g.FOOT_MASTER)
FOOT_BOOKS = ['1N', '2N', 'JAC', 'ENO', 'JAR', 'OMN', 'PDM', 'MOS', 'ALM', 'HEL', '3N', '4N', 'MRM', 'ETH', 'MRO']
note_key = {}
for seq, bid, ch, code, text in index.entries_in_order:
    note_key[seq] = (FOOT_BOOKS[bid], ch, code, text)
code_to_seq = {(FOOT_BOOKS[bid], ch, code): seq for seq, bid, ch, code, _ in index.entries_in_order}

# ---------- read the log, joining continuation lines ----------
START = re.compile(r'^(FAMILIA|Footnotes?\b|Indice|Testimonios|Página del|Notas p|Nota |Errata|Las notas|'
                   + BOOK_RE + r'\s+(\d|\(encabezado|[a-záéíóú]))')
entries = []
for n, ln in enumerate(open('errors in 1920.txt', encoding='utf-8').read().split('\n'), 1):
    if not ln.strip():
        continue
    if START.match(ln) or not entries:
        entries.append([n, ln])
    else:
        entries[-1][1] += ' ' + ln.strip()


def snippet_1886(t):
    m = re.search(r'([^()]{0,45}\b1886\b[^().;]{0,50})', t)
    return re.sub(r'\s+', ' ', m.group(1)).strip(' ,;-—') if m else ''


def snippet_cleaned(t):
    m = re.search(r'((?:->|→)?\s*(?:en\s+)?(?:librodm_)?_?cleaned[^.;)]{0,140})', t, re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''


def split_mis_cor(rest):
    m = re.match(r'\s*(.*?)\s*\(([^()]*)\)', rest)
    if m and m.group(1):
        return m.group(1).strip('"“” '), m.group(2).strip('"“” ')
    return rest[:80].strip(), ''


def vstrip(w):
    return w.translate(str.maketrans('áéíóúÁÉÍÓÚ', 'aeiouAEIOU'))


def good_pair(t):
    m = re.search(r'([^\s(),:]+) \(([^()]{1,40})\)', t)
    if not m or re.search(r'\d{3,}|1886|1879|duplicada|sin letra|faltante|ACTUALIZ', m.group(0)):
        return None
    if m.group(1)[-1] in ':.,' or re.search(r'\d', m.group(1)) or re.search(r'\d', m.group(2)):
        return None
    return m


def kind(mis, cor):
    if not cor:
        return 'otro'
    a, b = mis.strip(), cor.strip()
    if strip(a).lower() == strip(b).lower() and a != b:
        return 'tilde'
    if re.sub(r'[^\w]', '', a) == re.sub(r'[^\w]', '', b):
        return 'puntuación/espacio'
    if len(a.split()) == len(b.split()):
        return 'letra(s)'
    return 'palabra(s)/gramática'


rows = []          # dicts
families = []


def add(**kw):
    kw.setdefault('note', ''); kw.setdefault('notekey', ''); kw.setdefault('family', '')
    kw.setdefault('auto', '')
    rows.append(kw)


last_pos = ('FM', 0, 0)
for n, t in entries:
    if t.startswith('Errata'):
        continue
    if t.startswith('FAMILIA'):
        name = re.match(r'FAMILIA\s+(.+?)\s+(?:--|—|\(|ENTRADA)', t)
        name = name.group(1) if name else t[8:60]
        families.append((n, name, t))
        continue
    # ----- front matter -----
    m = re.match(r'^(Indice página|Testimonios página|Página del título)\s+([ivxl]+)\s+(.*)$', t)
    if m:
        mis, cor = split_mis_cor(m.group(3))
        pg = m.group(2)
        add(book='FM', chap=ROMAN.get(pg, 0), verse=0, page=pg, where={'Indice página': 'índice', 'Testimonios página': 'testimonios', 'Página del título': 'portada'}[m.group(1)],
            mis=mis, cor=cor, entry=t, line=n)
        continue
    # ----- footnotes -----
    m = re.match(r'^Footnote\s+' + BOOK_RE + r'\s+(\d+)(?:-(\d*[a-z]+)|([a-z]+))(?:\s*,?\s*\(?(\d{1,4})\)?)?[:,]?\s*(.*)$', t)
    if m:
        b = bkey(m.group(1)); ch = int(m.group(2)); code = m.group(3) or m.group(4)
        seq = int(m.group(5)) if m.group(5) else code_to_seq.get((b, ch, code))
        mis, cor = split_mis_cor(m.group(6))
        w = note_where.get(seq, (b, ch, 0))
        add(book=b, chap=ch, verse=w[2], page=note_page.get(seq, chap_page.get((b, ch), '')), where='nota',
            note=seq or '', notekey=f'{ch}{"-" if len(code) > 1 and code[0].isdigit() else ""}{code}',
            mis=mis, cor=cor, entry=t, line=n)
        last_pos = (b, ch, w[2]); continue
    m = re.match(r'^' + BOOK_RE + r'\s+\(encabezado del libro\)\s*(.*)$', t)
    if m:
        b = bkey(m.group(1)); mis, cor = split_mis_cor(m.group(2))
        add(book=b, chap=0, verse=0, page=chap_page.get((b, 1), ''), where='título del libro', mis=mis, cor=cor, entry=t, line=n)
        last_pos = (b, 0, 0); continue
    m = re.match(r'^Footnote\s+(\d+)(?:-(\d*[a-z]+)|([a-z]+)),\s*(\d{1,4}):?\s*(.*)$', t)
    if m and int(m.group(4)) in note_key:
        seq = int(m.group(4)); b, ch, code, _ = note_key[seq]; mis, cor = split_mis_cor(m.group(5))
        w = note_where.get(seq, (b, ch, 0))
        add(book=b, chap=ch, verse=w[2], page=note_page.get(seq, ''), where='nota', note=seq,
            notekey=f'{ch}{"-" if len(code) > 1 and code[0].isdigit() else ""}{code}', mis=mis, cor=cor, entry=t, line=n)
        last_pos = (b, ch, w[2]); continue
    # ----- body verse / heading -----
    m = re.match(r'^' + BOOK_RE + r'\s+(\d+):(\d+)(?:[-,]\d+)?:?\s+(.*)$', t)
    if m:
        b = bkey(m.group(1)); ch = int(m.group(2)); v = int(m.group(3))
        mis, cor = split_mis_cor(m.group(4))
        add(book=b, chap=ch, verse=v, page=verse_page.get((b, ch, v), chap_page.get((b, ch), '')), where='texto',
            mis=mis, cor=cor, entry=t, line=n)
        last_pos = (b, ch, v); continue
    m = re.match(r'^' + BOOK_RE + r'\s+(\d+)\s*\((encabezado|nota)[^)]*\)\s*(.*)$', t)
    if m:
        b = bkey(m.group(1)); ch = int(m.group(2))
        mis, cor = split_mis_cor(m.group(4))
        add(book=b, chap=ch, verse=0, page=chap_page.get((b, ch), ''), where='encabezado' if m.group(3) == 'encabezado' else 'nota',
            mis=mis, cor=cor, entry=t, line=n)
        last_pos = (b, ch, 0); continue
    # ----- anything else: place by first reference found, else after the previous row -----
    m = re.search(BOOK_RE + r'\s+(\d+)(?::(\d+))?', t)
    if m:
        b = bkey(m.group(1)); ch = int(m.group(2)); v = int(m.group(3) or 0)
    elif t.startswith(('Helaman ', 'Helamán ')):
        b, ch, v = 'HEL', 0, 0
    else:
        b, ch, v = last_pos
    add(book=b, chap=ch, verse=v, page=verse_page.get((b, ch, v), chap_page.get((b, ch), '')),
        where='nota' if re.match(r'^(Footnotes?|Notas|Nota|Las notas)', t) else 'otro',
        mis=(mc2.group(1) if (mc2 := good_pair(t)) else t[:70]),
        cor=(mc2.group(2) if mc2 else ''), entry=t, line=n, auto='ubicación aproximada')
    last_pos = (b, ch, v)

# ---------- expand FAMILIA entries ----------
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")
foot_fams = {'Mosíah/Mosiah': r'Mosiah', 'Véase/Vease': r'[Vv]ease', 'Versículos/Versiculos': r'Versiculos?',
             'Éxodo/Exodo': r'Exodo'}
for n, name, t in families:
    pat = next((p for k, p in foot_fams.items() if name.startswith(k)), None)
    count = 0
    if pat:
        for seq, (b, ch, code, text) in note_key.items():
            for mm in re.finditer(r'(?<![\wáéíóú])(' + pat + r')(?![\wáéíóú])', text):
                w = note_where.get(seq, (b, ch, 0))
                add(book=b, chap=ch, verse=w[2], page=note_page.get(seq, ''), where='nota', note=seq,
                    notekey=f'{ch}{"-" if len(code) > 1 and code[0].isdigit() else ""}{code}', mis=mm.group(1),
                    cor={'Mosiah': 'Mosíah', 'Vease': 'Véase', 'vease': 'véase', 'Versiculo': 'Versículo',
                         'Versiculos': 'Versículos', 'Exodo': 'Éxodo'}.get(mm.group(1), ''),
                    entry=t, line=n, family=name)
                count += 1
        if name.startswith('Mosíah'):
            for i in range(end):
                if re.search(r'(?<![\wáéíóú])Mosiah(?![\wáéíóú])', L[i]) and not L[i].isupper():
                    b = book_of_line(i + 1)
                    add(book=b, chap=0, verse=0, page='', where='texto', mis='Mosiah', cor='Mosíah', entry=t, line=n,
                        family=name, auto=f'librodm.txt l.{i + 1}: ' + L[i][:60])
                    count += 1
    else:
        seen = set()
        for mm in re.finditer(BOOK_RE + r'\s+(\d+):(\d+)', t):
            b = bkey(mm.group(1)); ch = int(mm.group(2)); v = int(mm.group(3))
            if (b, ch, v) in seen:
                continue
            seen.add((b, ch, v))
            ctx = t[mm.end():mm.end() + 60]
            q = re.search(r'["“]([^"”]{1,40})["”]', ctx)
            rx, fix = rule_for(name)
            vt = re.sub(r'\s+', ' ', verse_text.get((b, ch, v), ''))
            found = []
            if rx:
                for f in re.findall(rx, vt):
                    if f not in found:
                        found.append(f)
            if not rx and name.startswith('acento agudo espurio'):
                vwords = re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", vt)
                qwords = re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", q.group(1)) if q else []
                qkeys = {vstrip(x).lower() for x in qwords}
                spur = []
                for w in vwords:
                    if re.search('[áéíóú]', w) and len(w) > 1 and w not in spur and (not qkeys or vstrip(w).lower() in qkeys):
                        if (not HUN.lookup(w) and HUN.lookup(vstrip(w))) or w in qwords:
                            spur.append(w)
                spur = [w for w in spur if w not in ('á', 'é', 'ó', 'ú', 'él', 'más', 'sí', 'aquí', 'también', 'Él')] or spur
                spur = [w for w in spur if not HUN.lookup(w)] or spur
                fixw = lambda w: w.replace('íe', 'ié') if 'íe' in w else vstrip(w)
                mis = ' / '.join(spur) if spur else (q.group(1) if q else f'({name})')
                cor = ' / '.join(fixw(w) for w in spur) if spur else '(ver la entrada de la familia)'
                aviso = '' if spur else 'forma no hallada en este versículo: verificar'
            elif not rx:
                mis = q.group(1) if q else f'({name})'
                cor = '(ver la entrada de la familia)'
                aviso = '' if q else 'sin forma citada: verificar'
            elif found:
                mis = ' / '.join(found)
                cor = ' / '.join(fix(f) for f in found) if fix else '(ver la entrada de la familia)'
                aviso = ''
            else:
                mis = q.group(1) if q else f'({name})'
                cor = '(ver la entrada de la familia)'
                aviso = 'forma no hallada en este versículo: quizá cita de comparación, no error -- verificar'
            add(book=b, chap=ch, verse=v, page=verse_page.get((b, ch, v), ''), where='texto',
                mis=mis, cor=cor, entry=t, line=n, family=name, auto=aviso)
            count += 1
    families[families.index((n, name, t))] = (n, name, t, count)

# ---------- sort ----------
def sortkey(r):
    return (ORDER.index(r['book']) if r['book'] in ORDER else 99, r['chap'] or 0, r['verse'] or 0,
            0 if r['where'] != 'nota' else 1, r['note'] or 0, r['line'])


rows.sort(key=sortkey)

# ---------- workbook ----------
wb = Workbook()
ws = wb.active; ws.title = 'Errores'
HEAD = ['#', 'Libro', 'Cap.', 'Vers.', 'Pág. 1920', 'Lugar', 'Nota (n.º / clave)', 'Lectura 1920', 'Forma correcta',
        'Tipo', '1886 (según el registro)', 'Familia', 'Propuesta _cleaned ya registrada', 'Aviso', 'Línea en el registro',
        '1946: ¿qué dice?', '1946: lectura / nota', 'Decisión Gutenberg 1920 (_cleaned)', 'Decisión versión moderna',
        'Comentarios', 'Entrada completa del registro']
INPUT_COLS = {16, 17, 18, 19, 20}
F = 'Arial'
hdr_fill = PatternFill('solid', start_color='1F3864'); in_fill = PatternFill('solid', start_color='FFF2CC')
thin = Side(style='thin', color='BFBFBF')
for c, h in enumerate(HEAD, 1):
    cell = ws.cell(row=1, column=c, value=h)
    cell.font = Font(name=F, bold=True, color='FFFFFF'); cell.fill = hdr_fill if c not in INPUT_COLS else PatternFill('solid', start_color='BF8F00')
    cell.alignment = Alignment(wrap_text=True, vertical='center')
for i, r in enumerate(rows, 1):
    vals = [i, NAME.get(r['book'], r['book']), (r['chap'] or '') if r['book'] != 'FM' else '', r['verse'] or '', r['page'] or '', r['where'],
            (f"{r['note']} ({r['notekey']})" if r['note'] else r['notekey']), r['mis'], r['cor'],
            kind(r['mis'], r['cor']) if not r['family'] else 'familia', snippet_1886(r['entry']), r['family'],
            snippet_cleaned(r['entry']), r['auto'], r['line'], '', '', '', '', '', r['entry'][:3000]]
    for c, v in enumerate(vals, 1):
        cell = ws.cell(row=i + 1, column=c, value=clean(v))
        cell.font = Font(name=F, size=10)
        cell.alignment = Alignment(wrap_text=False, vertical='top')
        cell.border = Border(bottom=thin)
        if c in INPUT_COLS:
            cell.fill = in_fill
widths = [6, 13, 6, 6, 8, 10, 12, 26, 24, 14, 26, 18, 30, 18, 9, 16, 26, 26, 22, 26, 80]
for c, w in enumerate(widths, 1):
    ws.column_dimensions[ws.cell(row=1, column=c).column_letter].width = w
ws.freeze_panes = 'H2'
for i in range(2, len(rows) + 2):
    ws.row_dimensions[i].height = 15
ws.auto_filter.ref = f'A1:{ws.cell(row=1, column=len(HEAD)).column_letter}{len(rows) + 1}'
ws.row_dimensions[1].height = 45
last = len(rows) + 1
dv1 = DataValidation(type='list', formula1='"igual que 1920,corregido,otro cambio,no encontrado,no se puede leer"', allow_blank=True)
dv2 = DataValidation(type='list', formula1='"corregir,mantener,pendiente,ver comentario"', allow_blank=True)
dv3 = DataValidation(type='list', formula1='"modernizar,mantener,pendiente,ver comentario"', allow_blank=True)
for dv, col in ((dv1, 'P'), (dv2, 'R'), (dv3, 'S')):
    dv.error = 'Elija de la lista o escriba en Comentarios'; dv.showErrorMessage = False
    ws.add_data_validation(dv); dv.add(f'{col}2:{col}{last}')

# Familias sheet
wf = wb.create_sheet('Familias')
for c, h in enumerate(['Línea en el registro', 'Familia', 'Filas en "Errores"', 'Decisión Gutenberg (toda la familia)',
                       'Decisión moderna (toda la familia)', 'Comentarios', 'Entrada completa'], 1):
    cell = wf.cell(row=1, column=c, value=h); cell.font = Font(name=F, bold=True, color='FFFFFF'); cell.fill = hdr_fill
    cell.alignment = Alignment(wrap_text=True)
for i, (n, name, t, cnt) in enumerate(families, 2):
    for c, v in enumerate([n, name, f'=COUNTIF(Errores!L:L,B{i})', '', '', '', t[:30000]], 1):
        cell = wf.cell(row=i, column=c, value=clean(v)); cell.font = Font(name=F, size=10)
        cell.alignment = Alignment(wrap_text=False, vertical='top')
        if c in (4, 5, 6):
            cell.fill = in_fill
for c, w in enumerate([10, 34, 10, 26, 26, 30, 120], 1):
    wf.column_dimensions[wf.cell(row=1, column=c).column_letter].width = w
wf.freeze_panes = 'C2'

# Leyenda sheet
wl = wb.create_sheet('Leyenda', 0)
txt = [
    ('Revisión de los errores de 1920 contra el Libro de Mormón de 1946', True),
    ('', False),
    ('Hoja "Errores": una fila por cada error registrado en "errors in 1920.txt", en el orden del libro '
     '(preliminares, 1 Nefi ... Moroni). Las entradas FAMILIA se desglosan en sus instancias (columna Familia).', False),
    ('Columnas que usted llena (fondo amarillo):', True),
    ('  P  1946: ¿qué dice?  -- lista: igual que 1920 / corregido / otro cambio / no encontrado / no se puede leer', False),
    ('  Q  1946: lectura / nota  -- lo que imprime 1946, si difiere, o cualquier observación', False),
    ('  R  Decisión Gutenberg 1920 (_cleaned)  -- lista: corregir / mantener / pendiente / ver comentario', False),
    ('  S  Decisión versión moderna  -- lista: modernizar / mantener / pendiente / ver comentario', False),
    ('  T  Comentarios  -- texto libre', False),
    ('Las listas son una ayuda: puede escribir otra cosa en cualquier celda amarilla.', False),
    ('', False),
    ('Ejemplo de una fila llenada (formato esperado):', True),
    ('  Alma 36:20 | Lectura 1920: "Biblía" | 1946: corregido | Lectura/nota: "Biblia" | Gutenberg: corregir | Moderna: modernizar | Comentarios: 1946 lo corrige', False),
    ('', False),
    ('Columna N "Aviso": "instancia extraída ... verificar" = fila generada a partir del texto de una FAMILIA; '
     'puede ser una cita de comparación y no un error -- basta con marcarla "no encontrado" o anotarlo. '
     '"ubicación aproximada" = la entrada no tiene referencia exacta.', False),
    ('Hoja "Familias": una fila por FAMILIA, para decidir la familia entera de una vez si se prefiere.', False),
    ('Columna "Propuesta _cleaned ya registrada": lo que el registro ya propone; no es una decisión.', False),
    ('', False),
    ('Avance', True),
]
for i, (s, b) in enumerate(txt, 1):
    c = wl.cell(row=i, column=1, value=s); c.font = Font(name=F, bold=b, size=12 if i == 1 else 10)
    c.alignment = Alignment(wrap_text=True, vertical='top')
r0 = len(txt) + 1
prog = [('Filas en total', f'=COUNTA(Errores!A2:A{last})'),
        ('Filas con lectura de 1946', f'=COUNTA(Errores!P2:P{last})'),
        ('  de ellas "corregido"', f'=COUNTIF(Errores!P2:P{last},"corregido")'),
        ('  de ellas "igual que 1920"', f'=COUNTIF(Errores!P2:P{last},"igual que 1920")'),
        ('Filas con decisión Gutenberg', f'=COUNTA(Errores!R2:R{last})'),
        ('Filas con decisión moderna', f'=COUNTA(Errores!S2:S{last})')]
for j, (a, f) in enumerate(prog):
    wl.cell(row=r0 + j, column=1, value=a).font = Font(name=F, size=10)
    wl.cell(row=r0 + j, column=2, value=f).font = Font(name=F, size=10, bold=True)
wl.column_dimensions['A'].width = 120; wl.column_dimensions['B'].width = 12
if '--merge' in sys.argv:
    from openpyxl import load_workbook as _lw
    old = _lw(sys.argv[sys.argv.index('--merge') + 1])
    o = old['Errores']; keep = {}
    for r in o.iter_rows(min_row=2, values_only=True):
        if r[0] is not None and any(x not in (None, '') for x in r[15:20]):
            keep[(r[14], r[1], r[2], r[3], r[6], r[7])] = r[15:20]
    hit = 0
    for i in range(2, len(rows) + 2):
        k = tuple(ws.cell(row=i, column=c).value for c in (15, 2, 3, 4, 7, 8))
        k = tuple(None if x == '' else x for x in k)
        if k in keep:
            for j, v in enumerate(keep[k]):
                ws.cell(row=i, column=16 + j, value=v)
            hit += 1
    of = old['Familias']; fk = {r[0]: r[3:6] for r in of.iter_rows(min_row=2, values_only=True) if r[0] and any(r[3:6])}
    for i in range(2, wf.max_row + 1):
        if wf.cell(row=i, column=1).value in fk:
            for j, v in enumerate(fk[wf.cell(row=i, column=1).value]):
                wf.cell(row=i, column=4 + j, value=v)
    print('merged', hit, 'of', len(keep), 'filled rows;', len(fk), 'family rows')
wb.calculation.fullCalcOnLoad = True
wb.save(OUT)
print(OUT, len(rows), 'rows,', len(families), 'families,', sum(1 for r in rows if r['auto']), 'flagged')
