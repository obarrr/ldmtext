# Full-document pptext review — 2026-09-03

- **Input:** `librodm.txt` (33089 lines, complete Book of Mormon, pages 437–631) + `permitted words.txt` (1290 lines)
- **Command:** `pptext -i librodm.txt -g "permitted words.txt" -a es -v` (all test categories)
- **Report:** `workspace/report_wsl_20260903_fulltext.html`
- **Scope:** every category walked EXCEPT *short lines check* (skipped by request — floods on this project's wrapped-verse format).
- Line numbers below are `librodm.txt` line numbers unless noted.
- **Page references:** every citation below is given as `Book Chap:Verse (1920 PDF p.NNN)`. That page
  number is the **1920 PDF/PNG file page** — the page to open in `pages_1920\page_0NNNN.png` or the
  source PDF — NOT the printed page number at the top of the scanned page. It is the printed book
  page **+ 22** (this project's standard offset, per `process_page.py`/CLAUDE.md). Example: Alma
  23:34 prints "302" at the top of its page → 1920 PDF p.324.

---

## 1. Clean categories (no findings)

Smart Quote Scan · asterisk checks · adjacent spaces · trailing spaces · spacing pattern ·
main text headers · long lines · duplicate lines · ellipsis · scanno check · curly quote check ·
book level checks · Jeebies.

## 2. Categories with only already-resolved / structural items

| Category | Result |
|---|---|
| **Repeated word** (3 hits) | All 3 already in `errors in 1920.txt`: `la la` = Mosíah 3:18 (1920 PDF p.206), `era era` = Mosíah 23:32 (PDF p.322), `de de perversidad` = III Nefi 3:19 (PDF p.508). **No new.** |
| **Character checks** (3) | `"` at fn 425 (known straight-quote inside footnote text), `'` in "Zion's Printing and Publishing Company" (English company name, title page), `Ú` in all-caps "JESÚS" (title page). All benign. |
| **Dash check — adjacent dashes** | All `--` em-dashes (DP plain-text convention). Self-suppressed after 4 samples. Clean. |
| **Dash check — hyphen-minus** | Every hyphen digit/letter-flanked on both sides — programmatic scan found **no floating `" - "`** anywhere. All are verse ranges (`13:5-6`), TOC page ranges, or legitimate Spanish compound ordinals. |
| **Footnote check** | Anchor∪footnote buckets = **1..4663 contiguous, no duplicates, no out-of-range.** Anchor↔Block-2 sweep: only `[812]` defined-without-anchor (long-documented Jacob 2:15 print omission, 1920 PDF p.102). |
| **Paragraph level — "starts with upper-case word" / "unexpected paragraph end" / "paragraph ends in comma"** | All structural false positives for this project's format (TOC lines, `CAPÍTULO N.` headings, verses wrapping at a page/chapter boundary before a blank line). One genuine "ends in comma" (Éther 14:31 "á su campo,", 1920 PDF p.633) already logged. |
| **Special situations — abbreviation `&c` / ampersand** | 1920's own `&c.`/`&c` inconsistency; transcribe as printed (established). |
| **Special situations — "standalone 1"** | Structural (chapter:verse citations, TOC, `Página 1`, `[1]` anchor) — except a few footnote-text typos, listed in §5C below. |
| **Edit Distance** | Only pairs the spellcheck suspects (creereis/creeréis, peofeta/profeta, profecia/profecía, póspero/próspero, qulén/quién, limpiáos/limpios) — no new information beyond §5E. |

---

## 3. NEEDS REVIEW — period-for-comma ("full stop followed by unexpected sequence")

**CORRECTED 2026-09-05.** My original "already logged / not yet logged" split in this section
was unreliable — it was built from grep on long distinctive phrases, which don't match the
terse `errors in 1920.txt` entry style (e.g. `Helamán 9:4 he aquí. (he aquí,) (hé aquí, en
1886)`). On a proper recheck, **every period-for-comma hit pptext reported is accounted for in
`errors in 1920.txt`.** There is no unlogged backlog in this category.

**Reversed by editor review** — text now reads without the period; the errors-log entry was
removed:
- Helamán 13:22 "envidia. de antipatías" → "envidia, de antipatías" (2026-09-05; Google-OCR + 1886 + high-res scan all read a comma — defective comma).
- IV Nefi 1:14 "pasado ya. cuando" → "pasado ya, cuando" (2026-09-05; same three — defective comma; the earlier "unambiguously a period" call was a 400dpi crop).
- Helamán 9:6 "al pueblo. levantanado" → "al pueblo, levantanado" (2026-09-05; editor read a comma with a print defect — this page has multiple ink/dust letter defects; grammar + 1886 agree. Google-OCR read a period here, but the editor's higher-res read outweighs it.)
- III Nefi 1:13 "por. boca" → "por boca" (2026-09-05; editor confirmed the dot is a **stray scan mark**, not printed type — matching the standing connected-components note. Dot removed from the text.)
- III Nefi 9:22 "quienquiera. que" → "quienquiera que" (2026-09-05; **stray speck** — small, floating mid-height in the word gap; Google-OCR reads no mark. Dot removed from the text.)
- III Nefi 24:15 "orgullosos. sí" → "orgullosos, sí" (2026-09-05; **misprinted / very weak character**, lower piece missing, probably a comma. 1886 + grammar want a comma. Google-OCR read a period, but that was a 400dpi read.)
- III Nefi 28:15 "poder. contemplar" → "poder contemplar" (2026-09-05; **stray speck**, visibly larger than a real period, sitting where grammar allows nothing. Google-OCR read a comma. Mark removed.)
- Mormón 4:11 "corazón.se" → "corazón se" (2026-09-05; **stray speck** jammed between the words, no tail, following word lowercase. Mark removed; the missing space is what was intended.)
- IV Nefi 1:2 "disputas. y obraron" → "disputas, y obraron" (2026-09-05; **print defect** — the neighbouring "s" of "disputas" is damaged too. Google-OCR + 1886 read a comma.)

**Editor rule (2026-09-05):** `errors in 1920.txt` is for **textual** errors only — wrong/misspelled/missing
words, or a punctuation mark the typesetter genuinely *set* wrong. **Print defects** — stray specks,
weak/broken/half-inked type — are corrected silently in the transcription and NOT logged.

All the rest stay logged as genuine 1920 errors (a cleanly-set real period where 1886 / grammar
want a comma). Nine reversals since first catalogue have shifted the errors-log line numbers —
**search by reference**:

| Reference | 1920 PDF p. | Note |
|---|---|---|
| Alma 43:9, 48:6, 49:3, 52:34, 57:6 | p.324 ff. | earliest of the established pattern |
| Helamán 5:2, 6:21, 6:22, 10:15, 13:21 | — | |
| Helamán 9:4 "he aquí." | **p.481** | *enriched 2026-09-05 with the 1886 check: 1886 p.456 / file 474 prints "hé aquí, que cuando" — a comma. 1920 mark is a genuine round baseline period (zoom + Google-OCR agree), NOT a defective comma like Helamán 9:6 one line later.* |
| III Nefi 11:8, 22:17 | — | |
| Éther 2:10, 2:24 note q, 3:2 | — | |
| Éther 6:12 "prometida. y al" | p.610 | logged as `y (Y)` — the *period* matches 1886; only the lowercase sentence-initial "y" is the 1920 error |

**Nothing further to do in this section.** Editor has reviewed the whole category: **nine**
reversals applied as print defects (13:22, 1:14, 9:6, 24:15, 1:2 — defective commas; 1:13,
9:22, 28:15, Mormón 4:11 — stray specks); the rest confirmed as genuine 1920 textual errors
and staying logged.

---

## 4. line begins with stranded punctuation — DONE 2026-09-05
(pptext "line starts with suspect punctuation" / "comma spacing")

Transcription line-wrap defects: a `;` or `,` was left at the **start** of a wrapped line
instead of bound to the preceding word (rule 31 — a space-stripped mark binds left; a line
must not start with `;`/`,`). All three fixed in `librodm.txt`; page files `page_583.txt` and
`page_594.txt` synced to match and their Corrections notes updated (they had argued a
"decorative space" kept the mark detached — superseded). No `errors in 1920.txt` entry
(transcription formatting, not a 1920 defect). Editor reviewed and confirmed clear.

| Line | Reference | 1920 PDF page | Now reads |
|---|---|---|---|
| ~26005 | Éther 3:14 | p.605 | `...y esto eternamente;` / `y se convertirán en mis hijos...` |
| ~26471 | Éther 8:23 | p.616 | `...poder y ganancias;` / `y la obra, sí, aun la obra de destrucción...` |
| ~26474 | Éther 8:23 | p.616 | `...completa exterminación,` / `si consentís que se verifiquen estas cosas;` |

---

## 5. NEEDS REVIEW — other

### 5A. Compound-word misspelling / split

| Line | Reference | 1920 PDF page | Item | Note |
|---|---|---|---|---|
| 20810 | Helamán 11:3 | **p.486** | **`septusgésimo-tercio`** | ~~Not in errors in 1920.txt~~ — **it IS logged** (line was mis-detected by the phrase-grep, like the §3 items). Editor verified in the image 2026-09-05; entry enriched with the 1886 check (1886 p.461 prints "septuagésimo-tercio" at v.3 and "septuagésimo segundo" at v.1) + RAE + the 7 correct "septuagésimo-" instances on the same page. **Done.** |
| 20139 | Helamán 6:1 | p.471 | `sexagésimo-` split across two lines | **DONE 2026-09-05** — editor rejoined onto one line, hyphen kept; page_449.txt synced + Corrections note added. No errors-log entry (line-break choice only). |
| 20193 | Helamán 6:14 | p.472 | `sexagésimo-` split | **DONE 2026-09-05** — rejoined; page_450.txt synced. |
| 20287 | Helamán 6:33 | p.474 | `sexagésimo-` split | **DONE 2026-09-05** — rejoined; page_452.txt synced. |
| 22238 | III Nefi 6:22 | p.518 | `sumo-` split (`sumo-\nsacerdote`) | **DONE 2026-09-05** — editor moved `[3505]sumo-` down so the compound sits whole on the next line; page_496.txt synced + its Corrections note updated (Session A had deliberately kept it split at the hyphen; 1886 also hyphenates here — no errors-log entry). |
| 8760 | Mosíah 11:11 | p.210 | `sumosacerdotes` (one word — missing the compound hyphen) | **DONE 2026-09-05** — editor: in the 1920 image "sumo-sacerdote" straddled a line break and the hyphen was dropped when Session A rejoined it. Fixed to `sumo-sacerdotes` in librodm.txt (pre-437 text, no page file). **No errors in 1920.txt entry exists or is needed** (transcription slip, not a 1920 defect; distinct from the Alma 13:9–10 `Sumo Sacerdotes`→`Sumo-Sacerdotes` entries, which are the opposite error at a different spot). |
| 20118 vs 4625–4626 | Helamán 5:47 (p.470) vs II Nefi 15:1 (p.114) | — | `Bienamado` (1×, unhyphenated) vs `Bien-amado` (2×, hyphenated, Isaías 5:1 quote) | **DONE 2026-09-08 — do NOT regularize.** Editor's ruling: the transcription must reproduce each occurrence as the image prints it. `Bien-amado` (II Nefi 15:1, ×2) and `Bienamado` (Helamán 5:47, ×1) each stay as printed; the inter-passage difference is not a defect. No change; not logged. |
| 20542 | Helamán 8:21 | p.480 | `ha-sido` | **DONE 2026-09-05** — editor confirmed the "hyphen" is a **stray speck**, not printed type (1920 writes "ha sido destruida" correctly one clause earlier in the same verse). Removed → `ha sido` in librodm.txt + page_458.txt; **errors in 1920.txt entry deleted** (was `Helamán 8:21 no ha-sido destruida`); page_458 Corrections updated. Print defect, not logged. |

**§5A / §5B: editor finished the review through 5B (2026-09-05).** Only open item carried
forward: `Bienamado`/`Bien-amado` — **resolved 2026-09-08: leave each as printed, do not regularize** (faithful-to-image rule).

### 5B. Hyphenation / spaced-pair consistency (pptext "hyphenation" checks) — reviewed, clear
`jesu-cristo` (1× at line 24595, III Nefi ~10 area) vs `jesu cristo` (many) — per
`feedback_jesu_cristo_hyphen` both forms are legitimate in this edition; no action. `sumo grado`
vs `sumo-` and `sexagésimo` vs `sexagésimo-` — the `-` cases were the line-splits in §5A (now done).

### 5C. Footnote citation-text typos
**STATUS: editor finished §5C 2026-09-07 — all 8 rows DONE.** Faithful 1920 misprints
preserved as printed + logged (`3d/15`, the whole `Verículo`/`Versiculo` footnote family,
`Véase; 2c`); transcription slips fixed silently (`Alma:1:27,30`, `;,` in `22o/242`);
`I Nefi 1:4, 2:4` and `4d/1117`'s `22:13,42: 26` normalized to house-style `;`.
Also newly logged along the way: the spurious footnote superscript at Mormón 2:6.

Present in **both** `librodm_foot.txt` (Block 1) **and** `librodm.txt` (Block 2 / Notas).
Mostly in the pre-437 legacy section. Rules 22/23 normalization applies; most look like
transcription slips rather than faithful 1920 misprints — but confirm against the source
footnote block before editing. **Page number = where the `[N]` marker sits in the body text**
(that's the page whose footnote block actually needs zooming), not where the Notas entry lives.

| Block 1 entry | Reference (anchor) | 1920 PDF page | Block 2 line | Printed | Should be |
|---|---|---|---|---|---|
| `3d, 15` | I Nefi 3:17 | **p.28** | 28091 | `II Crónicas 36, 14-20.` | **DONE 2026-09-05** — editor verified the 1920 print genuinely sets a **comma** where `:` belongs (every sibling citation in the same footnote block uses `:`, incl. 1920's own `1c/1d/1g` citing `II Crónicas 36:15-16 / 36:17-20 / 36:16`). It's a faithful transcription of a 1920 misprint, so **text preserved as printed** (Block 1 + Block 2 unchanged) and **logged in `errors in 1920.txt`** as `Footnote 1 Nefi 3d, 15`. |
| `1b, 1057` | Mosíah 1:2 | **p.184** | 29292 | `Verículo 4;` | **DONE** — faithful 1920 misprint (dropped "s"), preserved as printed, logged at `errors in 1920.txt:128` (`Footnote Mosiah 1b`). Part of the `Verículo` footnote family; see `Footnote 2 Nefi 9i, 366` neighbourhood for the related `Versiculo` accent cases. |
| `4d, 1117` | Mosíah 4:6 | **p.194** | 29363–29364 | `Verículo 7; ...; 22:13,42: 26; ...` | **DONE 2026-09-07** — two parts. (1) `Verículo 7`: faithful 1920 misprint (dropped "s"), preserved as printed, logged at `errors in 1920.txt:147`. (2) `Alma ...; 22:13,42: 26; ...`: the `,` before `42:26` had to be a chapter-separating `;` (Alma 22 has only 35 verses, so `22:42` is impossible; `42:26` also fits the entry's ascending chapter order 12→13→18→22→42), plus a stray space in `42: 26`. Normalized to `22:13; 42:26` in `librodm_foot.txt` (1295) + `librodm.txt` (29363) — house-style footnote formatting, fixed silently, not logged (same treatment as `6f/1144`). |
| `4l, 1125` | Mosíah 4:26 | **p.196** | 29372 | `...21:17; Alma:1:27,30;` | **DONE 2026-09-07** — editor checked the 1920 image: it prints `Alma 1 : 27, 30 ;` with a **space** after the book name (1920 footnote style spaces its colons/commas). The `:` was a transcription slip, not a 1920 error, so **fixed silently** to `Alma 1:27,30;` in `librodm.txt` (29371) + `librodm_foot.txt` (1303); **not logged** in `errors in 1920.txt`. |
| `6f, 1144` | Mosíah 6:4 | **p.199** | 29401 | `I Nefi 1:4, 2:4.` | **DONE 2026-09-07** — 1920 prints a comma between the two chapter refs; editor is fine normalizing to the house-style `;` (consistent with other footnote-formatting regularizations). **Fixed silently** to `I Nefi 1:4; 2:4.` in `librodm.txt` (29400) + `librodm_foot.txt` (1332); **not logged**. |
| `18b, 1337` | Mosíah 18:4 | **p.225** | 29605 | `Versiculos 5,8,16,30` | **DONE 2026-09-07** — the 1920 note typesetting genuinely prints `Versiculo(s)` without the í-accent here **and in ~10 other Block 1 entries** (an earlier session had already verified this on the image for `14e/4517` and kept it). Editor's call: **preserve as printed** (rule 32 — accent-only inconsistency, not a missing letter) and **log all of them**. `errors in 1920.txt`: master entry rewritten at `Footnote 2 Nefi 9i, 366` (full explanation + index); brief back-referencing entries added/fixed for Omni 1i (1004), Mosíah 18b/18c/18d (1337-1339), Alma 14h (1978) / 17w (2076) / 21q (2191) / 30-2e (2419) / 34k (2493), Éther 14e (4517). Text in `librodm.txt` / `librodm_foot.txt` **unchanged**. |
| `2e, 4084` | Mormón 2:8 | **p.578** | 32451 | `Véase; 2c, IV Nefi 1.` | **DONE 2026-09-07** — the 1920 misprint was already logged (`errors in 1920.txt`, Mormón 2:8 fn 2e/4084, with full 1879 comparison). Editor's call: normalize the stray `;` out of Block 1 / Block 2 / `pages/page_556.txt`, since it was blocking `generate_block2.py`'s resolver (keyed on the literal `"Véase "` + space). After removal, `generate_block2.py --fix-unresolved` re-resolved fn 4084 → `Véase 4057.` (IV Nefi `1-2c`). Error stays logged; entry amended to note the normalization. |
| `22o, 242` | I Nefi 22:23 | **p.79** | 28346 | `...III Nefi 27:7-12; IV Nefi 1:25-29;, Mormón 8:...` | **DONE 2026-09-07** — 1920 image (p.79) prints `IV Nefi 1:25-29;   Mormón 8:28,32,33,36-38` with a clean `;` and no comma. The `;,` was a transcription artifact (stray comma). Removed → `IV Nefi 1:25-29; Mormón 8:28,32-33,36-38.` in `librodm_foot.txt` (277) + `librodm.txt` (28345). No page file (pre-437); not logged (not a 1920 error). |

### 5D. Special situations — "mixed letters and numbers in word"
**STATUS: editor finished §5D 2026-09-08 — all 3 rows resolved.** `2j` dead ref: documented, preserved as printed. `Véase; 2c`: done in §5C. `3ra. vez`: researched (non-normative but genuine Spanish ordinal abbrev., faithful transcription, transparent to a period reader) — **leave as printed, not logged**.

| Line | Reference | 1920 PDF page | Item | Status |
|---|---|---|---|---|
| 32372 | III Nefi 29b (fn 4013) | **p.570** | `4013: Véase 2j, III Nefi 15.` | **DONE** — the `2j` dead cross-reference, fully documented in `errors in 1920.txt` (`Footnote III Nefi 29b, 4013…`): no `2j` letter exists in III Nefi 15's notes; 1879 shares the same error (`b, see 2j, III. Nep. 15.`, p.550); intended target is `j` (fn 3702), which fits thematically and is cited validly by `16h`. Preserved as printed per rule 32; stays in letter form (unresolvable by design). |
| 32451 | Mormón 2:8 (fn 4084) | **p.578** | `4084: Véase; 2c, IV Nefi 1.` | **DONE 2026-09-07** — see §5C row 7: `;` normalized out, fn 4084 now resolves to `Véase 4057.` |
| 527 | ÍNDICE p.xii (line 527) | image `page_0020.png` | `Aparece Cristo por 3ra. vez` | **DONE 2026-09-08** — verified against the 1920 image at 6×: prints `3ra.` (baseline "ra", not voladita). Faithful transcription. `3ra.` = *tercera*: a non-normative, RAE-disfavoured ordinal abbreviation (the standard form is `3.ª`; the RAE ties the `1ro/2do/3ro` style to English influence), **but** a genuine, long-current form in 19th–20th c. Spanish commercial/administrative writing and fully transparent to a Mexican reader of 1886/1920, especially in an index. Only such abbreviation in the book (body text spells out "tercera vez" all 6×). Editor's call: **leave as printed, not logged.** |

### 5E. Spellcheck Suspect Words
**STATUS: DONE 2026-09-08.** The 2 real errors are logged in `errors in 1920.txt` (image-checked vs. 1886). The 5 legitimate words were appended to `permitted words.txt`.

Already tracked in `errors in 1920.txt`: **peofeta**, **Profecia**, **póspero**, **qulén**, **ne**. No action.

Errors — **DONE 2026-09-08**, logged (text preserved as printed):

| Word | Reference | 1920 p. | 1886 | Verdict |
|---|---|---|---|---|
| `rependeré` | III Nefi 24:11 | book 538 | book 535 prints the identical `rependeré` | **Shared error** (both editions, inherited) — should be `reprenderé`. Logged `III Nefi 24:11 rependeré (reprenderé)`. |
| `creereis` | Mormón 7:9 | book 568 | book 565 prints `creéreis` (accented) | **1920-only** — 1920 dropped the accent. Logged `Mormón 7:9 creereis (creeréis)`. |

Added to `permitted words.txt` 2026-09-08 (legit Spanish, not errors): `carbunclo`
(III Nefi 22:12), `limpiáos` (III Nefi 20:41), `Pobrecita` (III Nefi 22:11),
`Remuévate` (Éther 12:30), `Zerín` (Éther 12:30).
| carbunclo | 23951 | III Nefi 22:12 (Isaías 54:12) | **p.558** | Real Spanish word (gemstone). Just missing from `permitted words.txt` — add to suppress. |
| limpiáos | 23781 | III Nefi 20:41 (Isaías 52:11) | **p.554** | Imperative + enclitic, same shape as `perfeccionáos` (added to `permitted words.txt` for page 630). Add for consistency. |
| Pobrecita | 23947 | III Nefi 22:11 (Isaías 54:11) | **p.558** | Real word (diminutive of "pobre"), flagged for the capital. Add to `permitted words.txt`. |
| Remuévate | 26964 | Éther 12:30 | **p.627** | "Remove thou; and it was removed". Archaic imperative + enclitic. Add to `permitted words.txt`. |
| Zerín | 26963 | Éther 12:30 | **p.627** | Mount Zerin. Proper noun. Add to `permitted words.txt`. |

---

## 6. BONUS FIND — book-title header typo (not from pptext; found while page-mapping this file)

**Line 24725, 1920 PDF p.576** (the boundary between IV Nefi and Mormón — matches
`chapter_map.csv`'s `Mormon,1,576,...`): the body-text book header reads

```
LIBRO DF MORMON.
```

— **"DF" for "DE"**, and missing the accent on "MORMÓN".

**DONE — this note's original guess ("our own transcription slip, fix directly") was wrong.**
The editor checked the 1920 image (p.554/PDF 576): the print **genuinely reads `LIBRO DF
MORMON.`** — a real 1920 misprint (1886 prints `LIBRO DE MORMON.` correctly). Handled:
- `errors in 1920.txt` line 798 — logged, exclusive to 1920.
- `librodm.txt:24724` — `LIBRO DF MORMON.` **preserved as printed** (rule 32). Do **not** "fix".
- `librodm_foot.txt:4354` — structural nav header uses corrected `LIBRO DE MORMÓN` (navigation
  label, not literal body text). See `pages/page_554.txt` Corrections.
- Same treatment applied to the parallel `EL LIBRO DE ETHER` missing-accent header
  (`errors in 1920.txt` line 843).

---

## 7. Suggested next steps

**STATUS 2026-09-08: every item below is now complete** (worked across the 2026-09-05 and
2026-09-07/08 sessions). This section was only ever a triage/work-plan — a recommended
order of attack for the findings catalogued in §1–§6, grouped by effort — not a list of
new problems. Kept for the record.

1. **§4 (3 items)** — quick direct fixes to `librodm.txt` line-wrapping; no research needed.
2. **§6 (1 item)** — quick direct fix (`LIBRO DF MORMON.` → `LIBRO DE MORMÓN.`); confirm accent against 1920 PDF p.576 first.
3. **§3 (9 items)** — one 1886 crop each; the pattern (period ← comma) is well-established, so these will likely all become `errors in 1920.txt` entries. Items 3 and 6 additionally get the rule-36 stray-speck check.
4. **§5A `septusgésimo`, §5E `rependeré` / `creereis`** — 1886 crop each; likely `errors in 1920.txt`.
5. **§5C (8 footnote-text typos)** — check each against its source footnote block (page numbers now given); fix in both `librodm_foot.txt` and `librodm.txt`. Fixing `4084` also lets `generate_block2.py` resolve it.
6. **§5E noise words (carbunclo, limpiáos, Pobrecita, Remuévate, Zerín)** — batch-add to `permitted words.txt`.
7. **§5A ordinal/`sumo-` line-splits, `Bienamado`** — low-priority consistency cleanup.
