"""Extract the embedded OCR text layer of 'Libro_de_Mormon 1886.pdf' into
workspace/text_1886/page_NNNN.txt (NNNN = PDF page = pages_1886 PNG number)."""
import pdfplumber, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(ROOT, 'workspace', 'text_1886')
os.makedirs(out, exist_ok=True)
with pdfplumber.open(os.path.join(ROOT, 'Libro_de_Mormon 1886.pdf')) as pdf:
    for i, pg in enumerate(pdf.pages, 1):
        t = pg.extract_text() or ''
        open(os.path.join(out, f'page_{i:04d}.txt'), 'w', encoding='utf-8').write(t)
print('done', i)
