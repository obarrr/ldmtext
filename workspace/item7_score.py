"""Item 7: compare blind readings (footnotes + front matter) with the key.

Footnotes: workspace/item7/my_fn.txt  page <TAB> label <TAB> reading, in print order.
Paired with key_fn.tsv entries of the same page in footnote-number order.
Both sides get the transcription's own footnote-format rules applied first
(rules 22-25: no spaces around ":", consecutive verses as ranges, no space
after a comma in a verse list) and spacing normalized, so only real
character differences remain.  Separator-mark differences (rule: normalized
silently) still show and are classified by hand.
Front matter: workspace/item7/my_fm.txt  id <TAB> reading; " || " separates
alternatives (crop showed two columns); a reading ending in "[...]" is a
line cut by the crop and is compared with the same-length start of the key.
Output: workspace/item7/diffs.txt
"""
import os, re, difflib
from collections import defaultdict
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = 'workspace/item7'


def norm(s):
    s = s.replace('\u2013', '-').replace('\u2014', '-')
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'\s+([,;:.?!])', r'\1', s)
    return s


def fnorm(s):
    s = norm(s)
    s = re.sub(r'\s*:\s*', ':', s)

    def merge(m):
        items = re.split(r'\s*,\s*', m.group(0))
        out = []
        for it in items:
            if '-' not in it and out and '-' not in out[-1][1] and int(it) == out[-1][2] + 1:
                out[-1] = (out[-1][0], it, int(it))
            elif '-' not in it and out and '-' in out[-1][1] and int(it) == out[-1][2] + 1:
                out[-1] = (out[-1][0], it, int(it))
            else:
                last = int(it.split('-')[-1])
                out.append((it.split('-')[0] if '-' in it else it, it, last))
        res = []
        for first, lastitem, lastn in out:
            if '-' in lastitem and lastitem.split('-')[0] == first:
                res.append(lastitem)
            elif first == lastitem:
                res.append(first)
            else:
                res.append(f"{first}-{lastitem.split('-')[-1]}")
        return ','.join(res)
    s = re.sub(r'(?<![\d])\d+(?:-\d+)?(?![\d:])(?:\s*,\s*\d+(?:-\d+)?(?![\d:]))+', merge, s)
    return s


def diff(t, r):
    sm = difflib.SequenceMatcher(None, t, r, autojunk=False)
    return [op for op in sm.get_opcodes() if op[0] != 'equal'], sm


out, chars, nd, items_d, n_items = [], 0, 0, 0, 0
# ---- footnotes
key = defaultdict(list)
for l in open(f'{D}/key_fn.tsv', encoding='utf-8'):
    p, lab, t = l.rstrip('\n').split('\t', 2)
    key[int(p)].append((lab, t))
mine = defaultdict(list)
for l in open(f'{D}/my_fn.txt', encoding='utf-8'):
    if l.strip():
        p, lab, t = l.rstrip('\n').split('\t', 2)
        mine[int(p)].append((lab, t))
out.append('## FOOTNOTES')
fchars = fd = fitems = 0
for p in sorted(key):
    k, m = key[p], mine.get(p, [])
    if len(k) != len(m):
        out.append(f'p.{p}: COUNT MISMATCH key {len(k)} vs read {len(m)}: key labels {[x[0] for x in k]} read {[x[0] for x in m]}')
    for (kl, kt), (ml, mt) in zip(k, m):
        t, r = fnorm(kt), fnorm(mt)
        fchars += len(t); n_items += 1
        lab = '' if kl == ml else f' LABEL key {kl} vs read {ml}'
        ops, _ = diff(t, r)
        if ops or lab:
            fitems += 1
            for tag, a1, a2, b1, b2 in ops:
                fd += max(a2 - a1, b2 - b1)
                out.append(f'p.{p} {kl}: key[{t[max(0, a1 - 15):a2 + 15]}] -> read[{r[max(0, b1 - 15):b2 + 15]}]  ({tag} {t[a1:a2]!r}->{r[b1:b2]!r}){lab}')
            if not ops:
                out.append(f'p.{p} {kl}:{lab}')
out.insert(1, f'# footnote chars {fchars}, differing chars {fd}, entries with a difference {fitems}/{sum(len(v) for v in key.values())}')
# ---- front matter
out.append('## FRONT MATTER')
keyfm = {int(l.split('\t')[0]): l.rstrip('\n').split('\t') for l in open(f'{D}/key_fm.tsv', encoding='utf-8')}
minefm = {}
for l in open(f'{D}/my_fm.txt', encoding='utf-8'):
    if '\t' in l:
        i, t = l.rstrip('\n').split('\t', 1)
        minefm[int(i)] = [x.strip() for x in t.split(' || ')]
mchars = md = mlines = 0


def prep(r, t):
    if r.endswith('[...]'):
        r = norm(r[:-5])
        return r, t[:len(r)]
    return norm(r), t


for i in sorted(keyfm):
    _, rp, ln, t = keyfm[i]
    t = norm(t)
    best = max(minefm.get(i, ['']), key=lambda r: difflib.SequenceMatcher(None, *prep(r, t)[::-1]).ratio())
    r, tt = prep(best, t)
    mchars += len(tt)
    ops, _ = diff(tt, r)
    if ops:
        mlines += 1
        for tag, a1, a2, b1, b2 in ops:
            md += max(a2 - a1, b2 - b1)
            out.append(f'#{i} p.{rp} l.{ln}: key[{tt[max(0, a1 - 15):a2 + 15]}] -> read[{r[max(0, b1 - 15):b2 + 15]}]  ({tag} {tt[a1:a2]!r}->{r[b1:b2]!r})')
out.append(f'# front-matter chars compared {mchars}, differing chars {md}, lines with a difference {mlines}/{len(keyfm)}')
open(f'{D}/diffs.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('\n'.join(out))
