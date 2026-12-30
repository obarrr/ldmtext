"""Three-way OCR check: transcription vs Google OCR vs Tesseract.

For each book page, aligns the transcription (body + that page's Block 1
footnotes) with google_text_1920/ and workspace/tess_1920/, token by
token, and reports every token where Google and Tesseract AGREE with each
other but DIFFER from the transcription ("two of three against us").

Usage:  py workspace/three_way_ocr.py FIRST_BOOK_PAGE LAST_BOOK_PAGE [--all-diffs]
Output: workspace/three_way_<first>-<last>.txt
"""
import re, sys, os, difflib, unicodedata

OFFSET = 22  # file_page = book_page + 22
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORD = r"[0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+"
TOK = re.compile(WORD + r"|[.,;:¿?¡!()\-]")


def strip_accents(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def key(t):
    return strip_accents(t).lower()


def clean_ocr(text):
    text = re.sub(r'-\s*\n\s*(?=\w)', '', text)          # rejoin line-break hyphens
    text = text.replace('—', ' -- ').replace('–', '-')
    return text


def tokens(text):
    return TOK.findall(text)


def load_body_pages():
    lines = open(os.path.join(ROOT, 'librodm.txt'), encoding='utf-8').read().split('\n')
    pages, cur, buf = {}, None, []
    for ln in lines:
        if ln.startswith('Notas'):
            break
        m = re.match(r'^Página (\d+|[ivxl]+)$', ln)
        if m:
            if cur is not None:
                pages[cur] = buf
            g = m.group(1)
            cur, buf = (int(g) if g.isdigit() else 'fm:' + g), []
            continue
        if cur is not None:
            buf.append(ln)
    if cur is not None:
        pages[cur] = buf
    return pages


def load_foot():
    """Map footnote number -> Block 1 text (entry plus continuation lines)."""
    out, cur = {}, None
    for ln in open(os.path.join(ROOT, 'librodm_foot.txt'), encoding='utf-8').read().split('\n'):
        m = re.match(r'^[0-9]+(?:-\d*)?[a-z]+, (\d+): (.*)$', ln)
        if m:
            cur = int(m.group(1)); out[cur] = m.group(2)
        elif cur is not None and ln.strip() and not re.match(r'^[A-ZÁÉÍÓÚ ]+$', ln):
            out[cur] += ' ' + ln.strip()
        else:
            cur = None
    return out


KNOWN_OCR = {('Nefi', 'Nef'), ('Nefi', 'Nefl'), ('11', 'II'), ('1', 'I'), ('I', '1'), ('II', '11'), ('ó', '6'), ('Ó', '6')}


def is_noise(t, o, in_foot):
    """Filter differences that are known OCR habits or deliberate formatting."""
    if (t, o) in KNOWN_OCR:
        return True
    if in_foot and not re.fullmatch(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,}', t):
        return True                       # footnote punctuation/digits: normalized by rule
    if len(o) == len(t) + 1 and o[1:] == t and o[0].islower():
        return True                       # footnote superscript glued to the word
    if len(o) == len(t) + 2 and o[2:] == t and o[:2].isalnum():
        return True                       # two-character superscript (e.g. 2a) glued
    return False


def align(a, b):
    """Map index in a -> index in b for 1:1 matched or same-length replaced tokens."""
    sm = difflib.SequenceMatcher(None, [key(t) for t in a], [key(t) for t in b], autojunk=False)
    m = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                m[i1 + k] = j1 + k
    return m


def main():
    ROMAN = {'i': 1, 'iii': 3, 'iv': 4, 'v': 5, 'vii': 7, 'viii': 8, 'ix': 9, 'x': 10,
             'xi': 11, 'xii': 12, 'xiii': 13, 'xiv': 14}
    if sys.argv[1] == 'front':
        plist = [('fm:' + r, n + 8, r) for r, n in ROMAN.items()]
        first, last = 'front', 'matter'
    else:
        first, last = int(sys.argv[1]), int(sys.argv[2])
        plist = [(bp, bp + OFFSET, bp) for bp in range(first, last + 1)]
    all_diffs = '--all-diffs' in sys.argv
    body, foot = load_body_pages(), load_foot()
    out_lines, n_flag, n_tess, tess_only = [], 0, 0, []
    for bp, fp, label in plist:
        gpath = os.path.join(ROOT, 'google_text_1920', f'page_{fp:04d}.txt')
        spath = os.path.join(ROOT, 'workspace', 'tess_1920', f'page_{fp:04d}.txt')
        if bp not in body or not os.path.exists(gpath) or not os.path.exists(spath):
            out_lines.append(f'## page {label}: missing input'); continue
        btext = '\n'.join(body[bp])
        nums = [int(n) for n in re.findall(r'\[(\d+)\]', btext)]
        ftext = ' '.join(foot.get(n, '') for n in nums)
        ttext = re.sub(r'\[\d+\]', '', btext) + '\n' + ftext
        T = tokens(ttext)
        foot_start = len(tokens(re.sub(r'\[\d+\]', '', btext)))
        G = tokens(clean_ocr(open(gpath, encoding='utf-8').read()))
        S = tokens(clean_ocr(open(spath, encoding='utf-8').read()))
        mg, ms = align(T, G), align(T, S)
        page_hits = []
        for i, t in enumerate(T):
            if i in mg and i in ms:
                g, s = G[mg[i]], S[ms[i]]
                if g == s and g != t and not is_noise(t, g, i >= foot_start):
                    ctx = ' '.join(T[max(0, i - 6):i]) + ' [' + t + '] ' + ' '.join(T[i + 1:i + 7])
                    page_hits.append(f'   {t!r:>18} -> both OCR {g!r:<18} | {ctx}')
                if all_diffs and s != t and g == t and not is_noise(t, s, i >= foot_start):
                    n_tess += 1
                    ctx = ' '.join(T[max(0, i - 5):i]) + ' [' + t + '] ' + ' '.join(T[i + 1:i + 6])
                    tess_only.append(f'   p.{label} {t!r:>14} -> Tess {s!r:<14} | {ctx}')
        if page_hits:
            out_lines.append(f'## book page {label} (file {fp})')
            out_lines += page_hits
            n_flag += len(page_hits)
    out_lines.append(f'\nTOTAL flags (Google == Tesseract != transcription): {n_flag}')
    if all_diffs:
        out_lines.append(f'Tesseract-only disagreements (Google agrees with transcription): {n_tess}')
        out_lines.append('\n# Tesseract-only disagreements')
        out_lines += tess_only
    dest = os.path.join(ROOT, 'workspace', f'three_way_{first}-{last}.txt')
    open(dest, 'w', encoding='utf-8', newline='\n').write('\n'.join(out_lines) + '\n')
    print('\n'.join(out_lines[-2:]))
    print('written', dest)


if __name__ == '__main__':
    main()
