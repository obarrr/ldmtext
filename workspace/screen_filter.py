"""Second stage for workspace/screen/hits.tsv: drop spelling hits that are
verb + enclitic pronouns (díjole, mandóles, convencerles ...) or names used
consistently; flag rare name variants. Writes workspace/screen/review.tsv."""
import csv, re, collections, unicodedata
from spylls.hunspell import Dictionary
HUN = Dictionary.from_files('workspace/hunspell_es/es')
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
logtxt = fold(open('errors in 1920.txt', encoding='utf-8').read()).lower()
rows = list(csv.reader(open('workspace/screen/hits.tsv', encoding='utf-8'), delimiter='\t'))[1:]
body = open('librodm_transcribed.txt', encoding='utf-8').read()
body = body[body.index('\nPágina 1\n'):body.index('\nNotas\n')]
caps = collections.Counter(re.findall(r'\b[A-ZÁÉÍÓÚÑ][a-záéíóúñü]+\b', body))
ENC = ['selos', 'selas', 'selo', 'sela', 'seles', 'sele', 'noslo', 'oslo', 'les', 'los', 'las', 'le', 'lo', 'la', 'me', 'te', 'se', 'nos', 'os']
def enclitic_ok(w):
    lw = w.lower()
    for _ in range(2):
        for e in ENC:
            if lw.endswith(e) and len(lw) > len(e) + 2:
                stem = fold(lw[:-len(e)])
                for cand in (stem, stem + 'd', stem + 's', stem[:-1] if stem.endswith('d') else stem):
                    if HUN.lookup(cand) or HUN.lookup(fold(cand)):
                        return True
                lw2 = lw[:-len(e)]
                if any(lw2.endswith(e2) for e2 in ENC):
                    lw = lw2; break
        else:
            break
    return False
def edit1(a, b):
    a, b = fold(a).lower(), fold(b).lower()
    if a == b: return True
    if abs(len(a) - len(b)) > 1: return False
    if len(a) == len(b):
        d = [i for i in range(len(a)) if a[i] != b[i]]
        return len(d) == 1 or (len(d) == 2 and d[1] == d[0] + 1 and a[d[0]] == b[d[1]] and a[d[1]] == b[d[0]])
    s, l = (a, b) if len(a) < len(b) else (b, a)
    return any(l[:i] + l[i + 1:] == s for i in range(len(l)))
out = []
for r in rows:
    k, w = r[0], r[6]
    if r[9]: continue
    if k == 'ortografia':
        if w[0].isupper() and w.lower() not in ('dígoos', 'dígote', 'díjole', 'díjoles', 'vámonos'):
            n = caps[w]
            twins = [(c, m) for c, m in caps.items() if c != w and m >= 4 and m >= 3 * n and edit1(c, w)]
            if n <= 3 and twins:
                r[7] = f'nombre raro ({n}x); variante frecuente: ' + ', '.join(f'{c} ({m}x)' for c, m in twins)
                r[0] = 'nombre'
            else:
                continue
        elif enclitic_ok(w):
            continue
        elif int(r[7].split()[-1]) > 4:
            continue
    r[9] = 'citado en el registro' if fold(w).lower() in logtxt else ''
    out.append(r)
with open('workspace/screen/review.tsv', 'w', encoding='utf-8', newline='') as f:
    csv.writer(f, delimiter='\t').writerows(out)
print(collections.Counter((r[0], r[9]) for r in out))
