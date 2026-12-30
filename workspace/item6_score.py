"""Item 6: compare blind readings with the transcription key.

workspace/item6/my_readings.txt: id <TAB> reading (alternatives split by " || "
when a crop showed two printed lines; the best-matching one is used).
Spaces are normalized (collapsed; none before , ; : . ? !) on both sides,
since spacing is not part of the count.  Every remaining character
difference is listed for a decision on the image.
Output: workspace/item6/diffs.txt
"""
import os, re, difflib
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
key = {int(l.split('\t')[0]): l.rstrip('\n').split('\t') for l in open('workspace/item6/key.tsv', encoding='utf-8')}
mine = {}
for l in open('workspace/item6/my_readings.txt', encoding='utf-8'):
    if '\t' in l:
        i, t = l.rstrip('\n').split('\t', 1)
        mine[int(i)] = [x.strip() for x in t.split(' || ')]


def norm(s):
    s = re.sub(r'\s+', ' ', s).strip()
    return re.sub(r'\s+([,;:.?!])', r'\1', s)


chars = diffs_n = lines_diff = 0
out = []
for i in sorted(key):
    _, page, ln, t = key[i]
    t = norm(t)
    best = max(mine.get(i, ['']), key=lambda r: difflib.SequenceMatcher(None, norm(r), t).ratio())
    r = norm(best)
    chars += len(t)
    sm = difflib.SequenceMatcher(None, t, r, autojunk=False)
    ops = [op for op in sm.get_opcodes() if op[0] != 'equal']
    if ops:
        lines_diff += 1
        for tag, a1, a2, b1, b2 in ops:
            diffs_n += max(a2 - a1, b2 - b1)
            out.append(f'#{i} p.{page} l.{ln}: key[{t[max(0, a1 - 12):a2 + 12]}] -> read[{r[max(0, b1 - 12):b2 + 12]}]  ({tag} {t[a1:a2]!r}->{r[b1:b2]!r})')
open('workspace/item6/diffs.txt', 'w', encoding='utf-8', newline='\n').write(
    f'# chars {chars}, differing chars {diffs_n}, lines with a difference {lines_diff}/{len(key)}\n' + '\n'.join(out) + '\n')
print(f'chars {chars}, diffs {diffs_n}, lines {lines_diff}/{len(key)}')
print('\n'.join(out))
