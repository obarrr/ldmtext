---
name: language-read
description: Full manual language read of librodm.txt (body text), in book order from 1 Nefi 1, one batch of ~65,000 characters per session — reading for grammar, agreement, verb mood/tense, wrong or missing words, sense and meaning-changing punctuation, with spelling/accents as a second look. Candidates are checked against the log/workbook, the 1920 image and 1886, then presented to the editor for a ruling. Use when the user asks to "continue the language read", "do the next language-read batch", "language read from Book N", or names this pass.
---

# Full manual language read — librodm.txt, one batch per session

## Why this exists

Every earlier pass (transcription Sessions A–E, `ocr-diff-pilot`,
`manual-proofread`, the final verification checks) compared the text to the
1920 image: it proved the transcription faithful, and language errors were
logged only when noticed along the way. The 2026-12-30 automated screening
(`workspace/screen_report.md`) still found 12 new error instances plus
Alma 13:27 and Helamán 13:38 — several of them agreement/mood errors shared
with 1886, which only a reader catches. The editor chose (2026-12-30) a full
read before building `librodm_cleaned.txt`.

The goal is a complete list of errors for `_cleaned`, not corrections:
**never edit `librodm.txt` for a 1920 error** — it stays faithful to the
image. Only a genuine transcription slip (text differs from the image) is
fixed in `librodm.txt` (and the page file, if one exists for that page), then
`build_viewer_data.py --all`; `librodm_transcribed.txt` is re-copied by the
editor's instruction when this whole review ends.

## Where we are

Status lives in `workspace/language_read.md` ("Next batch starts at"). Read
that first. If the user names a start, use it.

## Steps per session

1. **Prep.** `py workspace/language_read_prep.py "<Book>" <ch>` (default
   `--chars 65000`; always ends at a chapter boundary). It writes
   `workspace/lr/batch_<Book>_<ch>.txt`: each verse (footnote markers
   stripped, verse 0 = book/chapter preface), with `[log]` lines (already in
   the workbook — don't raise again) and `[1886]` lines (1886 wording
   differences; 1886 is OCR, expect noise). It prints the next start.
2. **Read the whole batch file**, every verse, carefully. Look for:
   - agreement (article/demonstrative/possessive/adjective + noun; subject +
     verb, incl. existential "haber" in plural — a logged FAMILIA);
   - verb mood and tense (subjunctive after "deseo que", "para que",
     "hizo que"). Future subjunctive is period usage, not an error --
     also inside a past-tense frame when the verb of thinking/saying
     looks ahead to future events (editor, 2026-12-30: 1 Nefi 4:15
     "á menos que tuvieren", 10:11 "después que hubieren matado");
   - wrong word (real-word errors: acera/acerca, sobra/sobre, deferido),
     missing or doubled words, wrong preposition, broken sense;
   - punctuation that changes or breaks the meaning;
   - spelling and accents not already logged (the reform orthography of
     1920: á/ó/é/ú as words, "fué", "vió", "dió" are house style, not errors).
   A `[1886]` line where 1920 reworded is a good place to look twice: 1920
   sometimes introduced the error (Alma 13:27 "demoráis" for "pospongáis").
3. **Filter what is legitimate.** Before listing a candidate, apply the
   standing rules in memory: biblical register lags 100+ years (period
   dictionaries make a form legitimate); 1886 translators were native
   Spaniards (a shared construction needs CORDE before it is called a
   calque); a shared 1886 reading does NOT clear a word; names stay as
   printed (made uniform only in _cleaned — don't log name variants);
   "Jesu Cristo" is legitimate. When genuinely unsure, list it as
   "para juicio del editor" rather than dropping it.
4. **Check each candidate:**
   - grep `errors in 1920.txt` for the word near the reference — it may be
     logged inside another entry (then it needs its own entry/row);
   - 1920 image: tess word boxes in `workspace/tess_1920/page_FFFF.tsv`
     (FFFF = book page + 22) give the crop position in
     `pages_1920/page_FFFF.png`; confirm the print, ruling out a
     transcription slip;
   - 1886: `workspace/c1886/triage.tsv` gives the 1886 PNG page for the
     verse; crop it via pdfplumber word boxes of `Libro_de_Mormon 1886.pdf`
     scaled to `pages_1886/page_NNNN.png`.
   Doubtful readings (heavy ink, narrow space, speck) follow the memory
   rules for stray marks and narrow spaces.
5. **Present to the editor** in one table: ref, the full 1920 verse with the
   word in bold, what 1920 prints, proposed fix (minimal, 1886's when 1886
   is right), 1886 reading, note. Give full verses — the editor asked never
   to refer to items without listing them again. If the batch found
   nothing, say so plainly.
6. **Log what the editor accepts** (only after their ruling) with
   `workspace/add_log_entries.py <entries.tsv> "<hallazgo>" [--write]`:
   write the entries to `workspace/lr/log_batchN.tsv` (columns in the
   script's docstring; example `workspace/lr/log_batch1.tsv`), dry-run,
   then `--write`. It does all of the following; you still must, before
   writing: check for a LibreOffice lock
   file (`.~lock.errores_1920_revision.xlsx#`), back up the workbook and
   the log to `workspace/`, change only the cells involved, assign
   `cell.value` explicitly (openpyxl `ws.cell(value=None)` does not clear),
   insert the log entry in book order and the workbook row in book order,
   renumber column A, shift column O and Familias column A for later log
   lines, extend data validations / autofilter / Leyenda ranges, then
   verify against the backup (old rows unchanged except A/O; every O points
   to a log line containing the H word). Column P (1946): ask the editor to
   check rows with more than one possible fix; one-fix errata can be
   "no informa" with the editor's OK.
7. **Record.** Append the batch to `workspace/language_read.md` (range,
   candidates, rulings, what was logged, next start), update the CLAUDE.md
   status line and add a dated entry to `sessions-log.md`. The editor
   commits; never commit.

## Notes

- Body text only; footnotes were covered by the footnote accent sweep and
  the cross-reference audit.
- One batch per session unless the user asks for more.
- Spanish for log entries and workbook cells, matching existing entries;
  English for reports to the editor.
