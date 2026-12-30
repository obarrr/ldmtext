#!/usr/bin/env python3
"""
Whole-book scan for "silent corrections": places where librodm.txt has a
standard spelling but the 1920 print (as read by the PDF's Google OCR layer)
has a variant differing only by an accent or a single letter.

For each book page 1-631: align the page's body words from librodm.txt with
the words of google_text_1920/page_NNNN.txt (book page + 22), using difflib on
normalized tokens, and report one-to-one word substitutions where the two
forms are equal after stripping accents, or differ by exactly one edit.

Each candidate is annotated with how often each form occurs in librodm.txt
(a Google form that never occurs in the transcription is the strongest sign
of a silent normalization) and whether the Google form already appears in
"errors in 1920.txt" (already logged).

Usage: python workspace/_silent_fix_scan.py [first_page] [last_page] > out.tsv
"""
import re
import sys
import difflib
import unicodedata
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
LIBRODM = BASE / "librodm.txt"
GOOGLE = BASE / "google_text_1920"
ERRORS = BASE / "errors in 1920.txt"
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")


def strip_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


def lev1(a, b):
    """True if a and b differ by exactly one insert/delete/substitute."""
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    for i in range(len(b)):
        if b[:i] + b[i + 1:] == a:
            return True
    return False


def page_bodies():
    pages, cur, buf = {}, None, []
    text = LIBRODM.read_text(encoding="utf-8")
    text = text[: text.find("\nNotas")]
    for line in text.split("\n"):
        m = re.match(r"^Página (\d+)$", line)
        if m:
            if cur is not None:
                pages[cur] = buf
            cur, buf = int(m.group(1)), []
            continue
        if cur is not None:
            buf.append(line)
    if cur is not None:
        pages[cur] = buf
    return pages


def words_mine(lines):
    t = re.sub(r"\[\d+\]", "", "\n".join(lines))
    return WORD.findall(t)


def words_google(path):
    t = path.read_text(encoding="utf-8")
    t = re.sub(r"-\s*\n\s*", "", t)  # rejoin hyphenated line breaks
    return WORD.findall(t)


def main():
    first = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    last = int(sys.argv[2]) if len(sys.argv) > 2 else 631
    pages = page_bodies()
    all_words = Counter(w.lower() for ls in pages.values() for w in words_mine(ls))
    errors_text = ERRORS.read_text(encoding="utf-8").lower()
    print("page\tkind\tmine\tgoogle\tmine_n\tgoogle_n\tlogged\tcontext")
    for p in range(first, last + 1):
        g = GOOGLE / f"page_{p + 22:04d}.txt"
        if p not in pages or not g.exists():
            continue
        a = words_mine(pages[p])
        b = words_google(g)
        sm = difflib.SequenceMatcher(None, [w.lower() for w in a],
                                     [w.lower() for w in b], autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "replace" or (i2 - i1) != (j2 - j1):
                continue
            for k in range(i2 - i1):
                m, gg = a[i1 + k], b[j1 + k]
                ml, gl = m.lower(), gg.lower()
                if ml == gl or len(ml) < 2:
                    continue
                if strip_acc(ml) == strip_acc(gl):
                    kind = "accent"
                elif lev1(ml, gl) and len(ml) >= 4:
                    kind = "letter"
                else:
                    continue
                ctx = " ".join(a[max(0, i1 + k - 4): i1 + k + 5])
                logged = "Y" if re.search(r"\b" + re.escape(gl) + r"\b", errors_text) else ""
                print(f"{p}\t{kind}\t{m}\t{gg}\t{all_words[ml]}\t{all_words[gl]}\t{logged}\t{ctx}")


if __name__ == "__main__":
    main()
