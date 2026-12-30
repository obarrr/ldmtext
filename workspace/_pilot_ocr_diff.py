#!/usr/bin/env python3
"""
Pilot OCR-diff run for book pages that have no pages/pageNNN.txt working
file (i.e. pages outside the 437-631 Session-A-E range). Extracts each
page's body text directly from librodm.txt (between consecutive
"Página N" markers), applies the same running-header strip that
extract_google_text.py applies to the Google OCR side, and reuses the
exact diff logic from check_google_crosscheck.py.

Usage: python _pilot_ocr_diff.py <start_book_page> <end_book_page>
"""
import re
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))
from check_google_crosscheck import (
    build_stream, build_google_stream, near_marker, context, GOOGLE_DIR
)

LIBRODM = BASE_DIR / "librodm.txt"
PDF_OFFSET = 22

_HEADER_RE = re.compile(
    r'^.{0,15}(?:LIBRO\s+DE\s+\S+|CAP[IÍ]T[UV]LO|CAP\.\s+[IVX]+).{0,70}$',
    re.I,
)


def load_page_bodies():
    """Split librodm.txt into {book_page: [raw body lines]} keyed by the
    'Página N' marker that starts each page, stopping at the next marker."""
    text = LIBRODM.read_text(encoding="utf-8")
    lines = text.split("\n")
    pages = {}
    cur_page = None
    cur_lines = []
    marker_re = re.compile(r"^Página (\d+)$")
    for l in lines:
        m = marker_re.match(l)
        if m:
            if cur_page is not None:
                pages[cur_page] = cur_lines
            cur_page = int(m.group(1))
            cur_lines = []
            continue
        if cur_page is not None:
            cur_lines.append(l)
    if cur_page is not None:
        pages[cur_page] = cur_lines
    return pages


def clean_mine_lines(raw_lines):
    """Blank lines and running-header lines stripped (mirrors what
    extract_page_text() strips from the Google/PDF side), so headings at
    chapter/book boundaries don't produce spurious mismatches."""
    out = []
    for l in raw_lines:
        s = l.strip()
        if not s:
            continue
        if _HEADER_RE.match(s):
            continue
        out.append(l)
    return out


def main():
    start, end = int(sys.argv[1]), int(sys.argv[2])
    pages = load_page_bodies()
    total_candidates = 0
    for book_page in range(start, end + 1):
        if book_page not in pages:
            print(f"book_page={book_page}: NOT FOUND in librodm.txt, skipping")
            continue
        file_page = book_page + PDF_OFFSET
        google_txt_path = GOOGLE_DIR / f"page_{file_page:04d}.txt"
        if not google_txt_path.exists():
            print(f"book_page={book_page}: no google OCR file ({google_txt_path.name}), skipping")
            continue

        raw_lines = pages[book_page]
        mine_lines = clean_mine_lines(raw_lines)
        mine, marker_positions, line_of = build_stream(mine_lines)
        google_text = google_txt_path.read_text(encoding="utf-8")
        google = build_google_stream(google_text)

        from difflib import SequenceMatcher
        sm = SequenceMatcher(None, mine, google, autojunk=False)
        opcodes = sm.get_opcodes()

        candidates = []
        for tag, i1, i2, j1, j2 in opcodes:
            if tag == "equal":
                continue
            if i1 == i2 == len(mine):
                continue
            surplus = (j2 - j1) - (i2 - i1)
            if surplus >= 1 and (j2 - j1) <= 2 and near_marker(i1, marker_positions):
                continue
            candidates.append((tag, i1, i2, j1, j2))

        print(f"book_page={book_page} file_page={file_page} "
              f"mine={len(mine)}chars google={len(google)}chars "
              f"candidates={len(candidates)}")
        for tag, i1, i2, j1, j2 in candidates:
            approx_line_idx = line_of[i1] if i1 < len(line_of) else (line_of[-1] if line_of else "?")
            # approx_line_idx is 1-based within mine_lines
            src_line = mine_lines[approx_line_idx - 1] if isinstance(approx_line_idx, int) and 0 < approx_line_idx <= len(mine_lines) else "?"
            print(f"  [{tag}] mine_line~{approx_line_idx}: {src_line!r}")
            print(f"    mine:   {context(mine, i1, i2)!r}")
            print(f"    google: {context(google, j1, j2)!r}")
            total_candidates += 1
        print()
    print(f"=== TOTAL candidates across {start}-{end}: {total_candidates} ===")


if __name__ == "__main__":
    main()
