# Manual proofread pass — image vs. librodm.txt

Word-for-word manual read of the 1920 PDF page images against `librodm.txt`
(body + both footnote blocks), one unit (front matter, or one chapter) at a
time. See `.claude/skills/manual-proofread/SKILL.md` for full methodology.
Distinct from and a follow-up to the now-complete `ocr-diff-pilot` (automated
OCR-text diff, pages 1-631) — see that skill's writeup in
`workspace/diff1920ocr-trans.md` for why an automated diff structurally cannot
catch every error (a clean misprint both the transcription and Google's OCR
read the same way produces zero diff signal).

## Current Progress
(Updated 2026-10-16. Read this section first in a new session.)

Manual proofread pass: COMPLETE 2026-10-10 (front matter through
Moroni 10).
Three-way OCR check (transcription vs Google vs Tesseract): COMPLETE
2026-10-11, front matter and book pages 1-631 (20 transcription
corrections, 5 new log entries; details in "Three-way OCR check" near
the end of this file).
Footnote accent-variant sweep (item 2 below): steps a and b COMPLETE
2026-10-12 (94 transcription fixes); step d (log entries recounted)
COMPLETE 2026-10-16. Item 2 is DONE.

### Remaining checks before librodm_transcribed.txt is final
Order agreed with the editor 2026-10-11. Items 1 and 2 are done;
continue with items 3-6.

1. DONE 2026-10-11. **Three-way OCR: front matter.**

2. DONE 2026-10-16. **Footnote accent-variant sweep.** Every Mosíah/Mosiah,
   Véase/Vease, Versículo(s)/Versiculo(s), Éther/Ether, Éxodo/Exodo in
   the footnotes (~3,760 words) checked against the image.
   - Results: 94 transcription fixes. The big one: 82 footnote
     "Mosiah" were really "Mosíah" in the print (heavily inked accents
     earlier passes read as plain). Also Mosíah x6 more (incl. 1 Nefi
     11d, III Nefi 11n), Éther x2 (Alma 22-2m/2n), Vease x2 (Mosíah 9n,
     Alma 63n), Versículos (Alma 14h), and two silently corrected
     misprints restored and logged-or-annotated: "Nosíah" (Mosíah 23l)
     and "Versícúlos" (Alma 30y). Plus one body fix found in the spot
     check: italic summary of Alma 17 (book p.286) "hijos de Mosíah".
   - Spot check (editor's request, 2026-10-12): all 16 remaining plain
     "Mosiah" (14 footnotes, 2 body: book pp.158, 235) cropped -- all
     really unaccented.
   - Backups from before the 82-word edit: scratchpad
     foot_before_b.txt / librodm_before_b.txt (session scratchpad;
     git history has the previous state too).
   - Step d DONE 2026-10-16: each of the four FAMILIA entries got a
     "RECUENTO VERIFICADO (2026-10-16)" paragraph (old counts marked
     SUPERADO). Block 1 now: Mosíah 609/Mosiah 14 (body 82/2, Block 2
     310/4); Véase+véase 2148/Vease+vease 55 (3 new: 1207, 2135, 3135);
     Versículo(s) 730/Versiculo(s) 10; Éxodo 2/Exodo 12 (the four
     "unverified" 2 Nefi cases were checked in the sweep -- all
     unaccented). Also: line "Footnote Alma 14h, 1978 Versiculos"
     removed (print accented, editor 2026-10-11); new line "Footnote
     Helamán 14s, 3372 Versiculos" (fixed 2026-10-11 but never logged);
     root entry "Footnote 2 Nefi 9i, 366" annotated with the current
     list. Original step-d task, for reference: update the counts and wording of the FAMILIA
     entries in errors in 1920.txt: "Mosíah/Mosiah" (its counts --
     115 plain in Block 1 -- are badly wrong; now 14 plain in Block 1,
     2 in the body; its opening case 1 Nefi 11d was itself a misread
     and already has a correction note), "Véase/Vease",
     "Versículos/Versiculos", "Éxodo/Exodo". Recount with grep on
     librodm_foot.txt and the body of librodm.txt, and say in each
     entry that the counts were checked image by image on 2026-10-12.
   - Tools (workspace/, all reusable): tess_fn_hocr/ (Tesseract
     character boxes for every footnote block + rule_y.json -- do not
     redo); fn_accent_sweep2.py (word detector, usable for é/É words,
     NOT for i-words); fn_iword_sheets.py OUTDIR --per N (contact
     sheets of every Mosíah/Versículo grouped by transcription reading;
     env CW/CH/COLS/MAXSC/ONLY set the layout and group);
     contact_sheet.py; stack_crops.py; accent_cmp.py; crop_word.py;
     three_way_ocr.py (FIRST LAST | front matter); tess_1920/ (whole-
     page Tesseract text + word boxes).

3. **Re-check zoom-only log entries.** Every accent/punctuation entry in
   errors in 1920.txt whose only evidence was a zoom, where Google or
   1886 read it differently: re-check with a tight crop at modest zoom
   that has a known-good comparison mark beside it (see memory note
   "Heavy-ink zoom misreads"). Already overturned this way: Éther 14e,
   Éther 15:15, Moroni 7 heading, 1 Nefi 11d.

4. **Consistency and single-occurrence scans.** (a) Words appearing in
   two spellings that differ only by an accent: check the minority form
   on the image (this is how "cuan", "Desolacion", "Coriantumr" were
   found). Include italic headings and chapter summaries -- the Alma 17
   summary "Mosíah" slip shows they were not covered by the footnote
   sweep. (b) Words that occur only once in the book: check each on the
   image.

5. **Footnote audit (cross-references + 1879).** Confirm every "Véase x,
   Libro N" resolves in Block 2 to that letter in that chapter, and that
   the target note fits (e.g. cites the verse back). Also compare each
   1920 footnote with its 1879 Pratt counterpart (letter, target,
   content) -- the editor's addition; 1879 caught Alma 19l and Éther 7i.

6. **Random sample.** Re-check ~200 randomly chosen lines blind against
   the image, to measure the remaining error rate (a figure to state
   with the Project Gutenberg submission).

After 1-6: rename/freeze librodm.txt as librodm_transcribed.txt, then
start librodm_cleaned.txt (see CLAUDE.md item 3; plan and draft table in
workspace/error_table_20260909.md). The editor is also considering a
later librodm_modern.txt (modern accents, vocabulary, Latin-American-
neutral wording, e.g. "coger" -> "tomar"), built on top of _cleaned.

### Working conventions learned in this phase
- For a doubtful mark, make a tight crop at modest zoom with a
  known-good letter/mark beside it and SAY what it shows; isolated
  12x-26x crops misled us several times. The editor checks the hardest
  ones; their crops are evidence, describe what they show.
- Footnote end punctuation and separators are normalized silently;
  missing parts of a footnote (labels, letters), misspellings and wrong
  references are logged (memory note on footnote punctuation).
- Restore silently corrected misprints and log them (e.g. Nosíah,
  Versícúlos, muerté); grammar/usage questions get evidence first
  (CORDE queries run by the editor, Reina-Valera and Gutenberg texts in
  workspace/reference_corpora and the scratchpad gut/ folder).
- Uncommitted at the time of writing: the item-2 fixes (librodm.txt,
  librodm_foot.txt, errors in 1920.txt, permitted words.txt, viewer).
  The editor commits; do not commit unless asked.

Next: freeze librodm.txt as librodm_transcribed.txt and start _cleaned. ALL SIX CHECKS DONE 2026-10-17. Item 3 DONE
2026-10-17 (4 overturns of 335 entries); see "Item 3" at the end of
this file.

---

# Alma 56 (2026-09-24)

Pages: file 0428-0433 (book 406-411; "CAPÍTULO 56." mid-page 428,
chapter ends mid-page 433 where "CAPÍTULO 57." begins). Footnotes
56a-56z, 56-2a to 56-2g (2983-3015).

- Alma 56:1-57 body text, PDF pages 428-433. Checked word for word
  against the image. Matches librodm.txt except as noted below.
- Already logged: 56:5 "muestro", 56:14 "Antipárah", 56:22
  "muestras", 56:30 "la tanto", 56:39 "continamos", 56:52
  "perseguiéndoles", footnote 56b "Vernículos". 56:56 "lós" is in the
  FAMILIA acento espurio. 56:9 "á quién" is in the relative-accent
  FAMILIA. 56:18 "ordenes" is in the FAMILIA órdenes.
- **NEW ERRORS LOGGED:**
  - 56:15 "con todo su fuerza" should be "toda". Shared with 1886.
  - 56:19 "porque sí, débiles como éramos, hubieran caído": this is the
    conditional "si" and takes no accent. Same type as Éther 8:10.
    Shared with 1886 (file 423).
  - 56:46 "he aqui": the image has a dotted i with no accent (zoom),
    and Google agrees. 1886 has "hé aquí", so the error is 1920-only.
    **The transcription had silently "corrected" it to "aquí"**
    (the recurring pattern noted in CLAUDE.md), so it has been
    restored to the printed "aqui".
  - 56:53 "otro vez" should be "otra". 1886 has "otra vez", so the
    error is 1920-only.
  - Footnote 56t "misma cuidad" should be "ciudad" (the u and i are
    swapped). Same type as Alma 8:18 and 47:20. 1886 has no footnotes.
- **SILENT FIX (transcription slip):** footnote 56v "Versículo 1O"
  had a letter O for the digit zero. The image prints "10". Fixed in
  Block 1; Block 2 already read "10". A grep found no other letter O
  among digits in either file.
- Footnotes otherwise match the image. Block 2 targets were checked
  (292, 967, 2984, 2033, 2990, 2823, 1003, 1648, 2995).

Errors logged this unit: 56:15, 56:19, 56:46, 56:53, footnote 56t.
Silent fixes: 56:46 "aqui" restored; footnote 56v "10".
Flagged/open (needs editor's eyes):
1. **RESOLVED (2026-09-25): logged as FAMILIA "haber" existencial en
   plural (42 instances plus 1 in the índice).** 56:3 "habían dos mil
   hijos" (1886 "había"). The book-wide scan found 42 existential
   plurals ("habrán grandes guerras", "hubieron algunos que",
   "habían envidias", "no habían contenciones", "habían elefantes",
   and so on). Every instance located in 1886 (about 25) is SINGULAR,
   none plural, so the plural is purely a 1920 revision. The norm: RAE
   Gramática 1771 ("no se puede usar de este verbo en plural"), Cuervo
   1885 (calls it incorrect), and modern RAE (DPD; educated written
   Spanish uses the singular). Where the plural does occur, it is
   documented in popular or rural speech. The editor asked for exactly
   this check and research, and the entry was written on its result.
   librodm_cleaned restores the 1886 singular. **The editor classes
   it as a "gringismo"** (2026-09-25): an English-speaking 1920
   reviser, for whom the plural "sounds correct" (English "there WERE
   two thousand sons"). The native-Spanish 1886 translators always use
   the singular. 50:21 "habían entre
   ellos", which I passed over in Alma 50, is now covered.
2. **RESOLVED (editor, 2026-09-25): "nota" instead of "letra"; Block 2
   3002 now reads "señalada por la nota 2873". No other footnote had
   this problem.** Original note: **Block 2 wording, not a 1920 error:** footnote 56t is prose, "Esta
   no es la misma cuidad señalada por la letra l, Alma 50". The Block 2
   generator swapped "letra l, Alma 50" for the number, giving "Esta
   no es la misma cuidad señalada por la 2873", which reads badly.
   Suggest "señalada por la nota 2873". Block 2 is our own editorial
   layer, so this is the editor's call.

---

# Alma 55 (2026-09-24)

Pages: file 0425-0428 (book 403-406; "CAPÍTULO 55." at the bottom of
page 425, chapter ends mid-page 428 where "CAPÍTULO 56." begins).
Footnotes 55a-55i (2974-2982).

- Alma 55:1-35 body text, PDF pages 425-428. Checked word for word
  against the image. **Matches librodm.txt exactly; clean chapter,
  nothing new to log.**
- Already logged: 55:2 "dijó", 55:4 "occurrió", 55:21 "las
  Lamanitas". 55:5, 55:16, 55:24 and 55:25 "quién/quiénes" are covered
  by the relative-accent FAMILIA. 55:29 and 55:30 "intentaron á" +
  infinitive are ruled a legitimate archaism (see Alma 54), not
  logged.
- 55:24 "de la ciudad, y": the mark after "ciudad" is a tiny, faint
  dot, much smaller than a normal comma. I first read it as a weakly
  printed comma and kept it. **The editor judged it a stray speck
  (2026-09-24).** The comma is removed, so the text now reads "tomó
  posesión de la ciudad y libertó", following the 1920 image. 1886
  (file 420) prints a clear comma, "de la ciudad, y libertó". Not
  logged: a comma before "y" in this series is optional, and the 1920
  sentence reads correctly without it.
- Footnotes 55a-55i: all match the image. Block 2 is correct (2919 =
  51-2c, the Gid note, which cites 55:7,16,25-26; plus 2823, 2237,
  2877).

Errors logged this unit: none.
Silent fixes: 55:24 speck read as a comma, removed (editor).
Flagged/open: none.

---

# Alma 54 (2026-09-24)

Pages: file 0423-0425 (book 401-403; "CAPÍTULO 54." mid-page 423,
chapter ends mid-page 425 where "CAPÍTULO 55." begins). Footnotes
54a-54l (2962-2973).

- Alma 54:1-24 body text, PDF pages 423-425. Checked word for word
  against the image. **Matches librodm.txt; no transcription slips.**
- Already logged: 54:3 "Lamaintas", 54:12 "ejéritos", 54:17
  "pertencía", 54:24 "mprendido". 54:9, 54:18, 54:21 and 54:23
  "quién/quiénes" are covered by the relative-accent FAMILIA.
- **NEW ERROR LOGGED (1920-only; 1886 is correct):**
  - 54:24 "para obtener e mantener": the conjunction "e" can only
    stand before an /i/ sound. 1886 has "obtener y mantener".
- **FAMILIA relative-accent entry EXTENDED:** 54:22 "á quién vosotros
  habéis asesinado, y de quién decís" is a relative inside a direct
  question, which the first count excluded wholesale. I checked every
  "quién/dónde" inside ¿...? that isn't the opening question word:
  8 more relatives found (2 Nefi 7:1; Mosíah 5:13 x2; Mosíah 20:18;
  Alma 18:2; Alma 54:22 x2; III Nefi 14:9) and 5 true questions
  excluded. The family total is now **289** (275 quién + 14 dónde).
- **REVERSED BY THE EDITOR (2026-09-24): 54:18 "Así pues. he aquí"**.
  I first logged the mark after "pues" as a 1920 period error. The
  editor judged it a speck: it is visibly smaller than the real period
  after "pertenencía." on the line above, and there are other stray
  marks on the same line (for example under the "t" of "sujetáis").
  The mark is removed from librodm.txt (now "Así pues he aquí",
  matching 1886), and the errors-log entry is deleted. Lesson: compare
  a suspect period's SIZE with a known period in the same field of
  view, not just its shape.
- **SILENT FIX (footnote punctuation):** 54h "Véase n, Jacob 7" had no
  final period (the image lacks it too). Normalized under rule 21.
  Block 2 (2969) already had it.
- Footnotes 54a-54l: all otherwise match the image. Block 2 targets
  (292, 134, 967, 2969) are correct.

Errors logged this unit: 54:24 "e mantener"; FAMILIA
relatives +8.
Silent fixes: footnote 54h final period; 54:18 speck removed (editor).
Flagged/open: none (resolved below).
1. **Book-wide question, "intentar á" + infinitive:** 54:13 "habéis
   intentado á destruirnos… intentáis á destruirnos". The standard
   construction is "intentar" + infinitive with no preposition. 1920
   uses "intentar á" + infinitive 9 times and the plain form 4 times
   ("intentado quitarle", "intentáis matar", etc.). Earlier chapters
   also had "intentaba á destruirles" (52:34), not logged at the time.
   Same kind of question as the relative-accent family: is it a
   legitimate period construction, or an error?
   **Research so far (2026-09-24):** 1886 has all 13 identical (the
   same 9 with "á", the same 4 without). The local corpora barely use
   the verb. The modern DPD gives "intentar" + infinitive with no
   preposition. No period attestation was found either way. The
   editor notes that the 1886 translator and proofreader were native
   Spaniards, which argues against a "calque" explanation.
   **RESOLVED (editor, 2026-09-24): legitimate archaism, NOT logged.**
   The editor ran CORDE (corpus.rae.es). "intentó matar" had 8 hits
   (1589-1876) and "intentó a matar" had 0. "intentaron a" had 6 hits,
   3 of them genuine "intentar a" + infinitive, all from Spain and all
   from the Golden Age:
   - Fray Antonio de Guevara, *Reloj de príncipes* (1529-31):
     "intentaron a entrar a las vírgines vestales"
   - Fray Luis de León, *De los nombres de Cristo* (1583): "lo
     intentaron a hacer"
   - San Juan Bautista de la Concepción, *Memoria de los orígenes en
     la descalcez trinitaria* (c. 1607): "lo intentaron a hacer"
   The other 3 hits were false matches ("a veces" 1919, "a porfía"
   1780, "a su vez" 1876). The editor then searched the accented
   "intentaron á" and found 2 more genuine examples:
   - Anonymous, *Causa seguida en el Cuzco á Lúcas Martínez Vegaso*
     (1548): "porque se intentaron á huir". Published by José Toribio
     Medina, Santiago de Chile, 1896.
   - Alonso de Santa Cruz, *Crónica del Emperador Carlos V* (c. 1550):
     "muchas veces intentaron á entrar de noche". Published by the
     Real Academia de la Historia, Madrid, 1920.
   That makes 5 genuine examples, 1529 to c.1607. Both scholarly
   editions (1896 and 1920, the second the same year as our edition)
   print the "á" form, so educated readers of the period would have
   met it in print. So the construction is real
   16th/17th-century literary Spanish that later went out of use. It
   was archaic by 1886, which suits a Bible-style register
   ([[feedback_biblical_register_lag]]) and the native-Spanish 1886
   translators ([[project_1886_native_translators]]). The editor:
   "literate people would not be super surprised by this form even
   though it might sound a little archaic." All 9 instances (Alma
   49:19, 50:5, 52:34, 54:13 x2, 55:29, 55:30; Helamán 15:2; Éther
   13:22) stay as printed, with no log entry, and librodm_cleaned
   keeps them too. **Do not reopen.**

---

# Alma 53 (2026-09-24)

Pages: file 0421-0423 (book 399-401; "CAPÍTULO 53." mid-page 421,
chapter ends at the top of page 423, where "CAPÍTULO 54." begins).
Footnotes 53a-53l (2950-2961).

- Alma 53:1-23 body text, PDF pages 421-423. Checked word for word
  against the image. **Matches librodm.txt exactly; no transcription
  slips.**
- Already logged: 53:15 "afliciones". 53:10 and 53:18 "quiénes" are
  covered by the new FAMILIA relativos "quién/dónde" con tilde (see
  Alma 52).
- **NEW ERRORS LOGGED (both shared with 1886, inherited):**
  - 53:15 "Helamán temía de que haciéndolo así": this is dequeísmo.
    "Temer" takes a direct object ("temía que"). It is the only
    instance, against 10 correct "temer que" in the book. 1886 has
    the same form (file 415).
  - 53:17 "no renunciar nunca de su libertad" should be "á su
    libertad". Logged together with the book's only other "renunciar
    de", III Nefi 5:3 "renunciaron de todos sus pecados". Both are in
    1886 (files 415 and 507). The book otherwise uses "renunciar á"
    (4x) or "renunciar" + direct object (3x). The DLE doesn't list
    "de". The research was inconclusive: Cuervo's construction
    dictionary, which would settle it, only reaches D. The entry says
    so, and the editor may reverse it.
- **Checked, NOT logged:** 53:7 "no atentó á dar más batallas"
  ("attempted"). The DLE lists "atentar" with an out-of-use sense,
  "intentar, especialmente un delito", which counts as a legitimate
  period archaism for a Bible-style text
  ([[feedback_biblical_register_lag]]). 1886 has the same.
- Footnotes 53a-53l: all match the image. Block 2 targets (2920,
  2237, 2823, 1003, 1608) are correct.

Errors logged this unit: 53:15 "temía de que"; 53:17 + III Nefi 5:3
"renunciar de".
Silent fixes: none.
Flagged/open: none.

---

# Alma 52 (2026-09-24)

Pages: file 0417-0421 (book 395-399; "CAPÍTULO 52." mid-page 417,
chapter ends mid-page 421 where "CAPÍTULO 53." begins). Footnotes
52a-52v (2928-2949).

- Alma 52:1-40 body text, PDF pages 417-421. Checked word for word
  against the image. Matches librodm.txt except as noted below.
- Already logged: 52:1 "dispertaron", 52:5 "immense" (see mislabel
  note below), 52:25 "quisiéron", 52:27 "de ciudad", 52:27 and 52:28
  "encontraton", 52:33 "caracter" and "condució", 52:34 "su marcha.",
  52:35 "acontecio", 52:40 "ámbas". 52:16 "ordenes" is covered by the
  FAMILIA órdenes/ordenes entry.
- **NEW ERRORS LOGGED:**
  - 52:2 "ejército a la ciudad": the preposition has no accent (zoom,
    page 417). 1886 has "á la ciudad", so the error is 1920-only.
    1920 has 16 "á la ciudad" against this one. Same type as Alma 44:3.
  - 52:12 "el rey (Ammarón)" should be "Ammorón". The king is
    Amalickíah's brother, "Ammorón" in v.3 and 26x in the book.
    "Ammarón" is the later record keeper of IV Nefi and Mormón, so
    this is a name mix-up. 1879 has "(Ammoron)". 1886 has "(Ammaron)",
    so the error is shared and inherited.
  - 52:36 "no sabían que hacer" should be "qué hacer" (an indirect
    question). The other 4 "que hacer" in the book are "tener que
    hacer", which is correct without the accent. 1886 has the same
    "que hacer", so the error is shared.
- **SILENT FIXES (transcription slips in the footnotes):**
  - **52c** "Véase e, Alma 48" is now **"Véase c, Alma 48"**, and
    Block 2 2930 now reads "Véase 2823" instead of 2825. The printed
    superscript is an unreadable blob even at 2400dpi from the PDF.
    Three things point to "c": 1879 has "c, see *c*, Alma 48"; 48c is
    the fortifications note, which matches "fortificaciones", while
    48e is "Cristianos"; and 52d/h/l cite "c, Alma 48" for the same
    topic. The transcribed "e" was a guess. **Editor may wish to
    review.**
  - **52f** "Véase 2r, Alma 22" is now **"Véase 2v, Alma 22"**, and
    Block 2 2933 now reads "Véase 2248" instead of 2244. At 1600dpi
    the image clearly shows "2v". 1920's own 22-2v is the narrow-pass
    list and cites "52:9", this very verse. The "2r" matched 1879
    ("see 2 r"), but under rule 26 the editions can letter differently
    and must be matched by content.
- **MISLABEL, FIXED (editor approved, 2026-09-24):** the entry "Alma
  52:5 immense (inmense) (inmenso en 1886)" was labeled wrongly on
  both sides; it now reads "immenso (inmenso)". 1920 prints "immenso" ("lo immenso de su número"), and the
  correct form is "inmenso". Should read "immenso (inmenso)".
- Footnotes 52a-52v: all other Block 1 entries match the image, and
  the Block 2 targets were checked (2920, 2823, 2237, 1003, 2424).

Errors logged this unit: 52:2 "a la ciudad", 52:12 "Ammarón", 52:36
"que hacer", and FAMILIA relativos "quién/dónde" con tilde (281).
Silent fixes: footnotes 52c (e to c) and 52f (2r to 2v), both blocks.
Flagged/open (needs editor's eyes):
1. **52:1, file 417, first line of the chapter:** the image prints
   "vigésimo—sexto" with a long EM DASH, not the hyphen used for every
   other ordinal ("vigésimo-séptimo" etc.; zoom-confirmed). 1886 has a
   plain hyphen. The transcription has a hyphen, and librodm.txt has
   no em dashes anywhere. **RESOLVED (editor, 2026-09-24): keep the
   hyphen; typesetting slip, not logged.**
2. **RESOLVED (editor, 2026-09-24): logged as FAMILIA relativos
   "quién/quiénes" y "dónde" con tilde.** The research:
   - The RAE Prontuario (1844, pp. 26-27) prescribes the accent only
     for interrogative/exclamative use, including a stressed indirect
     question, and never for the unstressed relative. The 1870 Grammar
     and modern RAE agree.
   - Pre-1844 RAE wording could not be accessed (RAE pages refused;
     the scholarly PDF didn't cover it). But no RAE norm at any date
     accented the relative.
   - Period practice: 1886 never accents the relative (355 plain
     quien/quienes and 146 plain donde outside questions; 0 dónde; the
     only 2 "Quién" are questions missing their opening "¿"). The
     Reina-Valera 1909 NT follows the 1844 rule exactly.
   - The Quijote corpus turned out to use MODERN spelling, so it is
     not period evidence.
   - Full scan of 1920: 267 relative "quién/quiénes" (about 80 of them
     reverential "Quién"; 4 in headings: the title page x2, the III
     Nefi subtitle x2, and IV Nefi's "QUIÉN ES HIJO DE NEFI") and 14
     relative "dónde", 281 in all. 14 genuine indirect questions (or
     "tener á quién" + infinitive) are correctly accented and listed
     as excluded.
   - Position-by-position check against 1886: automated, 276 of 281
     located, all plain, 0 accented. Visual spot check of the 1886
     images (the editor asked for about 10-12 plus 3-4 controls): 11
     relatives, all plain; 3 real-question controls, all visibly
     accented. A perfect match, so treated as confirmed.
   - The editor: "1920 is wrong and if the rules were pointed out Rey
     Pratt would have agreed." Kept as printed; librodm_cleaned
     removes the accent.

---

# Housekeeping (2026-09-24, after Alma 51)

- **"continuo" verb family, finished:** the two remaining verb forms
  missing their accent are now logged. III Nefi 26:12 "y continuo
  escribiendo" (file 562; 1886 file 555 has "contínuo", with the accent
  misplaced) and Éther 6:1 "yo, Moroni, continuo dando" (file 609; 1886
  file 601 has "continuo", so shared). Both zoom-confirmed as clean type
  with no accent. With 2 Nefi 15:11 "continuan" and Alma 50:34
  "continua", all 4 unaccented verb forms of "continuar" in the book
  are now logged. Every other "continua/continuo" is the adjective,
  which is correct.
- **Line lengths:** librodm.txt (72-character limit, rule 9) had 2
  Block 2 lines over the limit: 797 (I/II Nefi chapter list) and 1025
  (Omni "pequeñas planchas" note). librodm_foot.txt (79-character
  limit, rule 18) had 2 over: 14a/453 (one 128-character line) and
  21d/573 (88). All 4 re-wrapped. Only line breaks moved, and a script
  check confirmed no word changed. Both files now pass. The other 31
  Block 1 lines that check_lines.py flags are 73-78 characters, which
  is within Block 1's 79-character limit.
- **Viewer:** past-z footnote letters (51-2a etc.) now display as "2a"
  (build_viewer_data.py regex fix). Also fixed 3 Block 1 key typos in
  Mormón 9: "9-x/9-y/9-z" to "9x/9y/9z".

---

# Alma 51 (2026-09-24)

Pages: file 0413-0417 (book 391-395; "CAPÍTULO 51." mid-page 413;
v.37 sits alone at the top of page 417, just above "CAPÍTULO 52.").
Footnotes 51a-51z, 51-2a to 51-2k (2891-2927).

- Alma 51:1-37 body text, PDF pages 413-417. Checked word for word
  against the image. Matches librodm.txt except as noted below.
- Already logged: 51:1 "vigésimo quinto", 51:17 "humiliarles", 51:34
  "javalina", 51:36 "nu fuera". 51:29 "fué él que" is covered by the
  FAMILIA "él" por "el" entry. 51g "Mosiah 29" (no accent, as printed)
  is covered by the FAMILIA Mosíah/Mosiah entry.
- **NEW ERRORS LOGGED:**
  - 51:1 "se había establecida la paz" should be "establecido". The
    participle after "haber" never changes form. This is the only such
    instance in the book (7x "había/habían establecido" elsewhere).
    1886 (file 405) has "establecido", so the error is 1920-only.
  - 51:32 "los limites" should be "límites". The image shows clean
    type with no accent (zoom, page 416). It is the only unaccented
    instance, against 3 "límites". 1886 (file 409) has "límites", so
    the error is 1920-only.
- **SILENT FIXES (transcription slips):**
  - 51:20 "en sus ciudades, **y** á tomar armas": the "y" was missing
    but is clearly printed (zoom, page 415), and 1886 has it too.
    Google's OCR drops it, the same blind spot as 50:31.
  - 51:8 "por aquéllos que buscaban": the image has the accent (zoom,
    page 414). Google missed it and the transcription followed.
  - 51:33 "de Amalickíah": the image has the accent, tucked against
    the k (zoom, page 416). Google missed it. It is now the only
    "Amalickiah" left, apart from the already-logged Alma 46:7.
  - Footnote 51x "Véase m Alma 50" was missing its comma; the image
    prints "Véase m, Alma 50". Normalized.
- **Same slip elsewhere, fixed (outside this unit):** a grep for
  "Véase <letter> <Book>" with no comma found 2 more: Alma 18z
  ("Véase d Mosíah 4") and Alma 61g ("Véase h Omni 1"). Normalized
  silently under the footnote separator-punctuation rule. Block 2 is
  unaffected. The grep now finds none.
- **FAMILIA LOGGED (editor's decision, 2026-09-24):** 51:32 "país
  Abundancia" (no "de"). My first call ("house style") was rejected.
  Standard Spanish wants "de" after país + a proper name, and the bare
  form calques the English "land Bountiful". New master entry: FAMILIA
  "país X" sin "de". It covers 9 body instances: Abundancia x5 (1 Nefi
  17:6, Alma 22:33, 27:22 x2, 51:32), Jershon x2 (Alma 27:22, 27:24),
  Desolación x1 (Alma 46:17) and Shemlon x1 (Mosíah 10:7). There are 2
  more in the índice. 1886 has the identical split in the identical
  places, so the family is shared. Kept as printed. The `_cleaned`
  version will insert "de" for uniform place names, following the
  majority form.
- Not logged: 51:18 "anivelados" is a valid form in the DLE. 51:12 has a dot over
  the "y" in "y sucedía"; it is a speck.
- Footnotes 51d/51e/51-2c/51-2d print consecutive verses as "7, 8",
  "25, 26" and so on. They are transcribed as ranges under rule 23,
  which is correct. All Block 1 entries match the image apart from 51x
  above. Block 2 targets 2874, 2877, 1608, 1600, 2895, 2872, 2873,
  2823 and 2237 were checked. All are correct, and no resolution bugs
  were found.

Errors logged this unit: 51:1 establecida, 51:32 limites, FAMILIA
"país X" sin "de" (9 instances).
Silent fixes: 51:20 "y"; 51:8 aquéllos; 51:33 Amalickíah; footnote 51x
comma (+ 18z, 61g commas); 51:37 colon->period (speck).
Flagged/open: none (both resolved by the editor, 2026-09-24):
- 51:37 "Amalickíah:" -- the editor judged the upper dot a speck, so
  the mark is a period. Changed to "Amalickíah." silently (print
  defect, not logged).
- "país X" sin "de" -- logged as a FAMILIA entry (see above).

# Alma 50 (2026-09-24)

Pages: file 0409-0413 (book 387-391; "CAPÍTULO 50." mid-page 409,
chapter ends at the top of page 413, where "CAPÍTULO 51." begins).
Footnotes 50a-50z, 50-2a to 50-2c (2862-2890).

- Alma 50:1-40 body text, PDF pages 409-413. Checked word for word
  against the image. Matches librodm.txt except as noted below.
- Already logged: 50:2 "monotones", 50:28 "de. Lehi", 50:37
  "restablacida". 50:35 and 50:37 "él que" are covered by the FAMILIA
  "él" por "el" entry. 50-2c "Mosiah 29" (no accent, as printed) is
  covered by the FAMILIA Mosíah/Mosiah entry.
- **NEW ERROR LOGGED:** 50:34 "paso que continua á lo largo" should be
  the verb "continúa". The image shows clean type with no accent (zoom,
  page 412). 1886 (file 404) also prints "continua", so the error is
  shared. Same type as 2 Nefi 15:11 "continuan".
- **SILENT FIX (transcription slip):** 50:31 "huyendo y salvándose".
  The "y" was missing from librodm.txt but is clearly printed (zoom,
  page 412). Google's OCR also drops it, so the diff pilot could not
  catch it. 1886 has "huyendo y salvándose" too.
- **SILENT FIX (formatting):** verse 30 had been run onto the last
  line of v.29 ("él. 30. Y, he aquí..."). Split so v.30 starts its own
  line, as in the image.
- **SILENT FIX (transcription slip):** footnote 50p. The image prints
  "Versículos 26, 28, 36; 51:26; 55:33; 59:5." with no book name. That
  is the house style, as in 14f "Versículos 11-17; 22:14". The
  transcription had inserted "Alma" before 51:26. Removed it in both
  Block 1 (librodm_foot.txt) and Block 2 (2877).
- Not logged: 50:25 "respeto del país de Lehi" ("respecto de"). 1886
  words this verse differently, so this is 1920's own revision.
  "respeto" in the sense of "respecto" is an older sense listed in the
  DLE as "desus." (out of use), which counts as a period archaism
  (feedback_biblical_register_lag). 50:21 "abominaciones que habían
  entre ellos, que causaron": 1886 has "había ... causó"; this is a
  deliberate 1920 rewording, not a misprint.
- 50:23 has a mark over "primo" at the end of a line in "vigésimo-primo".
  Google reads "primo", and the mark is a speck. The text is correct.
- Block 1 footnotes 50a-50-2c: all match the image apart from 50p
  above. Block 2 targets 2823, 1003, 292, 1648, 2237, 253, 1608,
  2238, 2248 and the in-chapter references (2874, 2877) were checked.
  All are correct, and no resolution bugs were found.
- **Same slip elsewhere, fixed (outside this unit):** a grep for
  verses run onto the previous line found 3 more: Mosíah 7:27-28
  (file 202, "tierra; 28. Y ahora"), Alma 34:14-15 (file 363, "eterno,
  15. Y así Él") and III Nefi 29:8-9 (file 570, "jurado; 9. Por lo
  tanto"). The editor checked all three images on 2026-09-24: in each
  one the new verse starts its own line. Split them the same way as
  50:30. The last word of the earlier verse stays on its own line,
  because joining it to the line above would reach 73+ characters with
  the footnote markers. After the fix the grep finds no verse run-ons;
  its one remaining match is ordinary footnote text.

Errors logged this unit: 50:34 continua.
Silent fixes: 50:31 "y"; v.29/30 line split; footnote 50p "Alma" removed.
Also fixed: verse run-ons at Mosíah 7:28, Alma 34:15 and III Nefi 29:9.
Flagged/open: none.

# Alma 49 (2026-09-24)

Pages: file 0406-0409 (book 384-387; "CAPÍTULO 49." mid-page 406,
chapter ends mid-page 409 where "CAPÍTULO 50." begins)

- Alma 49:1-30 body text, PDF pages 406-409 — checked word-for-word
  against the image; matches librodm.txt except as noted.
- Already logged: 49:3 "inqudad" and "en parte." (punto por coma),
  49:10 "atarcan", 49:25 "surfrir", 49:27 "enfuerció"; 49:7
  "facilmente" and 49:26 "él de" covered by FAMILIA entries.
- **NEW ERRORS LOGGED:** 49:7 "habíendose" (1886 "habiéndose");
  49:10 "ejercito" (only unaccented instance vs 241; 1886 "ejército");
  49:28 "dío" (1886 "dió"), logged together with the only other
  instance, 2 Nefi 15:2 "mas dío uvas" (1886 "dió"); footnote 49t
  "Véase c, Alma 43" — wrong citation (43c is the land of Jershon; the
  subject, earthworks, is 48c, which the neighboring 49b/d/f/j/q all
  cite as "Véase c, Alma 48") — almost certainly a mis-set "48".
- **SILENT FIX (transcription slip)** — 49:6 "escudos y corázas": the
  image prints plain "corazas" (zoom, page 406); the accent came from
  Google's OCR. Removed.
- **MISLABEL (for the editor)** — errors-log entry "Alma 49:30 en
  parte. (en parte,)" — verse 30 has no "en parte"; it duplicates the
  49:3 entry. Not edited.
- 49:4 "4 Pero" (verse number with no period) — matches the image.
- Block 1 footnotes 49a-49z, 49-2a (2835-2861) — match the image.
  Block 2 targets 1796, 2823, 2719, 292, 2843, 1648, 2852, 2680, 1520
  verified (2854→2680 resolves as printed; see 49t above).

Errors logged this unit: 49:7 habíendose, 49:10 ejercito, 49:28 dío
(+2 Nefi 15:2), footnote 49t citation.
Silent fixes: 49:6 corazas.
Flagged/open: none new.

# Alma 48 (2026-09-24)

Pages: file 0403-0406 (book 381-384; "CAPÍTULO 48." mid-page 403,
chapter ends mid-page 406 where "CAPÍTULO 49." begins)

- Alma 48:1-25 body text, PDF pages 403-406 — checked word-for-word
  against the image; matches librodm.txt except as noted.
- Already logged: 48:6 "campamento." (punto por coma), 48:15 "Dios."
  (punto por coma), 48:16 "Senor"; and "Y, así" — but see mislabel
  note below.
- **NEW ERROR LOGGED** — 48:7 "Y sucedío" (accent on the wrong vowel;
  1886 "sucedió"); logged together with the only other instance,
  Alma 6:1 "Ahora sucedío" (1886 also "sucedió").
- **SILENT FIX (transcription slip)** — 48:8 "cercarles alrededor de
  sus ciudades": the image and Google both read "al rededor" (two
  words, as 1920 prints it 27 times); restored.
- 48:2 "el país, tanto Nefitas" — at zoom the mark after "país" is a
  comma (short tail), not a period; matches transcription.
- **MISLABEL (for the editor)** — errors-log entry "Alma 48:4  Y, así
  (Y así)" is actually verse 5 ("5. Y, así nombró capitanes", image
  page 404); verse 4 has no "Y, así". Not edited.
- **FLAGGED** — 48:3 "para ir á pelear" (PDF page 404, ~y 650-690):
  the image prints "irá  pelear" — the "á" is set tight against "ir"
  with the word space falling after it (a misplaced space, i.e. "irá"
  = merged "ir á"). Transcription has "ir á". Narrow-space-vs-merge
  call per feedback_narrow_space_vs_merge — needs the editor's look.
- **FLAGGED** — 48:15 "ó en otros términos que si fueren" (PDF page
  405, ~y 660-690): the image shows a colon-like mark after
  "términos" ("términos : que") — upper dot clear, lower dot sitting
  low near the baseline; Google omits it and the transcription has no
  colon. Genuine colon vs. speck — needs the editor's look.
  **RESOLVED (editor, 2026-09-24):** both flags.
  - 48:3: editor confirmed "irá" is printed as one word — the gap
    between "ir" and "á" is the same as inside "ira" on the line
    above. 1886 (file 396) prints "para ir á pelear". Transcription
    reverted to "irá pelear" and LOGGED as a 1920-exclusive error.
  - 48:15: editor confirmed a real colon ("términos:") — it only looks
    high because the neighboring "o" sits low. 1886 (file 397) also
    prints "términos: que". Transcription slip: colon restored,
    silently (no log entry).
- Block 1 footnotes 48a-48n (2821-2834) — match the image (48c's long
  citation list and 48j "43:23, 24" already normalized). Block 2
  targets 2424, 1003, 2709, 2778, 2728, 253, 378 verified.

Errors logged this unit: 48:7 (+ Alma 6:1) "sucedío".
Silent fixes: 48:8 "al rededor".
Flagged/open: none (both resolved by editor 2026-09-24).

# Alma 47 (2026-09-23)

Pages: file 0400-0403 (book 378-381; "CAPÍTULO 47." mid-page 400,
chapter ends mid-page 403 where "CAPÍTULO 48." begins)

- Alma 47:1-36 body text, PDF pages 400-403 — checked word-for-word
  against the image; matches librodm.txt except as noted.
- Already logged: 47:1 "acompanaban", 47:11 "quisó", 47:13 "compos",
  47:14 "dispertaron", 47:34 "satisfacieron", 47:36 "tiendo".
- **NEW ERRORS LOGGED:** 47:20 "la cuidad de Nefi" (1886 "ciudad");
  47:26 "éllos se han huido" (1886 "ellos"; only other standalone
  "éllos" is the logged Alma 25:2); 47:35 "todo el pais" (shared with
  1886; 1920 has only 6 "pais"); new master entry **FAMILIA
  órdenes/ordenes** — 7 unaccented (Alma 47:2, 3, 8, 16, 21; 52:16;
  56:18) vs 5 accented in 1920, while 1886 accents all 12.
- **SILENT FIX (transcription slip)** — 47:32 "y ellos se escaparon)":
  the image prints "escaparon.)" (period inside the parenthesis,
  zoom-confirmed, Google agrees); period restored.
- 47:12 "Y vino á suceder que" — the comma position after "suceder" is
  under an ink blot; transcribed without comma, left as is.
- **SILENT FIX (transcription slip)** — 47:4 "quería Amalickiah" and
  47:19 "á Amalickiah": both images clearly print "Amalickíah" with the
  accent (zoom, pages 400/402); Google drops the accent where the "í"
  kerns into the "k", and the transcription had followed it. Accent
  restored in both. Caution for later chapters: other unaccented
  "Amalickiah" in librodm.txt (e.g. Alma 51, line ~17718) may be the
  same Google-induced slip — check each against its image.
- **FLAGGED** — 47:36 "de lós Lamanitas" (PDF page 403, ~y1545-1560):
  the image shows an acute-shaped mark over the "o"; transcription has
  "los" and Google reads "los". Candidate for the "acento agudo
  espurio" family (like Alma 56:56 "lós") OR a speck — needs the
  editor's look before logging.
  **RESOLVED (editor, 2026-09-23):** speck — lighter than the real
  accent marks. "los" stands as transcribed; no change, no log entry.
- Block 1 footnotes 47a-47s (2802-2820) — match the image (47l prints
  "Mosiah" with the "í" mashed/overprinted; transcribed "Mosiah" as
  Google reads it). Block 2 targets 292, 1003, 2289 verified.

Errors logged this unit: 47:20 cuidad, 47:26 éllos, 47:35 pais, FAMILIA
órdenes/ordenes (7).
Silent fixes: 47:32 missing period before ")".
Silent fixes also: 47:4, 47:19 Amalickíah accent restored.
Flagged/open: none (47:36 "lós" resolved as a speck).

# Alma 46 (2026-09-23)

Pages: file 0396-0399 (book 374-377; "CAPÍTULO 46." at the top of page
396, chapter ends on page 399 — Alma 47 starts at the top of file 400)

- Alma 46:1-41 body text, PDF pages 396-399 — checked word-for-word
  against the image; matches librodm.txt exactly.
- Already logged: 46:5 "guidos", 46:7 "Amalickiah", 46:10 "envío",
  46:13 "ciñiéndose" and "Cristanos", 46:19 "se adelanto", 46:22
  "arojaron", 46:25 "posteirdad", 46:7 footnote b "Alma 43:44" (1879
  "Alma 43, 44"). Covered by FAMILIA entries: 46:8 "facilmente"
  (-mente sin tilde), 46:26 "lenguage" (-age), 46:35 "vino a suceder"
  (vino á/a suceder — Alma 46:35 already listed there).
- Block 1 footnotes 46a-46-2h (2768-2801), PDF pages 396-399 — checked
  against the image; all match (print-side separators "Véase e; Mosíah
  29", "Versículos 12, 13" already normalized).
- Block 2 — targets 1520, 1608, 2709, 2719, 783, 2228, 1131, 2770,
  2772, 292, 1600, 1502 all verified against their Block 1 entries.
- **ERROR LOGGED (editor, 2026-09-23)** — footnote 46-2h (2801)
  "Véase g, Mosíah 25" on "Sumo-Sacerdotes" is a wrong citation: Mosíah
  25g (1502) is on "volvieron otra vez", and Mosíah 25 has no
  high-priest note at all; the right target is Mosíah 26g (1520, "Alma,
  que era el Sumo Sacerdote"), the note 46a cites for the same term.
  1879 has the identical error ("2h, see g, Mos. 25"; its own Mosiah
  25g is on "returned again"), so it is inherited, but per the editor
  a wrong citation is logged regardless of whether 1879 shares it.
  Preserved as printed; Block 2 still resolves as printed (→1502).
- 46:21/35/39-41 "hubieron" (pluralized impersonal haber) and 46:27
  "el resto… son estos disidentes" — match image; period usage, not
  logged.

Errors logged this unit: footnote 46-2h wrong citation (Mosíah 25 →
should be 26), inherited from 1879.
Flagged/open (needs editor's eyes): none

# Alma 45 (2026-09-23)

Pages: file 0393-0395 (book 371-373; "CAPÍTULO 45." + italic summary
begin mid-page 393, chapter ends at the bottom of page 395 — Alma 46
starts at the top of file 396)

- Alma 45 heading summary + 45:1-24 body text, PDF pages 393-395 —
  checked word-for-word against the image; matches librodm.txt.
- 45:1 "excessivo", 45:13 "vivien", 45:20 "suceeer" and "Jueses",
  45:22 "pertenecia" and "iglesais" — all already logged.
- **NEW ERROR LOGGED** — Alma 45:16 "cuando ya se haya llenada la
  medida", PDF page 395: participle agreeing with "medida" after
  "haber" (must be invariable "llenado"); 1886 (file 387) prints
  "llenado" — 1920-exclusive.
- Alma 45:4 "¿Crees tú en Jesu Cristo, Él que ha de venir?" — the
  capitalized form of the "él"-for-"el" pattern, which the FAMILIA
  "él" por "el" entry's original lowercase-only count had missed. Swept
  the whole book for capital "Él de/que": 29 more article/relative
  uses added to the master entry (11 genuine-pronoun uses excluded;
  Google OCR dropped the accent on 4 capitals — Alma 5:48, Mormón 6:22,
  7:5, Éther 4:12 — each confirmed accented in the 1920 image), plus
  2 "Él Señor" (accented article before a noun: Mosíah 12:24, shared
  with 1886; III Nefi 22:10, 1920-only). Family total now 187.
- 45:21 "las muchas pequeñas disensiones y disturbios que habían
  habido" (pluralized impersonal haber) — matches image; a very common
  period/colloquial usage, not logged.
- Block 1 footnotes 45a-45m (2755-2767), PDF pages 393-395 — checked
  against the image; match (print-side separator oddities "Alma, 37.",
  "Moroni. 9.", "I Nefi12" already normalized).
- Block 2 — targets 1559, 783, 79, 249, 1003, 1790, 1141 all verified.
- **FLAGGED** — footnote 45l (2766), PDF page 395: the print reads
  "Véasc c, Alma 8" at 5x zoom — final letter looks like an open "c"
  with no crossbar; could be a genuine wrong sort (c for e) or a
  broken "e". Google OCR reads "Véase". Kept as "Véase" per the
  correct-spelling tiebreak; needs the editor's look (if genuine "c",
  it's a misspelled footnote word → log).
  **RESOLVED (editor, 2026-09-23):** damaged "e", not a "c" —
  "Véase" stands as transcribed; no change, no log entry.
- 45:4 follow-up: 1886 image (file 386) prints "¿Crées tú en
  Jesu-Cristo, el que ha de venir?"; modern edition "¿Crees en
  Jesucristo, que ha de venir?". 1886 OCR comparison of all 29
  capitalized "Él que" instances added to the FAMILIA entry (20 "el",
  6 "él" unverified, 3 undetermined); editor confirmed all are logged.

Errors logged this unit: Alma 45:16 "llenada" (new); FAMILIA "él" por
"el" extended with 31 capitalized/"Él Señor" instances.
Flagged/open (needs editor's eyes): none (45l resolved: damaged "e").

# Alma 44 (2026-09-23)

Pages: file 0391-0393 (book 369-371; "CAPÍTULO 44." at the top of
page 391, chapter ends mid-page 393 where "CAPÍTULO 45." begins)

- Alma 44:1-24 body text, PDF pages 391-393 — checked word-for-word
  against the image; matches librodm.txt except as noted below.
- **NEW ERROR LOGGED** — Alma 44:3 "sucede así a causa de nuestra
  religión", PDF page 391: preposition printed without its accent
  (zoom: clean plain "a" right after the 44b superscript; Google also
  reads "a causa"); 1886 (file 383) prints "á cáusa" — 1920-exclusive;
  1920 itself has "á causa" 406x vs "a causa" 3x. Same type as the
  already-logged Alma 15:17 / 22:21 / Éther 2:14 entries.
- **SILENT FIX (transcription slip, footnote marker placement)** —
  Alma 44:14, PDF page 392: the image prints superscript j before
  "Aun de la manera…" (footnote 44j = "Versículo 18", i.e. the
  soldier's prophecy fulfilled in v.18), but librodm.txt had [2745]
  before "con" in "salgáis con alianza". Moved [2745] to "Aun". The
  1879 English parallel confirms: j on "Even as this scalp…", k on
  "covenant". The small heavy mark the 1920 print has before "con"
  corresponds to no footnote (Google OCR reads it as a quote mark) —
  a stray mark, not transcribed.
- Alma 44:10 "devlovió" — already logged, see errors in 1920.txt.
- Alma 44:18 "rapidamente" — already covered by the FAMILIA adverbios
  en -mente sin tilde master entry.
- Alma 44:5 "esa libertad que nos una á nuestras tierras" (subjunctive
  where the 1879 reads "which binds us") and 44:8 "toma… y
  permítanos" (tú→usted switch) — both match the image and are shared
  with 1886 (file 383/384); valid Spanish forms, not logged.
- Alma 44:9 "Dios Quién" (capitalized relative for the deity) —
  matches image; house style, not logged.
- Block 1 footnotes 44a-44s (2736-2754), PDF pages 391-393 — checked
  against the image; all match (comma-joined verse lists already
  normalized per rule 23).
- Block 2 — traced every "Véase" target (253, 2709, 2719, 2741, 2744,
  2699, 1648, 6); all correct.

Errors logged this unit: Alma 44:3 "a causa" (new).
Silent fixes: footnote marker [2745] moved from "con" (v.14 end) to
"Aun" (v.14 start).
Flagged/open (needs editor's eyes): none

# Alma 43 (2026-09-23)

Pages: file 0385-0390 (book 363-368; "CAPÍTULO 43." begins near the
bottom of page 385 after Alma 42:31, chapter ends at the bottom of
page 390 — Alma 44 starts at the top of file 391)

- Alma 43:1-54 body text, PDF pages 385-390 — checked word-for-word
  against the image; matches librodm.txt except as noted below.
- Alma 43:9 "niños." (punto por coma) and "previlegios"; 43:10
  "Laminitas"; 43:30 "unico"; 43:48 "emancipacion"; 43:52 missing
  final period after "Lehi"; footnotes 2t "Rivere Oste" and 2u "oste"
  — all already logged, see errors in 1920.txt.
- Alma 43:21 "mucho mayor que él de los Nefitas" (article "el"
  printed with accent), PDF page 387 — first logged as a new error
  (clean accent at zoom, Google reads "él", 1886 file 380 prints
  "el"), then **REVERSED the same day** on the internal-consistency
  check (feedback_errors_log_diligence): 1920 sets the article before
  "de"/relative "que" as "él" essentially everywhere — " él de " 33x
  vs " el de " 0x in the body, "en él que" 21x vs "en el que" 0x; the
  only unaccented "el que" instances (3) are the nominalizing "el que
  + subjunctive" ("me aflige el que se levanten"), a different
  construction. That is 1920 house style, not an error → no entry. The
  same construction at Alma 62:6 ("mayor que él de los partidarios",
  file 449; 1886 file 442 prints "el") was confirmed in the image and
  likewise NOT logged. **For the editor:** three existing entries
  log this same house-style form as errors and now look inconsistent
  with it — Alma 40:6 "él de" (shared with 1886 even), Mormón 6:21
  "en él que" (2x) and Éther 12:38 "en él que". Not removed
  unilaterally; your call whether to drop them or keep all ~50
  instances as one documented family.
  **FINAL (editor, 2026-09-23):** after the research (RAE: article
  "el" never takes the diacritic; no period source endorses "él de";
  1886 uses "el" in ~141 of the same 156 spots; modern edition "el"),
  the editor ruled it a "gringismo" — a second-language speaker's error,
  not a legitimate period variant — and asked for it to be LOGGED, text
  preserved as printed. Logged as one master entry, FAMILIA "él" por
  "el", in errors in 1920.txt: 156 article/relative instances (all
  confirmed "él" by Google OCR of 1920), ~29 genuine-pronoun "él de/que"
  excluded, a "¿Quién es él que...?" doubtful subgroup noted but
  included. The Alma 40:6 / Mormón 6:21 / Éther 12:38 entries now point
  to it; Alma 40:6's "él de en 1886" was wrong (1886 image, file 371,
  prints "el de" at both 40:6 and 40:9) and is corrected. Lesson: the
  "overwhelming internal consistency = house style" rule only clears a
  form that has period legitimacy; a consistent form that breaks
  grammar with no attestation is a systematic error, not house style.
- **FLAGGED** — Alma 43:27 "Y ocurrió; que Moroni hizo...", PDF page
  388 (~y 1295-1320, x 540-600). librodm.txt and Google OCR both read a
  semicolon. At zoom the mark is a normal comma with a small, faint dot
  up and to its right: measure_accent_mark.py gives the upper dot
  17 px, offset right of the comma (comma x 14-21, dot x 20-25),
  whereas a genuine semicolon on the same page ("su campo ;", v.23)
  has an upper dot of 45 px sitting directly over its comma (both x
  8-16). The 1920 house style also spaces semicolons (" ;"), and this
  mark is unspaced like a comma. 1886 (file 380) prints "Y ocurrió,
  que" — the standard formula everywhere. Evidence points to comma +
  speck (a print defect → silent fix to "ocurrió,"), but since Google
  also reads ";" this was left untouched for the editor's own look.
  **RESOLVED (editor, 2026-09-23):** editor confirmed on inspection —
  too small for a semicolon's dot and not aligned with the comma; it is
  a speck. Silently fixed to "Y ocurrió, que" in librodm.txt (print
  defect, no errors-log entry).
- Alma 43:24 "quién informó" (accented relative) — matches image;
  house style (7 ", quién <verb>" vs 0 unaccented in librodm.txt), not
  logged.
- Block 1 footnotes 43a-43-3f (2678-2735), PDF pages 386-390 — checked
  against the image; all match. 43d "Vease" (unaccented) matches the
  image as printed and is carried through to Block 2. Footnote
  separators (43-2p "Alma 44; 9", 43-3d "Véase g; Alma 2", markers with
  missing comma on page 390) were already normalized. Consecutive-verse
  citations printed with a comma ("23, 24", "34, 35", "48, 49") are
  correctly written as hyphen ranges per rules-doc rule 23.
- Block 2 — traced every "Véase" target (1520, 2424, 2359, 2427, 967,
  1608, 2268, 1229, 1647, 1648, 2033, 2699, 2709, 2719) to its Block 1
  footnote; all correct. **One fix:** 2709 (43-2f) still carried the
  unresolved letter citation mid-entry ("…Alma 44:5; Véase m, Mosíah
  29; Alma 46:12-20…") — resolved to "Véase 1608;" (Mosíah 29m),
  matching the existing convention for mid-entry resolutions (e.g. 174,
  247, 389). Same bug class as the Mosíah-pass cross-reference fixes.
  Noticed while grepping: 4 more unresolved mid-entry letter citations
  remain elsewhere in Block 2 — 4013 ("Véase 2j, III Nefi 15"), 4036
  ("Véase h, Omni 1"), 4038 ("Véase o, II Nefi 25"), 4297 ("Véase o,
  Éther 1; también véase d, II Nefi 1") — not touched here; fix when
  the pass reaches them, or in one sweep if the editor prefers.

Errors logged this unit: FAMILIA "él" por "el" master entry (156
instances book-wide, incl. Alma 43:21), per editor's ruling above.
Silent fixes: Block 2 entry 2709 resolution; Alma 43:27 "ocurrió;" →
"ocurrió," (speck, confirmed by editor).
Flagged/open (needs editor's eyes): none (43:27 resolved by editor).

## Alma 43 follow-up — cleanup of issues seen outside the chapter (2026-09-23)

At the editor's request ("log or fix all issues you saw"):

- Block 2 unresolved mid-entry letter citations, now resolved:
  4036 "Véase h, Omni 1" → "Véase 1003"; 4038 "Véase o, II Nefi 25" →
  "Véase 653"; 4297 "Véase o, Éther 1; también véase d, II Nefi 1" →
  "Véase 4287; también véase 249". 4013 ("Véase 2j, III Nefi 15") left
  unresolved on purpose — already logged as a 1920 citation error
  (III Nefi 15 has no "2j").
- Footnote 519 (II Nefi 19e, file 120): **transcription slip** — the
  image prints "véase 2b, Mosíah 7" (superscript 2b, zoom-confirmed;
  Google also dropped the "2"), but librodm_foot.txt had "véase b",
  which left Block 2 unresolved and would have pointed at the wrong
  note (Mosíah 7b = Zarahemla; 7-2b 1172 = Christ as God, fitting
  "Poderoso Dios"). Fixed Block 1 to "2b" and Block 2 to "véase 1172".
- librodm_foot.txt line 433 (continuation of 9i, 366): en-dash in
  "Mosíah 16:2–5,11" normalized to a hyphen (Block 2 already had one).
- Missing space after ";" in footnote citations, 20 entries in both
  blocks (3221, 3341, 3357, 3362, 3372-3378, 3633, 3661, 3663, 3805,
  3817, 3873, 3915, 4036-4038) — normalized to "; " per file convention
  (image check on page 445 shows "25 ; 39", spaced). Excluded 3482 and
  4226, whose errors-log entries quote the misprint verbatim
  ("5:9,12,1;7:8-10", "18-7;27"). Rewrapped the three lines this pushed
  over 72 chars (12b/3663 both blocks, 20o/3817).
- **For the editor — not changed:** a scan for comma-joined consecutive
  verses (rule 23 says "24,25" → "24-25" regardless of print) finds ~90
  entries across the whole document still in comma form, including
  in already-proofread chapters (e.g. Alma 40m "Versículos 19,20", 1
  Nefi 8b "11:8,9") and in 437-631 pipeline pages (III Nefi 14y
  "24,25", 11s "1:2,3", IV Nefi "13,14", Mormón "8:10,11"). Since it
  apparently hasn't been enforced, left for the editor to decide
  whether to apply rule 23 in one sweep.

## Alma 43 follow-up 2 — editor approved all three (2026-09-23)

1. **FAMILIA Véase/Vease** master entry added to errors in 1920.txt
   (after the Versículos/Versiculos family): 49 unaccented "Vease"/
   "vease" vs 2154 accented, clustered in notes 1039-1095 (end of
   Palabras de Mormón + Mosíah 1-2, file pages 183-186). Confirmed as
   printed: Google OCR of 1920 reads "Vease" on those pages, and a zoom
   of page 185 (Mosíah 1f/1g/1k/1l) shows clean unaccented type; 43d
   confirmed on page 386. Preserved as printed.
2. errors in 1920.txt line 524: "Alma 43:42 footnote 2u, oste (oste)"
   → correction fixed to "(oeste)".
3. **Rule 23 applied book-wide:** comma-joined consecutive verses
   merged into hyphenated ranges in both footnote blocks — 162 lines
   (83 Block 1, 79 Block 2), e.g. "11:8,9" → "11:8-9", "Versículos
   58,65,66,73,74" → "58,65-66,73-74", "III Nefi 8:8-10,14,24,25" →
   "…,14,24-25". Merged only when at least one side is a single verse;
   two adjacent printed ranges left as printed (4561 Moroni 7a
   "Versículos 21-39,40-44,45-48" — distinct passages). Logged
   misprints untouched: "Isaías 52; 9,10" (III Nefi 20d, no colon, so
   not matched) — its errors-log correction updated to "52:9-10".
   Rescan finds no remaining cases.
   Side observation while verifying (NOT changed, pre-existing): a
   Block 1 vs Block 2 comparison of non-cross-reference entries shows a
   handful of old drift cases, e.g. 3184 Block 1 "III Nefi 26:6-11" vs
   Block 2 "Véase 298"; 14 "I Nefi 2:4." vs "I Nefi 2:4" (missing final
   period); 1405 "Versículos, 10-11." vs "Versículos 10-11."; 3004
   "Versículo 1O." vs "10."; 2141 "16-17, 29" vs "16-17,29"; 2550 "IV
   Nefi1:1" vs "IV Nefi 1:1". Worth a dedicated Block 1/Block 2
   reconciliation pass.
- **FLAGGED** — Alma 47s (2820), file page 403: transcribed "Véasé t,
  Alma 24:30" (and Google reads "Véasé"), but at 6x zoom the mark over
  the final "e" looks like a small round dot, not the slanted accent
  stroke on the first "é" of the same word — possible speck. Not
  logged, not changed; needs the editor's look. (If genuine, it belongs
  with the misplaced-accent singles like Alma 10e "Veáse".)
  **RESOLVED (editor, 2026-09-23):** speck — too small for an accent
  mark. Silently fixed to "Véase" in both blocks (librodm_foot.txt 47s,
  librodm.txt Block 2 2820); print defect, no errors-log entry.


# Alma 42 (2026-09-23)

Pages: file 0382-0385 (book 360-363; chapter 42 body runs from mid
page 382 through the top of page 385, where "CAPÍTULO 43." begins
mid-page)

- Alma 42:1-31 body text, PDF pages 382-385 — checked word-for-word
  against the image, matches librodm.txt exactly.
- Alma 42:11 footnote n, "nurieran" (murieran), PDF page 383 —
  already logged, see errors in 1920.txt.
- Block 1 footnotes 42a-42-2i (2643-2677), PDF pages 382, 383, 384,
  385 — checked word-for-word against the image. One silent fix:
  footnote 42v (2664, "Véase 2m, Alma 12") was missing its comma
  after "2m" in librodm_foot.txt ("Véase 2m Alma 12"); confirmed
  present in the image via zoom crop (workspace/_tmp_alma42_v_zoom.png,
  not kept) and corrected per the footnote-separator-punctuation
  convention (silent fix, no log entry — see
  feedback_footnote_separator_punct_silent).
- Block 2 resolutions for all of chapter 42's cross-references
  (2643-2677, referencing Mosíah 2/3/4, II Nefi 2/9/11, Jacob 6, and
  several Alma 12 "2a"/"2m" second-cycle footnotes) — individually
  traced each Block 1 "Véase X, Book N" citation to its target
  footnote's sequential number and verified against librodm.txt's
  Block 2 entry; all correct, no resolution bugs found.
- Verse 19's odd phrasing ("¿habría pues quién miedo tuviere de morir
  por la muerte que hiciere?") — matches the image exactly; not a
  transcription error, just how the 1920 text reads.
- "Mosiah" (unaccented) in footnote 42y (2667, "Véase j, Mosiah 3")
  — matches image; this unaccented form appears ~113 times throughout
  librodm_foot.txt alongside ~508 accented "Mosíah" instances, an
  existing mixed pattern in the original print's own footnote
  citations, not specific to this chapter — not logged as a new
  finding.

Errors logged this unit: none (one existing error already covered;
one silent punctuation fix made).
Flagged/open (needs editor's eyes): none

# Alma 3 (2026-09-20)

Pages: file 0264-0266 (book 242-244)

- Alma 3:2 "granados", PDF page 264 — already logged, see errors in
  1920.txt.
- Alma 3:2 "destruídos", PDF page 264 — already logged, see errors in
  1920.txt.
- Alma 3:3-4 footnotes a-e (1663-1667), PDF page 264 — checked,
  matches image; Block 2 resolution for 1664 ("Véase g, Alma 2")
  correctly points to 1648 (Alma 2's own footnote g about the río
  Sidón).
- Alma 3:5-16 body + footnotes f-l (1668-1674), PDF page 265 —
  checked, matches image; Block 2 resolutions for 1669-1672 (cross-refs
  to I Nefi 1/2 and self-references) all verified correct (1669→1647,
  1670/1671→11, 1672→6).
- Alma 3:14 "malades", PDF page 265 — already logged, see errors in
  1920.txt.
- Alma 3:17 "siemiente" 2x, PDF page 265-266 — already logged, see
  errors in 1920.txt.
- Alma 3:19 "vieseis", PDF page 266 — already logged, see errors in
  1920.txt.
- Alma 3:18-27 body + footnotes m-p (1675-1678), PDF page 266 —
  checked, matches image; Block 2 resolutions for 1677 ("Véase m,
  Jacob 6") and 1678 ("Véase q, Mosíah 2") verified correct (→951,
  →1090).
- "Puesque" (Alma 3:27), PDF page 266 — archaic contraction of
  "puesto que", used dozens of times throughout librodm.txt; house
  style, not an error.

Errors logged this unit: none (all findings were already-documented
1920 misprints).
Flagged/open (needs editor's eyes): none

# Alma 4 (2026-09-20)

Pages: file 0267-0269 (book 245-247; chapter 4 body runs through the
top of page 269, verse 20, before "CAPÍTULO 5." begins mid-page)

- Alma 4:2 "aflijido" x2, PDF page 267 — already covered under
  FAMILIA j-por-g master entry in errors in 1920.txt.
- Alma 4:3 "juicos", PDF page 267 — already logged, see errors in
  1920.txt.
- Alma 4:1-9 footnotes a-k (1679-1689), PDF page 267 — checked,
  matches image after zoom-verifying several ambiguous superscript
  letters (a→h Omni 1, e→g Alma 2, g→g Mosíah 26, j→c Mosíah 6); all
  Block 2 resolutions verified correct (1679→1003, 1682→378,
  1683→1648, 1684→1517, 1685→1520, 1686→378, 1687→1639, 1688→1141),
  content of each target footnote cross-checked for thematic fit
  (baptism, ordination, riches) — no resolution bugs.
- Alma 4:6 "orgullercerse", PDF page 267 — already logged, see errors
  in 1920.txt.
- Alma 4:12 "aflijidos", PDF page 268 — already covered under FAMILIA
  j-por-g master entry.
- Alma 4:13 "profeciá", PDF page 268 — already logged, see errors in
  1920.txt.
- Alma 4:14 "Jesu Cristo" (unhyphenated), PDF page 268 — known
  legitimate archaic form throughout the edition, not an error.
- Alma 4:11-20 footnotes l-x (1690-1702), PDF page 268-269 — checked,
  matches image (zoom-verified l/m→k, n/o→j Jacob 2, q→"g, y j" II
  Nefi 9, t→e Mosiah 29 [no tilde, matches image — FAMILIA
  Mosíah/Mosiah pattern, already covered]); all Block 2 resolutions
  verified correct, no resolution bugs.
- Alma 4:20 "order" (orden), PDF page 269 — already logged, see
  errors in 1920.txt; recurs in the Alma 5 heading/subtitle
  immediately following on the same page ("santa order de Dios").

Errors logged this unit: none (all findings were already-documented
1920 misprints or established house-style/archaism patterns).
Flagged/open (needs editor's eyes): none

# Alma 5 (2026-09-20)

Pages: file 0269 (tail)-0275 (book 247-253; chapter 5 runs from
mid-page 269 through verse 62 on page 275, where "CAPÍTULO 6."
begins)

- Alma 5:3-5 footnotes a-e (1703-1712), PDF page 269 — checked,
  matches image; fixed a transcription-side punctuation slip (5f/1708
  "Mosíah 23:1-3," had a trailing comma instead of the image's period,
  in both blocks) — silent fix, not a 1920 defect. All Block 2
  resolutions verified correct.
- Alma 5:7-19 footnotes k-w (1713-1726), PDF page 270 — checked,
  matches image after zoom-verifying several ambiguous superscript
  letters (all confirmed as transcribed: g/j → II Nefi 9, h → II Nefi
  31, j → II Nefi 9's "j" not "i"); all Block 2 resolutions verified
  correct with thematic cross-checks.
- Alma 5:19 "una corazón", PDF page 270 — already logged, see errors
  in 1920.txt.
- Alma 5:20-27 body + footnotes x-2a, PDF page 271 — checked, matches
  image.
- Alma 5:22 "or paraseis", PDF page 271 — already logged, see errors
  in 1920.txt.
- Alma 5:28-37 body + footnotes 2b-2e, PDF page 272 — checked,
  matches image.
- Alma 5:29 "quisera", PDF page 272 — NEW finding, logged to errors
  in 1920.txt (1886 confirms "quisiera", so 1920-exclusive; a
  different instance from the already-logged Mosíah 1:7 "quisera",
  not previously documented).
- Alma 5:37 "ingreídos", PDF page 272 — already logged, see errors in
  1920.txt.
- Alma 5:38 "eschuchareis", PDF page 272 — NEW finding, logged to
  errors in 1920.txt; verified against 1886 (pages_1886/page_0265.png)
  which reads the identical "eschucháreis" — SHARED/inherited error,
  unlike the two other "eschuchar-" misprints already logged (1 Nefi
  14:1, 1 Nefi 16:3) which are 1920-exclusive. Noted 3 more
  unverified "eschuch-" instances remaining elsewhere in the document
  (II Nefi 9 line 2209, II Nefi 12 line 2462, Isaiah/II Nefi 20 line
  4485) for a future pass.
- Alma 5:39-49 body + footnotes 2f-2q, PDF page 273 — checked,
  matches image after zoom-verifying ambiguous letters (2o → Mosíah
  27's "t", not "i"); all Block 2 resolutions verified correct.
- Alma 5:41 "vos", PDF page 273 — already logged, see errors in
  1920.txt.
- Alma 5:47 "muestros", PDF page 273 — already logged, see errors in
  1920.txt.
- Alma 5:48 "firmamente", PDF page 273 — already logged, see errors
  in 1920.txt.
- Alma 5:48 "Jesu Cristo" (unhyphenated), PDF page 273 — known
  legitimate archaic form, not an error.
- Alma 5:50-62 body + footnotes 2r-3a, PDF page 274-275 — checked,
  matches image; fixed a transcription-side punctuation slip (5-2y/
  1753 "Véase 2e" was missing its trailing period per the image) in
  librodm_foot.txt — silent fix. All Block 2 resolutions verified
  correct (an apparent mismatch for 2v/2w was traced to a grep
  collision with 2 Nefi 5's identically-keyed footnotes, not an
  actual error — the real Alma 5 entries correctly read "Véase 2s."
  and "Véase 2e.").
- Alma 5:53 "vestras", PDF page 274 — already logged, see errors in
  1920.txt.
- Alma 6:1-4 body + footnotes a-d, PDF page 275 — checked, matches
  image; Block 2 resolutions verified correct (peeked ahead since the
  chapter-5 footnote block and chapter-6's body share page 275; full
  Alma 6 proofread still pending as its own unit).

Errors logged this unit: Alma 5:29 "quisera" (quisiera); Alma 5:38
"eschuchareis" (escuchareis, shared with 1886).
Flagged/open (needs editor's eyes): none

# Alma 6 (2026-09-20)

Pages: file 0275 (book 253; the entire chapter fits on one page,
between the tail of Alma 5's footnote block and "CAPÍTULO 7." further
down the same page)

- Alma 6:1-4, PDF page 275 — checked, matches image (already covered
  by the Alma 5 unit's page-275 peek; re-confirmed here as the
  chapter's own unit).
- Alma 6:1 "elders", PDF page 275 — already logged, see errors in
  1920.txt.
- Alma 6:5-8 body + footnotes e-k (1760-1766), PDF page 275-276 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks (e→Mosíah 27t fasting, f/g/j→Alma 2's
  own g/m for río Sidón/valle de Gideón, k→Mosíah 26g santa orden).
- Noted in passing on page 276 (Alma 7:3, next unit): "esparanza" —
  already logged, see errors in 1920.txt; not acted on here, belongs
  to the Alma 7 unit.

Errors logged this unit: none (only finding was already-documented).
Flagged/open (needs editor's eyes): none

# Alma 7 (2026-09-20)

Pages: file 0276-0279 (book 254-257; chapter 7 runs from the top of
page 276 through verse 27, "CAPÍTULO 8." beginning mid-page 279)

- Alma 7:1-2 body + footnotes a-b, PDF page 276 — checked, matches
  image.
- Alma 7:3 "habíaias", "esparanza", "estabáis" x2, PDF page 276-277 —
  already logged, see errors in 1920.txt.
- Alma 7:5 "he aqui", PDF page 277 — NEW finding, logged to errors in
  1920.txt. This is one of the instances flagged as unverified in the
  existing Alma 32:37 "he aqui" master note (line 11625 at the time of
  that finding); verified against 1886 (pages_1886/page_0269.png,
  "porque hé aquí, que mi gozo") which is accented — 1920-EXCLUSIVE
  error, matching the established recurring pattern.
- Alma 7:6 "puestro", PDF page 277 — already logged, see errors in
  1920.txt.
- Alma 7:6-12 footnotes c-g (1769-1774), PDF page 277 — checked,
  matches image after zoom-verifying an ambiguous letter (7d → Alma
  5's second-cycle "2t", not a first-cycle letter — confirmed by
  thematic fit and correct Block 2 resolution to 1748); FAMILIA
  Mosíah/Mosiah pattern instance (7g "Mosiah 14:3-5", no tilde) noted,
  already covered generically.
- Alma 7:13-21 body + footnotes h-r (1774-1785), PDF page 277-278 —
  checked, matches image; all Block 2 resolutions verified correct
  (1775→375 Alma 7:13 self-cite, 1782→384, 1785→372 which itself
  cites back "Alma 7:21" — strong confirmation of correct resolution).
- Alma 7:15 "facilmente", PDF page 278 — already covered under
  FAMILIA adverbios en -mente master entry.
- Alma 7:15 "bautizmo", PDF page 278 — already logged, see errors in
  1920.txt.
- Alma 7:22-27 body + footnote s-u (1785-1787), PDF page 279 —
  checked, matches image.
- Alma 7:24 "esparanza", PDF page 279 — already logged, see errors in
  1920.txt.
- Alma 8:1-2 body + footnotes a-c, PDF page 279 — checked, matches
  image; Block 2 resolutions verified correct (peeked ahead since
  chapter 7's tail and chapter 8's opening share page 279; full Alma
  8 proofread still pending as its own unit).

Errors logged this unit: Alma 7:5 "he aqui" (he aquí, shared 1920-
exclusive pattern; verified against 1886).
Flagged/open (needs editor's eyes): none

# Alma 8 (2026-09-20)

Pages: file 0279-0282 (book 257-260; chapter 8 runs from mid-page 279
through verse 32, "CAPÍTULO 9." beginning mid-page 282)

- Alma 8:3-14 body + footnotes d-n (1791-1801), PDF page 279-280 —
  checked, matches image after zoom-verifying an ambiguous letter (8k
  → II Nefi 32's "e", not "c" as first misread); all Block 2
  resolutions verified correct.
- Alma 8:15 "regocijate", "proque", PDF page 280-281 — already
  logged, see errors in 1920.txt.
- Alma 8:17 "juicos", PDF page 281 — NEW finding, logged to errors in
  1920.txt. Verified against 1886 (pages_1886/page_0274.png, "juicios"
  correct) — 1920-exclusive; same family as the already-logged Alma
  4:3 "juicos", different instance.
- Alma 8:18 "cuidad" (for "ciudad"), PDF page 281 — NEW finding,
  logged to errors in 1920.txt. Verified against 1886 (same page,
  "ciudad" correct) — 1920-exclusive. Noted a wider unverified pattern
  of the same ciudad→cuidad transposition elsewhere in librodm.txt
  (candidate lines ~8563, 9781, 17071, 19568, 31322) for a future
  pass.
- Alma 8:21 "Ysucedió" (missing space, "Y sucedió"), PDF page 281 —
  NEW finding, logged to errors in 1920.txt. Zoom-confirmed genuine
  zero-width fusion (not a narrow space), matching the same defect
  class as the already-logged Helamán 16:23 "ápesar".
- Alma 8:16-25 footnotes o-u (1802-1808), PDF page 281 — checked,
  matches image; all Block 2 resolutions verified correct with
  thematic cross-checks.
- Alma 8:26-32 body + footnotes v-2a (1809-1814), PDF page 281-282 —
  checked, matches image after zoom-verifying ambiguous letters (8x/8y
  → self-reference/Mosíah 27's "t", not "i" as first misread); all
  Block 2 resolutions verified correct.
- Alma 8:31 "puder", PDF page 282 — already logged, see errors in
  1920.txt.
- Alma 9:1-2 body + footnotes a-b, PDF page 282 — checked, matches
  image; Block 2 resolutions verified correct (peeked ahead since
  chapter 8's tail and chapter 9's opening share page 282; full Alma 9
  proofread still pending as its own unit).

Errors logged this unit: Alma 8:17 "juicos" (juicios); Alma 8:18
"cuidad" (ciudad); Alma 8:21 "Ysucedió" (Y sucedió, word fusion).
Flagged/open (needs editor's eyes): none

# Alma 9 (2026-09-20)

Pages: file 0282-0286 (book 260-264; chapter 9 runs from mid-page 282
through verse 34, "CAPÍTULO 10." beginning mid-page 286)

- Alma 9:1-2 body + footnotes a-b, PDF page 282 — checked, matches
  image (already covered by the Alma 8 unit's page-282 peek;
  re-confirmed here as the chapter's own unit).
- Alma 9:3-14 body + footnotes c-g (1817-1821), PDF page 283 —
  checked, matches image; Block 2 resolutions verified correct
  (including the already-documented missing-letter print defect at 9g
  — citation text present, superscript "g" glyph itself never
  printed, no transcription change needed).
- Alma 9:7 "interpidez", "atrvidamente", PDF page 283 — already
  logged, see errors in 1920.txt.
- Alma 9:12 "visitá", PDF page 283 — already logged, see errors in
  1920.txt.
- Alma 9:15-22 body + footnotes h-o (1822-1829), PDF page 284 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks.
- Alma 9:15 "so" (for "os"), PDF page 284 — already logged, see
  errors in 1920.txt.
- Alma 9:23-32 body + footnotes p-v (1830-1836), PDF page 285 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 9:25 "en reino" (for "el reino"), PDF page 285 — already
  logged, see errors in 1920.txt.
- Alma 9:33-34 body, PDF page 286 — checked, matches image.
- Alma 10:1-7 body + footnotes a-e, PDF page 286 — checked, matches
  image (peeked ahead since chapter 9's tail and chapter 10's opening
  share page 286; full Alma 10 proofread still pending as its own
  unit).

Errors logged this unit: none (all findings were already-documented
1920 misprints).
Flagged/open (needs editor's eyes): none

# Alma 10 (2026-09-20)

Pages: file 0286-0289 (book 264-267; chapter 10 runs from mid-page
286 through verse 32, "CAPÍTULO 11." beginning mid-page 289)

- Alma 10:1 "Ammonihah" (for "Ammoníhah"), PDF page 286 — already
  logged, see errors in 1920.txt.
- Alma 10:2-9 body + footnotes a-h (1837-1844), PDF page 286-287 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks.
- Footnote 10e "Veáse" (typo for "Véase"), PDF page 286 — already
  logged, see errors in 1920.txt.
- Alma 10:10-17 body + footnotes i-l (1845-1848), PDF page 287 —
  checked, matches image.
- Alma 10:17 "occurrió" (for "ocurrió"), PDF page 288 — NEW finding,
  logged to errors in 1920.txt. Verified against 1886
  (pages_1886/page_0280.png, "Mas occurrió" — same double-cc/double-rr
  misprint) — SHARED/inherited error, same family as the already-
  logged 1 Nefi 13:20, 1 Nefi 18:15, Alma 55:4, and IV Nefi 1:40
  instances. Noted 3 more unverified candidate lines (~5542, 8449,
  18146) for a future pass.
- Alma 10:18-27 body + footnotes m-q (1849-1853), PDF page 288 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 10:24 "muestras" (for "nuestras"), PDF page 288 — already
  logged, see errors in 1920.txt.
- Alma 10:28 redundant sentence ("Y dice ahora que no ha hablado...
  Y dice ahora que no ha hablado..."), PDF page 288-289 — already
  logged (shared with 1886, not a 1920-only defect), see errors in
  1920.txt.
- Alma 10:28-32 footnotes r-u (1854-1857), PDF page 289 — checked,
  matches image; all Block 2 resolutions verified correct.
- Alma 11:1-4 body + footnotes a-d, PDF page 289 — checked, matches
  image (peeked ahead since chapter 10's tail and chapter 11's opening
  share page 289; full Alma 11 proofread still pending as its own
  unit — note the errors log already flags footnotes 11q-y as
  duplicated across pages 269/270, to watch for when that unit runs).

Errors logged this unit: Alma 10:17 "occurrió" (ocurrió, shared
1920/1886 misprint).
Flagged/open (needs editor's eyes): none

# Alma 11 (2026-09-20)

Pages: file 0289-0292 (book 267-270; chapter 11 runs from mid-page
289 through verse 46, "CAPÍTULO 12." beginning at the bottom of page
292)

- Alma 11:1-4 body + footnotes a-d, PDF page 289 — checked, matches
  image (already covered by the Alma 10 unit's page-289 peek).
- Alma 11:5-20 body + footnotes e-k (1862-1868), PDF page 290 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 11:12 "exrom", 11:14 "computatión", PDF page 290 — already
  logged, see errors in 1920.txt.
- Alma 11:19 "shublones" (for "shiblones"), PDF page 290 — NEW
  finding, logged to errors in 1920.txt. Verified against 1886
  (pages_1886/page_0283.png, "tres shu-blones") — SHARED/inherited
  error; the rest of the chapter uses "shiblón"/"shiblum" with "i" in
  both editions, isolating this plural to the one instance with "u".
- Alma 11:21-39 body + footnotes l-q,r-y (1869-1882), PDF pages
  290-292 — checked, matches image with two fixes: (1) footnote 11u's
  "Véase n. II Nefi 9." had a stray period where the image clearly
  shows a comma — silent punctuation fix in librodm_foot.txt; (2) a
  missing "y" in the body at verse 39 ("del cielo de la tierra" →
  "del cielo y de la tierra") — transcription-side slip, silently
  restored to match the image. All other Block 2 resolutions verified
  correct with thematic cross-checks.
- Footnotes 11q-y duplicated across pages 269/270 (file 291/292) —
  already logged as a known print anomaly. NEW finding this unit: the
  two duplicate copies of footnote "w" actually DISAGREE with each
  other — page 269 reads "Véase h, II Nefi 31." while page 270 reads
  "Véase d, II Nefi 31." (zoom-confirmed on both, 8x). The body
  context (v.44, "...Eterno Dios, para ser juzgados según sus obras")
  fits II Nefi 31h (judgment/eternal-life doctrine) much better than
  31d (the Lamb's baptism scene, I Nefi 11:27), but since this is a
  contradiction between two printed copies of the same original rather
  than a plain transcription-vs-image mismatch, it was NOT resolved
  unilaterally — current transcription keeps "d" (matching the page
  270 copy) and the discrepancy is logged in errors in 1920.txt for
  the editor's own call.
- Alma 12:1 body, PDF page 292 — checked, matches image (peeked ahead
  since chapter 11's end and chapter 12's opening share page 292; full
  Alma 12 proofread still pending as its own unit).

Errors logged this unit: Alma 11:19 "shublones" (shiblones, shared
1920/1886 misprint).
Flagged/open (needs editor's eyes): Alma 11 footnote "w" — the two
duplicate print copies (pages 269/270) give different target letters
("h" vs "d") for the II Nefi 31 cross-reference; content favors "h"
but left as printed ("d") pending editor decision — see errors in
1920.txt.
**RESOLVED (editor, 2026-10-04): the intended note is II Nefi 31k.**
1879 (file 275) reads "w, see k, II. Nep. 31.", and 31k (778) itself
cites Alma 11:44. Both 1920 copies are wrong (the "h" is probably a worn
"k"). Block 1 kept as printed ("Véase d"); Block 2 changed from 771 to
778; the existing errors-log entry is annotated as a 1920 error (for
_cleaned: "Véase k, II Nefi 31.").

# Alma 12 (2026-09-20)

Pages: file 0292 (tail)-0297 (top) (book 270-275; chapter 12 runs
from mid-page 292 through verse 37, "CAPÍTULO 13." beginning mid-page
297)

- Alma 12:1-6 body + footnotes a-h (1883-1890), PDF page 292-293 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 12:7 "pueieran", 12:8 "para sel", PDF page 293 — already
  logged, see errors in 1920.txt.
- Alma 12:9 "sondados" (for "son dados"), PDF page 294 — NEW finding,
  logged to errors in 1920.txt. The current transcription read "son
  dados" (two words, matching 1886) but the 1920 image
  (pages_1920/page_0294.png, zoom-confirmed) clearly prints
  "sondados" as one fused word — 1886 (pages_1886/page_0286.png) has
  the correct two-word form, so this is 1920-EXCLUSIVE, same word-
  fusion family as Alma 8:21 "Ysucedió". Restored the transcription to
  match the actual image (this had silently drifted to the "corrected"
  1886 reading, the same regression pattern noted at 1 Nefi 1:16).
- Alma 12:9-18 body + footnotes i-p (1891-1898), PDF page 294 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 12:14 "presencía", PDF page 294 — already logged, see errors
  in 1920.txt.
- Alma 12:16 "moirirá", "justica", PDF page 295 — already logged, see
  errors in 1920.txt.
- Alma 12:19-24 body + footnotes q-2b (1899-1910), PDF page 295 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 12:22 "peridido", 12:24 "concdeido", PDF page 295 — already
  logged, see errors in 1920.txt.
- Alma 12:25-33 body + footnotes 2c-2n (1911-1922), PDF page 296 —
  checked, matches image; found and fixed a Block 2 resolution bug:
  footnote 12-2k's "Véase o, II Nefi 9" (1919) had resolved to 3729
  (Helamán 16's own "o") instead of 372 (the correct II Nefi 9o) —
  silently corrected, not a 1920 print error.
- Alma 12:31 "transgresado", PDF page 296 — already logged, see
  errors in 1920.txt.
- Alma 12:32 missing verse-number period ("32  Por tanto" with no
  period), PDF page 296 — NEW finding, logged to errors in 1920.txt.
  Zoom-confirmed genuinely absent (clean type); 1886
  (pages_1886/page_0289.png) has the period — 1920-exclusive.
- Alma 12:33-37 body + footnotes 2o-2v (1923-1930), PDF page 297 —
  checked, matches image; all Block 2 resolutions verified correct
  (including two self-references to the now-fixed 1919).
- Alma 12:36 "envie", "so", PDF page 297 — already logged, see errors
  in 1920.txt.
- Alma 13:1 body, PDF page 297 — checked, matches image; "Senor Dios"
  (missing tilde) noted but not logged yet at this point (peeked ahead
  since chapter 12's end and chapter 13's opening share page 297; full
  Alma 13 proofread still pending as its own unit — logged during that
  unit, see below).

Errors logged this unit: Alma 12:9 "sondados" (son dados, 1920-
exclusive, restored from a drifted/corrected transcription); Alma
12:32 missing verse-number period (1920-exclusive).
Flagged/open (needs editor's eyes): none

# Alma 13 (2026-09-20)

Pages: file 0297 (tail)-0300 (book 275-278; chapter 13 runs from
mid-page 297 through verse 31, "CAPÍTULO 14." beginning at the very
bottom of page 300)

- Alma 13:1 "Senor Dios" (missing tilde), PDF page 297 — NEW finding,
  logged to errors in 1920.txt. Verified against 1886
  (pages_1886/page_0290.png, "Señor Dios" correct) — 1920-exclusive;
  distinct from the existing FAMILIA "Señor con acento espurio"
  master entry (Sénor/Séñor), since here the tilde is simply absent
  rather than misplaced.
- Alma 13:2 "Sacerdores" (for "Sacerdotes"), PDF page 297 — NEW
  finding, logged to errors in 1920.txt. Verified against 1886 (same
  page, "Sacerdotes" correct) — 1920-exclusive.
- Alma 13:1-7 footnotes a-h (1931-1938), PDF page 297 — checked,
  matches image; all Block 2 resolutions verified correct.
- Alma 13:8-12 body + footnotes i-v (1939-1952), PDF page 298 —
  checked, matches image after zoom-verifying five ambiguous
  superscript letters (i/k/p/r/t all → Mosíah 26's "g", not "o" as
  first misread — confirmed by identical, thematically-correct Block 2
  resolution to 1520 in all five cases); all other resolutions
  verified correct.
- Alma 13:9 "Sumo Sacerdotes" (for "Sumo-Sacerdotes"), 13:10 same,
  PDF page 298 — already logged, see errors in 1920.txt.
- Alma 13:13-22 body + footnotes w-2f (1953-1962), PDF page 299 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 13:16 "Sénor" (spurious accent), 13:20 "destrución", PDF page
  299 — already logged, see errors in 1920.txt.
- Alma 13:23-31 body + footnotes 2g-2n (1963-1970), PDF page 300 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks.
- Alma 13:26 "vienda" (for "venida"), PDF page 300 — already logged,
  see errors in 1920.txt.

Errors logged this unit: Alma 13:1 "Senor Dios" (missing tilde,
1920-exclusive); Alma 13:2 "Sacerdores" (Sacerdotes, 1920-exclusive).
Flagged/open (needs editor's eyes): none

# Alma 14 (2026-09-21)

Pages: file 0301-0304 (book 279-282; chapter 14 runs from the top of
page 301 through verse 29, "CAPÍTULO 15." beginning mid-page 304)

- Alma 14:1-8 body + footnotes a-i (1971-1979), PDF page 301 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 14:3 "deschacerse", PDF page 301 — already logged, see errors
  in 1920.txt.
- Footnote 14h "Versiculos" (missing tilde), PDF page 301 — already
  logged, see errors in 1920.txt.
- Alma 14:9-18 body + footnotes j-u (1980-1991), PDF page 302 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 14:19-27 body + footnotes v-2c (1992-1999), PDF page 303 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 14:26 "calmó" (for "clamó"), PDF page 303 — already logged,
  see errors in 1920.txt.
- Alma 14:28 "dirijieron" (j for g), PDF page 304 — already covered
  under the FAMILIA j-por-g master entry, which specifically notes
  1886's own inconsistency at this exact verse ("dirigieron" with g);
  no new entry needed.
- Alma 14:28-29 footnotes 2d-2h, PDF page 304 — checked, matches
  image; all Block 2 resolutions verified correct.
- Alma 15:1-4 body + footnotes a-f, PDF page 304 — checked, matches
  image (peeked ahead since chapter 14's end and chapter 15's opening
  share page 304; full Alma 15 proofread still pending as its own
  unit).

Errors logged this unit: none (all findings were already-documented
1920 misprints or established house-style patterns).
Flagged/open (needs editor's eyes): none

# Alma 15 (2026-09-21)

Pages: file 0304 (tail)-0306 (top) (book 282-284; chapter 15 runs
from mid-page 304 through verse 19, "CAPÍTULO 16." beginning mid-page
306)

- Alma 15:1-4 body + footnotes a-d, PDF page 304 — checked, matches
  image (already covered by the Alma 14 unit's page-304 peek).
- Alma 15:5-10 body + footnotes e-k (2009-2014), PDF page 305 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 15:11 "salto" (for "saltó"), PDF page 305 — NEW finding,
  logged to errors in 1920.txt. Zoom-confirmed genuinely unaccented,
  clean type; grammatically the sentence requires the past-tense verb.
  1886 phrases this sentence differently ("se puso de pié en un
  salto"), so no direct letter-for-letter comparison is possible —
  classified 1920-exclusive by the 1920 sentence's own grammar. This
  is the only occurrence of this verb form in the whole document, so
  no internal comparison was available either.
- Alma 15:11-16 body + footnotes l-s (2015-2023), PDF page 305 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 15:17 "ya a humillarse" (missing tilde on the prepositional
  "á" before an infinitive), PDF page 305-306 — NEW finding, logged to
  errors in 1920.txt. Verified against 1886 (pages_1886/page_0298.png,
  "ya á humillarse" correct) — 1920-exclusive.
- Alma 15:17-19 footnotes t-u, PDF page 306 — checked, matches image;
  Block 2 resolutions verified correct.
- Alma 16:1-7 body + footnotes a-h, PDF page 306 — checked, matches
  image (peeked ahead since chapter 15's end and chapter 16's opening
  share page 306; full Alma 16 proofread still pending as its own
  unit).

Errors logged this unit: Alma 15:11 "salto" (saltó, 1920-exclusive by
grammar); Alma 15:17 "ya a humillarse" (ya á humillarse, 1920-
exclusive).
Flagged/open (needs editor's eyes): none

# Alma 16 (2026-09-21)

Pages: file 0306 (tail)-0308 (top) (book 284-286; chapter 16 runs
from mid-page 306 through verse 21, "CAPÍTULO 17." beginning mid-page
308)

- Alma 16:1-7 body + footnotes a-h, PDF page 306 — checked, matches
  image (already covered by the Alma 15 unit's page-306 peek).
- Alma 16:8-12 body + footnotes i-r (2034-2043), PDF page 307 —
  checked, matches image after zoom-verifying an ambiguous letter (16t
  → self-reference to Alma 15's own "t", not "i" as first misread —
  confirmed correct, cites forward to this very chapter); all Block 2
  resolutions verified correct.
- Alma 16:11 "cadaveres" (missing tilde), PDF page 307 — already
  logged, see errors in 1920.txt.
- Alma 16:13-17 body + footnotes s-x (2044-2049), PDF page 307-308 —
  checked, matches image. Traced through the already-logged "footnote
  w missing from the text" defect in detail: the body has no marker
  at all at verse 14 ("acepción de personas"), and the sequential
  number that would be "w" (2048) is instead anchored at verse 16
  ("no había desigualdad") with content (Mosíah 18:19-29 etc.,
  equality/no-partiality theme) that fits verse 16 far better than
  verse 14 — consistent with the existing entry's framing (the
  superscript glyph itself never printed at its rightful spot), not a
  mislocated citation. No new entry needed.
- Alma 16:14 "acepcíon" (missing tilde), PDF page 308 — already
  logged, see errors in 1920.txt.
- Alma 16:15 "circumvecina", PDF page 308 — already covered under the
  FAMILIA circum- master entry.
- Alma 16:18 "comision" (missing tilde), PDF page 308 — already
  logged, see errors in 1920.txt.
- Alma 16:18-21 footnotes y-2b (2050-2053), PDF page 308 — checked,
  matches image after zoom/Block-2-confirming an ambiguous letter (16y
  → Mosíah 26's "g", not "o" as first misread); all resolutions
  verified correct.
- Alma 17:1-2 body + footnotes a-d, PDF page 308 — checked, matches
  image (peeked ahead since chapter 16's end and chapter 17's opening
  share page 308; full Alma 17 proofread still pending as its own
  unit).

Errors logged this unit: none (all findings were already-documented
1920 misprints or established house-style/print-defect patterns).
Flagged/open (needs editor's eyes): none

# Alma 17 (2026-09-21)

Pages: file 0308 (tail)-0312 (book 286-290; chapter 17 runs from
mid-page 308 through verse 39, "CAPÍTULO 18." beginning at the very
bottom of page 312)

- Alma 17:1-2 body + footnotes a-d, PDF page 308 — checked, matches
  image (already covered by the Alma 16 unit's page-308 peek).
- Alma 17:3-11 body + footnotes e-p (2058-2069), PDF page 308-309 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks.
- Alma 17:4 "veread" (for "verdad"), PDF page 309 — already logged,
  see errors in 1920.txt.
- Alma 17:6 "Mosiah" (no tilde), PDF page 309 — already covered under
  FAMILIA Mosíah/Mosiah master entry.
- Alma 17:12-20 body + footnotes q-z (2070-2079), PDF page 310 —
  checked, matches image after zoom/Block-2-confirming an ambiguous
  letter (17t → Alma 9's "j", not "i" as first misread) and correctly
  parsing two letters (x, y) initially missed in a long two-line
  citation; all resolutions verified correct.
- Alma 17:21-31 body + footnotes 2a-2e (2080-2084), PDF page 311 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 17:31 "no nos mate" (missing final period), PDF page 311 —
  already logged, see errors in 1920.txt.
- Alma 17:32-39 body + footnotes 2f-2m (2085-2092), PDF page 312 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 17:33 "rodeandolos" (for "rodeándolos"), PDF page 312 — NEW
  finding, logged to errors in 1920.txt. Verified against 1886
  (pages_1886/page_0304.png, "rodeándolos" correct) — 1920-exclusive.

Errors logged this unit: Alma 17:33 "rodeandolos" (rodeándolos,
1920-exclusive).
Flagged/open (needs editor's eyes): none

# Alma 18 (2026-09-21)

Pages: file 0313-0316 (top) (book 291-294; chapter 18 runs from the
top of page 313 through verse 43, "CAPÍTULO 19." beginning mid-page
316)

- Alma 18:1-9 body + footnotes a-h (2093-2100), PDF page 313 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 18:9-19 body + footnotes i-u (2101-2113), PDF page 314-315 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 18:12 "observo" (for "observó"), PDF page 314 — already
  logged, see errors in 1920.txt.
- Alma 18:20 "hernamos" (for "hermanos"), PDF page 315 — already
  logged, see errors in 1920.txt.
- Footnote 18w "Cópias delas planchas de bronce" (missing space) —
  transcription-side slip, not a 1920 print defect; the image clearly
  shows "de las" with normal spacing (pages_1920/page_0315.png).
  Silently fixed in both librodm_foot.txt and librodm.txt.
- Alma 18:34-43 body + footnotes v-2d (2114-2120), PDF page 315-316 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 19:1-5 body + footnotes a-b, PDF page 316 — checked, matches
  image (peeked ahead since chapter 18's end and chapter 19's opening
  share page 316; full Alma 19 proofread still pending as its own
  unit).

Errors logged this unit: none (all findings were already-documented
1920 misprints or transcription-side slips silently corrected).
Flagged/open (needs editor's eyes): none

# Alma 19 (2026-09-21)

Pages: file 0316 (tail)-0320 (top) (book 294-298; chapter 19 runs
from mid-page 316 through verse 36, "CAPÍTULO 20." beginning mid-page
320)

- Alma 19:1-5 body + footnotes a-b, PDF page 316 — checked, matches
  image (already covered by the Alma 18 unit's page-316 peek).
- Alma 19:5-13 body + footnotes c-h (2125-2130), PDF page 317 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 19:14-22 body + footnotes i-p (2131-2138), PDF page 318 —
  checked, matches image. Two footnote entries (l, m) initially looked
  merged/misread on a first pass but Block 2 cross-checks confirmed
  both resolve correctly and distinctly (l→Alma 17-2d, m→Alma 17-2b).
- Alma 19:22 "espadav" (for "espada"), PDF page 318 — already logged,
  see errors in 1920.txt.
- Alma 19:22-31 body + footnotes q-u (2139-2143), PDF page 319 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 19:30 "he aqui" (missing accent), PDF page 319 — NEW finding,
  logged to errors in 1920.txt. This is one of the instances flagged
  as unverified in the existing Alma 32:37 "he aqui" master note
  (line 13451 at the time of that finding); verified against 1886
  (pages_1886/page_0311.png, "hé aqui" — also unaccented on "aqui")
  — SHARED/inherited error, unlike most other instances of this
  pattern which are 1920-exclusive.
- Alma 19:32-36 body + footnote v (2144), PDF page 319-320 — checked,
  matches image; Block 2 resolution verified correct.
- Alma 20:1-7 body + footnotes a-j, PDF page 320 — checked, matches
  image (peeked ahead since chapter 19's end and chapter 20's opening
  share page 320; full Alma 20 proofread still pending as its own
  unit).

Errors logged this unit: Alma 19:30 "he aqui" (he aquí, shared with
1886).
Flagged/open (needs editor's eyes): none

# Alma 20 (2026-09-21)

Pages: file 0320 (tail)-0323 (top) (book 298-301; chapter 20 runs
from mid-page 320 through verse 30, "CAPÍTULO 21." beginning at the
top of page 323)

- Alma 20:1-7 body + footnotes a-j, PDF page 320 — checked, matches
  image (already covered by the Alma 19 unit's page-320 peek).
- Alma 20:8-17 body + footnotes k-r (2155-2162), PDF page 321 —
  checked, matches image after Block-2-confirming an ambiguous letter
  (20q → Alma 17's "w", not "v" as first misread — the target content
  itself forward-cites "Alma 20:14-15", confirming the correct letter);
  all resolutions verified correct.
- Alma 20:8 "encontraton" (for "encontraron"), PDF page 321 — already
  logged, see errors in 1920.txt.
- Alma 20:18-30 body + footnotes s-2d (2163-2174), PDF page 322 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 20:28 "vino a suceder" (missing tilde), PDF page 322 — this
  was one of the three unverified instances named in the existing
  FAMILIA "vino á suceder" master entry. Verified against 1886
  (pages_1886/page_0314.png, "Y vino a suceder" — also unaccented) —
  SHARED/inherited error, matching the pattern of the other two
  already-verified instances (Mosíah 8:4, 10:3). Updated the master
  entry with this finding; two instances (Alma 46:35, III Nefi 4:7)
  remain unverified for future units.
- Alma 20:29 "cútis" (spurious accent), PDF page 322 — already logged,
  see errors in 1920.txt.
- Alma 21:1-7 body + footnotes a-m, PDF page 323 — checked, matches
  image (peeked ahead since chapter 20's end and chapter 21's opening
  share page 323; full Alma 21 proofread still pending as its own
  unit).

Errors logged this unit: none (Alma 20:28 updated an existing FAMILIA
master entry rather than creating a new one).
Flagged/open (needs editor's eyes): none

# Alma 21 (2026-09-21)

Pages: file 0323-0325 (top) (book 301-303; chapter 21 runs from the
top of page 323 through verse 23, "CAPÍTULO 22." beginning mid-page
325)

- Alma 21:1-7 body + footnotes a-m, PDF page 323 — checked, matches
  image (already covered by the Alma 20 unit's page-323 peek).
- Alma 21:8-19 body + footnotes n-x (2188-2198), PDF page 324 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks (including forward-citations to this
  very chapter and to Alma 20).
- Alma 21:9 "lá" (spurious accent on "la", "y lá expiación de su
  sangre") — NEW finding, logged to the existing FAMILIA "acento
  agudo espurio" master entry (extended from 10 to 12 instances).
  Verified against 1886 (pages_1886/page_0316.png, "la expiacion"
  correct) — 1920-exclusive. While researching this pattern, found a
  SECOND, independent, previously-undiscovered instance from a much
  earlier chapter: Alma 1:1 "quién pugnó lá buena batalla" (PDF page
  257, book page 235) — also verified against 1886
  (pages_1886/page_0250.png, "pugnó la buena batalla" correct) as
  1920-exclusive. Both added to the master entry.
- Alma 21:17 "benedecirles" (for "bendecirles") — NEW finding, logged
  to errors in 1920.txt. Zoom-confirmed genuine extra "e"
  (pages_1920/page_0324.png); 1886 (pages_1886/page_0316.png) has the
  correct spelling — 1920-exclusive.
- Alma 21:20-23 body + footnotes y-z (2199-2200), PDF page 325 —
  checked, matches image; Block 2 resolutions verified correct.
- Alma 21:21 "alredeor" (for "alrededor"), PDF page 325 — already
  logged, see errors in 1920.txt.
- Alma 21:23 "zelosos" (archaic z/c spelling) — checked internal
  consistency (4 "zeloso(s)" vs 1 "celoso" elsewhere in librodm.txt);
  majority house-style archaism, not an error.
- Alma 22:1-4 body + footnotes a-i, PDF page 325 — checked, matches
  image (peeked ahead since chapter 21's end and chapter 22's opening
  share page 325; full Alma 22 proofread still pending as its own
  unit).
- Alma 22:2 "deciéndole" (for "diciéndole"), PDF page 325 — already
  logged, see errors in 1920.txt.

Errors logged this unit: Alma 21:9 and Alma 1:1 "lá" (spurious
accent, added to the FAMILIA acento agudo espurio master entry);
Alma 21:17 "benedecirles" (bendecirles, 1920-exclusive).
Flagged/open (needs editor's eyes): none

# Alma 22 (2026-09-21)

Pages: file 0325-0328 (book 303-307; chapter 22 runs from mid-page
325 through verse 35, "CAPÍTULO 23." beginning near the bottom of
page 328)

- Alma 22:1-4 body + footnotes a-i, PDF page 325 — checked, matches
  image (already covered by the Alma 21 unit's page-325 peek).
- Alma 22:2 "deciéndole", PDF page 325 — already logged, see errors
  in 1920.txt.
- Alma 22:4 "el Espíritu de Señor" (missing "l" from "del", with an
  unusually wide type gap in its place) — NEW finding, logged to
  errors in 1920.txt. Zoom-confirmed (pages_1920/page_0325.png); 1886
  (pages_1886/page_0317.png) has "del Señor" complete — 1920-
  EXCLUSIVE, unlike the already-logged 1 Nefi 1:12 instance of this
  same pattern, which is shared with 1886.
- Alma 22:5-14 body + footnotes j-v (2210-2222), PDF page 326 —
  checked, matches image after Block-2-confirming three ambiguous
  letters (22l→Alma 15's "t" [forward-cites this very verse], 22r→II
  Nefi 9's "g,j", 22u→Mosíah 5's "c" — all first misread at low
  resolution, all confirmed correct); all resolutions verified
  correct.
- Alma 22:14 missing footnote "t" — already logged, see errors in
  1920.txt.
- Alma 22:15-24 body + footnotes w-2d (2223-2230), PDF page 326-327 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 22:18 "cayo" (for "cayó") — NEW finding, logged to errors in
  1920.txt. Verified against 1886 (pages_1886/page_0319.png, "cayó"
  correct) — 1920-exclusive.
- Alma 22:21 "fueran a llamar" (missing tilde on prepositional "a")
  — NEW finding, logged to errors in 1920.txt. Verified against 1886
  (same page, "fueran á llamar" correct) — 1920-exclusive.
- Alma 22:23 "ministróles" (for "ministrarles") — already logged
  (word-choice error, confirmed again against 1886, same page:
  "empezó á ministrarles"), but the transcription's FIRST occurrence
  in the verse was missing the accent the image clearly shows
  ("ministróles" with tilde, confirmed by zoom, matching the SECOND
  occurrence already transcribed correctly) — silently corrected to
  match the image; updated the existing errors-log entry to record
  the accent accurately.
- Alma 22:25-35 body + footnotes 2e-2v (2231-2248), PDF page 327-328
  — checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks.
- Alma 22:27 and 22:30 "extendia" (for "extendía"), 22:32
  "Anundancia" (for "Abundancia") — already logged, see errors in
  1920.txt.

Errors logged this unit: Alma 22:4 "el Espíritu de Señor" (missing
"l", 1920-exclusive); Alma 22:18 "cayo" (cayó, 1920-exclusive); Alma
22:21 "fueran a llamar" (fueran á llamar, 1920-exclusive). Also
updated the existing Alma 22:23 "ministróles" entry with the correct
accent and fixed a matching transcription-side drift.
Flagged/open (needs editor's eyes): none

# Alma 23 (2026-09-21)

Pages: file 0328 (tail)-0330 (book 307-309; chapter 23 runs from the
bottom of page 328 through verse 18, "CAPÍTULO 24." beginning at the
top of page 330)

- Alma 23:1-3 body + footnotes a-f (2249-2254), PDF page 328-329 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 23:1 "prepredicación", 23:3 "patrtes" — already logged, see
  errors in 1920.txt.
- Alma 23:4-18 body + footnotes g-s (2255-2267), PDF page 329-330 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks (including a forward-citation to this
  chapter's own verse 12, confirming 10d/1213's target).
- Alma 23:6 "Espírtu", 23:7 "escharon" — already logged, see errors
  in 1920.txt.
- Alma 23:10 "pais" (no tilde) — investigated (only 6 unaccented
  instances vs 938 accented "país" in the whole document), but 1886
  at the same location (pages_1886/page_0321.png) freely mixes
  accented and unaccented "pais" throughout its own text, so this
  doesn't show a clear 1920-specific defect pattern — not logged;
  flagged here for awareness in case a future pass wants to survey
  the other 5 unaccented instances (lines ~7580, 7695, 14417, 17131,
  21896).
- Alma 24:1-4 body + footnotes a-e, PDF page 330 — checked, matches
  image (peeked ahead since chapter 23's end and chapter 24's opening
  share page 330; full Alma 24 proofread still pending as its own
  unit).

Errors logged this unit: none (all findings were already-documented
1920 misprints).
Flagged/open (needs editor's eyes): none

# Alma 24 (2026-09-21)

Pages: file 0330 (tail)-0333 (book 309-312; chapter 24 runs from the
top of page 330 through verse 30, "CAPÍTULO 25." beginning at the
very bottom of page 333)

- Alma 24:1-4 body + footnotes a-e, PDF page 330 — checked, matches
  image (already covered by the Alma 23 unit's page-330 peek).
- Alma 24:5-9 body + footnotes f-j (2274-2279), PDF page 330-331 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 24:6 "a Señor", 24:8 "suavisar", 24:9 "agradezo" — already
  logged, see errors in 1920.txt.
- Found and fixed a Block 2 resolution bug in footnote 23u (=2269, not
  in this chapter but its target was re-verified while cross-checking
  23t's forward citation to this chapter): Block 2 read "II Nefi 30:6"
  where both Block 1 and the image (pages_1920/page_0331.png) clearly
  read "III Nefi 30:6" — silently corrected, not a 1920 print error.
- Alma 24:10-19 body + footnotes k-m (2280-2282), PDF page 332 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 24:20-30 body + footnotes n-t (2283-2289), PDF page 332-333 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks (including a forward-citation from
  Alma 23t confirming this chapter's verse 20).
- Alma 24:20 "Ante-Nefi-Lehi" (for "Anti-Nefi-Lehi") — NEW finding,
  logged to errors in 1920.txt. Verified against 1886
  (pages_1886/page_0325.png, "Ante-Nefi-Lehi" — also misspelled) —
  SHARED/inherited error, distinct from the already-logged Alma 27:2
  instance of this same typo, which is 1920-exclusive.
- Alma 24:22 "moror" (for "morar") — NEW finding, logged to errors in
  1920.txt. Zoom-confirmed (pages_1920/page_0333.png); 1886 (same
  page) has "morar" correct — 1920-exclusive.
- Alma 24:30 "conociminto" — already logged, see errors in 1920.txt.

Errors logged this unit: Alma 24:20 "Ante-Nefi-Lehi" (Anti-Nefi-Lehi,
shared with 1886); Alma 24:22 "moror" (morar, 1920-exclusive).
Flagged/open (needs editor's eyes): none

# Alma 25 (2026-09-21)

Pages: file 0333 (tail)-0335 (book 312-313; chapter 25 runs from the
bottom of page 333 through verse 17, "CAPÍTULO 26." beginning mid-
page 335)

- Alma 25:1-13 body + footnotes a-o (2290-2304), PDF page 334-335 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks (including forward-citations from Alma
  23t and Alma 17f confirming this chapter's own verses).
- Alma 25:2 "éllos", "Zarahelma", 25:8 "martiro" — already logged,
  see errors in 1920.txt.
- Alma 25:13 "porpia" (for "propia") — NEW finding, logged to errors
  in 1920.txt. Verified against 1886 (pages_1886/page_0328.png,
  "propia" correct) — 1920-exclusive, letters transposed.
- Alma 25:13-17 body + footnotes p-u (2305-2310), PDF page 335 —
  checked, matches image; all Block 2 resolutions verified correct,
  including confirming the existing terse note on footnote 25u (the
  transcription's "e, II Nefi 32" already matches the 1879-cross-
  referenced resolution that note recorded — no discrepancy).
- Alma 25:14 "obsrevando" — already logged, see errors in 1920.txt.
- Alma 26:1 body, PDF page 335 — checked, matches image (peeked ahead
  since chapter 25's end and chapter 26's opening share page 335;
  full Alma 26 proofread still pending as its own unit).

Errors logged this unit: Alma 25:13 "porpia" (propia, 1920-exclusive).
Flagged/open (needs editor's eyes): none

# Alma 26 (2026-09-21)

Pages: file 0335 (tail)-0339 (book 313-317; chapter 26 runs from
mid-page 335 through verse 37, "CAPÍTULO 27." beginning mid-page 339)

- Alma 26:1-3 body + footnotes a-c (2311-2313), PDF page 335-336 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 26:3 "benedición" — already logged, see errors in 1920.txt.
- Re-verified the existing terse note on footnote 25u (Alma 25:17):
  the 1920 image itself genuinely prints "u, Véase [letter], I Nefi
  23" (zoom-confirmed, pages_1920/page_0336.png) — but I Nefi has
  only 22 chapters, so "I Nefi 23" is an impossible citation in the
  original print. The current transcription instead shows "Véase e,
  II Nefi 32," matching the note's record that this was already
  cross-referenced via the 1879 English and deliberately resolved in
  an earlier session. Left as-is (not re-litigated) — the note's
  citation checks out against a fresh read of the image.
- Alma 26:4-14 body + footnotes d-k (2314-2321), PDF page 336-337 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks.
- Alma 26:12 "enzalsaré" — already logged, see errors in 1920.txt.
- Alma 26:15-24 body + footnotes l-n (2322-2326), PDF page 337-338 —
  checked, matches image; all Block 2 resolutions verified correct.
- Alma 26:17 "terrible" (missing comma) — already logged, see errors
  in 1920.txt.
- Alma 26:25-37 body + footnotes o-2f (2327-2342), PDF page 338-339 —
  checked, matches image; all Block 2 resolutions verified correct
  with thematic cross-checks (including a citation to Alma 24:22,
  this session's own "moror" verse, and the Jacob 5 olive-tree
  allegory matching "rama del árbol de Israel").
- Alma 26:29 "ensenamos" (2x) — already logged, see errors in
  1920.txt.
- Alma 27:1-4 body + footnotes a-c, PDF page 339-340 — checked,
  matches image (peeked ahead since chapter 26's end and chapter 27's
  opening share page 339; full Alma 27 proofread still pending as its
  own unit).
- Alma 27:2 "Ante-Nefi-Lehi" — already logged, see errors in 1920.txt.
- Alma 27:2 "destuirles" (for "destruirles") — NEW finding, logged to
  errors in 1920.txt. Verified against 1886 (pages_1886/page_0332.png,
  "destuirles" — also misspelled) — SHARED/inherited error.

Errors logged this unit: Alma 27:2 "destuirles" (destruirles, shared
with 1886).
Flagged/open (needs editor's eyes): none

# Alma 2 (2026-09-20)

Pages: file 0261 (book 239, tail of ch.1 + "CAPÍTULO 2." heading +
v.1-8 start) - file 0262 (book 240, v.9-20 start) - file 0263 (book
241, v.20 tail-32 start) - file 0264 (book 242, v.32 tail-38, tail end
+ "CAPÍTULO 3." heading + v.1-4). `librodm.txt` lines 10934-11077
(ch.2 only). 38 verses, footnotes a-u (21 letters, numbers
1642-1662).

- **v.1-38** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly. No new findings this unit.
- **All Block 2 cross-reference resolutions (1642-1662)** spot-checked
  against their Block 1 targets — all correct, no resolution bugs.
- **Already logged, confirmed present as printed:** v.15 "alí", v.19
  "quientas", v.37 "Osete" — all checked against the images, all
  match `errors in 1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 3." at the end of file 0264)
  — visually confirmed present and correctly positioned; full
  proofread of chapter 3's own content deferred to the next unit.

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Alma 2 is now completely proofread.** Next unit: Alma 3.

---

# Alma 1 (2026-09-20)

Pages: file 0257 (book 235, tail of Mosíah 29 + "LIBRO DE ALMA" title
block + "CAPÍTULO 1." heading + v.1 start) - file 0258 (book 236,
v.1 tail-12) - file 0259 (book 237, v.13-24 start) - file 0260 (book
238, v.24 tail-32 start) - file 0261 (book 239, v.32 tail-33, tail end
+ "CAPÍTULO 2." heading + v.1-8). `librodm.txt` lines 10789-10932
(ch.1 only). 33 verses, footnotes a-w (23 letters, numbers 1619-1641).

- **v.1-33** — checked word-for-word against all five page images,
  matches `librodm.txt` exactly. No new findings this unit.
- **All Block 2 cross-reference resolutions (1619-1641)** spot-checked
  against their Block 1 targets — all correct, no resolution bugs.
- **Already logged, confirmed present as printed:** v.1 "lá", v.2
  "administracion", v.10 "crimenes", v.12 "enforzarse", v.14
  "nuestra", v.28 "igelsia" — all checked against the images, all
  match `errors in 1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 2." at the end of file 0261)
  — visually confirmed present and correctly positioned; full
  proofread of chapter 2's own content deferred to the next unit.

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Alma 1 is now completely proofread.** Next unit: Alma 2.

---

# Mosíah 29 (2026-09-20)

Pages: file 0253 (book 231, tail of ch.28 + "CAPÍTULO 29." heading +
v.1-8 start) - file 0254 (book 232, v.9-20 start) - file 0255 (book
233, v.20 tail-31) - file 0256 (book 234, v.32-41) - file 0257 (book
235, v.42-47, tail end + "LIBRO DE ALMA" title block + "CAPÍTULO 1."
heading + v.1 start). `librodm.txt` lines 10513-10777 (ch.29 only,
the final chapter of the Book of Mosíah). 47 verses, footnotes a-w
(23 letters, numbers 1598-1618).

- **v.1-47** — checked word-for-word against all five page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **Footnote 29h/1603 "Mosíah 12:2-8"** — both blocks were missing the
  entry's terminating period. The image itself runs this citation into
  the next lettered entry with a semicolon rather than a period (an
  unusual run-together printing style at this spot), but this
  transcription's own format always gives each lettered footnote its
  own discrete "letter, num: citation." entry regardless of how the
  original visually joins entries — so per that standing convention
  (rule 21, period at end of every entry) this needed a period
  regardless of the image's own layout quirk. **Fixed** silently in
  both blocks — a formatting-consistency gap, not a 1920 misprint to
  preserve.
- **Already logged, confirmed present as printed:** v.7 "atrayendose",
  v.13 "digoos", v.21 "iniquo", v.22 "inquidad", v.25 "dades", v.32
  "sobra", v.40 "estamaban" — all checked against the images, all
  match `errors in 1920.txt`'s existing entries exactly.
- **Book/chapter boundary** ("LIBRO DE ALMA" title block, subtitle,
  narrative summary, and "CAPÍTULO 1." heading at the end of file
  0257) — visually confirmed present and correctly positioned; full
  proofread of Alma 1's own content deferred to the next unit.

**Errors logged this unit:** none.
**Silent fixes (not logged):** footnote 29h/1603 missing terminating
period added in both blocks (formatting-consistency fix, not a 1920
print matter).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 29 is now completely proofread — and with it, the entire
Book of Mosíah (chapters 1-29) is done.** Next unit: Alma 1.

---

# Mosíah 28 (2026-09-20)

Pages: file 0251 (book 229, tail of ch.27 + "CAPÍTULO 28." heading +
v.1-5 start) - file 0252 (book 230, v.6-18) - file 0253 (book 231,
v.19-20, tail end + "CAPÍTULO 29." heading + v.1-8). `librodm.txt`
lines 10511-10592 (ch.28 only). 20 verses, footnotes a-v (22 letters,
numbers 1574-1595).

- **v.1-20** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **Footnote 28g/1580 "Alma 17:35; 19:22=23"** — Block 1 had a literal
  equals sign between "22" and "23," clearly a typo (not a punctuation
  mark that exists in period printing). Checked the image (page 230,
  pages_1920/page_0252.png): it prints a comma, "19:22, 23" — matching
  Block 2, which had already correctly normalized this to the
  hyphenated "19:22-23" per rule 23. **Fixed** Block 1 to match. This
  was a transcription typo, not a 1920 misprint.
- **v.15 "Séñor" — FAMILIA entry instance confirmed.** Matches the
  already-documented "Señor con acento espurio" master entry (acute
  accent on the e plus a tilde on the ñ) exactly as described there —
  no new action needed.
- **Already logged, confirmed present as printed:** v.2 "conocimento",
  v.16 "objectos", v.18 "lamentrara" — all checked against the images,
  all match `errors in 1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 29." at the end of file
  0253) — visually confirmed present and correctly positioned; full
  proofread of chapter 29's own content deferred to the next unit.

**Errors logged this unit:** none new.
**Silent fixes (not logged):** footnote 28g/1580 "22=23" → "22-23"
(transcription typo, not a 1920 print matter).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 28 is now completely proofread.** Next unit: Mosíah 29.

---

# Mosíah 27 (2026-09-20)

Pages: file 0247 (book 225, tail of ch.26 + "CAPÍTULO 27." heading +
v.1-4 start) - file 0248 (book 226, v.5-14 start) - file 0249 (book
227, v.14 tail-23) - file 0250 (book 228, v.24-34 start) - file 0251
(book 229, v.34 tail-37, tail end + "CAPÍTULO 28." heading + v.1-5).
`librodm.txt` lines 10352-10509 (ch.27 only). 37 verses, footnotes a-z
plus 27-2a through 27-2h (34 letters, numbers 1540-1573).

- **v.1-37** — checked word-for-word against all five page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **Footnote 27v/1561 "Versículos 19:23"** — the image (page 227,
  pages_1920/page_0249.png, confirmed at zoom) clearly prints a colon
  between the two non-consecutive verse numbers "19" and "23," not a
  comma — the immediately adjacent footnote u/1560 ("Versículos 19,
  23") uses the correct comma for the same kind of citation, isolating
  this as a genuine, isolated 1920 punctuation error (colon where a
  comma belongs — the reverse of the already-documented comma-for-
  colon defects like Footnote 1 Nefi 3d/15 and Footnote Palabras de
  Mormón 1-2a/1052). **Fixed** both blocks to "19:23" (preserving the
  misprint, per convention) and newly logged.
- **All other Block 2 cross-reference resolutions (1540-1573)**
  spot-checked against their Block 1 targets — all correct.
- **Already logged, confirmed present as printed:** v.9 "much", v.13
  "presigues", v.28 "libarme" — all checked against the images, all
  match `errors in 1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 28." at the end of file
  0251) — visually confirmed present and correctly positioned; full
  proofread of chapter 28's own content deferred to the next unit.

**Errors logged this unit:** Footnote Mosíah 27v/1561 "Versículos
19:23" (colon-for-comma citation error, added to `errors in 1920.txt`).
**Silent fixes (not logged):** none — the finding above is logged
since it documents a genuine 1920 print state, not a transcription
slip.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 27 is now completely proofread.** Next unit: Mosíah 28.

---

# Mosíah 26 (2026-09-19)

Pages: file 0244 (book 222, tail of ch.25 + "CAPÍTULO 26." heading +
v.1-4 start) - file 0245 (book 223, v.5-18) - file 0246 (book 224,
v.19-32 start) - file 0247 (book 225, v.33-39, tail end + "CAPÍTULO
27." heading + v.1-4). `librodm.txt` lines 10228-10349 (ch.26 only).
39 verses, footnotes a-z (26 letters, numbers 1514-1539).

- **v.1-39** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly. No new findings this unit.
- **All Block 2 cross-reference resolutions (1514-1539)** spot-checked
  against their Block 1 targets, including same-letter-different-book
  cases like 1522→1355 (Mosíah 18's own t, not some other chapter's) —
  all correct, no resolution bugs.
- **Already logged, confirmed present as printed:** v.2 "vinida", v.12
  "ery", v.29 "transgresare" — all checked against the images, all
  match `errors in 1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 27." at the end of file
  0247) — visually confirmed present and correctly positioned; full
  proofread of chapter 27's own content deferred to the next unit.

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 26 is now completely proofread.** Next unit: Mosíah 27.

---

# Mosíah 25 (2026-09-19)

Pages: file 0242 (book 220, tail of ch.24 + "CAPÍTULO 25." heading +
v.1-5 start) - file 0243 (book 221, v.6-17) - file 0244 (book 222,
v.18-24, tail end + "CAPÍTULO 26." heading + v.1-4). `librodm.txt`
lines 10146-10226 (ch.25 only). 24 verses, footnotes a-r (18 letters,
numbers 1496-1513).

- **v.1-24** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **Footnote 25i/1504 "Mlsíah" — drift/regression caught and
  reversed.** The errors log already documented this as a confirmed
  1920 misprint ("Footnote Mosiah 25i Mlsíah (Mosíah)"), but both
  blocks had drifted back to the corrected spelling "Mosíah" at some
  point after that entry was written — the same kind of
  integration-stage regression the OCR-diff pilot found elsewhere
  (e.g. the "CAPÍTULO 12" case). Confirmed at zoom (page 221,
  pages_1920/page_0243.png) before fixing: the image clearly prints
  "Mlsíah 24:16-25." **Restored** "Mlsíah" in both blocks to match the
  image and the pre-existing log entry.
- **Already logged, confirmed present as printed:** v.4 "tambíen",
  v.11 "aimas", v.15 "puebo", v.18 "heho", v.24 "lamábanse" — all
  checked against the images, all match `errors in 1920.txt`'s
  existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 26." at the end of file
  0244) — visually confirmed present and correctly positioned; full
  proofread of chapter 26's own content deferred to the next unit.

**Errors logged this unit:** none new — the "Mlsíah" finding was a
drift/regression, already covered by a pre-existing entry.
**Silent fixes (not logged):** footnote 25i/1504 "Mosíah" restored to
the documented misprint "Mlsíah" in both blocks (drift/regression,
corrected to match image and the existing errors-log entry).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 25 is now completely proofread.** Next unit: Mosíah 26.

---

# Mosíah 24 (2026-09-19)

Pages: file 0240 (book 218, tail of ch.23 + "CAPÍTULO 24." heading +
v.1-7 start) - file 0241 (book 219, v.7 tail-19 start) - file 0242
(book 220, v.19 tail-25, tail end + "CAPÍTULO 25." heading + v.1-5).
`librodm.txt` lines 10052-10142 (ch.24 only). 25 verses, footnotes a-v
(22 letters, numbers 1474-1495).

- **v.1-25** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly. No new findings this unit.
- **All Block 2 cross-reference resolutions (1474-1495)** spot-checked
  against their Block 1 targets — all correct, no resolution bugs.
- **Already logged, confirmed present as printed:** v.1 "dey", v.4
  "enter", v.8 "ejecer", v.9 "conocia" — all checked against the
  images, all match `errors in 1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 25." at the end of file
  0242) — visually confirmed present and correctly positioned; full
  proofread of chapter 25's own content deferred to the next unit.

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 24 is now completely proofread.** Next unit: Mosíah 25.

---

# Mosíah 23 (2026-09-19)

Pages: file 0237 (book 215, tail of ch.22 + "CAPÍTULO 23." heading +
italicized intro line + v.1-9 start) - file 0238 (book 216, v.9
tail-22) - file 0239 (book 217, v.23-36) - file 0240 (book 218,
v.37-39, tail end before "CAPÍTULO 24." heading). `librodm.txt` lines
9924-10050 (ch.23 only). 39 verses, footnotes a-z plus 23-2a (27
letters, numbers 1447-1473).

- **v.1-39** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly apart from the findings below.
- **v.1 "Senor"** (for "Señor") — resolving last unit's "in passing"
  note properly rather than punting it further. Confirmed at zoom
  (page 215, pages_1920/page_0237.png): clean type, genuinely no
  tilde. 1886 at the same spot (pages_1886/page_0230.png, book page
  212/file 230) prints "amonestado del Señor" correctly. ERROR
  EXCLUSIVE TO 1920 — newly logged.
- **Footnote 23d/1450 "Vernículos 8-15"** — confirmed at zoom (page
  216, pages_1920/page_0237.png): the image genuinely prints
  "Vernículos" (n instead of the first s of "Versículos"), and the
  transcription already correctly preserves it. The existing `errors
  in 1920.txt` entry for this footnote described a different defect (a
  missing final "s") that didn't match what's actually printed — user
  confirmed to go ahead and correct it, so the entry's wording has been
  updated in place to accurately describe "Vernículos" (the n/s letter
  swap), rather than left as a flag.
- **Footnote 23l "Nosíah" (for "Mosíah")** — confirmed at zoom, matches
  the already-logged `errors in 1920.txt` entry exactly.
- **Internal format fix — footnote 23g in `librodm_foot.txt`.** The
  line read "23g. 1453: Mosíah 18:1." with a period instead of the
  standard comma between the letter-code and the sequence number — a
  transcription-file formatting slip (not a 1920 print matter at all;
  the actual footnote text itself, "Mosíah 18:1.", was already
  correct). **Fixed** silently to "23g, 1453: ...".
- **All Block 2 cross-reference resolutions (1447-1473)** spot-checked
  against their Block 1 targets — all correct, no resolution bugs.
- **Already logged, confirmed present as printed:** v.3 "diás", v.12
  "vistó", v.28 "posesion", v.32 "era era", v.37 "despues" — all
  checked against the images, all match `errors in 1920.txt`'s
  existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 24." at the end of file
  0240) — visually confirmed present and correctly positioned; full
  proofread of chapter 24's own content deferred to the next unit.

**Errors logged this unit:** Mosíah 23:1 "Senor" (added to `errors in
1920.txt`).
**Silent fixes (not logged):** `librodm_foot.txt` footnote 23g's
period-for-comma formatting slip corrected; the existing "Footnote
Mosiah 23d" entry's description corrected (user-authorized) from
"Versículo (Versículos)" to accurately describe the actual printed
defect, "Vernículos".
**Flagged/open (needs editor's eyes):** none.

**Mosíah 23 is now completely proofread.** Next unit: Mosíah 24.

---

# Mosíah 22 (2026-09-19)

Pages: file 0235 (book 213, tail of ch.21 + "CAPÍTULO 22." heading +
v.1 start) - file 0236 (book 214, v.2-12) - file 0237 (book 215,
v.13-16, tail end + "CAPÍTULO 23." heading + italicized intro line +
v.1-9). `librodm.txt` lines 9853-9917 (ch.22 only). 16 verses,
footnotes a-q (17 letters, numbers 1430-1446).

- **v.1-16** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly. No new findings this unit.
- **All Block 2 cross-reference resolutions (1430-1446)** spot-checked
  against their Block 1 targets — all correct, no resolution bugs.
- **Already logged, confirmed present as printed:** v.1 "liberatar",
  v.16 "epacio" — checked against the images, match `errors in
  1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 23." + italicized intro line
  at the end of file 0237) — visually confirmed present and correctly
  positioned. (In passing: chapter 23 v.1 has "Senor" without the
  tilde — not yet logged or checked against 1886; leaving for the
  next unit's proper investigation rather than resolving now.)

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 22 is now completely proofread.** Next unit: Mosíah 23.

---

# Mosíah 21 (2026-09-19)

Pages: file 0232 (book 210, tail of ch.20 + "CAPÍTULO 21." heading +
v.1-4 start) - file 0233 (book 211, v.5-17 start) - file 0234 (book
212, v.17 tail-27) - file 0235 (book 213, v.28-36, tail end before
"CAPÍTULO 22." heading). `librodm.txt` lines 9715-9852. 36 verses,
footnotes a-g plus 21-2a through 21-2g (33 letters, numbers
1397-1429).

- **v.1-36** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly. No new findings this unit.
- **Footnote 21i/1405 "Versículos, 10-11"** — the image genuinely
  prints a comma right after "Versículos" before the verse numbers (an
  unusual but real print quirk, confirmed at zoom on page 211,
  pages_1920/page_0233.png), and the transcription already preserves
  it exactly as printed, with the consecutive "10-11" correctly
  hyphenated — no change needed (double-checked this one carefully
  since the stray comma looked at first like it might need fixing).
- **Repeated "Véase f, Mosíah 11" citations (21l/1408, 21y/1421)** —
  both correctly resolve to 1229 in Block 2, no resolution bugs.
- **Already logged, confirmed present as printed:** v.2 "otro vez",
  v.13 "sugetándose", v.22 (missing footnote-o superscript, already
  documented), v.26 "llegrado", v.28 "intrepretar", v.34 "Alma sus" —
  all checked against the images, all match `errors in 1920.txt`'s
  existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 22." at the end of file
  0235) — visually confirmed present and correctly positioned; full
  proofread of chapter 22's own content deferred to the next unit.

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 21 is now completely proofread.** Next unit: Mosíah 22.

---

# Mosíah 20 (2026-09-19)

Pages: file 0230 (book 208, tail of ch.19 + "CAPÍTULO 20." heading +
v.1-7 start) - file 0231 (book 209, v.8-18) - file 0232 (book 210,
v.19-26, tail end + "CAPÍTULO 21." heading + v.1-4). `librodm.txt`
lines 9617-9713 (ch.20 only). 26 verses, footnotes a-n (14 letters,
numbers 1383-1396).

- **v.1-26** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **Footnote 20g/1389 "Mosíah 19:25,26"** — consecutive verses left
  comma-separated instead of hyphenated per rule 23 (image confirms
  "19:25, 26" comma-separated in print, but the transcription always
  normalizes consecutive pairs regardless of source punctuation).
  **Fixed** silently in both blocks to "19:25-26."
- **Repeated "Véase f, Mosíah 11" citations (20b/1384, 20i/1391,
  20m/1395)** — all three correctly resolve to 1229 in Block 2, no
  resolution bugs this time.
- **Already logged, confirmed present as printed:** v.3 "á al", v.4
  "ocultaton", v.12 "acontecar", v.13 "hibiendo", v.14 "habríaís"
  (spurious accent, FAMILIA acento agudo espurio entry), v.19
  "nostros" (x2), v.21 "quismos" — all checked against the images, all
  match `errors in 1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 21." at the end of file
  0232) — visually confirmed present and correctly positioned; full
  proofread of chapter 21's own content deferred to the next unit.

**Errors logged this unit:** none — the finding was a missed rule-23
normalization, not a new 1920 misprint.
**Silent fixes (not logged):** footnote 20g/1389 "25,26" → "25-26"
(rule 23 normalization).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 20 is now completely proofread.** Next unit: Mosíah 21.

---

# Mosíah 19 (2026-09-19)

Pages: file 0228 (book 206, tail of ch.18 + "CAPÍTULO 19." heading +
v.1-11 start) - file 0229 (book 207, v.12-23) - file 0230 (book 208,
v.24-29, tail end before "CAPÍTULO 20." heading). `librodm.txt` lines
9520-9615. 29 verses, footnotes a-x (24 letters, numbers 1359-1382).

- **v.1-29** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly. No findings — a clean chapter.
- **All Block 2 cross-reference resolutions (1359-1382)** spot-checked
  against their Block 1 targets, with particular attention to the
  repeated "Véase f, Mosíah 11" citations (19k/1369, 19o/1373,
  19s/1377, 20b/1384) given the resolution bugs found on this exact
  citation in the Mosíah 17 unit — all four correctly resolve to 1229
  this time, no bugs found.
- **Chapter boundary heading** ("CAPÍTULO 20." at the end of file
  0230) — visually confirmed present and correctly positioned. (In
  passing: chapter 20 v.4's "se ocultaton" for "se ocultaron" is
  already logged in `errors in 1920.txt` — confirmed present as
  printed.)

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 19 is now completely proofread.** Next unit: Mosíah 20.

---

# Mosíah 18 (2026-09-19)

Pages: file 0225 (book 203, "CAPÍTULO 18." heading + v.1-10 start) -
file 0226 (book 204, v.10 tail-21) - file 0227 (book 205, v.22-32) -
file 0228 (book 206, v.33-35, tail end before "CAPÍTULO 19." heading).
`librodm.txt` lines 9379-9518. 35 verses, footnotes a-w (23 letters,
numbers 1336-1358).

- **v.1-35** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly. No new findings this unit.
- **Already logged, confirmed present as printed:** v.2 "ascención",
  v.8 "los dijo" and "lijeras", v.13 "fundacion", v.18 "cicuenta",
  v.23 "Sabado" — all checked against the images, all match `errors
  in 1920.txt`'s existing entries exactly
  (including the Versículos-family footnotes 18b/18c/18d already
  covered by that FAMILIA entry).
- **All Block 2 cross-reference resolutions (1336-1358)** spot-checked
  against their Block 1 targets — all correct, no resolution bugs
  found this time (unlike the last three units).
- **Chapter boundary heading** ("CAPÍTULO 19." at the end of file
  0228) — visually confirmed present and correctly positioned; full
  proofread of chapter 19's own content deferred to the next unit.

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 18 is now completely proofread.** Next unit: Mosíah 19.

---

# Mosíah 17 (2026-09-19)

Pages: file 0223 (book 201, tail of ch.16 + "CAPITULO 17." heading +
v.1-6) - file 0224 (book 202, v.7-20, chapter ends here — no bleed
onto ch.18's own page). `librodm.txt` lines 9310-9376. 20 verses,
footnotes a-h (8 letters, numbers 1328-1335).

- **v.1-20** — checked word-for-word against both page images, matches
  `librodm.txt` exactly apart from the one finding below.
- **Block 2 resolution bug — footnotes 1328 and 1329.** Both cite
  "Véase f, Mosiah 11" in Block 1 (17a and 17b) — Mosíah 11's own
  footnote f is 1229 (confirmed: `11f, 1229` falls within Mosíah's
  section of `librodm_foot.txt`, matching the already-checked Mosíah
  11 unit). But Block 2 had both resolving to 1079, which is actually
  **Mosíah 2's** footnote f ("Vease h, II Nefi 5"), not Mosíah 11's —
  an unrelated citation. Oddly, a third identical citation in this
  same chapter (17d/1331) resolved correctly to 1229, so this wasn't a
  systematic single-cause bug, just two isolated resolution slips.
  **Fixed** both to "Véase 1229." to match the correct target (this is
  now the third distinct Block 2 resolution bug found in as many
  units — Mosíah 10's footnote 1221, Mosíah 15's footnote 1317, and
  now these — all the same failure pattern: a same-letter citation
  resolving to the wrong chapter/book).
- **Already logged, confirmed present as printed:** v.2 "eñ", v.10
  "sifriré", v.12 "para" (missing "que") — all checked against the
  image, all match `errors in 1920.txt`'s existing entries exactly.
  (v.6's documented missing footnote-b superscript was not
  re-investigated — already resolved in that entry via the 1879
  English edition.)

**Errors logged this unit:** none — the finding was a Block 2
resolution bug, not a new 1920 misprint.
**Silent fixes (not logged):** Block 2 footnotes 1328 and 1329
resolution corrected from 1079 (wrong chapter) to 1229 (Mosíah 11's
own footnote f).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 17 is now completely proofread.** Next unit: Mosíah 18.

---

# Mosíah 16 (2026-09-19)

Pages: file 0222 (book 200, "CAPÍTULO 16." heading + v.1-10) - file
0223 (book 201, v.10 tail-15, tail end + "CAPITULO 17." heading +
v.1-6). `librodm.txt` lines 9248-9308 (ch.16 only). 15 verses,
footnotes a-q (17 letters, numbers 1311-1327).

- **v.1-15** — checked word-for-word against both page images, matches
  `librodm.txt` exactly apart from the findings below.
- **Chapter 17's own heading: "CAPITULO 17." missing the tilde** —
  confirmed at zoom (page 201, pages_1920/page_0223.png): the image
  genuinely prints "CAPITULO 17." with no accent on the "I" at all,
  clean type. Every other chapter heading in the entire document reads
  "CAPÍTULO" (237 other instances, `grep -c`). 1886 at the same spot
  (pages_1886/page_0216.png, book page 198/file 216) prints "CAPÍTULO
  17." correctly. ERROR EXCLUSIVE TO 1920 — same type of defect as the
  already-logged III Nefi 12 heading ("CAPTULO 12.", a more severe
  case with the letter fully absent). Newly logged (this technically
  belongs to chapter 17, spotted while finishing chapter 16's page,
  but is a heading-level finding worth capturing now rather than
  losing track of).
- **Block 2 resolution bug — footnote 1317.** Block 1's 16g/1317 reads
  "Véase g, y j, Mosíah 15" — a self-reference to this book's own
  chapter 15's footnotes g (1284, "Versículo 2") and j (1287, itself
  "Véase c, Mosiah 3" → 1098). But Block 2 had 1317 resolving to "467,
  y 470" — which are actually **II Nefi 15's** footnotes g and j (a
  completely different chapter, coincidentally also lettered g/j),
  citing Ezequiel and Salmos. The resolver apparently matched the
  first "15g"/"15j" pair in the document without checking the book
  qualifier. **Fixed** Block 2 to "Véase 1284, y 1098." to match the
  correct target chain.
- **Already logged, confirmed present as printed:** v.8 "agujón", v.10
  "jusgada" — checked against the image, match `errors in 1920.txt`'s
  existing entries exactly.
- **All other Block 2 cross-reference resolutions (1311-1327)**
  spot-checked against their Block 1 targets, including the trickier
  same-letter-different-book cases (1315/1316 correctly resolve to II
  Nefi 9's own e/g/i, not some other chapter's) — all correct except
  the one bug above.

**Errors logged this unit:** Mosíah 17 chapter heading "CAPITULO 17."
(missing tilde, added to `errors in 1920.txt`).
**Silent fixes (not logged):** Block 2 footnote 1317 resolution
corrected from "467, y 470" (wrong book) to "1284, y 1098" (cross-
reference resolution bug, not a transcription slip of the source
text).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 16 is now completely proofread.** Next unit: Mosíah 17 (body
content — the heading was already covered above).

---

# Mosíah 15 (2026-09-19)

Pages: file 0219 (book 197, tail of ch.14 + "CAPÍTULO 15." heading +
v.1-9 start) - file 0220 (book 198, v.9 tail-21 start) - file 0221
(book 199, v.21 tail-31, chapter ends here — no bleed onto ch.16's own
page). `librodm.txt` lines 9129-9245. 31 verses, footnotes a-z plus
15-2a through 15-2f (32 letters, numbers 1278-1309).

- **v.1-31** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly apart from the two findings below.
- **Footnotes 15x/1301 and 15y/1302 — English "and" in a Spanish
  citation.** Block 1 had "Véase e and g, II Nefi 9" and "Véase g and
  j, II Nefi 9" — using the English word "and" instead of Spanish "y."
  Checked the image (page 198, pages_1920/page_0220.png, confirmed at
  zoom): it clearly prints "y" in both places, matching how every
  other multi-letter citation in this chapter is worded (e.g. 15n/1291
  "Véase g, y j, II Nefi 9"). This was a transcription slip, not a
  1920 misprint — 1920 is entirely Spanish text; an English "and"
  would be extraordinary and isn't what's printed. **Fixed** silently
  in `librodm_foot.txt` (Block 2 was unaffected, since it stores only
  the resolved numbers).
- **Footnote 15q/1294 "Mosiah 14:5-8,11,12"** — the trailing "11,12"
  are consecutive verses that should be hyphenated per rule 23 (like
  "5-8" earlier in the same citation already is). **Fixed** silently
  in both blocks to "11-12" — a transcription-normalization miss, not
  a 1920 print matter (rule 23 always normalizes consecutive pairs
  regardless of the source's own comma/hyphen choice).
- **Already logged, confirmed present as printed:** v.1 "enter", v.18
  "neuvas" — checked against the images, match `errors in 1920.txt`'s
  existing entries exactly.
- **No chapter-boundary page-sharing this time** — chapter 15 ends
  cleanly on file 0221 (book page 199) and chapter 16's heading starts
  fresh on file 0222 (book page 200) with no shared page, unlike most
  other chapter transitions in this book.

**Errors logged this unit:** none — both findings were transcription
slips (English "and", a missed rule-23 hyphenation), not new 1920
misprints.
**Silent fixes (not logged):** footnotes 15x/1301 and 15y/1302 "and" →
"y"; footnote 15q/1294 "11,12" → "11-12" (rule 23 normalization).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 15 is now completely proofread.** Next unit: Mosíah 16.

---

# Mosíah 14 (2026-09-19)

Pages: file 0218 (book 196, "CAPÍTULO 14. (Véase Isaías 53.)" heading
+ v.1-10) - file 0219 (book 197, v.11-12, tail end before "CAPÍTULO
15." heading). `librodm.txt` lines 9086-9127. 12 verses (an Isaiah-53
quotation chapter), no footnotes of its own.

- **v.1-12** — checked word-for-word against both page images, matches
  `librodm.txt` exactly. No findings — a clean chapter.
- **Chapter boundary heading** ("CAPÍTULO 15." at the end of file
  0219) — visually confirmed present and correctly positioned; full
  proofread of chapter 15's own content deferred to the next unit. (In
  passing, noticed chapter 15 v.1's "enter" for "entre" — already
  logged in `errors in 1920.txt` as Mosiah 15:1.)

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 14 is now completely proofread.** Next unit: Mosíah 15.

---

# Mosíah 13 (2026-09-19)

Pages: file 0215 (book 193, tail of ch.12 + "CAPÍTULO 13." heading +
v.1-3 start) - file 0216 (book 194, v.3 tail-18) - file 0217 (book
195, v.19-33 start) - file 0218 (book 196, v.33 tail-35, tail end +
"CAPÍTULO 14." heading + v.1-10). `librodm.txt` lines 8973-9084 (ch.13
only). 35 verses, footnotes a-m (13 letters, numbers 1265-1277).

- **v.1-35** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly apart from the two findings below.
- **v.33 "Porque. he aquí"** — 1920 prints a genuine period followed
  by lowercase "he" mid-sentence, page 195; confirmed at zoom
  (pages_1920/page_0217.png) — clean, round, baseline period, not
  debris. 1886 at the same spot (pages_1886/page_0211.png, book page
  193/file 211) reads cleanly "Porque hé aquí" with no interruption —
  ERROR EXCLUSIVE TO 1920, same "punto por coma"/"punto seguido de
  minúscula" family already documented at Mosíah 2:41 and several
  Alma/Helamán/III Nefi verses. **Added** the period to `librodm.txt`
  (it had been transcribed without one) and newly logged.
- **v.34 "hijos he los hombres"** (for "hijos de los hombres") —
  looked like a fresh 1920-exclusive error at first glance, but 1886
  at the same spot (pages_1886/page_0211.png) shares the IDENTICAL
  "he" for "de" — ERROR SHARED WITH 1886, inherited, not introduced in
  1920. Newly logged (was already correctly transcribed, just
  undocumented).
- **FAMILIA Éxodo/Exodo — two more instances verified.** Footnotes
  13d/1268 ("Exodo 34:29-35") and 13g/1271 ("Exodo 20:5-17") both
  confirmed at zoom (pages_1920/page_0216.png): both print "Exodo"
  without the tilde, matching the transcription. Updated the FAMILIA
  entry — every Mosíah instance in that family is now verified; only
  four 2 Nefi instances remain outstanding.
- **Already logged, confirmed present as printed:** v.35
  "recurrección" — checked against the image, matches `errors in
  1920.txt`'s existing entry exactly.
- **Chapter boundary heading** ("CAPÍTULO 14. (Véase Isaías 53.)" at
  the end of file 0218) — visually confirmed present and correctly
  positioned. Chapter 14 has no footnotes of its own (an Isaiah
  quotation chapter — chapter 13's own footnotes run a-m and the very
  next letter used is "15a," confirming chapter 14 needed none); v.1-10
  visible on this page were spot-checked in passing but full proofread
  of chapter 14 is deferred to the next unit.

**Errors logged this unit:** Mosíah 13:33 "Porque. he aquí" (stray
period) and Mosíah 13:34 "hijos he los hombres" (both added to `errors
in 1920.txt`).
**Silent fixes (not logged):** none — both fixes above are logged
since they document genuine 1920 print states, not transcription
slips.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 13 is now completely proofread.** Next unit: Mosíah 14.

---

# Mosíah 12 (2026-09-19)

Pages: file 0212 (book 190, tail of ch.11 + "CAPÍTULO 12." heading +
v.1-2 start) - file 0213 (book 191, v.2 tail-12) - file 0214 (book
192, v.13-27) - file 0215 (book 193, v.28-37, tail end before
"CAPÍTULO 13." heading). `librodm.txt` lines 8845-8972. 37 verses,
footnotes a-r (18 letters, numbers 1247-1264).

- **v.1-37** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly apart from the confirmations below.
- **Already logged, confirmed present as printed:** v.6 "envieré",
  v.8 "arrepentieren", v.29 "asi" — all checked against the images,
  all match `errors in 1920.txt`'s existing entries exactly.
- **Footnote 12r/1264 "Exodo" — FAMILIA entry instance verified.**
  This was one of the unverified instances named in the FAMILIA
  Éxodo/Exodo entry. Confirmed at zoom (page 193, pages_1920/
  page_0215.png): the image clearly prints "Exodo" without the tilde,
  matching the transcription. Updated the FAMILIA entry with this
  confirmation (only Mosíah 13d/1268 and 13g/1271 remain unverified in
  that family now, both in the next unit).
- **Chapter boundary heading** ("CAPÍTULO 13." at the end of file
  0215) — visually confirmed present and correctly positioned; full
  proofread of chapter 13's own content deferred to the next unit.

**Errors logged this unit:** none new — one FAMILIA entry updated with
a verification, not a new entry.
**Silent fixes (not logged):** none.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 12 is now completely proofread.** Next unit: Mosíah 13.

---

# Mosíah 11 (2026-09-19)

Pages: file 0209 (book 187, tail of ch.10 + "CAPÍTULO 11." heading +
v.1 start) - file 0210 (book 188, v.2-12 start) - file 0211 (book 189,
v.12 tail-20) - file 0212 (book 190, v.21-29, tail end before
"CAPÍTULO 12." heading). `librodm.txt` lines 8719-8843. 29 verses,
footnotes a-w (23 letters, numbers 1224-1246).

- **v.1-29** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **Footnote 11o/1238 "Véase d, Mosíah 1O"** — Block 1 had a capital
  letter "O" where the citation should read a digit "0" ("Mosíah 10").
  Checked the image (page 189, pages_1920/page_0211.png): it clearly
  prints "Mosíah 10" with a proper zero. Block 2 was unaffected (its
  resolved form, "Véase 1213," pointed to the correct target — Mosíah
  10's own footnote d — the whole time). This was a transcription
  typo, not a 1920 misprint. **Fixed** silently in `librodm_foot.txt`.
- **Already logged, confirmed present as printed:** v.5 "todas", v.11
  "todas", v.18 "despojo" (missing period), v.20 "íba" (spurious
  accent, part of the FAMILIA acento agudo espurio entry) and
  "forncaciones" — all checked against the images, all match `errors
  in 1920.txt`'s existing entries exactly.
- **Chapter boundary heading** ("CAPÍTULO 12." at the end of file
  0212) — visually confirmed present and correctly positioned; full
  proofread of chapter 12's own content deferred to the next unit.

**Errors logged this unit:** none — the "1O"/"10" finding was a
transcription typo, not a new 1920 misprint.
**Silent fixes (not logged):** footnote 11o/1238 "Mosíah 1O" → "Mosíah
10" (transcription typo, letter O for digit 0).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 11 is now completely proofread.** Next unit: Mosíah 12.

---

# Mosíah 10 (2026-09-19)

Pages: file 0207 (book 185, "CAPÍTULO 10." heading + v.1-2 tail from
ch.9's page + v.3-12) - file 0208 (book 186, v.13-22, tail end before
"CAPÍTULO 11." heading + v.1). `librodm.txt` lines 8621-8722. 22
verses, footnotes a-n (14 letters, numbers 1210-1223).

- **v.1-22** — checked word-for-word against both page images, matches
  `librodm.txt` exactly apart from the one finding below.
- **Block 2 resolution bug — footnote 1221.** Block 1's 10l/1221 reads
  "Véase n, Jacob 7" — identical citation text to 10g/1216, which
  correctly resolves to 967 (Jacob 7's own footnote n). But Block 2
  had 1221 resolving to 1158, which is actually Mosíah 7's footnote n
  (a different chapter that happens to also have a letter "n"), not
  Jacob 7's. Confirmed against the image (page 187, pages_1920/
  page_0209.png): footnote l clearly reads "Véase n, Jacob 7," same as
  g. **Fixed** Block 2 to "1221: Véase 967." to match.
- **v.3 "vino a suceder" — FAMILIA entry instance verified.** This is
  the Mosíah 10:3 instance named in the "vino á suceder"/"vino a
  suceder" FAMILIA master entry (opened last unit). Confirmed at zoom
  (pages_1920/page_0207.png): clean, genuinely unaccented "a." 1886 at
  the same spot (pages_1886/page_0201.png, book page 183/file 201)
  also reads unaccented "vino a suceder" — ERROR SHARED WITH 1886 for
  this instance too, same as Mosíah 8:4. Updated the FAMILIA entry
  with this confirmation (2 of 5 instances now verified, both shared
  with 1886; 3 remain — Alma 20:28, Alma 46:35, III Nefi 4:7).
- **Chapter boundary heading** ("CAPÍTULO 11." + v.1, partway through
  file 0208/0209) — visually confirmed present and correctly
  positioned; full proofread of chapter 11's own content deferred to
  the next unit.

**Errors logged this unit:** none new — the FAMILIA entry was updated
(not a new entry) and the footnote fix was a Block 2 resolution bug,
not a 1920 misprint.
**Silent fixes (not logged):** Block 2 footnote 1221 resolution
corrected from 1158 to 967 (cross-reference resolution bug, not a
transcription slip of the source text).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 10 is now completely proofread.** Next unit: Mosíah 11.

---

# Mosíah 9 (2026-09-19)

Pages: file 0205 (book 183, tail of ch.8 + "LOS ANALES DE ZENIFF."
heading + "CAPÍTULO 9." heading + v.1-2 start) - file 0206 (book 184,
v.2 tail-12) - footnotes o/p spill onto file 0207 (book 185, alongside
chapter 10's own v.1-2, confirmed matching — chapter 10 itself
deferred to next unit). `librodm.txt` lines 8531-8619. 19 verses,
footnotes a-p (16 letters, numbers 1194-1209).

- **v.1-19** — checked word-for-word against all three page images
  (205, 206, and the footnote tail on 207), matches `librodm.txt`
  exactly apart from the one finding below.
- **Footnote 9j/1203 "Dosconocido"** (for "Desconocido") — both blocks
  had the correctly-spelled "Desconocido," but the image (page 184,
  pages_1920/page_0206.png, confirmed at zoom) clearly prints
  "Dosconocido" with an "o" instead of "e" — a genuine 1920 misprint,
  not previously logged (a different, pre-existing entry, "Footnote
  Mosiah 9j (missing superscript for sheum)," covers an unrelated
  issue with this same footnote letter). 1886 has no footnote
  apparatus to compare against. **Corrected** both blocks to match the
  image and newly logged.
- **Already logged, confirmed present as printed:** v.1 "todo en el",
  v.3 "zelo", v.9 "sebada" — all checked against the image, all match
  `errors in 1920.txt`'s existing entries exactly.
- **v.2 "escapamos nosvolvimos"** — tight kerning with no visible gap
  between "nos" and "volvimos" in the image; treated as ordinary print
  tightness (same non-issue pattern seen throughout this project), not
  a missing space — the transcription's "nos volvimos" is correct.
- **Chapter boundary heading** ("CAPÍTULO 10." partway through file
  0206/0207) — visually confirmed present and correctly positioned;
  full proofread of chapter 10's own content deferred to the next
  unit.

**Errors logged this unit:** Footnote Mosíah 9j/1203 "Dosconocido"
(added to `errors in 1920.txt`).
**Silent fixes (not logged):** none — the "Dosconocido" fix is logged
above since it documents a genuine 1920 misprint, not a transcription
slip.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 9 is now completely proofread.** Next unit: Mosíah 10.

---

# Mosíah 8 (2026-09-18)

Pages: file 0203 (book 181, tail of ch.7 + "CAPÍTULO 8." heading +
v.1-8 start) - file 0204 (book 182, v.8 tail-17 start) - file 0205
(book 183, v.17 tail-21, tail end + "LOS ANALES DE ZENIFF." section
heading + "CAPÍTULO 9." heading + v.1-2 start). `librodm.txt` lines
8431-8526. 21 verses, footnotes a-q (17 letters, numbers 1177-1193).

- **v.1-21** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **v.17 "conócer"** (for "conocer") — 1920 prints "se darán á
  conócer que de otro modo" with a spurious acute accent, page 183;
  confirmed at zoom (pages_1920/page_0205.png) — clean type, genuine
  accent mark, not debris. "conocer" is an infinitive with natural
  final-syllable stress and takes no written accent (RAE); the
  document spells it correctly 78 other times, making this the only
  accented instance. 1886 doesn't offer a direct comparison here — the
  corresponding passage uses different wording entirely ("se harán
  saber cosas," pages_1886/page_0198.png, book page 180/file 198, no
  "conocer" at all), a translation-revision divergence, not a
  transcription gap. Same spurious-accent pattern already documented
  at Mosíah 2:41 "espírituales." **Corrected** `librodm.txt` to add
  the accent (preserving the misprint as printed) and newly logged.
- **v.16 stray micro-mark after "Ammón,"** — a tiny isolated speck
  floats between the comma and "que" ("respondióle Ammón,.que un
  vidente," page 182); already investigated by the OCR-diff pilot
  (batch 9) and dismissed as Google-noise-induced (a spurious period
  Google's OCR hallucinated with no real punctuation break in the
  grammar). Confirmed directly at zoom this session
  (pages_1920/page_0204.png): the mark is real but tiny — much smaller
  than a genuine period, floating above the baseline, disconnected —
  consistent with print debris, not a real character. No change, no
  log entry; matches the pilot's prior conclusion.
- **Section heading transitions** ("LOS ANALES DE ZENIFF." + "CAPÍTULO
  9." at the end of file 0205) — visually confirmed present and
  correctly positioned; full proofread of chapter 9's own content
  deferred to the next unit.

**Errors logged this unit:** Mosíah 8:17 "conócer" (spurious accent,
added to `errors in 1920.txt`).
**Silent fixes (not logged):** none — the "conócer" fix is logged
above since it corrects the transcription TO match a genuine 1920
misprint (the log entry documents the misprint, not a transcription
slip).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 8 is now completely proofread.** Next unit: Mosíah 9.

---

# Mosíah 7 (2026-09-18)

Pages: file 0199 (book 177, tail of ch.6 + "CAPÍTULO 7." heading +
v.1-3 start) - file 0200 (book 178, v.4-14 start) - file 0201 (book
179, v.14 tail-21 start) - file 0202 (book 180, v.22-31) - file 0203
(book 181, v.32-33, tail end before "CAPÍTULO 8." heading).
`librodm.txt` lines 8275-8429. 33 verses, footnotes a-z plus 7-2a
through 7-2f (32 letters, numbers 1145-1176).

- **v.1-33** — checked word-for-word against all five page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **v.20 "mimo"** (for "mismo") — 1920 prints "Ese mimo Dios trajo á
  nuestros padres" without the "s," page 179; confirmed at zoom
  (pages_1920/page_0201.png). 1886 at the same spot (pages_1886/
  page_0195.png, book page 177/file 195) prints "Ese mismo Dios"
  correctly. ERROR EXCLUSIVE TO 1920 — a different, unrelated instance
  from the already-logged Mormón 3:21 "mimo." Newly logged.
- **Already logged, confirmed present as printed:** v.3
  "descendeintes", v.7-8 "carcel" (x2, no tilde), v.20 "Jerusaem" —
  all checked against the image, all match `errors in 1920.txt`'s
  existing entries exactly.
- **Footnote citation comma → hyphenated normalizations** — several
  footnotes print consecutive verse/chapter numbers comma-separated in
  the image (7k/1155 "21:23, 24"; 7-2b/1172 "3:5, 8", "27:30, 31",
  "Mormón 9:11, 12") while the transcription correctly hyphenates the
  consecutive pairs per rule 23 — no changes needed.
- **Chapter boundary heading** ("CAPÍTULO 8." at the end of file 0203)
  — visually confirmed present and correctly positioned; full
  proofread of chapter 8's own content deferred to the next unit.
- **New FAMILIA master entry opened: "vino á suceder"/"vino a
  suceder"** — noticed in passing at chapter 8 v.4 (technically next
  unit's own content, but caught here). Checked the actual scope
  before deciding how to handle it (initially almost dismissed this
  without checking — corrected after the user pushed back): 352
  accented instances vs. only 5 unaccented in the whole document, the
  same shape as the existing Mosíah/Mosiah, Éxodo/Exodo, and
  Versículos/Versiculos FAMILIA entries. Opened a proper master entry
  in `errors in 1920.txt` rather than a one-off. Verified Mosíah 8:4
  at zoom (pages_1920/page_0203.png, clean unaccented "a") — 1886 at
  the same spot (pages_1886/page_0197.png, book page 179/file 197)
  shares the identical unaccented form, so this instance is inherited,
  not 1920-exclusive. The other 4 instances (Mosíah 10:3, Alma 20:28,
  Alma 46:35, III Nefi 4:7) are named in the entry but not yet
  verified against their own images — left as a pending per-instance
  audit for when the manual-proofread reaches those chapters, same
  protocol as the other FAMILIA entries.

**Errors logged this unit:** Mosíah 7:20 "mimo" (added to `errors in
1920.txt`); new FAMILIA master entry "vino á suceder"/"vino a
suceder" opened (one instance verified, 4 pending).
**Silent fixes (not logged):** none.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 7 is now completely proofread.** Next unit: Mosíah 8.

---

# Mosíah 6 (2026-09-18)

Pages: file 0198 (book 176, tail of ch.5 + "CAPÍTULO 6." heading +
v.1-3 start) - file 0199 (book 177, v.3 tail-7, tail end before
"CAPÍTULO 7." heading). `librodm.txt` lines 8241-8273. 7 verses,
footnotes a-f (6 letters, numbers 1139-1144).

- **v.1-7** — checked word-for-word against both page images, matches
  `librodm.txt` exactly apart from the one finding below.
- **Footnote 6c/1141 "IV Nefl 1:14"** — Block 1 (`librodm_foot.txt`)
  had "Nefl" (with an l) while Block 2 (`librodm.txt`) already
  correctly had "Nefi". Checked the image (page 177,
  pages_1920/page_0199.png, zoomed): it clearly reads the standard
  "fi" ligature of this typeface — "Nefi" — not "Nefl" (which isn't a
  word; there's no book "IV Nefl"). This was a Block 1 transcription
  misread of the ligature, not a 1920 misprint. **Fixed** silently in
  `librodm_foot.txt` to match Block 2 and the image.
- **Already logged, confirmed present as printed:** v.5 "Banjamín" —
  checked against the image, matches `errors in 1920.txt`'s existing
  entry exactly.
- **Footnote citation comma → hyphenated/semicolon normalizations**
  — 6d/1142 prints "Verículos 1, 2" (consecutive) → correctly
  hyphenated to "1-2"; 6f/1144 prints "I Nefi 1:4, 2:4" (two different
  chapters) → correctly normalized to "1:4; 2:4" (semicolon). Both
  already correct, no changes needed.
- **Chapter boundary heading** ("CAPÍTULO 7." at the end of file 0199)
  — visually confirmed present and correctly positioned; full
  proofread of chapter 7's own content deferred to the next unit. (In
  passing, noticed v.3's "descendeintes" — possible letter-order slip
  for "descendientes" — but this is chapter 7's own content, out of
  this unit's scope; left for the next session to investigate
  properly.)

**Errors logged this unit:** none — the one finding was a Block 1
transcription misread (ligature confusion), not a new 1920 misprint.
**Silent fixes (not logged):** footnote 6c/1141 "Nefl" → "Nefi" in
Block 1 (ligature misread, Block 2 was already correct).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 6 is now completely proofread.** Next unit: Mosíah 7.

---

# Mosíah 5 (2026-09-18)

Pages: file 0196 (book 174, tail of ch.4 + "CAPÍTULO 5." heading +
v.1 start) - file 0197 (book 175, v.1 tail-9) - file 0198 (book 176,
v.10 tail-15, tail end before "CAPÍTULO 6." heading). `librodm.txt`
lines 8163-8239. 15 verses, footnotes a-l (12 letters, numbers
1127-1138).

- **v.1-15** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **v.3 "prespectivas"** (for "perspectivas") — 1920 prints "grandes
  prespectivas de lo que ha de venir," page 175; confirmed at zoom
  (pages_1920/page_0197.png). 1886 at the same spot (pages_1886/
  page_0190.png, book page 172/file 190) shares the IDENTICAL
  misspelling "prespectivas" — ERROR SHARED WITH 1886, inherited, not
  introduced in 1920. Only occurrence of the word anywhere in the
  document. Newly logged in `errors in 1920.txt`.
- **Footnote citation comma → hyphenated normalizations** — 5d/1130
  prints "Alma 21:9, 34:9, 38:9" and 5k/1137 prints "Mosíah 3:5, 17,
  18, 21" in the image; the transcription correctly applies the mixed
  citation rule (rule 25): consecutive pairs hyphenated (17-18),
  non-consecutive numbers left comma/semicolon-separated. Already
  correct, no changes needed.
- **Chapter boundary heading** ("CAPÍTULO 6." at the end of file 0198)
  — visually confirmed present and correctly positioned; full
  proofread of chapter 6's own content deferred to the next unit.

**Errors logged this unit:** Mosíah 5:3 "prespectivas" (added to
`errors in 1920.txt`).
**Silent fixes (not logged):** none.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 5 is now completely proofread.** Next unit: Mosíah 6.

---

# Mosíah 4 (2026-09-18)

Pages: file 0193 (book 171, tail of ch.3 + "CAPÍTULO 4." heading +
v.1-6 start) - file 0194 (book 172, v.6 tail-13) - file 0195 (book
173, v.14-22) - file 0196 (book 174, v.23-30, tail end before
"CAPÍTULO 5." heading). `librodm.txt` lines 8006-8161. 30 verses,
footnotes a-m (13 letters, numbers 1114-1126).

- **v.1-30** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly. No new findings this unit.
- **Already logged, confirmed present as printed:** v.3 "taniendo",
  v.4 "abrío", v.12 "vardadero", v.26 "pecacos", "vistar", and
  "infermo" — all checked against the image, all match `errors in
  1920.txt`'s existing entries exactly.
- **Footnote citation comma → hyphenated/semicolon normalizations**
  — 4d/1117 prints "22:13, 42:26" comma-separated in the image (two
  DIFFERENT chapters, 22 and 42) → correctly normalized to "22:13;
  42:26" (semicolon) in the transcription; 4l/1125 prints "4:12, 13"
  and "34:28, 29" (consecutive verse pairs) → correctly hyphenated to
  "4:12-13" and "34:28-29". Both already correct, no changes needed.
- **Chapter boundary heading** ("CAPÍTULO 5." at the end of file 0196)
  — visually confirmed present and correctly positioned; full
  proofread of chapter 5's own content deferred to the next unit.

**Errors logged this unit:** none.
**Silent fixes (not logged):** none — this unit was clean.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 4 is now completely proofread.** Next unit: Mosíah 5.

---

# Mosíah 3 (2026-09-18)

Pages: file 0190 (book 168, tail of ch.2 + "CAPÍTULO 3." heading +
v.1-5 start) - file 0191 (book 169, v.5 tail-14) - file 0192 (book
170, v.15-24 start) - file 0193 (book 171, v.24 tail-27, tail end
before "CAPÍTULO 4." heading). `librodm.txt` lines 7887-8004. 27
verses, footnotes a-r (18 letters, numbers 1096-1113).

- **v.1-27** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly apart from the one finding below.
- **Footnote 3e/1100 "Véases s, II Nefi 9"** — the image (page 169,
  pages_1920/page_0191.png, confirmed at zoom) clearly prints singular
  "Vease s, II Nefi 9" — the transcription had an extra "s" tacked
  onto "Véase" that isn't in the image at all. This is our own
  transcription slip, not a 1920 misprint (Block 2's already-resolved
  "1100: Véase 376." was unaffected, since it doesn't reproduce the
  word "Véase" literally). **Fixed** silently in `librodm_foot.txt` —
  not logged, since the error originates in the transcription, not the
  1920 print.
- **Already logged, confirmed present as printed:** v.18 "la la
  condenación", v.26 "haberless negado" and "acausa" — checked against
  the image, match `errors in 1920.txt`'s existing entries exactly.
  Footnote 3m/1108 "Verículos" (missing s) also confirmed already
  logged.
- **Footnote citation comma → hyphenated/semicolon range
  normalizations** — several footnotes print citations differently in
  the image than the normalized transcription: 3b/1097 "III Nefi
  9:15, 16; 10:18, 19, 11-28" (image) → "9:15-16; 10:18-19; 11-28"
  (transcription, consecutive pairs hyphenated per rule 23, and the
  bare chapter-range "11-28" — III Nefi chapters 11 through 28,
  correctly left alone); 3g/1102 "III Nefi 11:14, 15" → "11:14-15";
  3j/1105 "15:24, 25" and "9:15, 16" and "Helamán 15:14, 15" → all
  hyphenated. All already correctly normalized, no changes needed.
- **Chapter boundary heading** ("CAPÍTULO 4." at the end of file 0193)
  — visually confirmed present and correctly positioned; full
  proofread of chapter 4's own content deferred to the next unit.

**Errors logged this unit:** none — the one finding was a
transcription-side slip, not a new 1920 misprint.
**Silent fixes (not logged):** footnote 3e/1100 "Véases" → "Véase"
(extra letter not in the image, our own transcription error).
**Flagged/open (needs editor's eyes):** none.

**Mosíah 3 is now completely proofread.** Next unit: Mosíah 4.

---

# Mosíah 2 (2026-09-18)

Pages: file 0186 (book 164, tail of ch.1 + "CAPÍTULO 2." heading +
v.1-8 start) - file 0187 (book 165, v.9-19) - file 0188 (book 166,
v.20-30 start) - file 0189 (book 167, v.30 tail-38 start) - file 0190
(book 168, v.38 tail-41, tail end before "CAPÍTULO 3." heading).
`librodm.txt` lines 7691-7886. 41 verses, footnotes a-v (22 letters,
numbers 1074-1095).

- **v.1-41** — checked word-for-word against all five page images,
  matches `librodm.txt` exactly apart from the findings below.
- **Block 2 unresolved cross-reference — footnote 1093.** Block 1's
  2t/1093 reads "Vease q" (a self-reference to this same chapter's own
  footnote q, 2q/1090), but Block 2 had never actually resolved it —
  it still read "1093: Vease q." literally, with the letter left
  in place instead of the sequential number. **Fixed** to "1093: Vease
  1090." in `librodm.txt`. This looks like a `generate_block2.py`
  resolution that got missed at some point (the kind of case its
  `--fix-unresolved` mode exists for) rather than anything wrong with
  the source image.
- **v.41 "Dios .lo ha declarado" — new stray-period finding.** Same
  page as the already-logged "espírituales" error. The image shows a
  clean, genuine period (not a speck — same weight as every other
  period on the page) inserted mid-sentence before "lo" ("porque el
  Señor Dios .lo ha declarado", with an odd leading space and none
  after — a print-shop error, not a legible convention). 1886 at the
  identical spot (pages_1886/page_0184.png, book page 166/file 184)
  reads cleanly "Dios lo ha declarado" with no interruption at all —
  ERROR EXCLUSIVE TO 1920. This is the same "punto por coma"/"punto
  seguido de minúscula" family already documented extensively in
  Alma/Helamán/III Nefi (Helamán 9:4 is the closest match — a period
  before a lowercase continuation of the same clause) — but far
  earlier in the book than any of those. Added to `librodm.txt` as
  "Dios. lo ha declarado" (standard punctuation spacing, matching how
  the rest of that error family is transcribed, not the image's own
  irregular spacing) and newly logged in `errors in 1920.txt`.
- **v.22 stray mark after "prosperéis."** — an irregular comma/backtick
  -shaped ink blot floats above and disconnected from the period at
  the very end of the verse (page 166, pages_1920/page_0188.png).
  Classified as a print defect (debris, not a real character) — sits
  at a position with no grammatical role (end of sentence, nothing
  follows), asymmetric shape unlike genuine punctuation. No change
  needed, no log entry.
- **Already logged, confirmed present as printed:** v.1 "pais el"
  (missing comma), v.3 "prímicias", v.8 "anquéllos", v.9
  "reuniendoos" and "veustros", v.14 "trabajodo", v.24 "haciendolo",
  v.41 "espírituales" — all checked against the image, all match
  `errors in 1920.txt`'s existing entries exactly.
- **Footnote citation "23,24"/"3,4" etc. → hyphenated range
  normalizations** — several footnotes in this chapter print
  consecutive verse numbers comma-separated in the image (2h/1081
  "Omni 1:23, 24", 2p/1089 "Mosíah 1:10; 6:3, 4", 2m/1086 "Éther
  3:15, 16") while the transcription correctly normalizes them to
  hyphenated ranges per rule 23 — no changes needed, consistent with
  every other unit checked so far.
- **Footnote 2q/1090's huge multi-citation** ("Mosíah 3:6, 4:14" in
  the image, correctly normalized to "Mosíah 3:6; 4:14" — a semicolon
  between two different chapter:verse citations, not a verse-range
  comma; and "30:42;53" in the image correctly normalized to
  "30:42,53" — the reverse direction, a semicolon wrongly separating
  two verses of the SAME chapter, fixed to a comma) — both already
  correctly handled as reference-separator normalizations, no action
  needed.
- **Chapter boundary heading** ("CAPÍTULO 3." at the end of file 0190)
  — visually confirmed present and correctly positioned; full
  proofread of chapter 3's own content deferred to the next unit.

**Errors logged this unit:** Mosíah 2:41 "Dios. lo ha declarado"
(stray period) — added to `errors in 1920.txt`.
**Silent fixes (not logged):** Block 2 footnote 1093's unresolved
"Vease q" → "Vease 1090"; v.22 stray ink blot after "prosperéis"
confirmed as print debris, no text change needed.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 2 is now completely proofread.** Next unit: Mosíah 3.

---

# Mosíah 1 (2026-09-18)

Pages: file 0184 (book 162, "LIBRO DE MOSIAH." heading + CAP 1 heading
+ v.1-7 start) - file 0185 (book 163, v.7 tail-17) - file 0186 (book
164, v.18, tail end before "CAPÍTULO 2." heading). `librodm.txt` lines
7590-7689. Book title block + 18 verses, footnotes a-r (18 letters,
numbers 1056-1073).

- Book title block ("LIBRO DE MOSIAH."), "CAPÍTULO 1." heading, and
  **v.1-18** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly apart from the two findings below.
- **v.3 stray mark over "que"** — a small irregular mark sits above the
  "e" in "quisiera qué recordareis," page 162; investigated per the
  stray-mark protocol (Google OCR checked first — `google_text_1920/
  page_0184.txt` reads plain "que" with no accent — then confirmed at
  zoom, pages_1920/page_0184.png: the mark is asymmetric with a
  separate tiny speck, unlike the clean single-stroke accents
  elsewhere on the same page). Classified as a print defect/ink speck,
  not a real accent — no change needed, the transcription already
  correctly reads unaccented "que."
- **v.6 "también que" — comma present in image but dropped from
  transcription.** The image (page 162) prints a comma between
  "también" and "que" ("y también ,que estos anales son verdaderos"),
  but with the comma misplaced — a space before it, none after,
  exactly the rule-31 pattern ("no space between the last letter of a
  word and the following comma"). The transcription had no comma there
  at all. **Fixed** in `librodm.txt` to "también, que" — comma restored
  in its correct position per rule 31 (which requires normalizing this
  regardless of how the original spaces it), not just repositioned.
- **Already logged, confirmed present as printed:** v.6 "recorder" and
  "veradaderas", v.7 "quisera", v.12 "transgressión", v.17 "havia",
  Footnote 1b/1057 "Verículo" (missing s) — all checked against the
  image, all match `errors in 1920.txt`'s existing entries exactly.
- **Footnote citation "3,4"/"12,13" → hyphenated range
  normalizations** — footnote 1i/1064 prints "Mosíah 6:3, 4" and
  footnote 1o/1070 prints "I Nefi 18:12, 13" comma-separated in the
  image; both correctly normalized in the transcription to "6:3-4" and
  "18:12-13" per rule 23 — no change needed.
- **All Block 2 cross-reference resolutions (1056-1073)** spot-checked
  against their Block 1 "Vease" targets (1056→1003, 1058→12, 1059→1057
  self-ref, 1060→967, 1061→253, 1062→1004, 1066→12, 1067→6, 1072→1003,
  1073→298) — all resolve correctly and consistently.
- **Chapter boundary heading** ("CAPÍTULO 2." at the end of file 0186,
  same book as the tail of chapter 1) — visually confirmed present and
  correctly positioned; full proofread of chapter 2's own content
  deferred to the next unit (its v.1-8 are visible on this same page
  but not in this unit's scope).

**Errors logged this unit:** none — both findings were transcription
slips (a dropped comma, a misread-as-accent print speck), not new 1920
misprints.
**Silent fixes (not logged):** v.6 comma restored to its correct
(rule-31-normalized) position in `librodm.txt`.
**Flagged/open (needs editor's eyes):** none.

**Mosíah 1 is now completely proofread.** Next unit: Mosíah 2.

---

# Palabras de Mormón 1 (2026-09-18) — Words of Mormon (single chapter)

Pages: file 0181 (book 159, tail of Omni + "PALABRAS DE MORMON."
heading + CAP 1 heading + v.1-2 start) - file 0182 (book 160, v.2
tail-10 start) - file 0183 (book 161, v.10 tail-18, tail end before
"LIBRO DE MOSIAH" heading). `librodm.txt` lines 7500-7589. Book title
block + 18 verses, footnotes a-x plus 1-2a through 1-2d (30 letters,
numbers 1026-1055).

- Book title block ("PALABRAS DE MORMON."), "CAPÍTULO 1." heading, and
  **v.1-18** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly apart from the findings below.
- **v.3 "Benjamin"/"Benjamín" internal inconsistency** — within the
  SAME verse, 1920 prints the name accented the first time ("hasta el
  reinado del rey Benjamín, de quién habló Amalekí") and unaccented
  the second time ("desde Jacob hasta el reinado del rey Benjamin; y
  también"), page 160; confirmed at zoom (pages_1920/page_0182.png),
  clean type both times, not a print defect. 1886 at the same spot
  (pages_1886/page_0175.png, book page 157/file 175) prints BOTH
  instances unaccented — so 1920's first instance is where an accent
  was added (matching this document's dominant "Benjamín" spelling,
  35 other instances), and the second instance is the one that matches
  1886. The transcription had "Benjamín" (accented) in BOTH spots —
  a drift/slip on the second one. **Corrected** the second instance in
  `librodm.txt` to unaccented "Benjamin" to match the actual 1920
  print; newly logged in `errors in 1920.txt` (this is now the only
  unaccented "Benjamin" in the whole document).
- **Footnote 1-2a/1052 "III Nefi 27,23-27"** — 1920 prints a comma
  where the chapter:verse colon belongs ("III Nefi 27, 23-27"), page
  161; confirmed at zoom (pages_1920/page_0183.png). Same defect type
  already logged for Footnote 1 Nefi 3d/15 ("II Crónicas 36, 14-20") —
  a genuine 1920 citation-punctuation error, not a separator-comma
  normalization case, so newly logged (not silently fixed) following
  that precedent; preserved as printed in both blocks.
- **v.15 "falso Cristos"** (for "falsos Cristos") — 1920 drops the
  plural "s" on "falso," breaking number agreement with "Cristos,"
  page 161; confirmed at zoom, clean type. 1886 at the same spot
  prints "falsos Cristos" correctly. ERROR EXCLUSIVE TO 1920 — newly
  logged.
- **Footnote 1r/1043 "Véase Doctrinas y Convenios Capítulo 3"** — both
  blocks were missing the semicolon after "Convenios" that the image
  clearly shows ("Véase Doctrinas y Convenios; Capítulo 3; Capítulo
  10.", page 160); a footnote reference-separator punctuation slip,
  fixed silently in both blocks per the standing rule (not logged).
- **Footnote citation "17,18"/"23,24" → hyphenated range
  normalizations** — footnote 1a/1026 prints "Mormón 2:17, 18" and
  "Moroni 9:23, 24" comma-separated in the image, correctly normalized
  in the transcription to "2:17-18" and "9:23-24" per rule 23 — no
  change needed, consistent with the pattern confirmed during the
  Jarom and Omni units.
- **Already logged, confirmed present as printed:** v.11 "segun las",
  v.16 "pubelo", v.17 "usuban" and "pais" (no accent — see below), v.18
  "nuevemente" — all checked against the image, all match `errors in
  1920.txt`'s existing entries.
- **v.17 "pais" — drift/regression caught and reversed.** The errors
  log has long documented this as a confirmed 1920 misprint ("pais",
  no accent, shared with 1886 — contrasted with the correctly-accented
  "país" one verse later at v.18). `librodm.txt` had drifted to the
  accented "país" at some point after that entry was written — the
  same kind of integration-stage regression the OCR-diff pilot found
  elsewhere (e.g. the "CAPÍTULO 12" case at book page 510). **Restored**
  to unaccented "pais" to match both the image and the existing log
  entry; confirmed at zoom (pages_1920/page_0183.png) before fixing.
- **Chapter boundary heading** ("LIBRO DE MOSIAH." + "CAPÍTULO 1." at
  the end of file 0183) — visually confirmed present and correctly
  positioned; full proofread of Mosíah's own content deferred to the
  next unit.

**Errors logged this unit:** Palabras de Mormón 1:3 "Benjamin" (accent
inconsistency), Footnote 1-2a/1052 "III Nefi 27,23-27" (citation
punctuation), Palabras de Mormón 1:15 "falso Cristos" (all added to
`errors in 1920.txt`).
**Silent fixes (not logged):** footnote 1r/1043 missing semicolon
after "Convenios" (both blocks, formatting slip); v.3 "Benjamin" second
instance restored to unaccented (drift, corrected to match image); v.17
"pais" restored to unaccented (drift/regression, corrected to match
image and the pre-existing errors-log entry).
**Flagged/open (needs editor's eyes):** none.

**Words of Mormon is now completely proofread.** Next unit: Mosíah 1.

---

# Omni 1 (2026-09-18) — the Book of Omni (single chapter)

Pages: file 0178 (book 156, tail of Jarom + "LIBRO DE OMNI." heading +
CAP 1 heading + v.1-3 start) - file 0179 (book 157, v.3 tail-13) -
file 0180 (book 158, v.14-24 start) - file 0181 (book 159, v.24
tail-30, tail end before "PALABRAS DE MORMON" heading). `librodm.txt`
lines 7368-7499. Book title block + 30 verses, footnotes a-z plus
1-2a through 1-2d (30 letters, numbers 996-1025).

- Book title block ("LIBRO DE OMNI."), "CAPÍTULO 1." heading, and
  **v.1-30** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly apart from the findings below.
- **v.14 "Senor"** (for "Señor") — 1920 prints "por haberles enviado
  el Senor al pueblo de Mosíah" with no tilde on the "ñ" at all
  (confirmed at zoom, page 158, pages_1920/page_0180.png, clean type,
  not a faded mark). 1886 at the same spot (pages_1886/page_0173.png,
  book page 155/file 173) prints "el Señor" correctly. ERROR EXCLUSIVE
  TO 1920 — newly logged in `errors in 1920.txt`.
- **v.15 "He aqui"** (for "He aquí") — 1920 drops the accent ("15. He
  aqui, que sucedió que supo Mosíah," page 158); confirmed at zoom,
  clean type. 1886 at the same spot prints "Hé aquí" with the accent.
  ERROR EXCLUSIVE TO 1920, part of the same recurring "he aqui"
  pattern as 2 Nefi 7:11, Alma 30:59, Alma 32:37 (x2), and Helamán
  8:23 — newly logged.
- **v.30 "estan"** (for "están") — 1920 prints "estas planchas estan
  llenas" without the tilde (page 159); confirmed at zoom. 1886 at the
  same spot (pages_1886/page_0174.png, book page 156/file 174) prints
  the SAME "estan" without a tilde — ERROR SHARED WITH 1886, heredado,
  not introduced in 1920. This is the third and last of the 3 total
  "estan"-without-tilde instances in the whole document (with 2 Nefi
  27:15 and Jacob 3:3) — newly logged, and the Jacob 3:3 master entry
  updated to note the group is now fully audited.
- **Footnote 1a/996** ("Véase b, I Nefi 6") — both blocks had it ending
  in a semicolon; the image (page 178, bottom) clearly ends this
  single-reference entry with a period, and rule 21 requires a period
  at the end of an entry regardless. Fixed silently in both blocks (not
  logged — formatting slip, not a textual error).
- **Footnote 1k/1006** ("Once años después de que salió Lehi de
  Jerusalem; Véase i") — same issue, same fix: image ends the entry
  with a period (page 159/file 0180), transcription had a trailing
  semicolon in both blocks. Fixed silently.
- **Footnote 1-2d/1025** — the image (page 159/file 0181) reads "una
  breve historia de **cosa de** cuatro siglos" (idiomatic "cosa de" =
  "about/roughly"), but both blocks had silently dropped "cosa de",
  reading just "una breve historia de cuatro siglos." This is a
  transcription omission, not a 1920 misprint (the phrase is
  grammatically complete and idiomatic as printed) — corrected in both
  `librodm_foot.txt` and `librodm.txt` to match the image.
- **Footnote citation "1,2"/"3,4" → hyphenated range normalizations**
  — several citations in this chapter's footnotes print consecutive
  verse numbers comma-separated in the image (Jarom 1:1,2,15 at 1b/997;
  Éther 12:19,20 carried from Jarom's own h/993, already checked;
  Mosiah 9:1,2,4 at 1-2a/1022; Mosiah 9:3,4 at 1-2c/1024) while the
  transcription correctly normalizes the consecutive pairs to hyphenated
  ranges (1-2,15 / 1-2,4 / 3-4) per rule 23 — confirmed correct as
  transcribed, no changes needed (same rule the user clarified during
  the Jarom unit for footnote 983).
- **All Block 2 cross-reference resolutions (996-1025)** — spot-checked
  several non-trivial ones (996→29, 998→993, 1000→997, 1001→6, 1005→12,
  1006→1004, 1015→1004, 1017→1012, 1018→1003, 1019→29, 1023→1003) against
  their Block 1 "Véase" targets; all resolve correctly and consistently.
- **Already logged, confirmed present as printed:** v.5 "viente", v.12
  "cauntos", v.13 "somo", footnote 1i/1004 "Versiculos" (no tilde),
  v.16 "teimpo", v.24 "guerra sería" and "obtuveiron", v.25 "las coass"
  and "verón", v.26 "vineiseis" — all checked against the image, all
  match `errors in 1920.txt`'s existing entries exactly, no changes.
- **Chapter boundary heading** ("PALABRAS DE MORMON." + "CAPÍTULO 1."
  at the end of file 0181) — visually confirmed present and correctly
  positioned; full proofread of Words of Mormon's own content deferred
  to the next unit.

**Errors logged this unit:** Omni 1:14 "Senor", Omni 1:15 "He aqui",
Omni 1:30 "estan" (all added to `errors in 1920.txt`; the Jacob 3:3
entry also updated with a completion note).
**Silent fixes (not logged — formatting/transcription slips, not 1920
errors):** footnote 1a/996 and 1k/1006 trailing semicolon → period
(both blocks); footnote 1-2d/1025 restored dropped "cosa de" (both
blocks).
**Flagged/open (needs editor's eyes):** none.

**The Book of Omni is now completely proofread.** Next unit: Palabras
de Mormón 1 (Words of Mormon).

---

# Jarom 1 (2026-09-18) — the Book of Jarom (single chapter)

Pages: file 0176 (book 154, tail of Enos + "LIBRO DE JAROM." heading +
CAP 1 heading + v.1-2 start) - file 0177 (book 155, v.2 tail-10 start)
- file 0178 (book 156, v.10 tail-15, tail end before "LIBRO DE OMNI"
heading). `librodm.txt` lines 7289-7367. Book title block + 15 verses,
footnotes a-j (10 letters, numbers 986-995).

- Book title block ("LIBRO DE JAROM."), "CAPÍTULO 1." heading, and
  **v.1-15** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly.
- **v.15 "mandamientoa"** (for "mandamientos") — 1920 prints the final
  letter of the word as "a" instead of "s" ("según los mandamientoa de
  mis padres," page 156); confirmed at zoom (pages_1920/page_0178.png).
  1886 at the same spot (pages_1886/page_0171.png, book page 153/file
  171) prints "mandamientos" correctly. No other instance of
  "mandamientoa" anywhere in the document (`grep -c` = 1). ERROR
  EXCLUSIVE TO 1920, already correctly preserved as printed in
  `librodm.txt` — newly logged in `errors in 1920.txt` (was present in
  the text but had never been added to the errors log).
- **Footnotes 1a-1j (986-995)** — checked against the images and
  against Block 2 (`librodm.txt` lines 986-995), all match exactly,
  including the resolved cross-references (995 → "Véase 29; Véase 6."
  correctly resolves 1j's "Véase b, I Nefi 6; Véase f, I Nefi I.").
- **Footnote 1k/983 revisit (Enos, not Jarom, but on the shared file
  0176 page)** — a stray-mark check during this unit's image read
  raised whether "I Nefi 1:4; 2:2-3." should instead read "2:2, 3."
  (the image's citation mark for "2" and "3" reads as a comma, not a
  hyphen, at zoom). The user corrected this in-session: rule 23 in
  `libro_de_mormon_rules.md` explicitly requires normalizing consecutive
  verse citations to a hyphenated range regardless of how the original
  prints them, so "2:2-3" is correct house style and no image match is
  required here. Reverted the brief edit that had changed it to
  "2:2, 3." in both `librodm_foot.txt` and `librodm.txt` — no net
  change from before this session.
- **Stray mark before "jefes" (v.7, page 155/file 0177)** — a
  distinct, clean-edged ink mark (dot above a hook, ~129 dark px at
  400dpi via `measure_accent_mark.py`) sits directly before "jefes" in
  "nuestros reyes y jefes eran poderosos," shaped enough like a
  superscript letter (closest in shape to this font's italic "i") to
  warrant investigation as a possibly-dropped footnote call. Resolved
  as a print defect, not a real footnote marker: (1) all 10 letters
  a-j for this chapter's 10 footnotes (986-995) are already accounted
  for elsewhere in the chapter, none missing; (2) the 1879 English
  edition (pages_1879/page_0161.png) has no footnote call on "kings and
  ...leaders" (the parallel phrase, v.7) at all — its own footnote f
  falls on "rich" in v.8, matching where 1920's f/991 already sits in
  our transcription ("excesivamente [991]ricos"). No text change; not
  logged (print defect, not textual).
- **Chapter boundary heading** ("LIBRO DE OMNI." + "CAPÍTULO 1." at
  the end of file 0178) — visually confirmed present and correctly
  positioned; full proofread of Omni's own content deferred to the
  next unit.

**Errors logged this unit:** Jarom 1:15 "mandamientoa" (added to
`errors in 1920.txt`).
**Flagged/open (needs editor's eyes):** none — the v.7 stray-mark
question was investigated and resolved in-session (see above), not
left open.

**The Book of Jarom is now completely proofread.** Next unit: Omni 1,
the Book of Omni.

---

# Front matter: title page + Testimony of Three/Eight Witnesses (2026-09-12)

Pages: file 0009 (i), 0011 (iii), 0012 (iv), 0013 (v) — `librodm.txt` lines 1-114.

- **Página i**, PDF page 0009 — half-title "LIBRO DE MORMON". Checked, matches
  image exactly.
- **Página iii**, PDF page 0011 — title page full text (publisher's
  block/translator credits/"1920"). Checked word-for-word, matches image.
  - "revalación" (for "revelación") — already logged in `errors in 1920.txt`
    line 1 ("Página del título iii revalación"); confirmed present in the
    image exactly as logged, correct in 1886. No new action.
  - "Jesu Cristo" (unhyphenated, publisher's line) — confirmed matches image;
    this is the edition's normal unhyphenated form throughout, not an error
    ([[feedback_jesu_cristo_hyphen]]).
  - Checked closely (zoomed 3-6x): the mark after "escondido al Señor" in
    "sellado por la mano de Moroni y escondido al Señor, para aparecer en su
    debido tiempo" — image shows a small baseline mark with a comma-shaped
    tail (not a plain period dot), and a following-period-with-lowercase-
    continuation would be inconsistent with this same page's own style
    (compare "profecía y revalación.  Escrito y sellado" two lines up, where
    a real period is followed by a capital). Read as a comma, matching the
    transcription's "Señor, para". Not added to the flagged period/comma list
    — resolved with reasonable confidence from the zoom, not an open ambiguity.
- **Página iv**, PDF page 0012 — imprint block ("Imprenta de Zion's Printing
  and Publishing Company..."). Checked, matches image exactly.
- **Página v**, PDF page 0013 — Testimony of Three Witnesses + Testimony of
  Eight Witnesses. Checked word-for-word, matches image except two spots, both
  already documented:
  - "de nuestros Señor, Jesu Cristo, que vimos y testificamos" (Three
    Witnesses, second occurrence of the phrase — the first occurrence earlier
    in the same testimony correctly reads "nuestro Señor, Jesu Cristo") —
    confirmed present in the image exactly as printed (zoomed). Already logged
    in `errors in 1920.txt` line 2, though filed under the label "Indice
    página v" — that label is inaccurate (this phrase is in the witnesses'
    testimony body text, not the índice, which starts at file page vii);
    relabeled to "Testimonios página v" at the editor's request. The
    substance of the entry is correct. **Confirmed against the modern Spanish
    Libro de Mormón** (churchofjesuschrist.org, Testimony of Three Witnesses):
    reads "nuestro Señor Jesucristo" (singular) at this exact position,
    supporting that 1920's "nuestros" is a genuine compositor error, not a
    period archaism. 1886 doesn't share this clause's wording at all — its
    Three Witnesses testimony is a differently-phrased, older translation
    (expected: 1920's title page states the text was "diligentemente
    comparado con anteriores ediciones y revisado"). No new log entry needed.
  - "también vimos los grabado que contienen" (Eight Witnesses, missing plural
    "s" on "grabado") — confirmed present in the image as printed. Already
    logged in `errors in 1920.txt` line 3, same relabeled entry as above (also
    not an índice entry). No new action beyond the relabel.
  - Eight Witnesses signature block's two-column layout (Cristiano Whitmer /
    Jacobo Whitmer, hijo / Pedro Whitmer / Juan Whitmer on the left; Hiram
    Page / José Smith, padre / Hyrum Smith / Samuel H. Smith on the right) —
    confirmed against the image, matches `librodm.txt`'s reading order exactly.
    Already documented as a diff-pilot false positive (Google's row-based OCR
    scrambles the two columns); re-confirmed here directly from the image, no
    issue.

**Errors logged this unit:** none (both real errors on this page were already
in `errors in 1920.txt`, confirmed and re-verified against the image, sources
checked more fully — see above).
**Flagged/open (needs editor's eyes):** none.
**Note:** `errors in 1920.txt` lines 2-3 were labeled "Indice página v" but are
actually from the witness testimonies' body text, not the índice (which starts
at file page vii) — relabeled to "Testimonios página v" at the editor's
request (2026-09-12).

---

# 1 Nefi 1 (2026-09-12)

Pages: file 0023-0025 (book pages 1-3) — `librodm.txt` lines 639-746. Chapter
1 runs verses 1-20, spanning book pages 1-3 (CAPÍTULO 2 starts mid-page-3).

- Book-header block ("LIBRO DE MORMON." / "PRIMER LIBRO DE NEFI, / SU REINADO
  Y MINISTERIO." + the italic chapter-synopsis paragraph) — checked
  word-for-word, matches image exactly.
- **CAPÍTULO 1, v.1-11** — checked word-for-word against the image, matches
  `librodm.txt` exactly. "lenguage" (v.2) already covered by the master
  `-age` archaism entry, no action.
- **v.9** "su resplendor era" — already logged in `errors in 1920.txt`;
  re-confirmed present in the image exactly as logged. No new action.
- **v.12** "él se llenó del Espíritu de Señor," — image is missing the "l" of
  "del" before "Señor" (should be "del Espíritu del Señor"). New finding:
  logged to `errors in 1920.txt`. Confirmed shared with 1886
  (`pages_1886/page_0020.png`, book page 2) — same missing "l" there, so this
  is an inherited error, not 1920-exclusive. Modern LDS Spanish text
  (churchofjesuschrist.org) confirms "del Espíritu del Señor" is the correct
  reading. Preserved as printed in `librodm.txt` (already read this way, no
  text change needed).
- **v.13-15** — checked, matches image. v.15's already-logged missing "que"
  ("por las cosas el Señor le había mostrado") re-confirmed against the image,
  no new action.
- **v.16** "profetizó y hablo á sus hijos" — image has NO accent on "hablo"
  (needs to be "habló", past tense, parallel with "profetizó"). New finding:
  `librodm.txt` actually had the *corrected* "habló" (with accent), which did
  **not** match the real 1920 print — fixed `librodm.txt` to read "hablo" (no
  accent) to match the actual misprint, and logged the error. Confirmed three
  ways: high-res zoom of `pages_1920/page_0024.png`; the PDF's own embedded
  Google-OCR text (`google_text_1920/page_0024.txt` line 43) independently
  reads "hablo" too; and 1886 (`pages_1886/page_0021.png`, book page 3) has
  the correct accented "habló", so this is 1920-exclusive, not inherited.
  **Note:** this exact spot would have been dismissed by the `ocr-diff-pilot`
  under its "Google drops or garbles a single... accent" false-positive
  category if it ever surfaced there — worth keeping in mind that category
  isn't 100% safe to dismiss on sight without at least a quick image check,
  since here Google's OCR had it right and the transcription (silently
  "corrected" at some point, presumably toward 1886) was wrong.
- **v.17-20** — checked word-for-word, matches image exactly.
- **Footnotes (Block 1, letters a-g / Block 2, numbers 1-7)** — all direct
  citations, no cross-references to resolve. Checked every citation against
  the image across all three pages, matches `librodm_foot.txt` and
  `librodm.txt`'s Notas section exactly, including the footnote "f" citation
  list where the image uses semicolon/comma between individual adjacent verse
  numbers (e.g. "3:13;14", "7:26,27") that the transcription renders as
  hyphenated ranges ("3:13-14", "7:26-27") — same verse set either way, and
  consistent with this project's standing silent-normalization convention for
  footnote separator punctuation, not a new issue.
- Stray marginal marks in the top-left margin of `pages_1920/page_0023.png`
  (fragments like "1a", digits) — outside the printed text block, looks like
  ordinary facing-page bleed-through/scan-registration noise, not real page
  content. Not investigated further.

**Errors logged this unit:** 1 Nefi 1:12 (el Espíritu de Señor), 1 Nefi 1:16
(hablo á sus hijos) — both new; 1 text fix applied to `librodm.txt` (v.16,
restoring the accent-dropped misprint after an apparent silent
over-correction).
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 2 (2026-09-12)

Pages: file 0025 (book 3, tail end, verses 1-5) - file 0026 (book 4, verses
6-18) - file 0027 (book 5, head end, verses 19-24) — `librodm.txt` lines
748-834. CAPÍTULO 3 begins on the same page (5) right after v.24.

- **v.1-18** (book pages 3-4) — checked word-for-word against the image,
  matches `librodm.txt` exactly. No footnote markers fall in this span.
- **v.19** "con humilidad de corazón" — image reads "humilidad" (extra "i",
  not the standard "humildad"). Already logged in `errors in 1920.txt`
  ("1 Nefi 2:19 con humilidad"); zoomed and re-confirmed the image does say
  "humilidad" as logged (an initial fast read had mentally auto-corrected this
  to "humildad" — worth the extra zoom to catch that kind of self-correction
  blind spot). No new action.
- **v.20-24** (book page 5) — checked word-for-word, matches image exactly,
  including footnote markers a-d ([8]-[11]) in the right places.
- **Footnotes (Block 1 letters a-d / Block 2 numbers 8-11)** — all direct
  citations, no cross-references to resolve. Matches image, including the
  same comma-between-adjacent-verse-numbers-vs-transcription's-hyphenated-
  range pattern already noted for chapter 1's footnotes (e.g. image
  "18:22,23" / "9:13,14" / "12:22,23" / "2:15,16" vs transcription's
  "18:22-23" / "9:13-14" / "12:22-23" / "2:15-16") — same silent-normalization
  convention, not a new issue. Footnote "d"'s image citation also has a spare
  comma ("I Nefi, 12:22,23") between book name and chapter, correctly dropped
  in the transcription — same normalization category.

**Errors logged this unit:** none (only pre-existing entry, re-confirmed).
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 3 (2026-09-12)

Pages: file 0027 (book 5, tail end, verses 1-7) - file 0028 (book 6, verses
8-21) - file 0029 (book 7, head end, verses 21-31) — `librodm.txt` lines
836-943. CAPÍTULO 4 begins on the same page (7) right after v.31.

- **v.1-31** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly. No new textual errors.
- **Footnotes (Block 1 letters a-h / Block 2 numbers 12-19)** — checked every
  citation against the image:
  - **3d** "II Crónicas 36, 14-20" (comma for colon) — already logged in
    `errors in 1920.txt`; re-confirmed present in the image exactly as
    logged. No new action.
  - **3c** was missing its closing period in `librodm_foot.txt` ("I Nefi
    2:4" vs. the image's "I Nefi 2:4.") — silent fix, added the period.
  - **3e** had a comma instead of the image's semicolon in
    `librodm_foot.txt` ("I Nefi 1:3, Mosíah 1:4." vs. image's "I Nefi 1:3;
    Mosíah 1:4.") — silent fix, matches Block 2's number-16 entry which
    already had the semicolon correctly, so Block 1 and Block 2 had drifted
    apart on this one; now consistent.
  - **3g** "Véase 3a" → Block 2 "Véase 12" — resolved correctly, matches
    image's "Véase a."
  - Multiple long citation lists (3a's I Nefi/II Nefi/Mosíah/Alma/III Nefi
    string; 3f's "I Nefi 2:4. 3:16.") use the same comma/period-between-
    adjacent-numbers-vs-transcription's-semicolon/hyphen pattern already
    noted in chapters 1-2 — checked carefully verse-by-verse against the
    image for factual accuracy (right book/chapter/verse in every case,
    nothing dropped or mis-cited), only the separator punctuation differs,
    consistent with the standing silent-normalization convention. Not flagged.
- Checked "oir" (v.8, no accent) and "aflijimos" (v.14) against internal
  consistency before treating either as a candidate: "oir" appears 56x / "oír"
  0x in `librodm.txt` (uniform house spelling, not an error); "aflijimos" is
  already covered by the master FAMILIA j/g archaism entry in
  `errors in 1920.txt`. Neither needed new investigation.

**Errors logged this unit:** none (2 silent footnote-punctuation fixes only,
per the existing separator-punctuation convention — not error-log material).
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 4 (2026-09-12)

Pages: file 0029 (book 7, tail end, v.1) - file 0030 (book 8, v.1-14) - file
0031 (book 9, v.15-31) - file 0032 (book 10, head end, v.32-38) —
`librodm.txt` lines 945-1068. CAPÍTULO 5 begins on the same page (10) right
after v.38.

- **v.1-38** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly. v.36 "que nos perseguieran" (for
  "persiguieran") already logged in `errors in 1920.txt`, re-confirmed against
  the image, shared with 1886. No new action.
- **Footnote 4a** (number 20, on v.9's "espada") — image reads "Doctrinas y
  Covenios 17:1", missing the "n" in "Convenios". New finding: both
  `librodm_foot.txt` and `librodm.txt`'s Block 2 already had the corrected
  "Convenios" — did **not** match the real 1920 misprint. Fixed both to read
  "Covenios" to preserve the actual print, and logged the error. "Doctrinas y
  Convenios" (correctly spelled) appears ~40 more times elsewhere in
  `librodm_foot.txt`, confirming this is an isolated compositor slip, not a
  house spelling. Same failure pattern as 1 Nefi 1:16's "habló"/"hablo" —
  worth watching for elsewhere: the transcription silently "fixing" a misprint
  toward the standard spelling instead of preserving it.
- **Footnotes 4b-4d** (numbers 21, 22, 23) — checked, matches image exactly.
  4c's "Véase 3a" → Block 2 "Véase 12" resolved correctly. Same
  comma-for-hyphen adjacent-number normalization pattern noted in prior
  chapters (IV Nefi 1:36,37 in the image vs. "36-37" in the transcription),
  not flagged.

**Errors logged this unit:** Footnote 1 Nefi 4a, 20 (Covenios) — new; 2 text
fixes applied (`librodm_foot.txt` and `librodm.txt`'s Block 2) restoring the
misprint after an apparent silent over-correction.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 5 (2026-09-12)

Pages: file 0032 (book 10, tail end, v.1-4) - file 0033 (book 11, v.5-17) -
file 0034 (book 12, head end, v.18-22) — `librodm.txt` lines 1069-1147.
CAPÍTULO 6 begins on the same page (12) right after v.22.

- **v.1-22** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly.
- **v.1** "acausa" and **v.22** "despuesto" — both already logged in
  `errors in 1920.txt`, re-confirmed against the image. No new action.
- **v.4** "y hubieria permanecido" — already logged, but the existing entry's
  quoted fragment ("no hubieria visto") **does not match any actual text in
  this verse** — v.4 correctly reads "si no hubiere visto" and "no habría
  conocido" at those spots (both standard forms, confirmed by zoom); the
  genuine, sole "hubieria" typo in the entire document (`grep -c hubieria` = 1)
  is later in the same verse, "y hubieria permanecido en Jerusalem" (split
  across the book 10/11 page break). Corrected the entry's quoted phrase to
  match reality rather than leave a citation that can't be found by search;
  the underlying classification (1920-exclusive, "hubiera" in 1886) was
  already right, confirmed against `pages_1886/page_0029.png` (book page 11).
- **Footnotes (Block 1 letters a-d / Block 2 numbers 24-27)** — checked,
  matches image. Same period/comma-vs-semicolon citation-separator pattern
  noted in prior chapters (5d's "I Nefi 3:12. 5:16;" in the image vs.
  transcription's "I Nefi 3:12; 5:16;"), not flagged. 5c's cross-reference
  comma placement ("Véase I Nefi 3, a." in the image vs. "Véase I Nefi, 3a."
  in the transcription) is a trivial formatting difference, doesn't change
  the target and resolves correctly in Block 2 ("Véase 12"); not flagged.

**Errors logged this unit:** none new; 1 existing entry (1 Nefi 5:4) corrected
to quote the actual misprinted phrase.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 6 (2026-09-12)

Pages: file 0034 (book 12) — `librodm.txt` lines 1148-1167. A short, 6-verse
chapter entirely on one page (CAPÍTULO 7 begins right after v.6, same page).

- **v.1-6** — checked word-for-word against the image, matches `librodm.txt`
  exactly.
- **Footnotes (Block 1 letters a-b / Block 2 numbers 28-29)** — checked,
  matches image. Same comma-for-hyphen adjacent-number pattern noted in prior
  chapters (image "Jarom 1:1,2,14,15" / "3:13,14" vs. transcription's
  "Jarom 1-2,14-15" / "3:13-14"), not flagged. Chapter 6's and chapter 7's
  footnote blocks print together at the bottom of this page (both chapters'
  openings share book page 12) — confirmed the two groups aren't cross-mixed.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 7 (2026-09-12)

Pages: file 0034 (book 12, tail end, v.1) - file 0035 (book 13, v.1-14) - file
0036 (book 14, head end, v.14-22) — `librodm.txt` lines 1168-1258. CAPÍTULO 8
begins on the same page (14) right after v.22.

- **v.1-22** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly.
- **Footnotes (Block 1 letters a-j / Block 2 numbers 30-39)** — checked every
  citation against the image. Same comma-for-hyphen adjacent-number pattern
  as prior chapters (18:22,23 / 6:8,9 / 8:20,21 in the image vs. transcription's
  hyphenated forms), not flagged.
  - **Print curiosity, not an error:** the footnote row at the bottom of book
    page 14 prints letter j's citation ("I Nefi 2:1") *before* letter i's
    ("Jeremías 37:15") — reversed from both the body's encounter order
    (marker i on "Jeremías" comes before marker j on "matar" in v.14) and
    numeric order (38 before 39). Confirmed by close comparison of the two
    superscript glyphs (i = plain vertical stroke, j = has a small hook/curl)
    both in the body and in the footnote row — the compositor set the two
    citations in swapped left-right order on the line. Each letter is still
    correctly paired with its own citation content, so nothing is actually
    wrong or ambiguous — `librodm_foot.txt` correctly stores i-then-j (by
    letter, as it does everywhere), not the physical print order, which is
    already this project's standing practice. Not logged (not a textual
    error, not even a print defect — just an odd but harmless layout quirk).

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 8 (2026-09-12)

Pages: file 0036 (book 14, tail end, v.1) - file 0037 (book 15, v.2-17) - file
0038 (book 16, v.18-30) - file 0039 (book 17, head end, v.31-38) —
`librodm.txt` lines 1259-1381. The Tree of Life vision chapter — long (38
verses, 4 pages). CAPÍTULO 9 begins on the same page (17) right after v.38.

- **v.1-38** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly.
- **v.9** "inmediatemente", **v.15** "equel fruto", **v.20** "extención",
  **v.23** "aconetció" — all already logged in `errors in 1920.txt`,
  re-confirmed against the image. No new action. In passing, fixed a
  citation typo in the existing v.9 entry: it was filed as "1 Nehi 8:9"
  (should be "1 Nefi 8:9") — a documentation typo unrelated to the actual
  1920 text, corrected for searchability.
- **Footnote lettering bug found and fixed:** this chapter has 11 footnotes
  (numbers 40-50, expected letters a through k), but `librodm_foot.txt` had
  letter "h" used twice — once correctly for number 47 ("8h, 47: I Nefi
  8:13-14; 15:26-29.") and again, wrongly, for number 50 ("8h, 50: II Nefi
  5:20." on v.36's "desechados"). Every other chapter checked so far in this
  pass keeps an unbroken a-through-whatever sequence with no repeats
  (confirmed again here: a-j for numbers 40-49 all check out cleanly against
  the image), so this 11th letter should be "k", not a second "h". The actual
  printed glyph is small enough at 400dpi that h/k are genuinely hard to
  distinguish by eye even under 6-8x zoom (both render as a compact blob with
  a small notch in this typeface) — this reads as a plausible original
  Session A/B misreading rather than a deliberate re-use. Fixed
  `librodm_foot.txt` to read "8k, 50: II Nefi 5:20." Not an `errors in
  1920.txt` matter (our transcription's letter, not the 1920 print's
  content) — same category as the letter-misread fixes already documented in
  `pages/page_437.txt`'s Corrections section for the tracked-pipeline range.
- Other footnotes (b, c, e, f, g on this chapter) — same comma/period-vs-
  hyphen/semicolon adjacent-citation pattern noted in every prior chapter,
  not flagged.

**Errors logged this unit:** none new; 1 existing entry (1 Nefi 8:9) had its
citation typo ("1 Nehi" → "1 Nefi") fixed. 1 silent transcription fix in
`librodm_foot.txt` (footnote letter h→k for number 50).
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 9 (2026-09-12)

Pages: file 0039 (book 17, tail end, v.1-4) - file 0040 (book 18, head end,
v.5-6) — `librodm.txt` lines 1382-1410. A short 6-verse chapter. CAPÍTULO 10
begins on the same page (18) right after v.6.

- **v.1-6** — checked word-for-word against the image, matches `librodm.txt`
  exactly.
- **v.4** "Sobre las otras planchas debería ser grabada" — the image has a
  solid black ink blot sitting right in the space between "planchas" and
  "debería", initially looked like it might be obscuring a missing accent or
  a stray character. Zoomed to 6x: it's a plain solid vertical blot with no
  internal letter-strokes, i.e. ordinary ink debris, not a real character —
  `librodm.txt` already reads through it correctly with a normal space and
  "debería" fully accented. Confirmed print defect, no fix needed, not
  logged (per the textual-vs-print-defect distinction).
- **Footnotes (Block 1 letters a-c / Block 2 numbers 51-53)** — checked,
  matches image. 9b's "Véase f, I Nefi 1" → Block 2 "Véase 6" resolved
  correctly (chapter 1's letter f = number 6). Same comma-vs-hyphen
  adjacent-number pattern as prior chapters, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 10 (2026-09-12)

Pages: file 0040 (book 18, tail end, v.1-8) - file 0041 (book 19, v.9-17) -
file 0042 (book 20, head end, v.18-22) — `librodm.txt` lines 1412-1507. 22
verses. CAPÍTULO 11 begins on the same page (20) right after v.22.

- **v.1-22** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly.
- **v.9** "Betabara" and **v.14** "ingertos" — both already logged in
  `errors in 1920.txt`, re-confirmed against the image. No new action.
- **Footnotes (Block 1 letters a-m / Block 2 numbers 54-66)** — full
  sequential a-through-m, no repeats or gaps this time (unlike chapter 8's
  h/k mix-up) — checked every citation against the image, matches exactly.
  10k's "Véase f, I Nefi 1" → Block 2 "Véase 6" resolved correctly (same
  cross-reference target as chapter 9's).

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 11 (2026-09-13)

Pages: file 0042 (book 20, tail end, v.1-8) - file 0043 (book 21, v.9-24) -
file 0044 (book 22, v.24-34) - file 0045 (book 23, head end, v.35-36) —
`librodm.txt` lines 1509-1638. 36 verses (tree-of-life vision continued/
interpreted). CAPÍTULO 12 begins on the same page (23) right after v.36.

- **v.1-36** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly.
- **Footnote 11d** (number 70, on v.18's "madre del Hijo de Dios") — image
  citation reads "Mosiah 15:2-5" (no accent), but both `librodm_foot.txt` and
  `librodm.txt`'s Block 2 had "Mosíah" (accented) — didn't match the actual
  print. Fixed both to "Mosiah" (no accent) to match the image. Checked scope
  before treating this as noteworthy: "Mosíah"/"Mosiah" accent presence is
  already massively mixed throughout the whole document as transcribed (507
  vs 115 in `librodm_foot.txt` alone, 348 vs 54 in `librodm.txt`'s body) —
  this is pervasive, pre-existing inconsistency in the 1920 print itself, not
  a new discovery, so this single instance is a plain transcription-vs-image
  mismatch (fixed silently) rather than an `errors in 1920.txt` candidate.
  Given the scale, a dedicated pass specifically auditing every "Mosíah" vs
  "Mosiah" instance against the image would be a large undertaking of its
  own — flagging that possibility for the editor rather than attempting it
  here; only the one instance actually encountered in this chapter was fixed.
  **Modern-target check (2026-09-13):** the current Spanish Libro de Mormón
  (churchofjesuschrist.org, book title and heading) spells it "Mosíah",
  accented, consistently. So for a future whole-document audit: "Mosíah"
  (accented) is both the modern target spelling and already 1920's own
  majority form (507/115 in `librodm_foot.txt`, 348/54 in `librodm.txt`'s
  body) — the unaccented "Mosiah" instances are the minority/archaic-leaning
  form relative to today's usage, not the other way around. That audit would
  mean checking each MINORITY unaccented instance against its actual page
  image (not assuming the majority spelling is always right, per this
  chapter's own finding of an image that read unaccented "Mosiah" where the
  transcription had wrongly regularized it to accented "Mosíah").
- Other footnotes (a, b, c, e, f, g, h, i) — same comma-for-hyphen
  adjacent-number pattern as every prior chapter, not flagged.

**Errors logged this unit:** promoted to a master `errors in 1920.txt` entry,
"FAMILIA Mosíah/Mosiah (acento inconsistente)" — covers the 507/115 and
348/54 split, the modern-target confirmation, and the editor's decision
(2026-09-13): the running transcription keeps reading each instance as
verified against its own image (no assuming the majority form), but the
future `_cleaned` version should normalize every instance to "Mosíah"
(accented) throughout. Also includes: footnote 70's silent fix
(`librodm_foot.txt` and `librodm.txt`'s Block 2, "Mosíah" → "Mosiah" to match
the image).
**Flagged/open (needs editor's eyes):** none — resolved into the master
entry's editor decision above. A dedicated image-by-image audit of the
remaining unaccented-minority instances is still not undertaken (out of any
one chapter's scope) but is no longer an open policy question, just
unfinished legwork for whenever a document-wide pass happens.

---

# 1 Nefi 12 (2026-09-13)

Pages: file 0045 (book 23, tail end, v.1-6) - file 0046 (book 24, v.7-19) -
file 0047 (book 25, head end, v.19-23) — `librodm.txt` lines 1640-1730. 23
verses. CAPÍTULO 13 begins on the same page (25) right after v.23.

- **v.1-23** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly.
- **Footnote 12b** (number 77) — `librodm_foot.txt` had "II Nefi 26;1,9"
  (semicolon between book/chapter and verse, where a colon belongs); the
  image (`pages_1920/page_0045.png` footnote row) and `librodm.txt`'s Block 2
  both correctly show "26:1,9". Silent fix — separator-punctuation slip in
  Block 1 only, not a wording error, not logged.
- Other footnotes (a, c, d, e, f, g, h) — same comma-for-hyphen
  adjacent-number pattern as every prior chapter (e.g. image "26:9,10" /
  "13:5,6,9,10" vs. transcription's "26:9-10" / "13:5-6,9-10"), not flagged.

**Errors logged this unit:** none; 1 silent punctuation fix in
`librodm_foot.txt` (footnote 77, semicolon → colon).
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 13 (2026-09-13)

Pages: file 0047 (book 25, tail end, v.1-10) - file 0048 (book 26, v.11-23) -
file 0049 (book 27, v.23-30) - file 0050 (book 28, v.30-38) - file 0051
(book 29, head end, v.39-42) — `librodm.txt` lines 1731-1917. A long chapter:
42 verses, 5 pages, 24 footnotes (letters a-x, numbers 84-107) — the vision
of the great and abominable church / the Gentiles / the Bible and other
books. CAPÍTULO 14 begins on the same page (29) right after v.42.

- **v.1-42** — checked word-for-word against the image across all five
  pages, matches `librodm.txt` exactly.
- **v.9** "Ví también" (footnote marker style), **v.20** "occurrió" — the
  latter already logged in `errors in 1920.txt`, re-confirmed against the
  image. No new action.
- **Footnotes 13e (88, "Oceano") and 13f (89, "Cristóval")** — both already
  logged (from an earlier session), re-confirmed present in the image exactly
  as logged.
- **All 24 footnotes (a-x)** checked against the image, including the
  editorial/interpretive ones unique to this chapter (Cristóval Colón, Los
  padres peregrinos de América, Los Indios, Los Europeos, Los Estados Unidos,
  La Biblia, El Libro de Mormón/Doctrinas y Convenios) — all match, letters
  fully sequential a-through-x with no gaps or repeats (unlike chapter 8's
  h/k bug). 13m's "Véase a, I Nefi 3" → Block 2 "Véase 12" resolved
  correctly. "Doctrinas y Convenios" in 13v (105) is correctly spelled with
  the "n" here (no repeat of chapter 4's "Covenios" misprint pattern).
  Comma-for-hyphen adjacent-number pattern present throughout as usual
  (13q's "33,34", 13t's "6:2,3", 13x's "29:13,14"), not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 14 (2026-09-13)

Pages: file 0051 (book 29, tail end, v.1-3) - file 0052 (book 30, v.3-12) -
file 0053 (book 31, v.12-24) - file 0054 (book 32, head end, v.25-30) —
`librodm.txt` lines 1918-2043. 30 verses, 16 footnotes (letters a-p, numbers
108-123). CAPÍTULO 15 begins on the same page (32) right after v.30.

- **v.1-30** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly.
- **Footnote 14k** (number 118) — image citation reads "III Nefi 20; 20;
  21:20, 21;" (semicolon where a colon belongs, between "20" and "20"); the
  transcription already has it correctly normalized as "20:20" — a case
  already covered by the same silent-normalization convention as chapter
  12's footnote 77, no fix needed here since it was already right.
- **Footnote 14n** (number 121) — cites "Ether 3:21-27" without an accent;
  checked against the image and it matches (both unaccented). Same broader
  "Ether/Éther" accent-inconsistency family noted for "Mosíah/Mosiah" in
  1 Nefi 11 (150 vs 44 in `librodm_foot.txt`), but this specific instance is
  already correctly transcribed — no fix needed.
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 15 (2026-09-13)

Pages: file 0054 (book 32, tail end, v.1-6) - file 0055 (book 33, v.7-17) -
file 0056 (book 34, v.17-27) - file 0057 (book 35, v.28-36) —
`librodm.txt` lines 2045-2195. 36 verses, 12 footnotes (letters a-l, numbers
124-135). Chapter ends exactly at v.36 on book page 35 — CAPÍTULO 16 starts
fresh on book page 36, no shared page this time.

- **v.1-36** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly.
- **v.13** "Evengelio" and "ingerto" — both already logged in
  `errors in 1920.txt`, re-confirmed against the image. No new action.
- **Footnote 15j** (number 133, "Mosíah 2:37") — checked specifically given
  the "Mosíah/Mosiah" family entry opened in 1 Nefi 11: this instance's image
  (line-wrapped "Mo-/síah") does carry the accent, matching the
  transcription. No fix needed — a data point for the eventual whole-document
  audit (majority-form instance that's actually correct here).
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 16 (2026-09-13)

Pages: file 0058 (book 36, fresh start, v.1-12) - file 0059 (book 37,
v.13-24) - file 0060 (book 38, v.24-36) - file 0061 (book 39, head end,
v.37-39) — `librodm.txt` lines 2198-2354. 39 verses, 7 footnotes (letters
a-g, numbers 136-142). CAPÍTULO 17 begins on the same page (39) right after
v.39.

- **v.1-39** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly.
- **v.3** "eschuchar" and **v.18** "acero muy fino: y, he aquí" — both
  already logged in `errors in 1920.txt`, re-confirmed against the image
  (v.18's colon-before-lowercase-continuation preserved exactly as the
  existing entry describes it). No new action.
- Footnotes a, c, d, g show the same comma-for-hyphen adjacent-number
  pattern as every prior chapter, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 17 (2026-09-13)

Pages: file 0061 (book 39, tail end, v.1-5) - file 0062 (book 40, v.6-17) -
file 0063 (book 41, v.18-27) - file 0064 (book 42, v.28-41) - file 0065
(book 43, v.42-48) - file 0066 (book 44, head end, v.49-55) —
`librodm.txt` lines 2356-2600. A long chapter: 55 verses, 6 pages, 12
footnotes (letters a-l, numbers 143-154) — the ship-building chapter.
CAPÍTULO 18 begins on the same page (44) right after v.55.

- **v.1-55** — checked word-for-word against the image across all six
  pages, matches `librodm.txt` exactly.
- **v.23** "eschuchado", **v.35** "madijo", **v.36** "terra" — all already
  logged in `errors in 1920.txt`, re-confirmed against the image. v.19's
  "aflijido/aflijirme" already covered by the master FAMILIA j/g entry.
- **v.44** "Judiós" (accent on the wrong vowel, should be "Judíos") — new
  finding, logged to `errors in 1920.txt`. Confirmed shared with 1886
  (`pages_1886/page_0061.png`, book page 43) — same misplaced accent there
  too, so this is an inherited error, not 1920-exclusive.
- **Footnote 17c** (number 145) — `librodm_foot.txt` had an en-dash
  ("18:1–6") where every other citation in the document uses a plain hyphen;
  the image and Block 2 both confirm a plain hyphen. Silent typographic fix,
  not error-log material.
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** 1 Nefi 17:44 (Judiós) — new. 1 silent
typographic fix in `librodm_foot.txt` (footnote 145, en-dash → hyphen).
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 18 (2026-09-13)

Pages: file 0066 (book 44, tail end, v.1-2) - file 0067 (book 45, v.2-12) -
file 0068 (book 46, v.12-21) - file 0069 (book 47, head end, v.22-25) —
`librodm.txt` lines 2602-2720. 25 verses, 14 footnotes (letters a-n, numbers
155-168) — the voyage chapter. CAPÍTULO 19 begins on the same page (47)
right after v.25.

- **v.1-25** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly.
- **v.25** "occurió" and "vacas bueyes" — both already logged in
  `errors in 1920.txt`, re-confirmed against the image. No new action.
- **v.15** "occurrió" (double c, double r) — new finding: this is the same
  recurring misspelling pattern already logged at 1 Nefi 13:20, Alma 55:4,
  and IV Nefi 1:40 (distinct from v.25's single-r "occurió" variant right in
  this same chapter), but this specific instance hadn't been logged. Added
  to `errors in 1920.txt`, cross-referencing the other instances. Confirmed
  shared with 1886 (`pages_1886/page_0064.png`, book page 46) — same double
  misspelling there too, inherited rather than 1920-exclusive.
- **Footnote 18e** (number 159, "Véase d, I Nefi 16") → Block 2 "Véase 139"
  resolved correctly (chapter 16's letter d = number 139, "esfera" — makes
  sense, both refer to the same instrument/Liahona).
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** 1 Nefi 18:15 (occurrió) — new, cross-referenced
with the other known instances of this same recurring misspelling.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 19 (2026-09-13)

Pages: file 0069 (book 47, tail end, v.1-3) - file 0070 (book 48, v.3-10) -
file 0071 (book 49, v.11-20) - file 0072 (book 50, head end, v.21-24) —
`librodm.txt` lines 2721-2850. 24 verses, 16 footnotes (letters a-p, numbers
169-184). CAPÍTULO 20 begins on the same page (50) right after v.24, with
its unusual parenthetical heading "CAPÍTULO 20. (Véase Isaías 48.)" —
confirmed matching the image exactly, including the parenthetical.

- **v.1-24** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly.
- **Footnotes (all 16, letters a-p)** — checked every citation against the
  image, matches exactly. Five are "Véase" cross-references (19a→f/I Nefi 1,
  19f→b/I Nefi 10, 19m→e/I Nefi 15, 19n→h same chapter, 19p→a/I Nefi 3); all
  five resolved correctly in Block 2 (169→6, 174→"...Véase 55", 181→128,
  182→176, 184→12). Same comma-for-hyphen adjacent-number pattern as every
  prior chapter elsewhere, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 20 (2026-09-13)

Pages: file 0072 (book 50, tail end, v.1-5) - file 0073 (book 51, v.6-19) -
file 0074 (book 52, head end, v.20-22) — `librodm.txt` lines 2852-2920. 22
verses (a direct quotation of Isaiah 48), 21 footnotes (letters a-u, numbers
185-205). CAPÍTULO 21 begins on the same page (52) right after v.22, with
its own parenthetical heading "(Véase Isaías 49.)" — confirmed matching.

- **v.1-22** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly, including the heading's parenthetical.
- **Footnote 20d** ("Isaías, 52:1" with a comma) and **20t** ("Isaías 44,
  22, 23" comma-separated instead of colon-separated) — both checked against
  the image and confirmed genuine features of the real 1920 print, not
  transcription slips; already correctly transcribed as-is. Not flagged.
- **Footnote 20s** (number 203) — image reads "Jeremias 50:8..." with no
  accent; new finding, logged to `errors in 1920.txt`. "Jeremías" (accented)
  appears correctly 23 other times in `librodm_foot.txt`, so this is an
  isolated slip, not house style — same category as the already-logged
  "Oceano"/"Cristóval" footnote-only accent drops. No 1886 comparison
  possible (no footnote apparatus there). Noted a second unaccented instance
  exists later at footnote 12j (number 423, "Jeremias 2:28") — not yet
  reached by this chapter-by-chapter pass, left for when that chapter comes
  up.
- **Footnotes 20h and 20n** (both "Véase f") → Block 2 both resolve to 190
  correctly.
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** Footnote 1 Nefi 20s, 203 (Jeremias) — new.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 21 (2026-09-13)

Pages: file 0074 (book 52, tail end, v.1-8) - file 0075 (book 53, v.8-20) -
file 0076 (book 54, head end, v.21-26) — `librodm.txt` lines 2921-3014. 26
verses (Isaiah 49), 22 footnotes (letters a-v, numbers 206-227). CAPÍTULO 22
begins on the same page (54) right after v.26.

- **v.1-26** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly.
- **v.7** "principes" and **v.13** "aflijidos" — both already logged
  (the latter under the master FAMILIA j/g entry), re-confirmed against the
  image. Footnote "j"'s "Ferrocariles" (for "Ferrocarriles") also already
  logged, re-confirmed.
- **Print curiosity, not an error:** the footnote block at the bottom of
  book page 54 prints footnote v's citation ("I Nefi 14:15-17; 22:13-14;
  II Nefi 6:14-18.") and then repeats the tail "Nefi, 6:14-18." again on its
  own line immediately after, before the rule separating chapter 21's
  footnotes from chapter 22's. Looks like a print-production duplication
  (a line accidentally set twice), not a second real citation — `librodm_foot.txt`
  already reads only the single, correct citation with no duplicate, so
  nothing needed fixing. Noted for the record, not logged.
- **Cross-reference footnotes** (21b, 21d, 21e, 21h, 21i, 21s — "Véase"
  targets pointing to II Nefi 3, II Nefi 15, chapter 20, and within-chapter)
  all resolved correctly in Block 2 (207→276, 209→206, 210→276, 213→205,
  214→212, 224→476) — the II Nefi target numbers aren't independently
  re-derived here (II Nefi is outside this pass's current chapter range) but
  the resolution mechanism ran correctly and consistently.
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 1 Nefi 22 (2026-09-13) — final chapter of 1 Nefi

Pages: file 0076 (book 54, tail end, v.1-4) - file 0077 (book 55, v.5-12) -
file 0078 (book 56, v.13-21) - file 0079 (book 57, head end, v.21-31) —
`librodm.txt` lines 3015-3164. 31 verses, 18 footnotes (letters a-r, numbers
228-245). Chapter (and book) ends cleanly at v.31 on book page 57 — 2 Nefi
starts fresh on book page 58, no shared page.

- **v.1-31** — checked word-for-word against the image across all four
  pages, matches `librodm.txt` exactly.
- **v.17** "protejerá" (2x) — already covered by the master FAMILIA j/g
  entry (which specifically cites this exact verse), re-confirmed against
  the image. **v.21** "quéin" — already logged in `errors in 1920.txt`,
  re-confirmed.
- **Print curiosity, not an error:** the running header at the top of book
  page 57 misprints as "CAP. XII.)" instead of "CAP. XXII.)" (missing an
  "X"). Running headers are discarded entirely per this project's
  transcription rules (rule 2) and were never part of `librodm.txt`, so
  there's nothing to fix or log — noted for the record only.
- **Cross-reference footnotes** 22a and 22r (both "Véase a, I Nefi 3") →
  Block 2 both resolve to 12 correctly.
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

**1 Nefi is now fully proofread, chapters 1-22 plus the front matter, with
no open/flagged items outstanding.** Next book: 2 Nefi, starting at chapter 1.

---

# 2 Nefi 1 (2026-09-13)

Pages: file 0080 (book 58, fresh start, v.1-7) - file 0081 (book 59,
v.7-15) - file 0082 (book 60, v.15-25) - file 0083 (book 61, head end,
v.25-32) — `librodm.txt` lines 3166-3329. First chapter of 2 Nefi: book
header, italic synopsis, and 32 verses, 14 footnotes (letters a-n, numbers
246-259). CAPÍTULO 2 begins on the same page (61) right after v.32.

- Book header ("LIBRO SEGUNDO DE NEFI." + italic synopsis) and **v.1-32** —
  checked word-for-word against the image across all four pages, matches
  `librodm.txt` exactly.
- **v.2** "porfundidades" and **v.5** "escojida" (FAMILIA j/g) — both
  already logged/covered, re-confirmed against the image.
- **v.13** "dispertareis, dispertáos" — new finding: same archaic
  despertar→dispertar family as the already-logged v.14 "Dispertad" (three
  instances of the same root within two verses of each other in this
  chapter — v.13 has two, v.23 a third repeat of "Dispertad" itself,
  identical to v.14's already-logged form so not separately logged). Added
  v.13's two forms to `errors in 1920.txt`, cross-referenced with v.14 and
  the existing Alma 47:14/52:1 instances. Confirmed shared with 1886
  (`pages_1886/page_0077.png`, book page 59) — same spelling there too,
  inherited archaism rather than a 1920-exclusive slip.
- Checked footnote 1h's "Mosíah 1:7" specifically (given the open
  Mosíah/Mosiah family) — initial low-res glance looked unaccented, but a
  tighter zoom confirmed the accent is present; matches the transcription,
  no issue.
- **Footnote 1b** ("Versículos 5-12; Véase a, I Nefi 2") → Block 2 "Véase 8"
  resolved correctly (1 Nefi chapter 2's letter a = number 8).
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** 2 Nefi 1:13 (dispertareis, dispertáos) — new,
cross-referenced with the related already-logged instances.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 2 (2026-09-13)

Pages: file 0083 (book 61, tail end, v.1-2) - file 0084 (book 62, v.2-10) -
file 0085 (book 63, v.10-17) - file 0086 (book 64, v.17-27) - file 0087
(book 65, head end, v.27-30) — `librodm.txt` lines 3330-3481. 30 verses (the
"opposition in all things" chapter), 12 footnotes (letters a-l, numbers
260-271). CAPÍTULO 3 begins on the same page (65) right after v.30.

- **v.1-30** — checked word-for-word against the image across all five
  pages, matches `librodm.txt` exactly.
- **v.21** "trangresión" and **v.28** "Espirítu Santo" (accent on the wrong
  syllable) — both already logged in `errors in 1920.txt`, re-confirmed
  against the image.
- **Mosíah/Mosiah spot-checks** (footnotes 2c "Mosíah 16:4-10", 2d "Mosíah
  13:35", 2e "Mosiah 14:12", 2f "Mosíah 3:11") — checked all four against
  the image given the open family entry from 1 Nefi 11. Three accented,
  one (2e) not — every single one already matches the transcription
  exactly as printed, no fixes needed. Useful confirmation that this
  chapter's citations were already transcribed correctly case-by-case.
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 3 (2026-09-13)

Pages: file 0087 (book 65, tail end, v.1-6) - file 0088 (book 66, v.6-16) -
file 0089 (book 67, head end, v.17-25) — `librodm.txt` lines 3483-3592. 25
verses, 12 footnotes (letters a-l, numbers 272-283). CAPÍTULO 4 begins on
the same page (67) right after v.25.

- **v.1-25** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly.
- **v.13** "empieze" — already logged in `errors in 1920.txt`, re-confirmed
  against the image.
- **Footnote 3e** (number 276) — `librodm_foot.txt` and `librodm.txt`'s
  Block 2 both had "Mosíah 8:13-18" (accented), but the image reads
  "Mosiah" unaccented — didn't match. Fixed both to remove the accent.
  Another data point for the Mosíah/Mosiah family entry, not logged
  separately (per that entry's own terms, individual instances get silently
  corrected to match their image during this pass, not re-logged one by
  one).
- **Footnote 3g** (number 278) — `librodm_foot.txt` had "Mormón 7:5,1O." —
  a capital letter "O" substituted for the digit "0" (the image and Block 2
  both clearly show "7:5,10", a real page-number citation). This is purely
  a transcription/data-entry slip, not a print-reading question — fixed
  `librodm_foot.txt` to the correct digit. Not `errors in 1920.txt` material
  (our own typo, not the 1920 print's).
- Other footnotes — same comma-for-hyphen adjacent-number pattern as every
  prior chapter, not flagged.

**Errors logged this unit:** none; 2 silent fixes in `librodm_foot.txt`
(footnote 3e's "Mosíah"→"Mosiah" to match the image, also applied to
Block 2; footnote 3g's stray letter "O"→digit "0").
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 4 (2026-09-14)

Pages: file 0089 (book 67, tail end, CAP 4 heading + v.1) - file 0090 (book
68, v.2-13) - file 0091 (book 69, v.13-27) - file 0092 (book 70, v.27-35) —
`librodm.txt` lines 3594-3726. 35 verses, 7 footnotes (letters a-g, numbers
284-290). CAPÍTULO 5 begins on the same page (70) right after v.35.

- **v.1-6, 8-32, 34-35** — checked word-for-word against the image across
  all four pages, matches `librodm.txt` exactly.
- **v.5** "no la abandonaríais ." — `librodm.txt` had a stray space before
  the period; image (`pages_1920/page_0090.png`) reads "abandonaríais."
  with no space. Our own transcription slip, not a print issue. **Fixed**
  silently (line 3616), not logged.
- **v.7** "de mi bendición" — a mark between "de" and "mi" in the image
  (`pages_1920/page_0090.png`) was initially misread as a printed period
  (matched by Google's OCR too, and absent in 1886 at the same spot). On
  the editor's own higher-resolution inspection, the mark does not
  actually read as a typed period — it's a stray speck. **Reverted**: no
  change to `librodm.txt` (stays "de mi", no period), and the
  `errors in 1920.txt` entry for this spot has been removed. Treated as a
  print-defect speck per usual convention, not logged.
- **v.13** (page 67, "Y de entre ellos saldrá un hombre poderoso") and
  **v.24** ("Dios hasta traer") — both already covered: v.24's stray
  ink-speck-not-punctuation call was resolved in the OCR-diff pilot
  (batch 3, book page 67) after two rounds of editor pushback; re-checked
  here, `librodm.txt` still correctly reads "Dios hasta traer" with no
  mark. No new action.
- **v.18, 20, 22, 23, 34** — several small ink specks/blots in the image
  (after "iniquidades.", after "abismo.", near "mí.", above "el día" in
  v.23, and a heavy blot between "carne" and "su" in v.34) — all confirmed
  as print debris at zoom (irregular shape/position, not matching any
  character), transcription already reads correctly through all of them.
  Print defects, not logged.
- **v.33** "obstruigas" — already logged in `errors in 1920.txt`,
  re-confirmed against the image.
- **Footnotes 4a-4g** (numbers 284-290) — checked against the image and
  against Block 2, matches. 4a's "Véase a, I Nefi 3" → Block 2 "Véase 12"
  resolved correctly. 4b shows the same comma-for-hyphen adjacent-number
  pattern noted in every prior chapter (image "II Nefi 10:18, 19" / "Helamán
  7:23, 24" / "Mormón 5:20, 21" vs. transcription's "18-19" / "23-24" /
  "20-21"), not flagged. The chapter-3 footnote block printed at the
  bottom of page 67 (already covered in the 2 Nefi 3 unit) also has one
  instance of this same pattern ("Mormón 8:14-16, 23, 25, 26" in the image
  vs. "25-26" in `librodm_foot.txt`) — same established convention, not a
  new issue.

**Errors logged this unit:** none. (v.7's "de. mi" candidate was
investigated, initially logged, then reverted after the editor's own
higher-res look identified it as a stray speck rather than a printed
period — see above.) 1 unrelated silent fix (v.5 stray space before a
period, our own transcription slip).
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 5 (2026-09-14)

Pages: file 0092 (book 70, tail end, CAP 5 heading + v.1-3) - file 0093
(book 71, v.3-14) - file 0094 (book 72, v.14-24) - file 0095 (book 73,
v.24-34) — `librodm.txt` lines 3728-3849. 34 verses, 17 footnotes (letters
a-q, numbers 291-307). CAPÍTULO 6 begins on the same page (73) right after
v.34.

- **v.1-31, 33-34** — checked word-for-word against the image across all
  four pages, matches `librodm.txt` exactly.
- **v.6** "con mis hermanos" — already logged in `errors in 1920.txt`
  (should be "hermanas"), re-confirmed against the image and against 1886
  (`pages_1886/page_0089.png`, which reads "hermanas").
- **v.24** "sútil" — already logged (part of the "FAMILIA acento agudo
  espurio" master entry), re-confirmed against the image.
- **Footnote 5b** (number 292) — `librodm_foot.txt` and `librodm.txt`'s
  Block 2 both had "Palabras de Mormon" (no accent), but the image
  (`pages_1920/page_0093.png`) clearly reads "Palabras de Mormón" with the
  accent — confirmed at 2x zoom. "Palabras de Mormón" (accented) appears
  correctly 9 more times elsewhere in both files; this was an isolated
  transcription slip, not a print issue. **Fixed** both files silently, not
  logged.
- **Footnotes 5a, 5c-5q** — checked against the image and against Block 2,
  matches. Several instances of the same comma-for-hyphen adjacent-number
  pattern noted in every prior chapter (e.g. image "Mosíah 7:6, 7, 9, 21" /
  "Omni 1:12, 19, 23, 24" vs. transcription's "6-7" / "23-24"), not flagged.
- **v.32 "agradable á Dios"** — resolved by the editor's own inspection: a
  normal acute "á" with a stray ink speck sitting just above-left of it
  (not a typeset grave accent). `google_text_1920/page_0095.txt` line 20
  had transcribed it as "à", which is what raised the question, but the
  editor confirmed directly it "definitely didn't come from a regular
  typeset character." `librodm.txt` unchanged (already correctly reads
  "á"). Not logged — print-defect speck, per usual convention.

**Errors logged this unit:** none. 1 silent fix (footnote 5b's "Mormon"→
"Mormón" accent, our own transcription slip, applied to both
`librodm_foot.txt` and `librodm.txt`'s Block 2).
**Flagged/open (needs editor's eyes):** none (v.32 resolved above).

---

# 2 Nefi 6 (2026-09-14)

Pages: file 0095 (book 73, tail end, CAP 6 heading + v.1-3) - file 0096
(book 74, v.3-12) - file 0097 (book 75, v.12-18) — `librodm.txt` lines
3851-3938. 18 verses, 11 footnotes (letters a-k, numbers 308-318).
CAPÍTULO 7 begins on the same page (75) right after v.18.

- **v.1, 3-18** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly.
- **v.2** "muchisimas" — already logged in `errors in 1920.txt`
  (should be "muchísimas"), re-confirmed against the image.
- **Footnotes 6a-6k** (numbers 308-318) — checked against the image and
  against Block 2, all match. Several instances of the usual
  comma-for-hyphen adjacent-number pattern noted in every prior chapter
  (e.g. image "Isaías 49:22, 23" / "I Nefi 7:13, 14" / "II Nefi 10:15, 16"
  vs. transcription's "22-23" / "13-14" / "15-16"), not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 7 (2026-09-14)

Pages: file 0097 (book 75, tail end, CAP 7 heading + v.1) - file 0098
(book 76, v.2-11) — `librodm.txt` lines 3940-3983. 11 verses (Isaías 50),
14 footnotes (letters a-n, numbers 319-332). CAPÍTULO 8 begins on the same
page (76) right after v.11.

- **v.1-10** — checked word-for-word against the image across both pages,
  matches `librodm.txt` exactly.
- **v.11** "He aqui" — already logged in `errors in 1920.txt` (should be
  "He aquí"), re-confirmed against the image.
- **Footnote key format** — `librodm_foot.txt` lines 381-382 had "7b:" and
  "7c:" (colon) instead of the file's standard "7b," / "7c," (comma) —
  the only two instances of this format anywhere in the file. Our own
  data-entry slip, not a print issue. **Fixed** silently (comma restored),
  not logged.
- **Footnote 7f** (number 324) "Doctrinos y Convenios" — already logged in
  `errors in 1920.txt`, re-confirmed against the image.
- **Footnote 7h** (number 326) — `librodm_foot.txt` and `librodm.txt`'s
  Block 2 both had "Exodo 7:18,21" (no accent), but the image
  (`pages_1920/page_0098.png`) clearly prints "Éxodo" with an accent here
  (confirmed at 4x zoom — solid, correctly-weighted type, not a speck) —
  didn't match. Since the image is what's actually printed here, our
  unaccented transcription was simply wrong — **fixed** in both
  `librodm_foot.txt` and `librodm.txt`'s Block 2 to add the accent. This
  surfaced a broader pattern: the same page's footnotes f, i, and k all
  print "Exodo" unaccented, and this is only the second "Éxodo" (accented)
  anywhere in the document (the other is 1 Nefi 20g/footnote 191) against
  12 unaccented instances total — opened a new master entry, "FAMILIA
  Éxodo/Exodo (acento inconsistente)," in `errors in 1920.txt` (mirrors
  the existing Mosíah/Mosiah family entry, but with the majority/minority
  reversed — here unaccented is dominant, 12:2). The remaining 12
  unaccented instances have not been individually re-verified against
  their own page images; per the master entry's decision, each is left as
  currently transcribed until checked against its own image during a
  future pass.
- **Footnotes 7a-7e, 7g, 7i-7n** — checked against the image and against
  Block 2, all match. The usual comma-for-hyphen adjacent-number pattern
  appears once more (image "Josué 3:15, 16" vs. transcription's "15-16"),
  not flagged.

**Errors logged this unit:** new master entry "FAMILIA Éxodo/Exodo (acento
inconsistente)" in `errors in 1920.txt` (see above). 2 silent fixes:
footnote key format ("7b:"/"7c:" → "7b,"/"7c,", our own data-entry slip)
and footnote 326's "Exodo" → "Éxodo" (matching the image, applied to both
`librodm_foot.txt` and `librodm.txt`'s Block 2).
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 8 (2026-09-14)

Pages: file 0098 (book 76, tail end, CAP 8 heading + v.1-2) - file 0099
(book 77, v.3-14) - file 0100 (book 78, v.15-25) — `librodm.txt` lines
3985-4067. 25 verses (Isaías 51), 25 footnotes (letters a-y, numbers
333-357). CAPÍTULO 9 begins on the same page (78) right after v.25.

- **v.1-11, 13-25** — checked word-for-word against the image across all
  three pages, matches `librodm.txt` exactly, including v.9's "¿No eres
  Tú Él que cortó á Rahab" (confirms the OCR-diff pilot's earlier fix for
  this dropped "¿No" is still correctly in place).
- **v.12** "¿Quíen" — already logged (part of the "FAMILIA acento agudo
  espurio" master entry, shared with 1886), re-confirmed against the
  image.
- **Footnotes 8a-8y** (numbers 333-357) — checked against the image and
  against Block 2, all match. The usual comma-for-hyphen adjacent-number
  pattern recurs several times (e.g. image "107:3, 4, 35-37" / "40:1, 2,
  9, 10" vs. transcription's "3-4" / "1-2,9-10"), not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 9 (2026-09-14)

Pages: file 0100 (book 78, tail end, CAP 9 heading + v.1-2) - file 0101
(book 79, v.2-9) - file 0102 (book 80, v.9-15) - file 0103 (book 81,
v.16-25) - file 0104 (book 82, v.25-39) - file 0105 (book 83, v.39-46) -
file 0106 (book 84, v.46-54) — `librodm.txt` lines 4069-4322. 54 verses
(Jacob's discourse), footnotes letters a-z then aa-ac (numbers 358-389).
CAPÍTULO 10 begins on the same page (84) right after v.54. Large chapter
(7 pages) — did the whole thing as one unit since it's one chapter.

- **v.1-8, 10-22, 24-36, 38-39, 41-51, 53-54** — checked word-for-word
  against the image across all seven pages, matches `librodm.txt` exactly.
- **v.9** "esto es," — already logged (previously mislabeled 9:8, corrected
  2026-09-12), re-confirmed against the image at the correct verse.
- **v.23** "bautizen" and **v.41** "guardian" — both already logged,
  re-confirmed against the image.
- **v.37** "de todas los diablos" — NEW finding. Image
  (`pages_1920/page_0104.png`) confirms "todas los diablos" (feminine
  article + masculine noun, gender mismatch); 1886 at the same spot
  (`pages_1886/page_0100.png`) reads "todos los diablos" (correct) —
  1920-exclusive. This is the same pattern as the already-logged, isolated
  "2 Nefi 31:20 todas los" entry; expanded that entry into a new master
  "FAMILIA 'todas los'" in `errors in 1920.txt` documenting all 6
  occurrences found via `grep` (2 confirmed against image now, 4 still
  pending). Also on this same line: "Si, ay de aquéllos que adoren
  ídolos" — unaccented "Si" (should be "Sí," as an affirmation) — checked
  1886 at the same spot, which reads the identical unaccented "Si," —
  shared with 1886, not logged as a fresh 1920 error.
- **v.40** "amados hermanos mios" (no accent) — already anticipated by the
  existing Moroni 7:27 "mios" entry, which named this exact verse as a
  second, not-yet-audited instance. Confirmed here: image
  (`pages_1920/page_0104.png`) and 1886 (`pages_1886/page_0100.png`) both
  read "mios" unaccented — same shared-omission pattern as Moroni 7:27.
  Updated that entry to record the confirmation rather than opening a
  new one.
- **v.52** "grácias" — already logged (part of "FAMILIA acento agudo
  espurio"), re-confirmed against the image. Also confirmed "Regocíjense
  vuestros corazones," still correctly ends in a comma (the OCR-diff
  pilot's earlier batch-4 fix for this spot is still in place).
- **Footnote 9a** (number 358) — the superscript letter was too degraded
  at 400dpi to read with full confidence at high zoom; matches the
  transcription's "e" by internal consistency (Block 2's "Véase 128"
  resolves to I Nefi 15e, and that citation's Restoration-of-Israel theme
  fits v.2's "restauración" better than 15c's olive-tree citation) —
  treated as checked/matches, not flagged, since nothing contradicts it.
- **Footnote 9i** (number 366) — `librodm_foot.txt` and `librodm.txt`'s
  Block 2 both had "Versiculos" (no accent), but the image
  (`pages_1920/page_0101.png`) clearly prints "Versículos" with the
  accent — didn't match. **Fixed** in both files. This is the same
  pattern as the Éxodo/Exodo case from 2 Nefi 7: opened a new master
  entry "FAMILIA Versículos/Versiculos (acento inconsistente)" in
  `errors in 1920.txt`, documenting all 8 unaccented instances found via
  `grep` (this one now confirmed/fixed, 7 still pending individual
  image checks).
- **Footnotes 9s, 9u** (numbers 376, 378) — both had "Mosíah" (with
  accent) in the transcription, but the image
  (`pages_1920/page_0103.png`) prints "Mosiah" unaccented in both spots.
  **Fixed** both (removed the accent to match the image) per the existing
  "FAMILIA Mosíah/Mosiah" entry's standing policy (transcribe each
  occurrence as verified against its own image).
- **Footnote 9-2a** (number 384) — two real transcription errors found:
  (1) `librodm_foot.txt` had "Helamán 3:29=30" with a stray equals sign
  where the image (`pages_1920/page_0105.png`) shows "29, 30" — our own
  data-entry slip; (2) both `librodm_foot.txt` and `librodm.txt`'s Block 2
  had "II Nefi 14:13-14" but the image clearly reads "III Nefi 14:13,14"
  — a dropped Roman numeral, also our own error. **Fixed** both issues in
  both files (not logged — our own slips, not 1920 print errors).
- **Footnote 9y** (number 382) — checked, matches image exactly across
  its two-line citation.
- **All other footnotes** (9a-9z, 9-2b, 9-2c, 10a boundary) — checked
  against the image and against Block 2, all match. The usual
  comma-for-hyphen adjacent-number pattern recurs frequently throughout
  this long chapter (e.g. image "Alma 11:14, 15" / "27:14, 15" / "Mormón
  9:13, 14" vs. transcription's hyphenated forms), not flagged. One
  footnote citation (9p, number 373) has an odd separator mix in the
  image (semicolon/comma/period) that didn't fully resolve at this zoom
  level, but the underlying numbers match the transcription and this
  falls under the same established silent-normalization convention as
  the other separator-punctuation cases — not flagged individually. One
  footnote (9n, number 371) has what reads as a period between "Alma
  11:43" and "12:14" in the image at zoom — confirmed at 3x this is the
  same "defective semicolon prints as a period" pattern already covered
  by [[feedback_footnote_separator_punct_silent]]; transcription's
  semicolon there is the correct silent normalization, not flagged.

**Errors logged this unit:** 2 new master entries in `errors in 1920.txt`
— "FAMILIA Versículos/Versiculos (acento inconsistente)" and "FAMILIA
'todas los' (por 'todos los', discordancia de género)" (the latter
consolidates and replaces the old standalone 2 Nefi 31:20 entry). Updated
the existing Moroni 7:27 "mios" entry to confirm its second instance
(2 Nefi 9:40). Silent fixes: footnote 366 "Versiculos"→"Versículos";
footnotes 376 and 378 "Mosíah"→"Mosiah" (2 instances, matching image per
the Mosíah/Mosiah family's standing policy); footnote 384's stray "="
→ "," and "II Nefi"→"III Nefi" (2 fixes, our own transcription slips).
**Flagged/open (needs editor's eyes):** none — the "todas los" family's
4 remaining unverified instances and the "Versículos" family's 7
remaining unverified instances are noted for a future dedicated pass, not
urgent enough to interrupt the sequential proofread.

---

# 2 Nefi 10 (2026-09-15)

Pages: file 0106 (book 84, tail — CAPÍTULO 10 heading + v.1-2, shared with
2 Nefi 9's page) - file 0107 (book 85, v.2-14) - file 0108 (book 86,
v.15-23) - file 0109 (book 87, v.23-25, tail — CAPÍTULO 11 begins right
after). 25 verses, footnotes a-q (numbers 390-406).

- **v.1-2, 4-20, 22-23, 25** — checked word-for-word against the image
  across all four pages, matches `librodm.txt` exactly.
- **v.3** "que crucificara á sú Dios" — a small mark over the "u" in "sú"
  initially read as a spurious acute accent (confirmed independently by
  both a 6x zoom crop and Google's own OCR of page 107, which also
  transcribed "sú"). Raised with the editor, who inspected the page
  directly and judged it a print defect/speck, not a real accent —
  overriding both automated checks. Fixed silently in `librodm.txt`
  ("sú"→"su"); no `errors in 1920.txt` entry (a brief entry had been
  added to the "FAMILIA acento agudo espurio" master list on the initial
  read and was reverted once the editor's call came back). Retroactive
  pixel measurement (`measure_accent_mark.py`, built the same session at
  the editor's suggestion) confirmed the call quantitatively: the mark is
  a 10-dark-pixel isolated blob sitting 2px above the "u", vs. 55-66
  dark pixels forming one continuous stroke touching the letter for a
  genuine "á" on the same page.
- **v.21** "preciso es qué haya más que esta" — the same phenomenon as
  v.3: a small, thin mark over the first "que" (a subordinating
  conjunction here, not the interrogative — "es preciso que haya" — so a
  real accent would be a genuine error), visibly thinner than the bold
  "más" accent two words later in the same line; Google's OCR of page
  108 also independently read "qué". 1886 at this exact location (book
  page 86/file 104 in that edition) prints unaccented "que" — so if this
  mark is real ink rather than a defect, it would be 1920-exclusive.
  Given the v.3 precedent, raised with the editor before deciding either
  way; the editor's own look confirmed it: the mark sits too high for an
  actual accent position and isn't typewritten (i.e. debris, not press
  type) — a print defect, same disposition as v.3. Fixed silently in
  `librodm.txt` ("qué"→"que"); no `errors in 1920.txt` entry. Pixel
  measurement confirmed this one too: 9 dark pixels split across two
  disconnected fragments, sitting 7px above the letter — vs. 66 dark
  pixels in one continuous stroke touching the letter for "más"'s
  genuine accent two words later on the same line.
- **v.24** "volundad" — already logged (`errors in 1920.txt`, 2 Nefi
  10:24), re-confirmed against the image; also shared with 1886 at this
  location, consistent with the existing entry.
- Footnotes 10a-10q (390-406) — checked against the image across all
  four pages, all match `librodm_foot.txt` and the inline Block 2
  numbers. The usual comma-for-hyphen adjacent-number pattern recurs
  several times (e.g. image "15:17,18" / "6:6,7" / "Alma 46:24,25" vs.
  transcription's hyphenated forms) — established silent-normalization
  convention, not flagged individually.

**Errors logged this unit:** none (the v.3 candidate was logged briefly
then reverted per the editor's on-page inspection — see above). Silent
fixes: "sú"→"su" (2 Nefi 10:3) and "qué"→"que" (2 Nefi 10:21), both
speck-over-word marks the editor confirmed by direct look are print
defects, not real accents — despite both being independently read by
Google's OCR and surviving a same-page stroke-weight zoom comparison.
Worth noting for future units: this pass's two automated checks
(Google OCR + zoom) were NOT sufficient by themselves this time; the
editor's own look overturned both. See
[[feedback_stray_mark_google_ocr_order]].
**Flagged/open (needs editor's eyes):** none — both candidates resolved
above.

---

# 2 Nefi 11 (2026-09-15)

Pages: file 0109 (book 87, tail — CAPÍTULO 11 heading + v.1-7, shared with
2 Nefi 10's page) - file 0110 (book 88, v.7-8, tail — CAPÍTULO 12 begins
right after). Short chapter, 8 verses, footnotes a-g (numbers 407-413).

- **v.1, 3-8** — checked word-for-word against the image across both
  pages, matches `librodm.txt` exactly.
- **v.2** "Porque yo aplicaré sus palabras á mi pueblo, las enviaré á
  todos mis hijos" — `librodm.txt` was missing a word: the image
  (`pages_1920/page_0109.png`) clearly reads "...á mi pueblo, **y** las
  enviaré á todos mis hijos". A dropped "y", our own transcription slip
  (not a 1920 print error — the 1920 print has the word). Fixed silently
  in `librodm.txt`; no `errors in 1920.txt` entry.
- **Footnote 11g (413)** "en los seguientes 13 capítulos" — image (page
  110/book 88) confirms "seguientes" (nonstandard for "siguientes") is
  really printed, not a scan artifact. Already logged — see
  `errors in 1920.txt`, "Notas p88 seguientes (siguientes)".
- Footnotes 11a-11f (407-412) — checked against the image on both pages,
  all match `librodm_foot.txt` and the inline Block 2 numbers; the usual
  comma/semicolon separator variation recurs (e.g. image "5:11;15,17")
  and is silently normalized per the established convention, not flagged.

**Errors logged this unit:** none (the v.2 fix was our own transcription
slip, not a 1920 error — see above).
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 12 (2026-09-15)

Pages: file 0110 (book 88, tail — CAPÍTULO 12 heading + v.1-9, shared with
2 Nefi 11's page) - file 0111 (book 89, v.10-22, tail — CAPÍTULO 13
begins right after). Isaías 2 quotation, 22 verses, footnotes a-y
(numbers 414-438).

- **v.1-5, 7-22** — checked word-for-word against the image across both
  pages, matches `librodm.txt` exactly.
- **v.6** "eschuchan" — already logged (`errors in 1920.txt`, 2 Nefi
  12:6), re-confirmed against the image.
- **Footnote 12j (423)** "Jeremias 2:28" (no accent) — already flagged
  as an unverified second instance in the existing "Footnote 1 Nefi 20s"
  entry; confirmed against the image (page 110/book 88) this session and
  that entry updated to record the confirmation.
- **Footnote 12q (430)** — real citation error found: `librodm_foot.txt`
  and `librodm.txt`'s Block 2 both had "Zacarías 2:1-2", but the image
  (`pages_1920/page_0111.png`, book page 89) clearly reads "Zacarías
  11:1,2" — a dropped digit. Zacarías 11:1-2 (cedars of Lebanon) fits
  the verse's own subject (Isaiah 2:13, "todos los cedros del Líbano")
  far better than Zacarías 2 (measuring Jerusalem), confirming "11" is
  correct. Our own transcription slip, not a 1920 print error — fixed
  silently in both files ("Zacarías 2:1-2"→"Zacarías 11:1-2").
- Remaining footnotes 12a-12i, 12k-12p, 12r-12y — checked against the
  image across both pages, all match `librodm_foot.txt` and the inline
  Block 2 numbers; the usual comma/hyphen separator variation recurs
  (e.g. image "17:16,17" / "19,21") and is silently normalized per the
  established convention, not flagged.

**Errors logged this unit:** none (the footnote 12q fix was our own
transcription slip, not a 1920 error — see above). Silent fix:
"Zacarías 2:1-2"→"Zacarías 11:1-2" in both `librodm_foot.txt` (12q) and
`librodm.txt` (Block 2, entry 430).
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 13 (2026-09-15)

Pages: file 0111 (book 89, tail — CAPÍTULO 13 heading + v.1, shared with
2 Nefi 12's page) - file 0112 (book 90, v.2-18) - file 0113 (book 91,
v.19-26, tail — CAPÍTULO 14 begins right after). Isaías 3 quotation, 26
verses, footnotes a-n (numbers 439-452).

- **v.1-26** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly.
- Footnotes 13a-13n (439-452) — checked against the image across all
  three pages, all match `librodm_foot.txt` and the inline Block 2
  numbers. The usual separator-punctuation variation recurs (e.g. image
  "Génesis 13:13; 18:20,21. 19:5." — a defective-looking semicolon before
  "19:5" prints as a period — vs. transcription's semicolon; and "e,
  Versículo 4;" ending with a semicolon rather than a period before the
  next footnote letter) — established silent-normalization convention,
  not flagged individually.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none. First fully clean chapter
in several units — no transcription slips or 1920 misprints found
anywhere in this chapter.

---

# 2 Nefi 14 (2026-09-15)

Pages: file 0113 (book 91, tail — CAPÍTULO 14 heading + v.1-6, shared
with 2 Nefi 13's page; chapter ends on this same page). Isaías 4
quotation, short chapter, 6 verses, footnotes a-h (numbers 453-460).

- **v.1-6** — checked word-for-word against the image, matches
  `librodm.txt` exactly.
- **Footnote 14a (453)** "escasarce" (for "escasarse") — already logged
  (`errors in 1920.txt`, "Notas p91 escasarce"), re-confirmed against
  the image.
- Remaining footnotes 14b-14h (454-460) — checked against the image,
  all match `librodm_foot.txt` and the inline Block 2 numbers; the usual
  separator-punctuation variation recurs (image "Exodo 13:21. Zacarías
  2:5." vs. transcription's semicolon) and is silently normalized, not
  flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 15 (2026-09-15)

Pages: file 0114 (book 92, v.1-14) - file 0115 (book 93, v.15-29) - file
0116 (book 94, v.30, tail — CAPÍTULO 16 begins right after). Isaías 5
quotation, 30 verses, footnotes a-r (numbers 461-478).

- **v.1-10, 12-24, 26-30** — checked word-for-word against the image
  across all three pages, matches `librodm.txt` exactly.
- **v.11** "continuan" — already logged (`errors in 1920.txt`, 2 Nefi
  15:11), re-confirmed against the image.
- **v.25** "extremecieron" — already logged (`errors in 1920.txt`, 2
  Nefi 15:25), re-confirmed against the image.
- Footnotes 15a-15r (461-478) — checked against the image across both
  footnote pages (114, 115), all match `librodm_foot.txt` and the
  inline Block 2 numbers. Noted but not actionable: footnote 15j (470,
  attached to "observan" in v.12) reads "34:27; Salmos 28:5." with no
  book name before "34:27" in BOTH the image and the transcription.
  Follow-up research (user asked, 2026-09-15): the 1879 Pratt English
  edition has the identical gap at the same spot (`pages_1879/page_0099.png`,
  page 91: "j, 34:27. Ps. 28:5."), confirming this is inherited from the
  1879 source, not a 1920-specific error. The modern LDS edition
  (churchofjesuschrist.org, both Spanish and English, 2 Nefi 15:12)
  simply dropped the "34:27" citation rather than fixing it — its
  footnote now reads only "Sal. 28:5." / "Ps. 28:5. TG Rebellion."
  CONFIRMED (editor checked directly, 2026-09-15): the 1920 English
  edition (the George F. Richards/Anthony W. Ivins/Joseph Fielding
  Smith/James E. Talmage/Melvin J. Ballard committee edition, via
  Internet Archive, "Book of Mormon 1920 Salt Lake City Edition") prints
  this same footnote in full as "j, Job 34:27, Psalms 28:5" — settling
  it on the authority of Dr. James E. Talmage (LDS apostle, theologian,
  and scriptorian on that committee): the missing book is "Job," exactly
  matching the thematic-fit guess above ("porque se apartaron de en pos
  de él, y no consideraron ninguno de sus caminos" / "no observan la
  obra del Señor, ni consideran las operaciones de sus manos"). Both
  Isaiah 34 (17 verses) and Doctrine & Covenants 34 (12 verses) were
  ruled out first, since neither has a verse 27 at all. Editor's
  reading of the timeline (2026-09-15): the gap originated in 1879
  (dropping "Job"), and the 1920 Spanish translation/typesetting
  inherited that already-incomplete 1879 apparatus rather than the
  corrected form — while the English-language tradition fixed it
  separately at some point between 1879 and 1920 (not necessarily
  first fixed exactly at 1920; no intervening 1879-1910 English edition
  has been checked to date), so the Spanish and English 1920 editions
  ended up on different sides of that correction despite being
  contemporaneous. The modern edition later dropped the orphaned
  "34:27" entirely rather than restoring the book name. Still not
  logged in `errors in 1920.txt` — inherited apparatus incompleteness
  shared with 1879, not a 1920-exclusive or
  transcription error — but now fully resolved rather than an open
  guess.

**Errors logged this unit:** none (both findings were pre-existing
entries, reconfirmed).
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 16 (2026-09-15)

Pages: file 0116 (book 94, tail — CAPÍTULO 16 heading + v.1-12, shared
with 2 Nefi 15's page) - file 0117 (book 95, v.13, tail — CAPÍTULO 17
begins right after). Isaías 6 quotation, short chapter, 13 verses,
footnotes a-f (numbers 479-484).

- **v.1-13** — checked word-for-word against the image across both
  pages, matches `librodm.txt` exactly.
- Footnotes 16a-16e (479-483) — printed at the bottom of page 116,
  checked against the image, all match `librodm_foot.txt` and the
  inline Block 2 numbers.
- **Footnote 16f (484)** "Esdrás 9:2." — an unusual layout quirk, not an
  error: this leftover chapter-16 footnote prints on page 117 in its
  own short line ABOVE chapter 17's own footnote block (which starts
  fresh with its own "a" and separator rule below it), rather than
  appearing with 16a-16e on page 116 or blending into chapter 17's
  footnotes. Took a second look down the page to find it; text matches
  `librodm_foot.txt` exactly once located.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 17 (2026-09-15)

Pages: file 0117 (book 95, tail — CAPÍTULO 17 heading + v.1-13, shared
with 2 Nefi 16's page) - file 0118 (book 96, v.14-25, tail — CAPÍTULO 18
begins right after). Isaías 7 quotation, 25 verses, footnotes a-n
(numbers 485-498).

- **v.1-3, 5-25** — checked word-for-word against the image across both
  pages, matches `librodm.txt` exactly.
- **v.1** "Face" (Pekah) — already logged (`errors in 1920.txt`, 2 Nefi
  17:1), re-confirmed against the image.
- **v.4** "Y díle Ten cuidado" — `librodm.txt` was missing a colon: the
  image (`pages_1920/page_0117.png`) clearly reads "Y díle**:** Ten
  cuidado, estáte quieto..." Our own transcription slip (not a 1920
  print error), fixed silently.
- Footnotes 17a-17n (485-498) — checked against the image across both
  pages, all match `librodm_foot.txt` and the inline Block 2 numbers;
  the usual comma/hyphen separator variation recurs (e.g. image
  "28:5,6" / "16:7,8" / "28:20,21") and is silently normalized, not
  flagged.

**Errors logged this unit:** none (the v.4 fix was our own transcription
slip, not a 1920 error).
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 18 (2026-09-15)

Pages: file 0118 (book 96, tail — CAPÍTULO 18 heading + v.1, shared with
2 Nefi 17's page) - file 0119 (book 97, v.2-19) - file 0120 (book 98,
v.19-22, tail — CAPÍTULO 19 begins right after). Isaías 8 quotation, 22
verses, footnotes a-p (numbers 499-514).

- **v.1-22** — checked word-for-word against the image across all three
  pages, matches `librodm.txt` exactly (one stray ink speck noticed
  between "sirviendo" and "duramente" in v.21 on page 120 — a print
  defect, not a character, no action needed).
- **v.2** "Jebaraquías" — already logged (`errors in 1920.txt`, 2 Nefi
  18:2), re-confirmed against the image.
- **v.6** "Rezin" — already logged (`errors in 1920.txt`, 2 Nefi 18:6),
  re-confirmed against the image.
- **Footnote 18l (510)** "Isaias 54:8" — NEW finding: the image
  (`pages_1920/page_0119.png`, book page 97) genuinely lacks the accent
  on "Isaias," confirmed by direct comparison with footnote 18m
  immediately below it in the same footnote block, which correctly
  reads "Isaías 19:3" — ruling out a stroke-weight/print-defect
  explanation, since the correctly accented form sits one line away in
  the same ink. "Isaías" appears correctly accented 366 more times
  across both files. Logged as a new standalone entry in
  `errors in 1920.txt` (isolated 1920-exclusive misprint, no 1886
  footnote apparatus to compare against).
- **Footnote 18p (514)** "Isaías 5:30." — `librodm_foot.txt` and
  `librodm.txt`'s Block 2 were both missing a second citation: the image
  (page 120) reads "Isaías 5:30; 9:1." in full (the extra citation makes
  sense — Isaiah 9:1 in the Hebrew/LDS versification is the tail of what
  English Bibles number as 8:22-23, the same verse this footnote
  attaches to). Our own transcription omission, not a 1920 print error —
  fixed silently in both files.
- Remaining footnotes 18a, 18b-18k, 18m-18o (499-500, 502-509, 511-513)
  — checked against the image across all three pages, all match; the
  usual comma/hyphen separator variation recurs (e.g. image "15:29,30")
  and is silently normalized, not flagged. Footnote 18a (499, "Versículo
  3") again prints ahead of the next chapter's own footnote block on the
  same page, matching the pattern already seen with 16f/17a.

**Errors logged this unit:** 1 new entry — footnote 2 Nefi 18l (510)
"Isaias" (Isaías), added directly after the existing 2 Nefi 18:6 entry.
Silent fix: footnote 18p (514) — appended missing "; 9:1" citation in
both `librodm_foot.txt` and `librodm.txt` (our own omission).
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 19 (2026-09-15)

Pages: file 0120 (book 98, tail — CAPÍTULO 19 heading + v.1-9, shared
with 2 Nefi 18's page) - file 0121 (book 99, v.10-21, tail — CAPÍTULO 20
begins right after). Isaías 9 quotation, 21 verses, footnotes a-t
(numbers 515-534).

- **v.1-10, 13-21** — checked word-for-word against the image across
  both pages, matches `librodm.txt` exactly.
- **v.3** "el gozo:" — already fixed in an earlier pass (`workspace/
  diff1920ocr-trans.md` batch 4, 2026-09-12); reconfirmed current
  against the image, no further action.
- **v.7** "zelo" — already logged (`errors in 1920.txt`, 2 Nefi 19:7),
  re-confirmed against the image.
- **v.11** "Rezin" (Rezín) — a second, previously undocumented instance
  of the same error already logged at 2 Nefi 18:6; confirmed genuinely
  unaccented in the image (`pages_1920/page_0121.png`, book page 99)
  and also shared with 1886 at this exact spot
  (`pages_1886/page_0116.png`, book page 98/file 116). Added to the
  existing 2 Nefi 18:6 entry rather than creating a new one.
- **v.12** "Filesteos" — already logged (`errors in 1920.txt`, 2 Nefi
  19:12), re-confirmed against the image.
- Footnote 19e (519) "Mosíah 7" — double-checked at high zoom after an
  initial low-zoom misread suggested it might lack the accent; confirmed
  the accent IS present, matches `librodm_foot.txt` exactly. No error —
  a reminder to zoom before trusting a first read on tight footnote text.
- Footnotes 19a-19d, 19f-19t (515-518, 520-534) — checked against the
  image across both pages, all match `librodm_foot.txt` and the inline
  Block 2 numbers; the usual comma/hyphen separator variation recurs
  (e.g. image "4:15,16" / "147:10,11" / "7:2,3") and is silently
  normalized, not flagged.

**Errors logged this unit:** none new as a standalone entry — v.11's
"Rezin" was added to the existing 2 Nefi 18:6 entry rather than logged
separately.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 20 (2026-09-16)

Pages: file 0121 (book 99, CAP 20 heading + v.1-2) - file 0122 (book 100,
v.2-16) - file 0123 (book 101, v.17-32) - file 0124 (book 102, v.32-34,
tail end before CAP 21 heading) — `librodm.txt` lines 4953-5052.
34 verses (Isaías 10), footnotes a-z plus 2a-2i (35 letters, numbers
535-569).

- **v.1-12, 14-34** — checked word-for-word against the image across all
  four pages, matches `librodm.txt` exactly.
- **v.13** — image (`pages_1920/page_0122.png`, confirmed at 2x zoom)
  reads "...y robé sus tesoros, **y**
  derribé á sus habitantes como hombre valiente;" but `librodm.txt` had
  dropped the "y" before "derribé" ("...y robé sus tesoros, derribé á
  sus habitantes..."). A silent transcription-slip, not a 1920 print
  issue — **fixed** in `librodm.txt` to restore the "y".
- **v.34** "esperruras" (espesuras) — already logged in
  `errors in 1920.txt`, re-confirmed against the image
  (`pages_1920/page_0124.png`).
- **Footnote 20n** (548) "II Cronicas" (no accent) — already logged,
  re-confirmed against the image.
- **Footnote 20w** (557), body-text "Midian" (v.26, no accent on the
  proper noun) — already logged, re-confirmed against the image.
- **Footnotes 20t (554) and 20x (558)** "Exodo" (no accent) — both are
  on the pending list in the `errors in 1920.txt` master entry "FAMILIA
  Éxodo/Exodo (acento inconsistente)"; verified against the image
  (`pages_1920/page_0123.png`, zoomed) — both print unaccented "Exodo"
  in the image, matching the transcription exactly. Master entry updated
  to move these two out of "pending" into "verified, confirmed 1920
  print inconsistency, no fix needed."
- **All other footnotes (20a-20z, 20-2a through 20-2i)** — checked
  against the image and against Block 2 (`librodm.txt` lines
  28697-28731), all match. The usual comma-for-hyphen adjacent-number
  citation pattern recurs several times (e.g. image "9:18,19" / "28:20,21"
  / "37:6,7" / "14:26,27" vs. transcription's hyphenated ranges), silently
  normalized per established convention, not flagged.

**Errors logged this unit:** none new as a standalone entry — one silent
transcription-slip fix (v.13's dropped "y"); the Éxodo/Exodo master entry
updated with a verification note for 20t/554 and 20x/558.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 21 (2026-09-16)

Pages: file 0124 (book 102, tail end — CAP 21 heading + v.1-10) - file
0125 (book 103, v.11-16, tail end before CAP 22 heading) — `librodm.txt`
lines 5054-5104. 16 verses (Isaías 11), footnotes a-u (21 letters,
numbers 570-590).

- **v.1-16** — checked word-for-word against both page images, matches
  `librodm.txt` exactly.
- **v.7** "escharán" (echarán) — already logged in `errors in 1920.txt`,
  re-confirmed against the image.
- **Footnote 21a (570)** — two spurious-accent misprints in the same
  citation, both new findings, both logged to `errors in 1920.txt`:
  - "Vérsiculo 10" — accent misplaced onto the é instead of the í
    (should be "Versículo"); confirmed at 5x zoom
    (`pages_1920/page_0124.png`). Isolated: the same page's two other
    "Versículo" citations (21i/578, 21j/579) print the accent correctly.
  - "Revelaciónes 5:5" — spurious accent on the ó ("Revelaciones" is a
    llana word, no accent needed); confirmed at 3x zoom. Isolated: the
    same page's other two "Revelaciones" citations (21c/572, 21d/573)
    print correctly unaccented. Block 2 (`librodm.txt` line 28732) had
    the correct unaccented "Revelaciones" — out of sync with Block 1 and
    the image — **fixed** to restore the accent and match.
- **Footnote 21k (580)** "Conveniós" (spurious accent) — already logged,
  re-confirmed against the image.
- **Footnote 21p (585)** "Véase e, I Nefi 15" — an initial quick read
  misread the cross-reference letter as "q"; re-zoomed
  (`pages_1920/page_0125.png`) and confirmed it's actually "e", matching
  `librodm_foot.txt` exactly. No error — logged here as a reminder that
  the first read of a small superscript letter isn't always reliable.
- **Footnotes 20t/554, 20x/558 (carried over from the FAMILIA
  Éxodo/Exodo entry) and 21u/590** — all three verified against their
  images this session/last: all print unaccented "Exodo", matching the
  transcription. Master entry updated accordingly (see above and the
  entry itself).
- **All other footnotes (21b, 21c-21j, 21l-21t)** — checked against the
  image and against Block 2 (`librodm.txt` lines 28734-28753), all
  match. The usual comma-for-hyphen adjacent-number pattern recurs
  (e.g. image "72:2,4" / "63:12,13" vs. transcription's hyphenated
  forms), not flagged.
- **Pre-existing mislabel (not part of this chapter, noted in passing,
  fixed at the editor's request):** the existing `errors in 1920.txt`
  entry "Footnote 2 Nefi 21j, 215 Ferrocariles" was mislabeled — file
  page 0075 and footnote number 215 (`librodm_foot.txt` line 245) both
  fall within **1 Nefi 21**'s range per `chapter_map.csv` (1 Nefi 21
  starts file 74, 1 Nefi 22 starts file 76), confirmed under the
  "PRIMER LIBRO DE NEFI" heading in `librodm_foot.txt`, not 2 Nefi 21.
  Relabeled to "Footnote 1 Nefi 21j, 215" in `errors in 1920.txt`
  (2026-09-16, editor confirmed).

**Errors logged this unit:** new entry, footnote 21a/570 "Vérsiculo" +
"Revelaciónes" (two spurious/misplaced accents, one citation) in
`errors in 1920.txt`. One silent Block 2 fix (570's "Revelaciones" →
"Revelaciónes" to match Block 1/image). Éxodo/Exodo master entry updated
with a verification note for 21u/590. Pre-existing mislabel fixed: "2
Nefi 21j, 215 Ferrocariles" → "1 Nefi 21j, 215 Ferrocariles".
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 22 (2026-09-16)

Pages: file 0125 (book 103, tail end — CAP 22 heading + v.1-6 in full)
— `librodm.txt` lines 5106-5121. 6 verses (Isaías 12), footnotes a-g
(numbers 591-597).

- **v.1-6** — checked word-for-word against the image, matches
  `librodm.txt` exactly.
- **Footnote 22g (597)** "Zacarías 2:10-13" — image
  (`pages_1920/page_0125.png`, confirmed at 5x zoom) clearly prints
  "**Zcarías**" — the initial "a" of "Zacarías" is completely absent (a
  clean stroke gap, not a faint/broken letter), a genuine missing-letter
  misprint. "Zacarías" prints correctly dozens of other times in the
  document, isolating this to one instance. New entry logged in
  `errors in 1920.txt`. Both blocks needed fixing to match the image
  (neither previously preserved the misprint): Block 1
  (`librodm_foot.txt`) had the non-standard character "Ż" (Z with a
  dot above, U+017B) instead of a plain Z, and Block 2 (`librodm.txt`)
  had the fully-corrected "Zacarías" with the "a" restored — both now
  read "Zcarías" to match what's actually printed.
- **Footnote 22c (593)** "Exodo 15:2" — on the Éxodo/Exodo master
  entry's pending list; verified against the image (same page) —
  prints unaccented "Exodo", matching the transcription. Master entry
  updated.
- **All other footnotes (22a, 22b, 22d, 22e, 22f)** — checked against
  the image and against Block 2 (`librodm.txt` lines 28755-28761), all
  match. No other issues.

**Errors logged this unit:** new entry, footnote 22g/597 "Zcarías"
(missing "a") in `errors in 1920.txt`, with fixes to both blocks to
match the image. Éxodo/Exodo master entry updated with a verification
note for 22c/593.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 23 (2026-09-16)

Pages: file 0126 (book 104, CAP 23 heading + v.1-14) - file 0127 (book
105, v.14 tail-16, tail end before CAP 24 heading) — `librodm.txt` lines
5125-5189. 22 verses (Isaías 13), footnotes a-r (18 letters, numbers
598-615).

- **v.1-22** — checked word-for-word against both page images, matches
  `librodm.txt` exactly.
- **v.21** "danzasán" (danzarán) — already logged in `errors in
  1920.txt`, re-confirmed against the image.
- **Footnote 23a (598)** "Véase p, Nefi 15" — image
  (`pages_1920/page_0126.png`, confirmed at 3x zoom) is missing the "II"
  before "Nefi 15" (should read "II Nefi 15"). New entry logged. Block 1
  fixed to match (removed "II" to preserve the misprint); Block 2 was
  unaffected since it already stores the cross-reference as a resolved
  number ("Véase 476"), not the source text.
- **Footnote 23b (599)** "4: Isaías 10:32" — image (same page, 3x zoom)
  clearly prints an extraneous "4:" before the citation, with no
  plausible reading. New entry logged (same pattern as the previously-
  logged Mormón 8-2r/4226 stray-digit case). Both blocks fixed to
  include the "4:" and preserve the misprint.
- **Footnote 23g letter marker** — the superscript "g" (and its comma)
  that should precede "Isaías 24:23" in the footnote block simply never
  printed (genuine blank ink gap at 6x zoom, not a faint mark); the body
  text's own "g" marker at v.10 prints fine. Same pattern as the
  existing "Footnote Alma 9g faltando la g" / "Footnote Éther 1p
  faltando la letra p" entries — new entry logged, no transcription
  change needed since `librodm_foot.txt`'s "23g," key already carries
  the letter structurally rather than reproducing the glyph.
- **Footnote 23g (604) — significant find:** the image (100-word zoom)
  clearly reads "...Joel 2:31; 3:15; Mateo 24:29; **Maros** 13:24;
  Lucas 21:25..." — TWO separate citations ("Mateo 24:29" and "Maros
  13:24," "Maros" being a genuine misprint of "Marcos," missing the
  "c"). Both blocks had lost "Mateo 24:29" entirely and silently merged
  "Maros 13:24" into "Mateo 13:24" (an old, incorrect "correction" of
  the misspelling that also dropped a whole citation) — this was a
  transcription error, not present in any prior session's notes. Fixed
  in both blocks to restore "Mateo 24:29; Maros 13:24;" as two separate
  citations. "Maros" (for "Marcos") logged as a new confirmed 1920
  misprint, preserved as printed.
- **All other footnotes (23c-23f, 23h-23r)** — checked against the
  image and against Block 2 (`librodm.txt` lines 28762-28780), all
  match. The usual comma-for-hyphen and reference-separator-punctuation
  quirks recur (e.g. image "Isaías 2:17.;24:6" / "Malaquías:4:1" vs.
  transcription's normalized forms), not flagged.

**Errors logged this unit:** four new entries in `errors in 1920.txt` —
23a/598 missing "II" in "Nefi 15"; 23b/599 stray "4:"; 23g missing
footnote-letter marker (print defect, no text change); 23g/604 "Maros"
(for "Marcos"). One real transcription-error fix (not a 1920 print
issue): restored the dropped "Mateo 24:29;" citation and un-merged it
from "Maros 13:24" in both blocks.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 24 (2026-09-16)

Pages: file 0127 (book 105, tail end — CAP 24 heading + v.1-3) - file
0128 (book 106, v.4-19) - file 0129 (book 107, v.19 tail-32, tail end
before CAP 25 heading) — `librodm.txt` lines 5191-5288. 32 verses
(Isaías 14), footnotes a-w (23 letters, numbers 616-638).

- **v.1-32** — checked word-for-word against all three page images,
  matches `librodm.txt`, with one exception:
- **v.1** — image (`pages_1920/page_0127.png`, confirmed at zoom) reads
  "...en su propio país**:** y los extranjeros..." with a colon that
  `librodm.txt` had dropped ("país y los"). Silent transcription-slip
  fix — restored the colon.
- **v.7, 9, 10** "prorumpen" / "muetros" / "Haste" — already logged in
  `errors in 1920.txt`, re-confirmed against the images.
- **Footnote 24f (621)** — `librodm_foot.txt` had "Isaías 55:12**=**13"
  (a stray equals sign); the image clearly shows a comma ("12, 13"),
  which per house style (rule 23, consecutive verses → hyphenated
  range) normalizes to "12-13" — matching what Block 2 already had.
  Silent fix (our own data-entry slip, not a 1920 print issue).
- **Footnote 24m (628)** "Exodo 20:5" — on the Éxodo/Exodo master
  entry's pending list; verified against the image — prints unaccented
  "Exodo", matching the transcription. Master entry updated.
- **Footnote 24v (637)** "Los misioneros ó sirvientes de Dios" — an
  initial low-zoom read misread "ó" as "6."; re-zoomed and confirmed
  it's the old-orthography accented "ó" ("or"), matching
  `librodm_foot.txt` exactly. No error.
- **All other footnotes (24a-24e, 24g-24l, 24n-24u, 24w)** — checked
  against the image and against Block 2 (`librodm.txt` lines
  28781-28803), all match. The usual comma-for-hyphen and separator-
  punctuation quirks recur (e.g. image "60:4,5,10" / "Exodo 20:5."
  vs. transcription's normalized forms), not flagged.

**Errors logged this unit:** none new as a standalone entry. Two silent
fixes (our own transcription slips, not 1920 print errors): v.1's
dropped colon after "país", and footnote 24f's "12=13" typo → "12-13".
Éxodo/Exodo master entry updated with a verification note for 24m/628.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 25 (2026-09-16)

Pages: file 0130 (book 108, CAP 25 heading + v.1-9) - file 0131 (book
109, v.9 tail-16) - file 0132 (book 110, v.17-23) - file 0133 (book
111, v.23 tail-30, tail end before CAP 26 heading) — `librodm.txt`
lines 5292-5461. 30 verses, footnotes a-o (15 letters, numbers
639-653).

- **v.1-30** — checked word-for-word against all four page images,
  matches `librodm.txt`, with the exceptions below.
- **v.9** "generción en generación" (falta "a") — already logged in
  `errors in 1920.txt`, re-confirmed against the image.
- **v.12** "ciélo" (tilde espuria) — already logged as part of the
  "FAMILIA acento agudo espurio" master entry. **New finding:** cross-
  checked 1886 at the same location (`pages_1886/page_0125.png`, book
  page 107) and it ALSO prints "ciélo" with the identical spurious
  accent — this instance is shared/heritage, not 1920-exclusive as the
  master entry's phrasing implied (it had been left uncross-checked).
  Master entry updated to record "ciélo" as confirmed shared with 1886.
- **v.17** — `librodm.txt` had a stray space before the period in
  "caído **.** Por" (rule 31); the image
  (`pages_1920/page_0132.png`, confirmed at zoom) shows a normal
  "caído. Por" with no space. Silent fix (our own transcription
  artifact, not a 1920 print issue) — removed the space.
- **Footnote 25f (644) and 25o (653)** — both had a stray Unicode en
  dash (–, U+2013) instead of a plain hyphen in a verse range
  ("10:7–9", "9:17–19") — our own data-entry artifact (Block 2 already
  had plain hyphens in both spots), not present in the image at all
  since this is purely a transcription-format matter. Silent fix in
  both cases, normalized to a plain hyphen in `librodm_foot.txt`.
- **Period/comma print-defect ambiguities (2 new, 1 already flagged)**
  — per the editor's standing 2026-09-12 policy, left untouched,
  flagged here for the editor's own inspection, not resolved
  unilaterally:
  - **v.3** — image (`pages_1920/page_0130.png`, confirmed at 6x zoom)
    shows "...que escribo**.**  para que sepan..." (period-shaped mark,
    lowercase continuation); transcription has a comma, matching 1886
    (`pages_1886/page_0124.png`, book page 106: "escribo,para que
    sepan" — comma, no space). New flag.
  - **v.10** "...con mi profecía**,** fueron destruidos..." — already
    on the diff pilot's flagged list (`workspace/diff1920ocr-trans.md`);
    re-confirmed against the image, transcription unchanged.
  - **v.14** — image (confirmed at 7x zoom) shows "...he aquí**.** que
    acontecerá..." (period-shaped mark, lowercase continuation);
    transcription has a comma, matching 1886
    (`pages_1886/page_0125.png`, book page 107, same construction
    style). New flag.
- **All footnotes (25a-25o)** — checked against the image and against
  Block 2 (`librodm.txt` lines 28804-28821), all match (aside from the
  en-dash slips above). The usual comma-for-hyphen pattern recurs
  throughout, not flagged.

**Errors logged this unit:** none new as a standalone entry. Three
silent fixes (our own transcription slips, not 1920 print errors):
v.17's stray space before a period, and two stray en-dashes in
footnote citations (25f/644, 25o/653). Updated the existing "FAMILIA
acento agudo espurio" master entry with a new 1886 cross-check finding
for "ciélo".
**Flagged/open (needs editor's eyes):** two NEW period/comma print-
defect ambiguities (v.3, v.14), plus a re-confirmation of the existing
v.10 flag — all three left as-is per the editor's standing policy; see
above for zoom/1886 detail on each.

---

# 2 Nefi 26 (2026-09-16)

Pages: file 0133 (book 111, tail end — CAP 26 heading + v.1 start) -
file 0134 (book 112, v.1 tail-10) - file 0135 (book 113, v.11-20) -
file 0136 (book 114, v.21-31) - file 0137 (book 115, v.32-33, tail end
before CAP 27 heading) — `librodm.txt` lines 5463-5613. 33 verses,
footnotes a-z (26 letters, numbers 654-679).

- **v.1-33** — checked word-for-word against all five page images,
  matches `librodm.txt` exactly except for v.17 below.
- **v.8** "prefetas" — already logged in `errors in 1920.txt`,
  re-confirmed against the image.
- **v.17 — new finding:** "occurrirán" (double "c") — confirmed at
  zoom (`pages_1920/page_0135.png`); cross-checked 1886 at the same
  location (`pages_1886/page_0130.png`, book page 112) and it ALSO
  prints "occurrirán" — a shared, inherited misspelling, not 1920-
  exclusive. 20 correct "ocurrir..." instances elsewhere in
  `librodm.txt` isolate this as the sole double-c occurrence. New entry
  logged in `errors in 1920.txt`.
- **v.27** "álguien" (spurious accent) — already logged as part of the
  "FAMILIA acento agudo espurio" master entry, re-confirmed. Noted in
  passing: 1886 at the same page also accents "álguien" in v.25 and
  v.27 (unlike 1920, which only accents it in v.27, per the existing
  master entry's own note that vv.25/28 are unaccented in 1920) — not
  pursued further since the existing entry's classification (isolated
  1920-internal inconsistency) still holds regardless.
- **Footnote 26h (661)** — `librodm_foot.txt` had a duplicated "h,"
  inside the entry's own text ("h, Véase s, I Nefi 13..." — the key
  letter repeated as if part of the citation), not present in the image
  at all. Silent fix — removed the stray duplicate.
  (Also double-checked the cross-reference letter itself against
  Block 2's already-resolved "Véase 102" → confirmed footnote 13s — the
  transcription's "s" was already correct, only the duplicate "h," was
  wrong.)
- **v.26 "No" — investigated, no change:** a faint mark near "No" in
  "dígoos que No" initially looked like it might be an uncaptured
  footnote superscript (possibly "x"). Checked whether any of this
  chapter's 26 footnote numbers (654-679) are missing an inline
  placement in `librodm.txt`'s body text — all 26 are already present
  exactly once, in correct ascending order (letters x/677, y/678, z/679
  landing on v.29 "supercherías", v.30 "caridad", and v.33 "claro"
  respectively, consistent with the footnote block's own alphabetical
  listing and, for y/678, a strong content match — Moroni 7:47's
  "caridad es el... amor" citation fits v.30's "caridad es el amor"
  precisely). Concluded the mark at v.26 is very likely a print speck
  or a misreading of tightly-set type, not a genuine dropped marker —
  no action taken.
- **All other footnotes (26a-26g, 26i-26z)** — checked against
  the image and against Block 2 (`librodm.txt` lines 28804-28853), all
  match. The usual comma-for-hyphen pattern recurs throughout, not
  flagged.

**Errors logged this unit:** new entry, v.17 "occurrirán" (shared with
1886) in `errors in 1920.txt`. One silent fix: footnote 26h/661's
duplicated "h," removed (our own transcription artifact).
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 27 (2026-09-16)

Pages: file 0137 (book 115, tail end — CAP 27 heading + v.1-5) - file
0138 (book 116, v.5 tail-14) - file 0139 (book 117, v.15-27) - file
0140 (book 118, v.27 tail-35, tail end before CAP 28 heading) —
`librodm.txt` lines 5615-5757. 35 verses, footnotes a-z plus 2a-2f (32
letters, numbers 680-711).

- **v.1-35** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly except for v.31 below.
- **v.2, v.15 (×2), v.21** "vistados" / "estan" / "diciendole" /
  "demonstraré" — already logged in `errors in 1920.txt`, re-confirmed
  against the images.
- **v.31 — new finding, silent fix:** `librodm.txt` had a spurious
  "¿" ("[709]¿Porque tan seguro como el Señor vive...") that isn't in
  the image (`pages_1920/page_0140.png`, confirmed at zoom) — the image
  reads plain "Porque", and the sentence is declarative, not a
  question, consistent with there being no "?" anywhere before the
  next semicolon. Our own transcription slip, not a 1920 print issue —
  removed the "¿".
- **Footnote 27g (686)** "José Smith, híjo" (spurious accent) — already
  logged, re-confirmed against the image; contrasted correctly against
  27l/691, 27r/697, 27v/701, 27z/705's unaccented "José Smith, hijo" at
  the same zoom pass.
- **Footnote 27j (689) — new finding, silent fix:** both blocks had
  "Ether 4:15" (no accent), but the image
  (`pages_1920/page_0138.png`, confirmed at zoom) clearly prints
  "Éther" — matching the accented form used in the immediately
  neighboring 27i/688 and 27k/690 ("Éther 4:7,15" / "Éther
  4:6-7,13-17"). Our own isolated transcription slip — fixed in both
  blocks to add the accent.
- **Footnote 27-2c (708)** "Véase c" — an initial zoom read of the
  tiny cross-reference letter looked ambiguous (could pass for "e");
  cross-checked against Block 2's already-resolved value ("Véase 682",
  which is footnote 27c) — confirms "c" was already correct. No change;
  noted here as a reminder that Block 2's existing resolutions are a
  reliable tie-breaker for an ambiguous superscript letter.
- **All other footnotes (27a-27f, 27h-27i, 27k-27z, 27-2a, 27-2b,
  27-2d-27-2f)** — checked against the image and against Block 2
  (`librodm.txt` lines 28853-28879 and the "Véase" resolutions), all
  match. The usual comma-for-hyphen pattern recurs throughout, not
  flagged.

**Errors logged this unit:** none new as a standalone entry. Two silent
fixes (our own transcription slips, not 1920 print errors): v.31's
spurious "¿", and footnote 27j/689's missing accent ("Ether" →
"Éther") in both blocks.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 28 (2026-09-16)

Pages: file 0140 (book 118, tail end — CAP 28 heading + v.1-3) - file
0141 (book 119, v.3 tail-14) - file 0142 (book 120, v.14 tail-25) -
file 0143 (book 121, v.26-32, tail end before CAP 29 heading) —
`librodm.txt` lines 5759-5883. 32 verses, footnotes a-z (26 letters,
numbers 712-737).

- **v.1-32** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly.
- **v.1** "habladoos" — already logged in `errors in 1920.txt`,
  re-confirmed against the image.
- **Footnote 28t (731) — two silent fixes:** `librodm_foot.txt` had
  "Alma 12:**1O**-11" with a capital letter O standing in for the digit
  zero (Block 2 already had the correct "10-11") — our own data-entry
  slip, fixed. Separately, both blocks had "**Ether** 4:8" (no accent),
  but the image (`pages_1920/page_0143.png`, confirmed at zoom) clearly
  prints "**Éther** 4:8" — fixed in both blocks to add the accent.
- **Three ambiguous cross-reference letters investigated, no changes
  needed:** footnotes 28a ("Véase c"), 28b ("Véase q"), and 28q ("Véase
  j") all had tiny superscript cross-reference letters that looked
  ambiguous on a first zoom pass; each was cross-checked against
  Block 2's already-resolved value (e.g. 28q's "Véase 367" resolves to
  footnote 9j, confirming "j" was already correct, not "i" as an
  initial read suggested) — all three confirmed already correct, no
  changes. This continues to be the most reliable tie-breaker for a
  superscript letter too small to read with confidence at 400dpi.
- **All other footnotes (28c-28s, 28u-28z)** — checked against the
  image and against Block 2 (`librodm.txt` lines 28887-28915), all
  match, including footnote 28k's "Ether 2:8-11" and 28f's "Éther
  8:22-24" — both correctly reproducing the image's inconsistent
  accenting (no new pending items added to the Éxodo/Exodo-style
  family list since these are isolated, already-matching instances,
  not new discoveries of a systemic pattern).

**Errors logged this unit:** none new as a standalone entry. Two silent
fixes to footnote 28t/731 (our own transcription slips, not 1920 print
errors): "1O-11" → "10-11", and "Ether" → "Éther" in both blocks.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 29 (2026-09-16)

Pages: file 0143 (book 121, tail end — CAP 29 heading + v.1-2) - file
0144 (book 122, v.2 tail-11) - file 0145 (book 123, v.11 tail-14, tail
end before CAP 30 heading) — `librodm.txt` lines 5885-5959. 14 verses,
footnotes a-p (16 letters, numbers 738-753).

- **v.1-14** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly.
- **v.10, v.14** "tangáis" / "pasa" (for "para") — already logged in
  `errors in 1920.txt`, re-confirmed against the images.
- **Footnote 29c (740)** — both blocks had "Véase l; II Nefi 26:16"
  with a semicolon where every other "Véase X, Book Chapter" citation
  in the document uses a comma; image (`pages_1920/page_0143.png`,
  confirmed at zoom) confirms a comma is actually printed there.
  Reference-separator punctuation — normalized silently in both blocks
  per the standing convention, no log entry.
- **Footnote 29h (745) — new finding, silent fix:** both blocks had
  "I Nefi 3:12" but the image
  (`pages_1920/page_0144.png`, confirmed at zoom) clearly prints
  "**II** Nefi 3:12" — a dropped "I" in our own transcription (this
  chapter is itself II Nefi, and the cross-reference to "II Nefi 3:12"
  fits the context — testimony/witness records — far better than a
  1 Nefi reference would). Fixed in both blocks.
- **All other footnotes (29a, 29b, 29d-29g, 29i-29p)** — checked
  against the image and against Block 2 (`librodm.txt` lines
  28916-28940), all match. The usual comma-for-hyphen pattern recurs
  throughout, not flagged.

**Errors logged this unit:** none new as a standalone entry. Two silent
fixes (our own transcription slips/formatting, not 1920 print errors):
footnote 29c's semicolon→comma normalization, and footnote 29h's
missing "I" ("I Nefi" → "II Nefi") in both blocks.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 30 (2026-09-17)

Pages: file 0145 (book 123, tail end — CAP 30 heading + v.1-3) - file
0146 (book 124, v.3 tail-16) - file 0147 (book 125, v.16 tail-18, tail
end before CAP 31 heading) — `librodm.txt` lines 5961-6035. 18 verses,
footnotes a-n (14 letters, numbers 754-767).

- **v.1-18** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly.
- **v.7, v.18** "empezerán" / "demonstradas" — already logged in
  `errors in 1920.txt`, re-confirmed against the images.
- **All footnotes (30a-30n)** — checked against the image and against
  Block 2 (`librodm.txt` lines 754-767), all match exactly. The usual
  comma-for-hyphen and reference-separator-punctuation quirks recur
  (e.g. image "22:8,9" / "I Nefi 15:14. II Nefi 3:12" vs.
  transcription's normalized forms), not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 31 (2026-09-17)

Pages: file 0147 (book 125, tail end — CAP 31 heading + v.1-7) - file
0148 (book 126, v.7 tail-17) - file 0149 (book 127, v.17 tail-21, tail
end before CAP 32 heading) — `librodm.txt` lines 6037-6135. 21 verses,
footnotes a-k (11 letters, numbers 768-778).

- **v.1-21** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly.
- **v.20** "todas los hombres" (gender discordance) — already logged
  as part of the "FAMILIA todas los" master entry, re-confirmed against
  the image.
- **Footnote 31b (769)** "Véase f, I Nefi 10" — an initial zoom read of
  the tiny cross-reference letter was uncertain; cross-checked against
  Block 2's already-resolved value ("Véase 59", which is footnote 10f)
  — confirms "f" was already correct. No change.
- **Footnote 31h (775)** "Mosíah 5:11" — checked closely given the
  ongoing Mosíah/Mosiah accent-family pattern; the image
  (`pages_1920/page_0148.png`, confirmed at 5x zoom) clearly shows the
  accent, matching the transcription exactly. No error.
- **All other footnotes (31a, 31c-31g, 31i-31k)** — checked against the
  image and against Block 2 (`librodm.txt` lines 768-778), all match.
  The usual comma-for-hyphen pattern recurs throughout, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 32 (2026-09-17)

Pages: file 0149 (book 127, tail end — CAP 32 heading + v.1-4 start) -
file 0150 (book 128, v.4 tail-9, tail end before CAP 33 heading) —
`librodm.txt` lines 6137-6178. 9 verses, footnotes a-e (5 letters,
numbers 779-783).

- **v.1-9** — checked word-for-word against both page images, matches
  `librodm.txt` exactly.
- **v.3, v.8** "festejaos" / "oyeseis" (missing accents) — already
  logged in `errors in 1920.txt`, re-confirmed against the images.
- **Footnote 32a (779)** "Véase g, II Nefi 31" — the tiny cross-
  reference letter was hard to read directly at zoom; cross-checked
  against Block 2's already-resolved value ("Véase 774", which is
  footnote 31g) — confirms "g" was already correct. No change.
- **Footnote 32e (783)** — a very long citation list; specifically
  double-checked "Mosíah 3:4" and "Ether 1:34-43" against the image
  given the ongoing Mosíah/Mosiah and Éxodo/Exodo-style accent
  inconsistency patterns — both confirmed to match the transcription
  exactly (accented "Mosíah", unaccented "Ether" in this instance).
- **Footnote 32b (780), 32c (781), 32d (782)** — checked against the
  image and against Block 2 (`librodm.txt` lines 779-784), all match.
  The usual comma-for-hyphen pattern recurs throughout, not flagged.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# 2 Nefi 33 (2026-09-17) — final chapter of 2 Nefi

Pages: file 0150 (book 128, tail end — CAP 33 heading + v.1-2) - file
0151 (book 129, v.2 tail-13) - file 0152 (book 130, v.13 tail-15, tail
end before "LIBRO DE JACOB" heading and Jacob 1). `librodm.txt` lines
6180-6244. 15 verses, footnotes a-j (10 letters, numbers 784-793).

- **v.1-15** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly.
- **v.5** "asperamente" (for "ásperamente") — already covered by the
  "FAMILIA adverbios en -mente sin tilde" master entry, re-confirmed
  against the image.
- **Footnote 33b (785)** "Véase g, II Nefi 3; También véase e, II Nefi
  30" — both tiny cross-reference letters were essentially illegible at
  zoom (one rendered as a solid ink blob with no distinguishable
  shape); cross-checked against Block 2's already-resolved value
  ("Véase 278; También véase 758", which resolve to footnotes 2 Nefi 3g
  and 2 Nefi 30e respectively) — confirms both letters were already
  correct. No change; another case for the Block-2-resolution
  tie-breaker over straining at an illegible glyph.
- **Footnote 33j (793)** — both blocks were missing the space after
  the semicolon in "Helamán 10:5-11;Véase q" — our own formatting
  slip, not from the image. Silent fix in both blocks (added the
  space).
- **All other footnotes (33a, 33c-33i)** — checked against the image
  and against Block 2 (`librodm.txt` lines 784-793), all match.

**Errors logged this unit:** none new as a standalone entry. One silent
formatting fix (missing space after a semicolon) in footnote 33j/793,
both blocks.
**Flagged/open (needs editor's eyes):** none.

**2 Nefi is now completely proofread, chapters 1 through 33.** Next
unit: Jacob 1, the first chapter of the Book of Jacob.

---

# Jacob 1 (2026-09-17) — first chapter of the Book of Jacob

Pages: file 0152 (book 130, tail end — "LIBRO DE JACOB." title block,
"HERMANO DE NEFI." subtitle, italic summary paragraph, CAP 1 heading +
v.1-4 start) - file 0153 (book 131, v.4 tail-15) - file 0154 (book 132,
v.15 tail-19, tail end before CAP 2 heading). `librodm.txt` lines
6246-6330. Book title block + 19 verses, footnotes a-j (10 letters,
numbers 794-803) — footnote lettering restarts at "a" for the new book,
per the project's standing convention.

- Book title block ("LIBRO DE JACOB." / "HERMANO DE NEFI." / italic
  summary "Palabras de su predicación...") — checked word-for-word,
  matches `librodm.txt` exactly.
- **v.1-19** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly.
- **v.4** "me alma" (for "mi alma"), **v.8** "íra" (spurious accent,
  part of the FAMILIA acento agudo espurio master entry), **v.12**
  "aconieció", **v.14** "destruccion" — all already logged in
  `errors in 1920.txt`, re-confirmed against the images.
- **Footnote 1d (797) — new finding, silent fix:** both blocks were
  missing an entire citation, "2:3;", that the image
  (`pages_1920/page_0153.png`, confirmed at zoom) clearly prints
  between "II Nefi 1:5-12;" and "Capítulo 3;". Our own transcription
  omission (dropped citation), not a 1920 print issue — restored in
  both blocks.
- **All other footnotes (1a-1c, 1e-1j)** — checked against the image
  and against Block 2 (`librodm.txt` lines 794-804), all match.

**Errors logged this unit:** none new as a standalone entry. One silent
fix (our own dropped citation, not a 1920 print error): footnote
1d/797's missing "2:3;" restored in both blocks.
**Flagged/open (needs editor's eyes):** none.

---

# Jacob 2 (2026-09-17)

Pages: file 0154 (book 132, tail end — CAP 2 heading + v.1-7 start) -
file 0155 (book 133, v.7 tail-15) - file 0156 (book 134, v.16-27) -
file 0157 (book 135, v.27 tail-35, tail end before CAP 3 heading).
`librodm.txt` lines 6332-6478. 35 verses, footnotes a-w (23 letters,
numbers 804-826).

- **v.1-35** — checked word-for-word against all four page images,
  matches `librodm.txt` exactly except for v.13 below.
- **v.15, v.24, v.32** "falta referencia i" / "concubines" / "saque" —
  all already logged in `errors in 1920.txt`, re-confirmed against the
  images (v.15's missing inline "i" marker specifically re-verified:
  no superscript appears at "mirada" in the image, matching the
  existing entry exactly).
- **v.13 — new finding, silent fix:** the footnote marker for 811
  ("h") is printed directly attached to "ponéis" in the image
  ("y os ʰponéis de cuello tieso"), but `librodm.txt` had it one word
  earlier, attached to "y" ("...corazones, [811]y os ponéis..."). Our
  own marker-placement slip, not a 1920 print issue — moved the
  bracket to sit before "ponéis" to match the image.
- **Footnote 2j (813) — new finding:** the image
  (`pages_1920/page_0156.png`, confirmed at 6x zoom) prints "IV Nefi
  **3**:24-26" — missing the "**1:**" chapter prefix that every other
  IV Nefi citation in the whole document uses (checked: at least 8
  other instances, all "IV Nefi 1:NN"). Since IV Nefi is a one-chapter
  book, this reads as though a nonexistent "chapter 3" is being cited.
  Logged as a confirmed, isolated 1920 print error; preserved as
  printed (not adding the "1:" that isn't there). Separately, both
  blocks had a stray comma instead of the image's colon between "3"
  and "24-26" ("IV Nefi 3,24-26") — our own transcription slip, fixed
  silently in both blocks to match the image's colon.
- **Footnote 2p (819) — silent fix:** both blocks were missing the
  closing period after "Éther 2:7-12" (the image ends this entry with
  a semicolon before "q," rather than the usual period, but every
  other footnote entry in this document closes with a period per house
  style) — added the period in both blocks, consistent with the
  standing entry-punctuation convention.
- **Footnote 2w (826) — new finding, silent fix:** both blocks were
  missing an entire trailing citation, "; 3:5.", that the image
  (`pages_1920/page_0157.png`, confirmed at zoom) clearly prints after
  "Jacob 2:27,34" — our own dropped citation, not a 1920 print issue.
  Restored "Jacob 2:27,34; 3:5." in both blocks.
- **All other footnotes (2a-2g, 2i-2o, 2q-2v)** — checked against the
  image and against Block 2 (`librodm.txt` lines 804-827), all match,
  including footnote 2o/818's unaccented "Vease" (matches image
  exactly, a minor print inconsistency not part of any existing
  tracked family).

**Errors logged this unit:** new entry, footnote 2j/813 "IV Nefi 3:..."
missing chapter prefix, in `errors in 1920.txt`. Four silent fixes (our
own transcription slips, not 1920 print errors): v.13's footnote
marker moved to the correct word; footnote 2j/813's comma→colon;
footnote 2p/819's missing closing period; footnote 2w/826's missing
"; 3:5." citation restored — all in both blocks where applicable.
**Flagged/open (needs editor's eyes):** none.

---

# Jacob 3 (2026-09-17)

Pages: file 0157 (book 135, tail end — CAP 3 heading + v.1 start) -
file 0158 (book 136, v.1 tail-10) - file 0159 (book 137, v.10 tail-14,
tail end before CAP 4 heading). `librodm.txt` lines 6480-6549. 14
verses, footnotes a-m (13 letters, numbers 827-839).

- **v.1-14** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly.
- **v.3 — new finding:** "estan" (for "están") — confirmed at zoom
  (`pages_1920/page_0158.png`); cross-checked 1886 at the same location
  (`pages_1886/page_0151.png`, book page 133) and it also reads "estan
  maldecidos" unaccented — shared/inherited, not 1920-exclusive. Same
  family as the already-logged 2 Nefi 27:15 "estan" (3 total
  unaccented instances in `librodm.txt` vs. 98 accented). New entry
  added to `errors in 1920.txt`, cross-referenced with the 2 Nefi 27:15
  entry.
- **All footnotes (3a-3m)** — checked against the image and against
  Block 2 (`librodm.txt` lines 827-840), all match exactly.

**Errors logged this unit:** Jacob 3:3 (estan) — new, cross-referenced
with the related 2 Nefi 27:15 entry.
**Flagged/open (needs editor's eyes):** none.

---

# Jacob 4 (2026-09-17)

Pages: file 0159 (book 137, tail end — CAP 4 heading + v.1-3) - file
0160 (book 138, v.4-11) - file 0161 (book 139, v.11 tail-18, tail end
before CAP 5 heading). `librodm.txt` lines 6551-6657. 18 verses,
footnotes a-o (15 letters, numbers 840-854).

- **v.1-18** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly except for two silent fixes below.
- **v.7** "Senor", **v.10** "vosostros", **v.11** "recurrección" /
  "manifeste" — all already logged in `errors in 1920.txt`,
  re-confirmed against the image.
- **v.6-7 — print defect, no action:** several words on the same two
  lines (image "n uestra", "hijos le los hom)res, iue o)tenemos
  poder") have faint or broken initial letters (u, d, b, q) — a
  localized ink/print-quality defect affecting one run of text, not a
  real character. `librodm.txt` already reads through it correctly
  ("nuestra... hijos de los hombres, que obtenemos poder"); no change,
  not logged per the print-defect convention.
- **v.6 — new finding, silent fix:** `librodm.txt` was missing a
  colon before "y nuestra fe" ("...obtenemos la esperanza y nuestra
  fe..."); the image (`pages_1920/page_0160.png`, confirmed at zoom)
  clearly prints "esperanza**:** y nuestra fe". Our own transcription
  omission, not a 1920 print issue — restored the colon.
- **v.9 — new finding, silent fix:** `librodm.txt` had "la cual **fue**
  creada" (no accent), but the image confirms "fué" (accented,
  matching this document's dominant archaic spelling used everywhere
  else) — our own accent slip, fixed to match the image.
- **Footnote 4b (841)** "Véase o, II Nefi 25" — cross-checked against
  Block 2's resolved value ("Véase 653", which is footnote 25o) —
  confirms "o" was already correct.
- **All other footnotes (4a, 4c-4o)** — checked against the image and
  against Block 2 (`librodm.txt` lines 840-855), all match, including
  4n/853 and 4o/854 both legitimately citing the identical "Salmos
  118:22-23" (two different body-text words pointing to the same
  citation) — confirmed intentional, not a duplication error.

**Errors logged this unit:** none new as a standalone entry. Two silent
fixes (our own transcription slips, not 1920 print errors): v.6's
missing colon, and v.9's "fue" → "fué" accent.
**Flagged/open (needs editor's eyes):** none.

---

# Jacob 5 (2026-09-17) — Allegory of the Olive Tree

Pages: file 0162 (book 140, CAP 5 heading + v.1-12) - file 0163 (book
141, v.13-22) - file 0164 (book 142, v.22 tail-32) - file 0165 (book
143, v.32 tail-44) - file 0166 (book 144, v.44 tail-53) - file 0167
(book 145, v.54-63) - file 0168 (book 146, v.64-73) - file 0169 (book
147, v.74-77, tail end before CAP 6 heading). `librodm.txt` lines
6660-6993. 77 verses (the long allegory chapter), 7 pages, footnotes
a-z plus 2a-2z, 3a-3z, 4a-4f (85 letters, numbers 855-938).

- **v.1-77** — checked word-for-word against all eight page images,
  matches `librodm.txt` exactly.
- **v.3, v.59** "compareré" / "podran" — already logged in `errors in
  1920.txt`, re-confirmed against the images. **v.71** "rapidamente" —
  already covered by the "-mente sin tilde" master entry.
- **v.6-9 area (footnotes)** — no print-defect issues found this
  chapter (unlike Jacob 4's faint-letter run); text throughout was
  clean and legible.
- **Footnote 5s (873) — new finding:** "Como diesiocho siglos" (for
  "dieciocho") — confirmed at zoom (`pages_1920/page_0164.png`); no
  1886 comparison possible (editorial footnote, no apparatus there).
  New entry logged. Block 2 had the silently-corrected "dieciocho" —
  synced back to "diesiocho" to match Block 1 and the image.
- **Footnote 5u (875)** — both blocks had "Ether 4:16" (no accent),
  image confirms "Éther" (accented) — our own transcription slip,
  fixed silently in both blocks.
- **Footnote key format** — `librodm_foot.txt` had "5-2d:" (colon)
  instead of the standard "5-2d," (comma) — silent fix, our own
  data-entry artifact, matches the same pattern already seen in past
  chapters (1 Nefi 7's "7b:"/"7c:").
- **v.77 — new finding:** the verse number "77" prints with NO period
  after it ("77 Y cuando llegue"), unlike every other verse number in
  the chapter; confirmed at 6x zoom — genuinely no ink, not a speck.
  Cross-checked 1886 at the same location
  (`pages_1886/page_0162.png`, book page 144) and it correctly prints
  "77." with the period — confirmed 1920-exclusive. New entry logged,
  preserved as printed (no period added).
- **Several ambiguous cross-reference letters** (5-3j/916, 5-4b/934,
  and others across this long chapter) were hard to read directly at
  zoom; all cross-checked against Block 2's already-resolved values and
  confirmed already correct — no changes. This is now a well-
  established, reliable pattern for this project's tiny superscript
  footnote letters.
- **All other footnotes** — checked against the image and against
  Block 2 (`librodm.txt` lines 855-939), all match. The usual comma-
  for-hyphen pattern recurs throughout this citation-heavy chapter, not
  flagged.

**Errors logged this unit:** two new entries — footnote 5s/873
"diesiocho" and v.77's missing verse-number period — both in `errors
in 1920.txt`. Three silent fixes (our own transcription slips/
formatting, not 1920 print errors): footnote 5u/875's accent, the
5-2d key-format colon→comma, and Block 2's "dieciocho"→"diesiocho"
sync for footnote 873.
**Flagged/open (needs editor's eyes):** none.

---

# Jacob 6 (2026-09-18)

Pages: file 0169 (book 147, tail end — CAP 6 heading + v.1-2) - file
0170 (book 148, v.2 tail-11) - file 0171 (book 149, v.12-13, tail end
before CAP 7 heading). `librodm.txt` lines 6994-7050. 13 verses,
footnotes a-o (15 letters, numbers 939-953).

- **v.1-13** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly. No errors found — a clean chapter.
- **Footnote 6m (951)** "Mosíah 3:25,27" — double-checked the accent
  given the ongoing Mosíah/Mosiah pattern; an initial narrow crop cut
  off the accent mark, but a wider capture confirmed it's genuinely
  present, matching the transcription. No error.
- **All footnotes (6a-6o)** — checked against the image and against
  Block 2 (`librodm.txt` lines 939-954), all match exactly.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

---

# Jacob 7 (2026-09-18) — final chapter of the Book of Jacob

Pages: file 0171 (book 149, tail end — CAP 7 heading + v.1-8 start) -
file 0172 (book 150, v.8 tail-20) - file 0173 (book 151, v.21-27, tail
end before "LIBRO DE ENOS" heading). `librodm.txt` lines 7052-7170. 27
verses (the Sherem confrontation), footnotes a-s (19 letters, numbers
954-972).

- **v.1-27** — checked word-for-word against all three page images,
  matches `librodm.txt` exactly except for two silent fixes below.
- **v.27** "Adios" (for "Adiós") — already logged in `errors in
  1920.txt`, re-confirmed against the image.
- **v.19 — new finding, silent fix:** `librodm.txt` had "dan
  testimonio de **El**." (unaccented article) where the image clearly
  shows "de **Él**." (accented pronoun, referring to Christ) — our own
  accent slip, fixed to match the image.
- **Footnote 7n (967) — new finding, silent fix:** both blocks were
  missing an entire leading citation, "Versículo 26; Enos 1:14,20;",
  that the image (`pages_1920/page_0173.png`, confirmed at zoom)
  clearly prints before "Jarom 1:6; Mosíah 10:11-18...". Our own
  dropped text, not a 1920 print issue — restored in both blocks. This
  is the third instance this proofread pass of a whole citation
  fragment having gone missing from a footnote (after Jacob 1d/797 and
  Jacob 2w/826) — worth flagging as a pattern for the editor's
  awareness, though each individual case has already been fixed.
- **Footnote 7n's "Mosíah"** — double-checked the accent given the
  ongoing Mosíah/Mosiah pattern; confirmed present in the image at 5x
  zoom, matching the transcription. No error.
- **All other footnotes (7a-7m, 7o-7s)** — checked against the image
  and against Block 2 (`librodm.txt` lines 954-973), all match.

**Errors logged this unit:** none new as a standalone entry. Two silent
fixes (our own transcription slips, not 1920 print errors): v.19's
"El" → "Él" accent, and footnote 7n/967's missing leading citation
restored in both blocks.
**Flagged/open (needs editor's eyes):** none directly, but see the
pattern note above — three separate "whole citation fragment dropped
from a footnote" fixes across Jacob 1, 2, and 7 in this pass might be
worth a broader spot-check of other long multi-citation footnotes
elsewhere in the document, at the editor's discretion.

**The Book of Jacob is now completely proofread, chapters 1 through
7.** Next unit: Enos 1, the single-chapter Book of Enos.

---

# Enos 1 (2026-09-18) — the Book of Enos (single chapter)

Pages: file 0174 (book 152, "LIBRO DE ENOS." title + CAP 1 heading +
v.1-11) - file 0175 (book 153, v.12-21 start) - file 0176 (book 154,
v.21 tail-27, tail end before "LIBRO DE JAROM" heading). `librodm.txt`
lines 7173-7287. Book title block + 27 verses, footnotes a-m (13
letters, numbers 973-985).

- Book title block ("LIBRO DE ENOS.") and **v.1-27** — checked word-
  for-word against all three page images, matches `librodm.txt`
  exactly.
- **v.21** "cocechaba" (for "cosechaba") — already logged in `errors in
  1920.txt`, re-confirmed against the image. **v.23** "rapidamente" —
  already covered by the "-mente sin tilde" master entry.
- **Footnote 1c (975)** "Versículos 15-18; Véase c, II Nefi 27" — the
  tiny cross-reference letter looked like it could be "e" on a first
  pass; cross-checked against Block 2's already-resolved value ("Véase
  682", which is footnote 27c) — confirms "c" was already correct. No
  change.
- **All other footnotes (1a, 1b, 1d-1m)** — checked against the image
  and against Block 2 (`librodm.txt` lines 973-986), all match exactly.

**Errors logged this unit:** none.
**Flagged/open (needs editor's eyes):** none.

**The Book of Enos is now completely proofread.** Next unit: Jarom 1,
the Book of Jarom (also a single chapter).

---

# Alma 27 (2026-09-22)

Pages: file 0340-0343 (book 318-321). `librodm.txt` lines 14367-14494
(chapter heading + v.1-30). Footnotes 27a-27z (2343-2368), numbers
2343-2372 checked against Block 1 (`librodm_foot.txt` lines 2583-2611)
and Block 2 (`librodm.txt` lines 30652-30682).

- **v.1-8, v.10-30 and the CAPÍTULO 27 heading** — checked word-for-word
  against all four page images (340-343), matches `librodm.txt` exactly.
- **v.9** "que haya esclavos entre ellos por tanto, descendamos" — the
  image shows a raised dot between "ellos" and "por tanto" that the
  transcription had dropped entirely (no punctuation at all). Compared
  the dot's shape/height against a known semicolon elsewhere on the same
  page (v.34, "hermanos ; no consentirían") — the 1920 mark is the same
  height as a semicolon's upper dot, with the lower comma-tail apparently
  failing to ink. 1886 (page 333) confirms a semicolon at this exact
  clause break ("esclavos entre ellos; por tanto,descendamos"). Fixed
  silently in `librodm.txt` to "entre ellos; por tanto," — not logged
  (missing punctuation restored to match the image/1886, not a wrong
  word).
- **v.2** "Ante-Nefi-Lehi" and "destuirles" — already logged in `errors
  in 1920.txt`, both re-confirmed against the image.
- **v.13** "secedió" and "habío" — already logged, both re-confirmed.
- **v.16** "él sus hermanos" (missing "y") — already logged, re-confirmed.
- **v.21** "Anti-Nefi-Lehi" spelled correctly here (unlike v.2) —
  matches the image and matches 1886; consistent with the existing
  errors-log note distinguishing this instance from v.2's error.
- **v.29** "cimitarra" — the image glyph looks like "cim'tarra" (the "i"'s
  stem/dot printed as a stray floating tick between "m" and "t"), but
  this is a print-ink defect, not a real spelling variant: `librodm.txt`
  already correctly reads "cimitarra" here, matching all 10 other
  instances of the word elsewhere in the document and matching 1886.
  No change needed.
- **Footnote 27z (2368)** "Alma 24:20-23; 27:3." — the 1920 image itself
  prints this oddly ("24:20-23, 27; 3."), but the 1879 English (page 325)
  confirms this is two separate citations ("Alma 24:20—23." then "27:3.",
  i.e. Alma 24:20-23 AND Alma 27:3) — `librodm_foot.txt`/Block 2 already
  join them correctly with a semicolon per house style (rule 21). No
  change needed.
- **All other footnotes (27a, 27c-27y, plus the chapter-26 continuation
  footnotes 26-2b through 26-2f printed at the top of page 340)** —
  checked against the images and against Block 1/Block 2, all match
  exactly, including the hyphenated-consecutive-verse-range house style
  (e.g. 27q's "23-24,26" and "35:1-2...13-14" vs. the image's plain
  comma-separated "23,24,26"/"1,2...13,14").

**Errors logged this unit:** none new. One silent fix: v.9's missing
semicolon between "ellos" and "por tanto" restored (see above).
**Flagged/open (needs editor's eyes):** none.

**Alma 27 is now completely proofread.** Next unit: Alma 28.

---

# Alma 28 (2026-09-22)

Pages: file 0343-0344 (book 321-322). `librodm.txt` lines 14494-14554
(chapter heading + v.1-14). Footnotes 28a-28j (2369-2378), checked
against Block 1 (`librodm_foot.txt` lines 2610-2619) and Block 2
(`librodm.txt` lines 30679-30688).

- **CAPÍTULO 28 heading, v.1-14, all footnote citation text (a-j)** —
  checked word-for-word against both page images (343-344), matches
  `librodm.txt` exactly.
- **v.5 "doliendose"** — already logged, see `errors in 1920.txt`
  ("Alma 28:5 doliendose (doliéndose) (doliéndose en 1886)").
- **v.11 "putrificándose"** — nonstandard spelling, but checked 1886
  (`pages_1886/page_0336.png`) and it reads the identical
  "putrificándose" — shared archaic spelling, not a 1920-exclusive
  error, no log entry.
- **Stray dot between "absorta" and "por" (Alma 27:28, tail end of
  this page range, already covered by the Alma 27 unit)** — a small
  mid-height dot sits between the words with no baseline weight;
  print-debris speck, not a real character (transcription correctly
  has no mark there already). No change needed.
- **Block 2 cross-reference bug found and fixed**: footnote 2373
  (28e, body v.6 "ayuno y oración") is `Véase t, Mosíah 27` in Block
  1 — Mosíah 27's own footnote t (sequence 1559) is the fasting/prayer
  cross-reference list that explicitly cites "Alma 28:6" among its
  targets, confirming it's the right one. Block 2 had resolved this to
  `Véase 2362` instead, which is *Alma* 27's own footnote t (a
  same-letter, wrong-book collision — Alma 27 also has its own "t").
  Fixed `librodm.txt` line 30683 to `2373: Véase 1559.` Same recurring
  cross-reference-resolution bug pattern noted repeatedly during the
  Mosíah pass.
- **Footnotes 2370 and 2375** (both `Véase q, Alma 27`) — correctly
  resolved to 2359 (Alma 27's own q); this one is same-book so no bug.
  **Footnote 2371** (`Véase h, Omni 1`) — correctly resolved to 1003
  (Omni 1's own h, about the location of Zarahemla — thematically
  matches "país de Zarahemla" in the body). Both double-checked.

**Errors logged this unit:** none new (v.5 and v.11 both already
covered, see above). One Block 2 resolution bug fixed (2373, detailed
above).
**Flagged/open (needs editor's eyes):** none.

**Alma 28 is now completely proofread.** Next unit: Alma 29.

---

# Alma 29 (2026-09-22)

Pages: file 0344-0346 (book 322-324). `librodm.txt` lines 14555-14626
(chapter heading + v.1-17). Footnotes 29a-29j (2379-2388), checked
against Block 1 (`librodm_foot.txt` lines 2620-2629) and Block 2
(`librodm.txt` lines 30689-30698).

- **CAPÍTULO 29 heading, v.1-17, all footnote citation text (a-j)** —
  checked word-for-word against all three page images (344-346),
  matches `librodm.txt` exactly.
- **v.4 "qne"** — already logged, see `errors in 1920.txt` ("Alma
  29:4 qne (que) (que en 1886)").
- **Transcription slip fixed (not a 1920 error)**: Block 1 footnote
  29a (`librodm_foot.txt` line 2620) read "Véase j, Mosiah 3." with
  no accent; the image (`pages_1920/page_0345.png`, high-zoom crop)
  clearly prints "Mosíah" accented — confirmed unambiguous at 5-8x
  zoom (curved accent mark clearly separate from the dot of the í),
  and the very next footnote on the same page (29f, "Mosíah
  27:11-31") already has the accent correctly, so this was an
  isolated transcription typo, not a print defect. Fixed to "Véase
  j, Mosíah 3." Also double-checked the target letter itself (looked
  like a plain "i" at low zoom, confirmed at 8x zoom to have the
  hooked descender of an italic "j" — matches Block 1's "j" and
  Block 2's resolution).
- **Block 2 cross-references double-checked, all correct**: 2379
  (`Véase j, Mosíah 3` → 1105) — Mosíah 3's own j explicitly lists
  "Alma 29:5" among its citations, confirming the match; 2380 (`Véase
  l, II Nefi 2` → 271) — II Nefi 2's own l explicitly lists "Alma 29"
  among its citations; 2388 (`Véase b, II Nefi 5` → 292) — thematic
  match (país de Nefi / land-settlement citations). No resolution
  bugs found in this chapter (unlike Alma 28's).

**Errors logged this unit:** none new (v.4 already covered, see
above). One silent transcription fix (29a's missing accent on
"Mosíah", detailed above).
**Flagged/open (needs editor's eyes):** none.

**Alma 29 is now completely proofread.** Next unit: Alma 30.

---

# Alma 30 (2026-09-22)

Pages: file 0346-0352 (book 324-330). `librodm.txt` lines 14627-14886
(chapter heading + v.1-60, the full Korihor chapter). Footnotes 30a-30z
plus 30-2a through 30-2k (2389-2425, 37 total), checked against Block 1
(`librodm_foot.txt` lines 2630-2667) and Block 2 (`librodm.txt` lines
30699-30736).

- **CAPÍTULO 30 heading, v.1-60, all footnote citation text** — checked
  word-for-word against all seven page images (346-352), matches
  `librodm.txt` exactly.
- **Already-logged errors confirmed present, not re-decided**: v.31
  "ingreídas", v.35 "enagñar", v.36 "Corihor", v.53 "engaño", v.57
  "inmediamente", v.59 "aqui", footnote 30-2e (2419) "Versiculos"
  missing tilde — all present in the image exactly as already
  documented in `errors in 1920.txt`.
- **Transcription slip fixed (not a 1920 error)**: Block 1 footnote
  30r (`librodm_foot.txt` line 2647) read "Véase c, Mosiah 6." with
  no accent; the image (`pages_1920/page_0349.png`, zoomed) clearly
  prints "Mosíah" accented. Same pattern as Alma 29a's fix last unit.
  Fixed to "Véase c, Mosíah 6."
- **New error logged**: footnote 30z (2414), attached to "escrituras"
  in v.44, reads "Copias del las planchas de bronce; Alma 63:12." —
  "del" (de+el, masculine singular) doesn't agree with "las planchas"
  (feminine plural). Confirmed at high zoom
  (`pages_1920/page_0350.png`) that the print genuinely says "del
  las", not a smudge/print-defect misread. Only instance of "del las"
  anywhere in `librodm.txt`/`librodm_foot.txt` (grepped). 1886 has no
  footnote apparatus at all on the parallel page
  (`pages_1886/page_0342.png`), so no direct 1886 comparison was
  possible — logged on internal grammar/isolation grounds alone. Added
  to `errors in 1920.txt`.
- **Block 2 cross-references, systematically checked (this chapter has
  many)**: 2390 (`Véase q, Alma 27`→2359) — self-citing "30:1,19" in
  the target's own text confirms it; 2393 (`Véase t, Mosíah 27`→1559)
  — same fasting-topic footnote confirmed for Alma 29 last unit,
  correct here too; 2394 (`Véase o, II Nefi 25`→653) — matches
  "keep the law of Moses until fulfilled" theme; 2399 (`Véase g, Alma
  27`→2349) — Alma 27:2-3, matches Jershon/Ammón's-people theme; 2401
  and 2403 (`Véase g, Mosíah 26`→1520, both instances, internally
  consistent) — Sumo Sacerdote definition; 2402 (`Véase m, Alma
  2`→1654) — país de Gideón; 2404 (`Véase h, Omni 1`→1003) — país de
  Zarahemla, same target already confirmed for Alma 28; 2406 (`Véase
  c, Mosiah 6`→1141) — Sacerdotes y Maestros ordination; 2408 (`Véase
  c, Alma 11`→1860) — self-citing "Alma 30:33" confirms it (the
  senine); 2425 (`Véase k, I Nefi 15`→134) — great gulf/misery, matches
  "infierno". **No resolution bugs found** — every cross-book
  reference checked out correct.

**Errors logged this unit:** one new (footnote 30z "Copias del las
planchas de bronce", detailed above). Seven already-logged errors
confirmed present (see above), not re-logged.
**Flagged/open (needs editor's eyes):** none.

**Alma 30 is now completely proofread.** Next unit: Alma 31.

---

# Alma 31 (2026-09-22)

Pages: file 0352-0355 (book 330-333). `librodm.txt` lines 14887-15037
(chapter heading + v.1-38, the Rameúmptom/Zoramite chapter). Footnotes
31a-31x (2426-2449, 24 total), checked against Block 1
(`librodm_foot.txt` lines 2668-2691) and Block 2 (`librodm.txt` lines
30737-30760).

- **CAPÍTULO 31 heading, v.1-38, all footnote citation text** — checked
  word-for-word against all four page images (352-355), matches
  `librodm.txt` exactly.
- **Already-logged errors confirmed present, not re-decided**: v.7
  "Zoranitas", footnote i (2434) "Alma 39:42" citation typo, v.13
  "siangoga", v.32 "conolarás" — all present in the image exactly as
  already documented in `errors in 1920.txt`.
- **New error logged**: v.12 "he aqui" (missing accents on both "he"
  and "aquí") — this resolves one of the 4 instances left unverified
  since the Alma 32:37 "empieze" audit flagged 8 total unaccented
  "he aqui" instances document-wide (this one was line 14932 at the
  time of that finding). Checked 1886 (`pages_1886/page_0345.png`,
  book page 327/file 345): reads "hé aquí" with both accents present
  — 1920-exclusive error, confirmed at zoom
  (`pages_1920/page_0353.png`). Added to `errors in 1920.txt`. (Note:
  of the other 3 unverified instances from that list — lines 6631,
  14880, 15147 — line 14880 turned out to already be the
  previously-logged Alma 30:59 "aqui"; the other two are outside this
  unit's range and remain unverified.)
- **Block 2 cross-references, systematically checked**: 2426, 2430,
  2435 (all `Véase 2j, Alma 30`→2424, self-citing "Alma 31:1-4,7-12…"
  in the target — confirms all three); 2428, 2431 (`Véase h, Omni
  1`→1003, país de Zarahemla, same target as Alma 28/30); 2429
  (`Véase g, Alma 27`→2349, país de Jershon, same as Alma 30's
  target); 2432 (`Véase c, Alma 8`→1790, self-citing "Alma 31:6" —
  confirms it, país de Melek); 2436 (`Véase o, II Nefi 25`→653, ley
  de Moisés, same as Alma 30); 2437 (`Véase e, II Nefi 32`→783, the
  "pray always" chapter, matches "pedir y suplicar"); 2438 (`Véase u,
  Alma 16`→2046, self-citing "31:12-13" — confirms it, sinagogas).
  **No resolution bugs found.**

**Errors logged this unit:** one new (v.12 "he aqui", detailed above).
Four already-logged errors confirmed present (see above), not
re-logged.
**Flagged/open (needs editor's eyes):** none.

**Alma 31 is now completely proofread.** Next unit: Alma 32.

---

# Alma 32 (2026-09-22)

Pages: file 0355-0359 (book 333-337). `librodm.txt` lines 15038-15221
(chapter heading + v.1-43, the "seed of faith" chapter). Footnotes
32a-32t (2450-2469, 20 total), checked against Block 1
(`librodm_foot.txt` lines 2692-2711) and Block 2 (`librodm.txt` lines
30761-30780).

- **CAPÍTULO 32 heading, v.1-43, all footnote citation text** — checked
  word-for-word against all five page images (355-359), matches
  `librodm.txt` exactly.
- **Already-logged errors confirmed present, not re-decided**: v.1
  "impezaron", v.2 "émpezaron", v.13 "slavo", v.21 "Y ahoras, egún",
  v.26 "conocimente" and "conocimiente" (two distinct misspellings in
  the same verse, both separately logged), v.37 "cerzca", "empieze",
  and "he aqui" ×2, v.40/41 "preveyendo" ×2 — all present in the image
  exactly as already documented.
- **Two new errors logged**:
  - v.4 "habado" for "hablado" (missing "l") — checked 1886
    (`pages_1886/page_0348.png`, book page 330/file 348): reads
    "hablado" correctly. Only instance of "habado" anywhere in
    `librodm.txt`. 1920-exclusive error, added to `errors in 1920.txt`.
  - v.27 "he aqui" (missing both accents) — checked 1886
    (`pages_1886/page_0350.png`, book page 332/file 350): reads "hé
    aquí" with both accents. This is the line-15147 instance from the
    original 8-instance "he aqui" list (see Alma 32:37's entry in
    `errors in 1920.txt`) — noted as still-unverified in last unit's
    log entry, now resolved. 1920-exclusive error, added. (Of the
    original list, only line 6631 remains unverified — outside this
    project's current sequential range.)
- **Silent fix (footnote separator punctuation, not logged per house
  style)**: Block 1 footnote 32t read "Véase b I Nefi 8." missing the
  comma after "b" — confirmed the image (`pages_1920/page_0359.png`,
  zoomed) prints "Véase b, I Nefi 8." with the comma. Fixed in
  `librodm_foot.txt`.
- **Block 2 cross-references, systematically checked**: 2450, 2452,
  2456, 2458 (all `Véase u, Alma 16`→2046, sinagogas, same target
  reused from Alma 31); 2461, 2463 (`Véase h, II Nefi 31`→775,
  "persevere hasta el fin" / enduring-to-the-end citations); 2469
  (`Véase b, I Nefi 8`→41, Lehi's tree-of-life dream — matches the
  fruit imagery in v.42). **No resolution bugs found.**

**Errors logged this unit:** two new (v.4 "habado", v.27 "he aqui",
detailed above). Ten already-logged errors confirmed present (see
above), not re-logged. One silent footnote-punctuation fix (32t).
**Flagged/open (needs editor's eyes):** none.

**Alma 32 is now completely proofread.** Next unit: Alma 33.

---

# Alma 33 (2026-09-22)

Pages: file 0359-0361 (book 337-339). `librodm.txt` lines 15222-15307
(chapter heading + v.1-23, Zenos/Zenock prayer and prophecy chapter).
Footnotes 33a-33m (2470-2482, 13 total), checked against Block 1
(`librodm_foot.txt` lines 2712-2724) and Block 2 (`librodm.txt` lines
30781-30793). Note: v.1 was already independently confirmed clean by
the 2026-09-12 book-page-337 spot-audit (`workspace/diff1920ocr-trans.md`).

- **CAPÍTULO 33 heading, v.1-23, all footnote citation text** — checked
  word-for-word against all three page images (359-361), matches
  `librodm.txt` exactly.
- **Already-logged errors confirmed present, not re-decided**: v.20
  "quiseron", v.22 "juzados", v.23 "alijeren" — all present in the
  image exactly as already documented.
- **Silent fix (footnote punctuation, not logged per house style)**:
  Block 1 footnote 33i was missing its trailing period ("Véase h, I
  Nefi 19" with nothing after); confirmed the image
  (`pages_1920/page_0360.png`, zoomed) prints "Véase h, I Nefi 19."
  with the period. Fixed in `librodm_foot.txt`.
- **Note for the editor, not an error**: footnote 33c ("Copia de las
  planchas de bronce") correctly has singular "Copia" and grammatical
  "de las" in both image and transcription — worth noting only because
  it confirms Alma 30z's "Copias **del** las planchas" (logged last
  unit) really is an isolated 1920 misprint, not a recurring pattern in
  this footnote's stock phrasing.
- **Block 2 cross-references, systematically checked**: 2471 (`Véase
  u, Alma 16`→2046, sinagogas, same target reused again); 2473, 2476,
  2478 (all `Véase h, I Nefi 19`→176, self-citing "Alma 33:3,13,15;
  34:7" — confirms all three, the Zenos citations); 2474 (`Véase e, II
  Nefi 32`→783, prayer chapter, same as Alma 31); 2479 (`Véase g, I
  Nefi 19`→175, self-citing "Alma 33:15" — confirms it, the Zenock
  citation); 2481 (`Véase f, II Nefi 2`→265, atonement theme, matches
  "expiación"); 2482 (`Véase d, II Nefi 2`→263, resurrection theme,
  matches "resurrección"). **No resolution bugs found.**

**Errors logged this unit:** none new. Three already-logged errors
confirmed present (see above), not re-logged. One silent
footnote-punctuation fix (33i).
**Flagged/open (needs editor's eyes):** none.

**Alma 33 is now completely proofread.** Next unit: Alma 34.

---

# Alma 34 (2026-09-22)

Pages: file 0361-0365 (book 339-343). `librodm.txt` lines 15309-15472
(chapter heading + v.1-41, Amulek's discourse on the atonement).
Footnotes 34a-34z plus 34-2a (2483-2509, 27 total), checked against
Block 1 (`librodm_foot.txt` lines 2725-2751) and Block 2 (`librodm.txt`
lines 30794-30820).

- **CAPÍTULO 34 heading, v.1-41, all footnote citation text** — checked
  word-for-word against all five page images (361-365), matches
  `librodm.txt` exactly except for the findings below.
- **Already-logged errors confirmed present, not re-decided**: v.2
  "se entre" and "abundantantemente", v.7 "Zenoch", v.11
  "sacrificiar", footnote k (2493) "Versiculos" missing tilde, v.28
  "despresiareis", v.31 "arrepentiereis" and "vostros", v.40
  "vilipendieis" — all present in the image exactly as already
  documented.
- **v.8 "expiará" — false alarm, retracted.** Initially misread as
  "explará" (took the "i" for an "l") from the base zoom crop and
  logged as a restored misprint. The editor caught this by comparing
  the letter directly against known "i" and "l" shapes elsewhere on
  the page from their own PDF viewer and pointed out the letterform
  didn't match this page's other "l"s. Checking Google's OCR text
  (`google_text_1920/page_0362.txt`, line 19) independently confirms
  "expiará" — which should have been checked first, per
  [[feedback_stray_mark_google_ocr_order]], before trusting an
  ambiguous zoom read. Reverted `librodm.txt` back to "expiará" and
  removed the `errors in 1920.txt` entry. No error here; the original
  transcription was already correct.
- **Two more new errors logged** (these remain confirmed, unaffected
  by the v.8 retraction above):
  - v.36 "que el justo se sentará es su reino" — "es" for "en" (single-
    letter swap). Checked 1886 (`pages_1886/page_0357.png`, book page
    339/file 357): reads "se sentará en su reino" correctly.
    1920-exclusive, confirmed at zoom.
  - v.39 "he aqui" (missing both accents) — checked 1886 (same page,
    357): reads "hé aquí" with both accents. 1920-exclusive, confirmed
    at zoom (`pages_1920/page_0365.png`).
  - Footnote 34u: "Sobre las planchas de bronce y otros planchas de
    metal" — "otros" (masculine) doesn't agree with "planchas"
    (feminine plural). Confirmed at zoom
    (`pages_1920/page_0364.png`) that the print genuinely says "otros
    planchas". Only instance in the document. The 1886 pages for this
    chapter carry no footnote apparatus at all, so no direct 1886
    comparison was possible — logged on internal grammar/isolation
    grounds alone, same basis as Alma 30z's "del las" last similar
    case.
- **Three silent fixes (footnote punctuation/accents, not logged per
  house style)**: footnote 34g was missing its comma ("Véase f II
  Nefi 2" → "Véase f, II Nefi 2"); footnotes 34s and 34y were each
  missing the accent on "Mosíah" ("Mosiah 4"/"Mosiah 5" →
  "Mosíah 4"/"Mosíah 5") — both confirmed accented in the image at
  zoom, same recurring transcription-slip pattern as Alma 29a and
  Alma 30r.
- **Block 2 cross-references, systematically checked**: 2489, 2491
  (both `Véase f, II Nefi 2`→2481, a chained reference to Alma 33's
  own l-footnote, which itself resolves to 265 — verified the chain
  terminates correctly, not a bug); 2495 (`Véase o, II Nefi 25`→653,
  ley de Moisés, same target reused); 2499 (`Véase 2m, Alma 12`→1921,
  self-citing "Alma 34:15-16" — confirms it); 2500, 2508 (both `Véase
  e, II Nefi 32`→783, prayer chapter); 2501 (`Véase l, Mosíah 4`→1125,
  caring-for-the-poor theme, matches "despresiareis al indigente");
  2504 (`Véase 2a, Alma 12`→1909, self-citing "Alma 34:32-35" —
  confirms it); 2505 (`Véase i, II Nefi 9`→366, eternal-torment theme,
  matches "todo poder sobre vosotros"); 2506 (`Véase r, Alma 7`→1784,
  self-citing "Alma 34:36" — confirms it); 2507 (`Véase e, Mosíah
  5`→1131, taking-Christ's-name theme, self-citing "34:38" — confirms
  it). **No resolution bugs found.**

**Errors logged this unit:** three new (v.36 "es su reino", v.39 "he
aqui", footnote 34u "otros planchas" — all detailed above). v.8
"explará" was logged, then retracted the same session after the
editor's correction — see note above; not counted. Nine already-logged
errors confirmed present, not re-logged. Three silent fixes (footnotes
34g, 34s, 34y).
**Flagged/open (needs editor's eyes):** none.

**Alma 34 is now completely proofread.** Next unit: Alma 35.

---

# Alma 35 (2026-09-22)

Pages: file 0365-0367 (book 343-345). `librodm.txt` lines 15474-15545
(chapter heading + v.1-16, Zoramites vs. people of Ammón). Footnotes
35a-35r (2510-2527, 18 total), checked against Block 1
(`librodm_foot.txt` lines 2752-2769) and Block 2 (`librodm.txt` lines
30821-30838).

- **CAPÍTULO 35 heading, v.1-16, all footnote citation text** — checked
  word-for-word against all three page images (365-367), matches
  `librodm.txt` exactly except for the findings below.
- **Already-logged errors confirmed present, not re-decided**: Block 1
  footnote 2j "Alma 3." (should be Alma 30, per the existing entry
  citing 1879 Pratt), footnote j "Alma 30.", v.11 "Lmananitas" and
  "preparacones", v.14 "arrpintieron" and "tenian", v.15 "curazones"
  — all present exactly as already documented.
- **Two transcription slips fixed (not 1920 errors)**:
  - Footnote 35j (2519), attached to "pueblo de Ammón" in v.13: both
    Block 1 and Block 2 read "Alma 27:6" — confirmed at high zoom
    (`pages_1920/page_0366.png`) the print clearly shows "Alma
    27:26" (a dropped "2"). "Alma 27:26" is also the exact citation
    used repeatedly elsewhere for this same "pueblo de Ammón" phrase
    (Alma 28a, 30a, 30l, 35d, 35g), confirming it's the right number.
    Fixed both blocks.
  - Footnote 35m (2522), attached to "adelante" in v.13 (referring
    forward to the war narrative): both blocks had "Alma 43:44"
    (colon) — confirmed at zoom the print shows "Alma 43; 44"
    (semicolon), i.e. two chapter-level citations, not a verse
    reference. Alma 30's own 2j footnote (2424) independently
    confirms this reading — it lists "43:4-6,13,20,44" among its own
    citations, i.e. chapters 43 and 44 both being relevant to this
    war narrative. Fixed both blocks to "Alma 43; 44." matching the
    house-style semicolon-between-chapters pattern seen in Alma
    30f/30-2j.
- **Block 2 resolution bug found and fixed**: footnote k (2520,
  attached to "país de Jershon" in v.13) is `Véase g, Alma 27` in
  Block 1 — Alma 27's own g (2349, "Versículos 2-3", the Jershon-grant
  passage, same target already confirmed for Alma 30k/31d) is clearly
  the right one. Block 2 had it resolved to 2352 instead, which is
  Alma 27's **j** (not g) — "Alma 19:14,17", an unrelated Lamanite-
  conversion citation with no connection to Jershon. A same-chapter,
  wrong-letter mix-up rather than the usual wrong-book collision.
  Fixed `librodm.txt` line 30831 to `2520: Véase 2349.`
- **Other Block 2 cross-references, checked**: 2510, 2512, 2527 (all
  `Véase g, Alma 27`→2349, correctly this time — see bug above for
  the one that wasn't); 2511, 2514, 2518, 2525 (all `Véase 2j, Alma
  30`→2424, self-citing "35:2-3,7-11,13-14" and the "43…44" war
  chapters — confirms all four, including cross-validating the 35m
  fix above); 2517 (`Véase l, Mosíah 4`→1125, poor/needy theme,
  matches feeding/clothing the Zoramite refugees); 2521 (`Véase c,
  Alma 8`→1790, self-citing "Alma 31:6", país de Melek); 2524 (`Véase
  h, Omni 1`→1003, país de Zarahemla). All correct.

**Errors logged this unit:** none new (all findings this unit were
transcription slips or a Block 2 bug, not genuine 1920 print errors).
Seven already-logged errors confirmed present, not re-logged. Two
silent footnote-citation fixes (35j digit, 35m punctuation) and one
Block 2 resolution bug fixed (35k/2520).
**Flagged/open (needs editor's eyes):** none.

**Alma 35 is now completely proofread.** Next unit: Alma 36.

---

# Alma 36 (2026-09-22/23)

Pages: file 0367-0369 (book 345-347). `librodm.txt` lines 15547-15671
(subtitle "Mandamientos de Alma á su hijo Helamán" + v.1-30, Alma's
conversion account to Helamán). Footnotes 36a-36z plus 36-2a
(2528-2554, 27 total), checked against Block 1 (`librodm_foot.txt`
lines 2770-2798) and Block 2 (`librodm.txt` lines 30839-30867).

- **Chapter heading/subtitle, v.1-30, all footnote citation text** —
  checked word-for-word against all three page images (367-369),
  matches `librodm.txt` exactly except for the finding below.
- **Already-logged errors confirmed present, not re-decided**: v.3
  "mió", v.7 "nuestos", v.8 "Lavántate", v.18 "mí", footnote w's
  "Alma 19:13-14,30" citation-punctuation issue, v.30 "prosperaéis" —
  all present in the image exactly as already documented.
- **Block 2 resolution bug found and fixed**: footnote g (2534),
  attached to "santo ángel" in v.6, is `Véase e.` in Block 1 — a
  same-chapter reference meaning Alma 36's own e (2532, "Mosíah
  27:11-27", the young-Alma-and-sons-of-Mosíah conversion account —
  a direct thematic match for "santo ángel"). Block 2 had it resolved
  to 2514 instead, which is *Alma 35's* own e (a different chapter,
  war-narrative content, no connection to angels) — the same
  same-letter/wrong-chapter collision pattern already seen a few
  units back (Alma 28's footnote 2373). Fixed `librodm.txt` line
  30845 to `2534: Véase 2532.`
- **Mosíah/Mosiah accent instances — resolved by the editor's own
  look.** This chapter's footnotes cite "Mosíah" (mostly chapter 27,
  plus 5 and 23) an unusually large number of times (14+), several
  sitting right at the edge of legibility in the base scan; my own
  zoom crops were giving contradictory reads on repeat attempts at
  the same word, so I left everything as transcribed and flagged it.
  The editor checked the page directly and confirmed only **36j**
  ("Mosiah 27:16") is genuinely unaccented — every other instance in
  the chapter carries the accent. Block 1 already had 36j unaccented
  (correct) and 36k/36x/36z accented (correct), but 36d and 36v were
  transcribed unaccented — fixed both to "Mosíah". Block 2 correctness
  was never in question either way: all four "Mosíah 5" Véase targets
  (36d/36t/36v/36x) resolve to the same terminal footnote (1129,
  Mosíah 5c) regardless of the Block 1 accent.
- **Other Block 2 cross-references, checked**: 2528, 2554 (both
  `Véase h, II Nefi 1`→253, self-citing "Alma 36:1,30; 37:13" —
  confirms both); 2530, 2553 (both `Véase p, Mosíah 23`→1462,
  consistent target for the two "...en el postrer día" phrases in
  v.3/v.28); 2531, 2547, 2549, 2551 (all `Véase c, Mosíah 5`→1129,
  the four instances discussed above); 2541 (`Véase m, Jacob 6`→951,
  eternal-torment doctrine, matches v.12); 2543 (`Véase f, II Nefi
  2`→265, atonement theme, same target as Alma 34); 2544 (`Véase p,
  II Nefi 28`→727, self-citing "Alma 36:18" — confirms it, chains
  imagery). All correct.

**Errors logged this unit:** none new. Six already-logged errors
confirmed present, not re-logged. One Block 2 resolution bug fixed
(36g/2534). Two silent accent fixes (36d, 36v — "Mosiah"→"Mosíah",
resolved by the editor's direct look; see above).
**Flagged/open (needs editor's eyes):** none — the Mosíah/Mosiah
question above was resolved this session.

**Alma 36 is now completely proofread.** Next unit: Alma 37.

---

# Alma 37 (2026-09-23)

Pages: file 0369-0374 (book 347-352). `librodm.txt` lines 15668-15878
(chapter heading + v.1-47, Alma's charge to Helamán about the records,
the 24 Jaredite plates, and the Liahona). Footnotes 37a-37z plus
37-2a through 37-2k (2555-2591, 37 total), checked against Block 1
(`librodm_foot.txt` lines 2799-2836) and Block 2 (`librodm.txt` lines
30868-30905).

- **CAPÍTULO 37 heading, v.1-47, all footnote citation text** — checked
  word-for-word against all six page images (369-374), matches
  `librodm.txt` exactly except for the finding below.
- **Already-logged errors confirmed present, not re-decided**: v.6
  "muchas", v.12 "proposito", v.24 "direcores", v.32 "ensénales",
  v.40 "diarimente", v.42 "afijidos", v.45 "de nos" and "valle de
  Cristo" — all present in the image exactly as already documented.
- **New error logged**: v.9 "hernamos" for "hermanos" — checked 1886
  (`pages_1886/page_0363.png`, book page 345/file 363): reads
  "hermanos" correctly. 1920-exclusive. This is a second, separate
  isolated instance of the identical typo already logged at Alma
  18:20 — distinct location, distinct verse, so logged as its own
  entry per house convention (each location gets its own line even
  when the misprint pattern repeats).
- **Checked, not changed**: footnotes 37-2b and 37-2c ("Los
  Jareditas; Véase [letter], Mosíah 8") — at extreme zoom the target
  letter looked like a plain "i" rather than Block 1's transcribed
  "j". However, Block 1 and Block 2 (independently resolving both to
  1186) agree with each other, and Mosíah 8's own j (1186) explicitly
  says "Véase Libro de Éter" — a direct, obvious match for "Los
  Jareditas" that Mosíah 8's i (1185, unrelated content) doesn't
  have. Given this session's demonstrated unreliability reading these
  particular tiny italic letters (see the Alma 36 Mosíah/Mosiah
  episode), and per the editor's benefit-of-the-doubt guidance, left
  both as already transcribed rather than overriding two
  internally-consistent, content-supported blocks on one shaky zoom
  read.
- **Block 2 cross-references, systematically checked (this chapter
  has many)** — the great majority confirmed by the target footnote
  explicitly self-citing back into Alma 37: 2566/2589 (`Véase 2a, II
  Nefi 9`→384, self-citing "Alma 37:44-45"); 2574/2576/2579/2581/2584
  (all `Véase i, II Nefi 10`→398, self-citing "Alma 37:21-32");
  2573 (`Véase k, Mosíah 8`→1187, self-citing "Alma 37:21-31");
  2559 (`Véase d, I Nefi 5`→27, self-citing "Alma 37:3"); 2568
  (`Véase h, II Nefi 1`→253, self-citing "37:13", same target
  confirmed for Alma 36); 2556 (`Véase f, I Nefi 1`→6, record-keeping
  theme); 2558 (`Véase a, I Nefi 3`→12, brass-plates theme); 2575/2578/2580
  (all `Véase n, Mosíah 8`→1190, seer-stone/24-plates theme); 2577/2582/2583
  (all `Véase j, Mosíah 8`→1186, see note above); 2586 (`Véase e, II
  Nefi 32`→783, prayer chapter); 2587 (`Véase p, Mosíah 23`→1462,
  "postrer día" theme, same target as Alma 36); 2588/2590 (both
  `Véase d, I Nefi 16`→139, Liahona theme); 2591 (`Véase a, I Nefi
  2`→8, promised-land theme). **No resolution bugs found.**

**Errors logged this unit:** one new (v.9 "hernamos", detailed
above). Eight already-logged errors confirmed present, not re-logged.
**Flagged/open (needs editor's eyes):** none.

**Alma 37 is now completely proofread.** Next unit: Alma 38.

---

# Alma 38 (2026-09-23)

Pages: file 0374-0376 (book 352-354). `librodm.txt` lines 15880-15943
(subtitle "Mandamientos de Alma á su hijo Shiblón" + v.1-15). Footnotes
38a-38j (2592-2601, 10 total), checked against Block 1
(`librodm_foot.txt` lines 2837-2846) and Block 2 (`librodm.txt` lines
30906-30915). Short, clean chapter.

- **Chapter subtitle, v.1-15, all footnote citation text** — checked
  word-for-word against all three page images (374-376), matches
  `librodm.txt` exactly.
- **Already-logged error confirmed present, not re-decided**: v.14
  "mís" — present in the image exactly as already documented.
- **Block 2 cross-references, all checked and correct**: 2592 (`Véase
  h, II Nefi 1`→253, same recurring target); 2593 (`Véase h, II Nefi
  31`→775, "persevera hasta el fin" — exact match, same target as
  Alma 32); 2594/2601 (both `Véase 2j, Alma 30`→2424, self-citing
  "38:3" in its list); 2595 (`Véase p, Mosíah 23`→1462, "postrer día"
  theme, same target as Alma 36/37); 2596 (`Véase e, Mosíah 5`→1131,
  born-of-God/take-His-name theme); 2599 (`Véase d, Mosíah 5`→1130,
  "no other way" salvation-only-through-Christ theme); 2600 (`Véase
  m, Mosíah 16`→1323, self-citing "Alma 38:9" directly — confirms it,
  "light and life of the world"). **No resolution bugs found.**

**Errors logged this unit:** none new. One already-logged error
confirmed present, not re-logged.
**Flagged/open (needs editor's eyes):** none.

**Alma 38 is now completely proofread.** Next unit: Alma 39.

---

# Alma 39 (2026-09-23)

Pages: file 0376-0378 (book 354-356). `librodm.txt` lines 15945-16028
(subtitle "Mandamientos de Alma á su hijo Corianton" + v.1-19; Alma 39
verses spill onto file 378, the same page where CAPÍTULO 40 begins).
Footnotes 39a-39g (2602-2608, 7 total), checked against Block 1
(`librodm_foot.txt` lines 2847-2853) and Block 2 (`librodm.txt` lines
30916-30922).

- **Chapter subtitle, v.1-19, all footnote citation text** — checked
  word-for-word against all three page images (376-378), matches
  `librodm.txt` exactly except for the finding below.
- **Already-logged errors confirmed present, not re-decided**: v.11
  "extravíar", v.15 "Christo", v.17 "satisfaceré" — all present in the
  image exactly as already documented.
- **New error logged**: v.18 "necsario" for "necesario" (missing "e")
  — checked 1886 (`pages_1886/page_0370.png`, book page 352/file 370):
  reads "necesario" correctly. Only instance of "necsario" in the
  document. 1920-exclusive.
- **Block 2 cross-references, all checked and correct**: 2602 (`Véase
  2j, Alma 30`→2424, self-citing "39:2,11" in its list — confirms it);
  2603 (`Véase i, II Nefi 28`→720, self-citing "Alma 39:5" directly —
  confirms it). The rest (2604, 2605, 2607, 2608) are direct citations
  or same-chapter references, no book-collision risk. **No resolution
  bugs found.**

**Errors logged this unit:** one new (v.18 "necsario", detailed
above). Three already-logged errors confirmed present, not re-logged.
**Flagged/open (needs editor's eyes):** none.

**Alma 39 is now completely proofread.** Next unit: Alma 40.

---

# Alma 40 (2026-09-23)

Pages: file 0378-0380 (book 356-358). `librodm.txt` lines 16030-16147
(chapter heading + v.1-26, Alma's teaching on the resurrection to
Corianton). Footnotes 40a-40s (2609-2627, 19 total), checked against
Block 1 (`librodm_foot.txt` lines 2854-2872) and Block 2
(`librodm.txt` lines 30923-30941).

- **CAPÍTULO 40 heading, v.1-26, all footnote citation text** — checked
  word-for-word against all three page images (378-380), matches
  `librodm.txt` exactly.
- **Already-logged errors confirmed present, not re-decided**: v.6
  "intérvalo" and "él de", v.9 "intérvalo" ×2 (opens the verse), v.20
  "seran", v.21 "intérvalo", footnote 40c "Eclesiástes" — all present
  in the image exactly as already documented.
- **Checked and confirmed correct (not a repeat of the earlier i/j
  issue)**: footnote 40b's "También j, y, m, II Nefi 9" — the
  "j" glyph looked like a plain "i" at first pass but a tight zoom on
  `pages_1920/page_0378.png` showed the hooked descender that marks
  italic "j" in this font, matching Block 1. Confirmed via Block 2 too
  (II Nefi 9's own j and m both explicitly self-cite "Alma 40:23-26"
  and "40:21-24" respectively).
- **Block 2 cross-references, systematically checked — an unusually
  high proportion confirmed by direct self-citation back into this
  chapter**: 2609/2620/2625 (all `Véase d, II Nefi 2`→263, resurrection
  theme); 2610 (`Mosíah 16:10; Véase d…; También j, y, m, II Nefi
  9`→263 plus 367/370, both self-citing "40:23-26"/"40:21-24,41");
  2612/2616 (both `Véase l, II Nefi 9`→369, self-citing "Alma
  40:12,14" — the "paraíso" references); 2613 (`Véase i, II Nefi
  9`→366, eternal-torment theme); 2614 (`Mosíah 16:2; Véase k, I Nefi
  15`→134, great-gulf/misery theme); 2618/2623 (both `Véase g, Jacob
  4`→846, self-citing "Alma 40:16-21" directly); 2626 (`Véase q, Alma
  12`→1899, self-citing "Alma 40:26" directly). **No resolution bugs
  found** — the cleanest chapter yet for Block 2, likely because so
  much of ch.40's own footnote apparatus is the *target* of citations
  from earlier chapters (II Nefi 9, Jacob 4, Alma 12), making the
  cross-checks unusually easy to verify both directions.

**Errors logged this unit:** none new. Six already-logged errors
confirmed present, not re-logged.
**Flagged/open (needs editor's eyes):** none.

**Alma 40 is now completely proofread.** Next unit: Alma 41.

---

# Alma 41 (2026-09-23)

Pages: file 0381-0382 (book 359-360). `librodm.txt` lines 16151-16221
(chapter heading + v.1-15, Alma's teaching on restoration to
Corianton). Footnotes 41a-41o (2628-2642, 15 total), checked against
Block 1 (`librodm_foot.txt` lines 2873-2887) and Block 2
(`librodm.txt` lines 30942-30956). **Genuinely clean chapter — no
prior errors logged for it at all, and none found this pass.**

- **CAPÍTULO 41 heading, v.1-15, all footnote citation text** —
  checked word-for-word against both page images (381-382), matches
  `librodm.txt` exactly.
- **No errors found, new or previously logged** — this chapter had no
  existing `errors in 1920.txt` entries going in, and none were added.
- **Curiosity, not an error**: the running page header on file 382
  (book page 360) misprints the chapter's roman numeral as "CAP.
  CLII." instead of "CAP. XLI." — but running headers are page
  furniture, not part of `librodm.txt`'s transcribed content (no body
  text, footnote, or citation corresponds to it), so it's outside this
  project's transcription scope and not logged.
- **Block 2 cross-references, all checked and correct**: 2628 (`Véase
  q, Alma 40`→2625, which itself self-cites "41:2" — a direct
  round-trip confirmation); 2631 (`Véase d, II Nefi 2`→263, same
  resurrection-theme target used throughout ch.40); 2632/2636 (both
  `Véase m, Jacob 6`→951, eternal-punishment doctrine, matches
  "interminable miseria"/"interminables tinieblas"). **No resolution
  bugs found.**

**Errors logged this unit:** none. Nothing already logged for this
chapter either.
**Flagged/open (needs editor's eyes):** none.

**Alma 41 is now completely proofread.** Next unit: Alma 42.

---

# Alma 57 (2026-09-25)

Pages: file 0433-0437 (book 411-415; "CAPÍTULO 57." mid-page 433,
chapter ends mid-page 437 where "CAPÍTULO 58." begins). Footnotes
57a-57w (3016-3038).

- Alma 57:1-36 body text, PDF pages 433-437. Checked word for word
  against the image, plus a word-level diff against Google's OCR
  (only narrow-space fusions differed: "conseguimosnuestro" 57:12,
  "cuandoyo"/"queno" 57:36; the 57:12 gap was zoomed and is a real
  space). Matches librodm.txt except as noted below.
- Already logged: 57:2 "prisoneros" (2x), 57:6 "fuerzas." (punto por
  coma), 57:10 "prisoneros", 57:19 "impavidamente", 57:25 "péridida",
  57:27 "constantamente". 57:16, 18, 22, 27, 35, 36 "quién/quiénes"
  are in the relative-accent FAMILIA.
- **NEW ERRORS LOGGED:**
  - 57:5 "concluyo" should be "concluyó". 1886 has the accent, so the
    error is 1920-only.
  - 57:14 "con cuánto llegaba á sus manos": a relative "cuanto" with
    an accent. 1886 has "cuanto", so the error is 1920-only.
  - 57:18 "a quiénes": the preposition has no accent. 1886 has "á
    quienes", so the error is 1920-only.
  - 57:28 "en gran numero" should be "número". Shared with 1886.
  - 57:34 "preservar la cuidad" should be "ciudad". 1886 has
    "ciudad", so the error is 1920-only.
  - Page 412 footnote block: it prints an extra, orphan note, "i,
    Véase h, Alma 56.", between h and the real i (Omni 1). The body
    has only markers h and i. The transcription had dropped it without
    logging it.
  - Footnote 57j "Véase l." on "ciudad de Cumeni" has no book, so it
    points to 57l ("Versículo 16", about the men of 57:18). Every other
    Cumeni note says "Véase l, Alma 56". Block 2 3025 keeps the printed
    reading; in librodm_cleaned it should be "Véase 2994".
- **SILENT FIX (Block 2 resolution bug):** 3018 (57c "Véase c, Alma
  48") resolved to 2984 (56b). Every other "c, Alma 48" resolves to
  2823, so it is now "Véase 2823".
- Footnotes otherwise match the image (57n's printed "47, 48" is
  written "47-48" per rule 23). Block 2 targets checked: 2995, 2823,
  1003, 2994, 2990, 2984, 2033, 3029.

Errors logged this unit: 57:5, 57:14 (+ FAMILIA "cuánto" extension), 57:17, 57:18, 57:28 (x2), 57:34, the orphan
note on page 412, footnote 57j.
Silent fixes: Block 2 3018.
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-09-25): a speck, a print defect. The
   transcription "huido y" stands; nothing logged.** Original note:
   **57:34 "huido ,y no les podíamos"**: the image has a thin
   comma-shaped mark after a space, just before "y". Google and the
   transcription both omit it. 1886 words the verse differently. It is
   either a misplaced comma ("huido, y") or debris. Transcription
   left without it, per the period/comma policy.
2. **RESOLVED (editor, 2026-09-25): logged individually as 57:17
   (no family exists for a missing accent on an indirect question).**
   Original note: **57:17 "preguntarles que se había hecho de los prisioneros"**: an
   indirect question, which by the 1844 norm would take "qué". 1886
   also has "que". Not logged; the editor decides whether to log it.
3. **RESOLVED (editor, 2026-09-25): logged in errors in 1920.txt.**
   Original note: **57:28 "los prisioneros, que se le había confiado"**: the
   singular "había" goes with a plural subject ("habían"). 1886 has
   the same reading. Not logged; the editor decides.
4. **RESOLVED (editor, 2026-09-25): all 4 added to the
   relative-accent FAMILIA as the "cuánto" extension, Helamán 9:13
   included; family total now 293.** Original note: **Relative "cuánto" with an accent (see 57:14)**: 3 more instances,
   Mosíah 29:15 "á cuántos hayan cometido", Alma 34:15 "á cuántos
   creyeren", and Helamán 9:13 "dijeron cuánto habían hecho". Should
   they be added to the relative-accent FAMILIA?
5. **RESOLVED for 1 Nefi 19 (editor, 2026-09-26): 1 Nefi 19:22
   logged (1920-only; 1886 "número", file 68). Alma 62 and Helamán 3
   will be handled when those chapters are proofread.** Original note:
   **Noun "numero" without an accent (see 57:28)**: 3 more instances.
   1 Nefi 19 was missed in its own proofread, and Alma 62 and Helamán
   3 are still ahead.

# Alma 58 (2026-09-26)

Pages: file 0437-0441 (book 415-419; "CAPÍTULO 58." mid-page 437,
chapter ends mid-page 441 where "CAPÍTULO 59." begins). Footnotes
58a-58o (3039-3053).

- Alma 58:1-41 body text, PDF pages 437-441. Checked word for word
  against the image. Matches librodm.txt; no transcription slips.
- Already logged: footnote 58b "Véase, Omni 1." (letter missing),
  58:14 "alredores", 58:28 "Manti" (see note 1 below), 58:31
  "posesion". 58:15 "facilmente" falls under the -mente FAMILIA (house
  style). 58:31 "á quiénes", 58:33 "Quién", and 58:39 "de quiénes"
  are in the relative-accent FAMILIA.
- **NEW ERROR LOGGED:** 58:34 "no sabemos por que razón" should be
  "por qué razón" (indirect question). Shared with 1886 ("por que
  razon", file 433). Logged as an individual entry, following the
  Alma 57:17 precedent.
- Checked, not an error: 58:3 "esperásemos hasta que recibiéremos".
  The future subjunctive after a past main verb is archaic, and 1886
  has the same reading (file 430). Left as is.
- 58:16 "desierto. ." The extra dot after the period is a tiny speck,
  much smaller than the real period at the zoom. It's print debris and
  the transcription correctly omits it.
- Footnotes 58a-58o match the image. 58f's printed "16, 17, 20, 23"
  is written "16-17,20,23" per house style. Block 2 targets checked:
  2033 (16h), 1003 (Omni 1h), 783 (II Nefi 32e), 1608 (Mosíah 29m),
  292 (II Nefi 5b).

Errors logged this unit: 58:34; after the editor's ruling (2026-09-26,
"log all of the errors"), also 2 new FAMILIA entries: neuter
demonstratives with an accent (22), and "aún" for "aun" (195). The
58:27 label was corrected to 58:28.
Silent fixes: none.

Detail of the 2026-09-26 follow-up (items 1-3 below):
- **Verse locator.** Instances were located with a script that parses
  librodm.txt by book / "CAPÍTULO N." / verse number. Its first run
  missed the two misprinted headings "CAPITULO 17." (Mosíah) and
  "CAPTULO 12." (III Nefi), so Mosíah 17 verses showed up as 16:x and
  III Nefi 12 verses as 11:x. Fixed before the lists were written.
  The same bug is in the existing relative-accent FAMILIA list: it
  gives "III Nefi 11:42; III Nefi 11:42", but III Nefi 11 has only 41
  verses, and both instances ("Da á quién te pida, y á quién te
  pidiere prestado") are **III Nefi 12:42**. Not edited; see open
  note 4 below. No other impossible labels were found in
  errors in 1920.txt or this log.
- **"aún" rule.** From the RAE Gramática of 1880 until 1952 the rule
  was positional: "aun" before the word it modifies, "aún" after it.
  Since the 1952 Nuevas normas (rule 17) it has been based on meaning:
  "aún" = "todavía", "aun" = "incluso/hasta/siquiera". Only cases that
  BOTH rules condemn were logged: 192 preposed "aún" meaning "even", 1
  in footnote Éther 3a/4307, and 2 postposed "aun" meaning "still"
  (Mosíah 25:11 "más aun", Alma 30:45 "¿quieres aun rechazar"). Not
  logged: "todavía" placed before the word it modifies (the two rules
  disagree), and every "aun/aún más", "aun mayor". The editor
  confirmed on 2026-09-26 that these stay unlogged, since each is
  correct under one of the two rules. The 389 body
  instances were classified by hand, using the English for the
  unclear ones. In 1886, 179 of the 194 positions match "aun"
  automatically. 1886 has only one "aún" in the whole book (Alma
  20:30, an excluded case), so the 15 unmatched positions can't have
  an accent either. Group (a) is 1920-only; group (b) is shared.
- **Neuter demonstratives.** 16 "ésto" + 6 "aquéllo", all unaccented
  in 1886 (18 matched automatically, 4 by hand). 1920-only.

Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-09-26): corrected to "Alma 58:28 Manti
   (Mantí)", with a note of the old label.** Original note:
   **Mislabeled existing entry:** "Alma 58:27 Manti (Manti) (Mantí en
   1886)". In the image and librodm.txt, 58:27 reads "Mantí" (with an
   accent). The unaccented "Manti" is in 58:28 ("la ciudad de Manti
   sin efusión de sangre"), and 1886 has "Mantí" there. The substance
   is right but the verse label should be 58:28, and the correct form
   in the middle column should probably read "(Mantí)". Not edited.
2. **RESOLVED (editor, 2026-09-26): all logged as a new FAMILIA
   (22 instances).** Original note: **58:5 "ésto no nos sirvió"**: the neuter pronoun has an accent,
   while 1886 has "esto" (1920-only). There are 16 "ésto" and 6
   "aquéllo" in librodm.txt, against 410 "esto" and 2 "aquello".
   Neuter demonstratives can't be confused with anything, so the
   accent has no normative basis. Is this a new FAMILIA, or house
   style? Not logged.
3. **RESOLVED (editor, 2026-09-26): all logged as a new FAMILIA
   (195 instances; criterion above).** Original note:
   **58:24 "sí, aún atrás por el mismo camino"**: "aun" here means
   "even" (English "yea, even back"), which by the period norm and
   today's norm takes no accent. 1886 has "aun atrás" (1920-only).
   librodm.txt has 218 "aún" and 167 "aun", so the misuse may be
   widespread. Is this a candidate FAMILIA? Not logged.
4. **RESOLVED (editor, 2026-09-26): both labels corrected to "III
   Nefi 12:42" in the FAMILIA list.** Original note:
   **Relative-accent FAMILIA location labels**: its list has "III
   Nefi 11:42; III Nefi 11:42", which should be "III Nefi 12:42 x2"
   (the locator bug above). Only the labels are wrong; the count (293)
   is right. Not edited.

# Alma 59 (2026-09-26)

Pages: file 0441-0442 (book 419-420; "CAPÍTULO 59." mid-page 441,
chapter ends mid-page 442 where "CAPÍTULO 60." begins). Footnotes
59a-59k (3054-3064).

- Alma 59:1-13 body text, PDF pages 441-442. Checked word for word
  against the image and against 1886 (file 434-435). Matches
  librodm.txt.
- Already logged: 59:1 "excessivamente", 59:6 "alredores". 59:3 and
  59:9 "facilmente" are in the -mente FAMILIA (named there
  explicitly). 59:5 "estaba dónde estaban" is in the relative-accent
  FAMILIA.
- **NEW ERROR LOGGED:** 59:9 "se mandaría hombres" should be "se
  mandarían" (passive "se" with the plural subject "hombres"), the
  same type as Alma 57:28. Shared with 1886; the modern Spanish
  edition has "mandarían hombres".
- **SILENT FIX (footnote 59h):** the image prints "Véase h, Alma 16:
  58: 29, 30." The transcription had "Véase h, Alma 16, Alma
  58:29-30." That's a comma where a semicolon belongs, plus a
  repeated "Alma" that isn't printed. Following the Mosíah 11u
  precedent ("Véase k, Mosíah 9; 12:2." / Block 2 "Véase 1204;
  Mosíah 12:2."), Block 1 now reads "Véase h, Alma 16; 58:29-30." and
  Block 2 3061 reads "Véase 2033; Alma 58:29-30." Colon→semicolon
  and "29, 30"→"29-30" are separator normalizations (rules 22/23).
  Viewer rebuilt.
- Other footnotes match the image (59g "Alma50" has no space in the
  print). Block 2 targets checked: 1003 (Omni 1h), 2872 (50k), 2873
  (50l), 2874 (50m), 2877 (50p), 2033 (16h), 1608 (Mosíah 29m).
- Specks, no action: "sε apesadumbró" (59:11, broken e) and "á causa
  .del" (59:12).
- 59:11 "no sea que viniese á caer": 1886 has only "que viniese";
  this is the 1920 revision's reading, not an error.

Errors logged this unit: 59:9.
Silent fixes: footnote 59h (Block 1 and Block 2 3061).
Flagged/open (needs editor's eyes): none.

# Alma 60 (2026-09-26)

Pages: file 0442-0446 (book 420-424; "CAPÍTULO 60." mid-page 442,
chapter ends mid-page 446 where "CAPÍTULO 61." begins). Footnotes
60a-60s (3065-3083).

- Alma 60:1-36 body text, PDF pages 442-446. Checked word for word
  against the image. Matches librodm.txt except for the flagged item
  below.
- Already logged: 60:16 "hubieramos", 60:30 "impdeir", 60:32
  "nosortos", 60:33 "He quí", 60:34 "alegaré", footnote 60r
  "Versiculo". 60:16 "ésto" is in the neuter-demonstrative FAMILIA;
  60:17 "aún esos" and 60:24 "aún la gran cabeza" are in the "aún"
  FAMILIA; 60:1 "quién es Juez", 60:27 "quién ame", and 60:28 "á
  Quién temo" are in the relative-accent FAMILIA.
- **NEW ERROR LOGGED:** 60:16 "la guerra que se levanto" should be
  "levantó". 1886 has "se levantó" (file 436), so the error is
  1920-only. Google OCR reads "levanto" too.
- 60:7, end of the verse: a lone ";" set well to the right of
  "hermanos." It's a stray piece of type in the margin, not part of
  the text. The transcription omits it; no action.
- Footnotes 60a-60s match the image. Block 2 targets checked: 1003
  (Omni 1h), 1647 (Alma 2f), 1600 (Mosíah 29e), 1930 (Alma 12-2v),
  2895 (51e), 253 (II Nefi 1h), 2709 (43-2f), 967 (Jacob 7n).

Errors logged this unit: 60:16 "levanto".
Silent fixes: none.
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-09-26): a large speck, not a piece of
   type. The transcription "menos" stands; nothing logged.** Original
   note: **60:24 "Y á mènos que no os arrepintáis"** (file 445, book 423,
   first line of the verse). Above the "e" of "menos" there is a
   GRAVE-shaped mark. Checked in order:
   (a) Google OCR reads "menos", but Google routinely drops accents,
   and a grave isn't one it would output anyway.
   (b) At 4x zoom it looks like a solid, correctly shaped grave accent,
   not a speck.
   (c) measure_accent_mark.py (page_0445.png, box 740-800 x
   405-445): the mark is one 65 px component (9x11) sitting 2 px
   above the e. That's accent-sized (real accents run 50-70 px;
   confirmed specks ~9-10 px), but not joined to the letter the way
   real accents usually are.
   (d) 1886 at the same spot (file 437) prints "á ménos" with an
   ACUTE accent, the old spelling (1920 elsewhere writes "menos" 90
   times). So the likely reading is that 1920 kept 1886's accent but
   set it with the wrong sort (è), and the transcription silently
   normalized it to "menos". If you confirm it's a real grave accent,
   the options are: transcribe "mènos" and log it (a spurious accent,
   wrong sort), or treat it as a print defect and leave it. Not
   changed and not logged.

# Alma 61 (2026-09-26)

Pages: file 0446-0448 (book 424-426; "CAPÍTULO 61." mid-page 446,
chapter ends mid-page 448 where "CAPÍTULO 62." begins). Footnotes
61a-61h (3084-3091).

- Alma 61:1-21 body text, PDF pages 446-448. Checked word for word
  against the image and against 1886 (file 439-441). Matches
  librodm.txt.
- Already logged: 61:17 "caermos". 61:9 "como no sea él de retener"
  is in the "él" por "el" FAMILIA (listed there as "61:9").
- **NEW ERRORS LOGGED:**
  - 61:1 "su epístola a Pahoran": the preposition has no accent. At
    zoom it's a clean "a", and Google also reads "a". 1886 has "á
    Pahóran", so the error is 1920-only. Same type as Alma 44:3, 52:2
    and 57:18.
  - 61:19 "por no saber que deberíamos hacer" should be "qué"
    (indirect question). Shared with 1886. Individual entry, like
    57:17 and 58:34.
- Footnotes 61a-61h match the image. Block 2 targets checked: 1608
  (Mosíah 29m), 1654 (Alma 2m, Gideón), 1003 (Omni 1h).

Errors logged this unit: 61:1, 61:7, 61:19.
Silent fixes: none.
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-09-26): logged as an error shared with
   1886.** Original note: **61:7 "de tal modo que nos temen, y no se atrevan á
   combatirnos"**: this is an actual result, parallel to the
   indicative "temen", so the expected form is the indicative "no se
   atreven". The subjunctive "atrevan" breaks the parallel. 1886 has
   the same reading (file 440), so it's shared. Elsewhere in
   librodm.txt "de modo que no se atrevan" (Alma 30:27) is
   a purpose clause, where the subjunctive is correct, so that one
   isn't the same case. The modern Spanish edition (same verse number)
   reads "nos temen, y no se atreven a salir a la batalla contra
   nosotros"; English "they do fear us and durst not come out". Not
   logged; the editor decides.

# Alma 62 (2026-09-26)

Pages: file 0448-0453 (book 426-431; "CAPÍTULO 62." mid-page 448,
chapter ends mid-page 453 where "CAPÍTULO 63." begins). Footnotes
62a-62-2d (3092-3121).

- Alma 62:1-52 body text, PDF pages 448-453. Checked word for word
  against the image and against 1886 (file 441-446). Matches
  librodm.txt except for the fix below.
- Already logged: 62:7 "ál", 62:8 "murío", 62:9 "cojidos", 62:49
  "entiviaban". 62:6 "mayor que él de los partidarios" is in the "él"
  FAMILIA; 62:21 "rapidamente" is in the -mente FAMILIA.
- **SILENT FIX (transcription slip):** 62:52 "todo eso fue hecho"
  → "fué". The image clearly prints "fué" (4x zoom), and 1886 has
  "fué" too. Google's OCR dropped the accent, which is probably how
  the slip got in. Viewer rebuilt.
- **NEW ERRORS LOGGED:**
  - 62:20 "examinar en que parte de la ciudad" should be "en qué
    parte" (indirect question). Shared with 1886 (file 443).
  - 62:30 "un gran numero de prisioneros" should be "número". 1886
    has "gran número" (file 444), so the error is 1920-only. This
    was the Alma 57 follow-up.
  - 62:43 "el mando de su ejército a su hijo": the preposition has
    no accent. Shared with 1886 (file 445, "a su hijo").
  - 62:40 "Y hubieron muchos asesinatos" was added to the "haber"
    existencial FAMILIA (new total 43). 1886 has "hubo" (file 445),
    so it's 1920-only.
- Print defects, no action: the "O" in "PahOran" (62:2) is a
  wrong-size letter; transcribed "Pahoran".
- Footnotes 62a-62-2d match the image (62b/k/x printed "12, 13, 36"
  → "12-13,36" per rule 23). Block 2 targets checked: 1654, 1608,
  1003, 2873, 2872, 2874, 783, 2823, 378.

Errors logged this unit: 62:20, 62:30, 62:43; 62:40 (FAMILIA haber);
new FAMILIA "por que" por "porque" (5, incl. 62:35); relative-accent
FAMILIA "cuál" extension (9, incl. 62:32).
Silent fixes: 62:52 "fue" → "fué".
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-09-26): all 9 added to the relative-accent
   FAMILIA as the "cuál" extension; family total now 302.** Original
   note: **62:32 "delante de los cuáles emprendieron"**: the relative
   "cual" has an accent. 1886 has "los cuales" (file 444), so it's
   1920-only. The 1844 Prontuario rule behind the relative-accent
   FAMILIA also names "cual". librodm.txt has 9 relative "cuál/cuáles"
   with an accent: Alma 62:32; Helamán 7:10 ("la cuál estaba"), 11:24
   ("los cuáles algunos años antes"); III Nefi heading ("el cuál");
   III Nefi 1:9 ("en el cuál"), 11:1 ("los cuáles se admiraban"),
   24:1 ("el cuál preparará"); Mormón 7:8 ("los cuáles vendrán");
   Moroni 2:2 ("sobre los cuáles"). There are 124 unaccented. The 4
   accented "cuál" that are real questions are excluded (Alma 5:10,
   5:22, 44:7, 56:44). Should these be a "cuál" extension of the
   relative-accent FAMILIA, like the "cuánto" extension?
2. **RESOLVED (editor, 2026-09-26): logged as FAMILIA "por que" por
   "porque" (5 instances: 3 shared with 1886, 2 1920-only).** The RAE
   has written causal "porque" as one word since its 1771 Grammar
   ("unidas por el uso"), and the 1880 Grammar's example is "porque
   está enfermo". No period source accepts the separated causal form.
   Original note: **62:35 "á excepción de Teáncum; por que se hallaba en extremo
   irritado"**: the causal "porque" is written as two words. 1886 has
   the same "por que se hallaba" (file 445), so it's shared. There are
   5 causal "por que" against 1115 "porque": 2 Nefi 3:15 ("por que la
   cosa"), Alma 47:5 ("por que era allí á donde"), Alma
   62:35, III Nefi 10:16 ("por que ellos testificaron"),
   and III Nefi 19:22 ("por que creen"). Separated causal "por que"
   occurs in older Spanish; before logging it as a FAMILIA it needs
   period research, or your ruling.
3. **RESOLVED (editor, 2026-09-26): leave it; not logged.** Original
   note: **62:25 "que se hallaba cerca las playas de la mar"**: "de" is
   missing after "cerca" ("cerca de las playas"). 1886 has the same
   (file 444), so it's shared. This is the only "cerca" + noun without
   "de" in librodm.txt. "cerca" used directly as a preposition is
   attested in older Spanish, so it may be a legitimate archaism
   ([[feedback_biblical_register_lag]]) and needs checking before
   logging.
4. Not logged, noted only: 62:50 "recordaron cuán grandes cosas había
   hecho por ellos el Señor, como les había librado de la muerte".
   "como" could be read as an indirect "cómo", but the English "that
   he had delivered them" supports the plain conjunction. 1886 has the
   same.

# Alma 63 (2026-09-26)

Pages: file 0453-0455 (book 431-433; "CAPÍTULO 63." mid-page 453,
chapter ends mid-page 455 where "LIBRO DE HELAMAN." begins). Footnotes
63a-63u (3122-3142). **This completes the Book of Alma.**

- Alma 63:1-17 body text, PDF pages 453-455. Checked word for word
  against the image and against 1886 (file 446-448). Matches
  librodm.txt except for the fix below.
- Already logged: 63:16 "gubierno". 63:17 "Shiblón, quién era su
  hijo" is in the relative-accent FAMILIA. 63:8 "á dónde fué no lo
  sabemos" is a true indirect question, so the accent is correct.
- **SILENT FIX (transcription slip):** 63:14 "se habían pasado á los
  Lamanitas; se hallaban" → "; y se hallaban". The image prints the
  "y", and 1886 has "y se hallaban" too. Viewer rebuilt.
- **NEW ERRORS LOGGED:**
  - 63:15 "sufriendo gran perdida" should be "pérdida". 1886 has
    "gran pérdida" (file 448), so the error is 1920-only.
  - Footnote 63t (3141): the last note on page 432 is printed without
    its letter ("s, Versículo 11. Versículo 10."), though the body has
    the t marker at 63:13. Confirmed at zoom and in Google's OCR.
    librodm_foot.txt keys it "63t" by position.
- Footnotes otherwise match the image. 63p is the long note on the
  copies of the sacred books. Block 2 targets checked: 1003, 2237
  (22-2k), 2238 (22-2l), 2248 (22-2v), plus the internal 3127, 3122
  and 3124.

Errors logged this unit: 63:15, footnote 63t; after the editor's
ruling, also 63:4 "cuatro cientos", 63:10 "abordo", and 1 Nefi 10:4
"seis cientos".
Silent fixes: 63:14 missing "y".
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-09-26): logged, both 63:4 and 1 Nefi
   10:4 (1886 also "séis cientos", file 37); both shared.** Original
   note: **63:4 "cinco mil cuatro cientos hombres"**: the number is split
   into two words ("cuatrocientos"). 1886 breaks it across a line,
   "cuatro / cientos", with no hyphen, so it's probably also two
   words there. librodm.txt has "cuatrocientos" 6 times and
   "cuatro cientos" once. The only other split hundreds is 1 Nefi
   10:4 "seis cientos años", against "seiscientos" 4 times; it isn't
   logged. The RAE writes the hundreds as one word (Autoridades
   "quatrocientos", DRAE). Log both, as a pair?
2. **RESOLVED (editor, 2026-09-26): logged (shared with 1886).**
   Original note: **63:10 "Coriánton había ido para el país del Norte, abordo de
   un barco"**: the adverbial "a bordo" is written as one word.
   "abordo" is a noun (= "abordaje"). 1886 has the same "abordo"
   (file 447), so it's shared. It's the only instance in the book.
   Log it?

# Helamán heading + Helamán 1 (2026-09-27)

Pages: file 0455-0458 (book 433-436; "LIBRO DE HELAMAN." and the
book's summary heading mid-page 455, "CAPÍTULO 1." follows; chapter
ends mid-page 458 where "CAPÍTULO 2." begins). Footnotes 1a-1h
(3143-3150).

- Book heading and Helamán 1:1-34, PDF pages 455-458. Checked word
  for word against the image and against 1886 (file 448-451).
- Already logged: heading "de os Lamanitas". The heading's "aún hasta
  la venida" is in the "aún" FAMILIA; 1:9 "él que asesinó" is in the
  "él" FAMILIA.
- **SILENT-CORRECTION REVERSALS (misprints restored):** 1:33 "hizo
  enviar pacíficamente" → "pacificamente". The image and Google
  both lack the accent, and 1886 lacks it too. The transcription had
  quietly "corrected" it. Prompted by this, I checked all 7 accented
  -mente adverbs in librodm.txt against Google's OCR. 5 match the
  print. The other one, Helamán 8:19 "intrépidamente", is also printed
  unaccented (image checked, file 479) and was restored to
  "intrepidamente". Both added to the -mente FAMILIA (AMPLIACIÓN).
  Recount from librodm.txt: 24 unaccented against 2 accented. The
  original entry's "facilmente x9" is actually 7 today; noted in the
  entry. Viewer rebuilt.
- **NEW ERRORS LOGGED:**
  - 1:27 "la cuidad de Zarahemla" should be "ciudad". 1886 has
    "ciudad" (file 451), so it's 1920-only.
  - 1:31 "ni por el Este, no por el Oeste" should be "ni por el
    Oeste". 1886 has "ni" (file 451), so it's 1920-only.
- Footnotes 1a-1h match the image. Block 2 targets checked: 1598
  (Mosíah 29c), 2719 (Alma 43-2p), 1003, 2237.

Errors logged this unit: 1:20 (after CORDE research), 1:27, 1:31;
-mente FAMILIA extended (1:33, 8:19).
Silent fixes: none new. Two misprints were restored (reversals of
earlier silent corrections).
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-09-27): logged as an error shared with
   1886.** The editor ran CORDE ("le/les opusieron"). All 31 "resist"
   uses have "se", including Mármol Carvajal 1600, "mataron muchos de
   los que se les opusieron". The hits without "se" are all transitive
   with an explicit object ("la resistencia que le opusieron").
   Original note: **1:20 "entró su ejército en ella; y mató á todos los que les
   opusieron"**: when "oponer" means "to resist" it's pronominal
   ("oponerse á alguien"), so the expected form is "los que se les
   opusieron". Without "se", "oponer" is transitive and needs a
   direct object. 1886 has the same "les opusiéron" (file 450), so
   it's shared. The English is "slew every one who opposed them".
   Log it?

# Helamán 2 (2026-09-27)

Pages: file 0458-0460 (book 436-438; "CAPÍTULO 2." mid-page 458,
chapter ends mid-page 460 where "CAPÍTULO 3." begins). Footnotes
2a-2h (3151-3158).

- Helamán 2:1-14, PDF pages 458-460. Checked word for word against
  the image and against 1886 (file 451-452).
- Already logged: 2:1, 2:6 and 2:9 "quién" (relative) are in the
  "quién" FAMILIA.
- **SILENT-CORRECTION REVERSAL (misprint restored):** 2:11 "no
  pudieron ser hallados" → "pueidron". The image and Google both have
  "pueidron", and it was already in errors in 1920.txt. Session A had
  taken it for an OCR slip and "fixed" it (pages/page_437.txt
  Corrections). Restored in librodm.txt and page_437.txt, with a note
  added to both the errors entry and page_437's Corrections.
  chapters_emailed/Helaman_2.txt (already sent) still has "pudieron".
- 2:13 "veremos ála conclusión": tightly set, with no visible gap.
  This is the usual kerning non-issue, so the transcription keeps
  "á la". 2:14 "noquiero" was already handled the same way in Session
  A.
- Footnotes 2a-2h match the image. Block 2 targets checked: 1600
  (Mosíah 29e), 398 (II Nefi 10i), 3154 (2d), 6 (I Nefi 1f).

Errors logged this unit: new FAMILIA "mas" adverb without an accent
(14 instances, incl. 2:12); 2:11 entry expanded.
Silent fixes: none. One misprint was restored (2:11).
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-09-27): not an error, a legitimate period
   variant.** The editor ran CORDE for "en asecho": 9 hits from Berceo
   (c.1236) to Carrasquilla (1928), including Guzmán de Alfarache
   (1604, twice), Castellanos (1589) and, in biblical register,
   González Carvajal's Salmos (1819), "Que están mis enemigos en
   asecho". Not logged. Mosíah 21:21 "asechando" is fine too.
   Original note: **2:3 "se puso en asecho para destruir también á Helamán"**: the
   noun should be "acecho" ("ponerse en acecho" = lie in wait). DLE
   has "asechar" (= to lay snares) and "asechanza", but no noun
   "asecho". 1886 has the same "asecho" (file 452), so it's shared.
   This is the only instance. librodm.txt's one other form, Mosíah 21:21
   "les estaban asechando", is also spelled with s and isn't logged.
   Quijote has none; Reina-Valera spells it both ways (acecha x3,
   asecha x1). Per [[project_1886_native_translators]], it needs CORDE
   before logging. Suggested queries: "en asecho", "puso en asecho",
   "en acecho" (1500-1920).
2. **RESOLVED (editor, 2026-09-27): new FAMILIA opened in errors in
   1920.txt.** A full survey of the body's 421 unaccented "mas" found
   14 adverbial ones. All are confirmed by Google's OCR of the 1920
   PDF. 10 are shared with 1886 and 4 are 1920-only: Alma 26:24,
   30:49, 30:50, 32:10. Alma 33:22 and Éther 12:19 were excluded as
   the conjunction. The full list is in the entry.
   Original note: **2:12 "Mas adelante se hablará más extensamente"**: the adverb is
   printed without the accent (it's clearly "más", as in "más
   extensamente" on the same line). 1886 has the same "Masadelante"
   (file 452). Elsewhere librodm.txt has "Más/más adelante" x5. This
   isn't isolated. Unaccented adverbial "mas" appears about 8 times
   in the book, all unlogged, including in chapters already
   proofread: "mas bien" x4 (against "más bien" x16), "no hay otra
   entrada mas que la de la puerta", "adorar á Dios mas que en
   vuestras sinagogas", "de nadie mas que de mí", "mas de otro modo"
   (possibly the conjunction). The accented adverb "más" is standard
   in both the 1844 Prontuario and the Quijote corpus (9/9 "más
   adelante"). Suggestion: open a FAMILIA "mas" adverb without an
   accent, after a full survey. Do you want that?
3. **RESOLVED (editor, 2026-09-27): the second dot is a splotch.**
   Ignored. The transcription's single period stands, no change.
   Original note: **2:12 "sobre el pueblo de Nefi.."**: two periods are printed. The
   second is slightly heavier, and Google also reads "Nefi..". The
   transcription has one period. This is a period ambiguity (a
   doubled period, or type/debris), so I left it for you:
   pages_1920/page_0460.png, end of the 3rd line of 2:12.

# Helamán 3 (2026-09-27)

Pages: file 0460-0463 (book 438-441; "CAPÍTULO 3." at the foot of
page 460, chapter ends mid-page 463 where "CAPÍTULO 4." begins).
Footnotes 3a-3z, 3-2a-3-2p (3159-3200).

- Helamán 3:1-37, PDF pages 460-463. Checked word for word against
  the image and against 1886 (file 453-455).
- Already logged: 3:26 "prospero", 3:29 "rapida", 3:32 "las paz";
  3:3 "en él que" ("él" FAMILIA); 3:19, 3:26, 3:28 "aún" ("aún"
  FAMILIA).
- **SILENT-CORRECTION REVERSAL (misprint restored):** 3:22
  "cuadragésimo-octavo" → "ocatvo". The image prints "cuadragésimo-/
  ocatvo", which was already in errors in 1920.txt. Session A had
  "fixed" it (page_440 Corrections). Restored in librodm.txt and
  page_440.txt, and the errors entry was expanded.
- 3:16 "transmltidos": at 400dpi it looks like an "l", and Session A
  called it an OCR error. A pixel render shows the stroke's top is
  level with the dotted "i" of "tidos" (row 16-17), not with the "d"
  ascender (row 0). So it's an "i" whose dot has filled into the stem,
  a print defect. "transmitidos" stands, and Google agrees.
- **NEW ERRORS LOGGED:**
  - 3:3 "un numero muy considerable" should be "número". 1886 has
    "número" (file 453), so it's 1920-only. This makes 4 "numero" in
    the book, all now logged.
  - 3:2 "en él / año cuadragésimo-cuarto" is the article accented
    before a noun. Added to the "él" FAMILIA as an AMPLIACIÓN (total
    now 188). The family survey missed it because "él" ends the line.
    I swept every line-final "él" before que/de/del/año: the other 11
    are already listed, except Alma 25:11, which is a pronoun
    ("what he meant").
  - Footnote 3d (page 460): printed "Véas j· Mosíah 8." with no "d,"
    label at all, "Véase" missing its final "e", and a raised dot
    instead of the comma. "Véas" is preserved in both blocks.
- **FOOTNOTE TRANSCRIPTION FIXES (silent, transcription slips):**
  - 3x/3z: Block 1 had their texts swapped (page_439 had reversed the
    x/y/z labels). They now read 3x (3182) "III Nefi 26:6-11" and 3z
    (3184) "Véase h, II Nefi 5." Block 2 was already right.
  - 3-2i: "Véase v, Mosíah 26" → "Véase g". Mosíah 26g [1520] is
    "Sumo Sacerdote", which fits "sumo-sacerdotes". Block 2 already
    pointed to 1520. I also added its missing final period.
  - 3-2m: "Véase i, Alma 12" → "Véase t". Block 2 3197 changed from
    1891 to 1902. Alma 12t is "no pueden morir", which fits
    "inmortales"; 12i ("no darán más que en proporción") was wrong.
  - 3-2o: "Véase i, Mosíah 27" → "Véase t". Block 2 3199 changed from
    1548 to 1559. Mosíah 27t is "ayunar", which fits "ayunaban". The
    printed glyphs in 2m and 2o are an undotted, crossbarred "t",
    unlike the dotted "i" in 2g on the facing page. page_441's
    Corrections had said "l"; that was a misread too.
  - Block 2 3162 was broken as "Mosíah 1186." and is now "Véas 1186."
    (see footnote 3d above).
  - The Block 1 lines in the page files (438-441) were updated to
    match, with notes.
- Every other footnote and cross-reference in the chapter matches the
  image and resolves correctly.

Errors logged this unit: 3:3 "numero"; footnote 3d "Véas" / missing
label; "él" FAMILIA extended (3:2); 3:22 entry expanded.
Silent fixes: footnotes 3x/3z, 3-2i, 3-2m, 3-2o (Block 1 and Block
2), Block 2 3162 and 3193. One misprint was restored (3:22).
Flagged/open (needs editor's eyes): none.

# Block 1 / Block 2 reconciliation (2026-09-30)

A book-wide comparison of every footnote's Block 1 text
(librodm_foot.txt) with its Block 2 text (librodm.txt Notas), done at
the editor's request. There were two checks: (1) the non-cross-reference
text, compared with every "Véase ..." clause removed; (2) each
cross-reference, resolved with generate_block2.py's own book-aware index
and compared with Block 2's number. Every real mismatch was settled
against the 1920 page image, and against 1879 where a letter or a
citation was in doubt. The comparison script is in the session
scratchpad (not kept).

**Block 2 fixes** (cross-reference resolved to the wrong note, text
lost, or a silent correction of a printed misprint):
- 14 missing final period added. 348 "Véase 237, I Nefi 22." → "Véase
  237.". 2644 "1909." → "Véase 1909.".
- Wrong resolutions: 740 749→665 (II Nefi 26l); 1090 1082→268 (the
  print's "i, II Nefi 2", confirmed by 1879 "see i, II. Nep. 2:37");
  1317 "1284, y 1098" → "1284, y 1287" (Mosíah 15 g, j as printed);
  1593 6→12 (print "a, I Nefi 3"); 2177 2146→1337 (print "b, Mosíah
  18"); 2489 and 2491 2481→265 (II Nefi 2f, "expiación"); 4363 "4342;
  III Nefi 29; Véase 4214" → "Véase 4016; Véase 4214".
- Lost text restored: 3290 "; Ezequiel 17:22-23; Véase 1004"; 4057
  268→398 plus "; Helamán 2:3-14".
- Printed misprints restored (Block 2 had corrected them silently): 470
  "Job 34:27" → "34:27"; 595 "I Crónicas" → "Crónicas"; 1450
  "Versículos" → "Vernículos"; 1498 "encabezamiento" → "encabezamento".
**Block 1 fixes** (transcription slips against the image):
- 1932 "Véase o." → "Véase a." (Alma 13a "Sacerdotes"; Block 2
  1897→1931).
- 2520 "Véase j, Alma 27" → "Véase g" (as printed; Block 2 already had
  27g).
- 2269 "II Nefi 30:6" → "III Nefi 30:6". This restores the logged
  misprint; 1879 has "II. Nep.".
- 1493 "Mosiah 23" → "Mosíah 23" (accent is in the print; Block 2 too).
- Separator/spacing normalized silently (editor's 2026-09-08 rule):
  1405 "Versículos, 10-11"; 2141 "16-17, 29"; 2550 "IV Nefi1:1"; 3585
  "13-14, 20-22"; 4135 "Véase a; Mormón 1"; 4145 "Véase j; Mormón 4";
  4474 "Véase f Éther 3". The page files for 564 and 604 were synced,
  with a note that this supersedes their earlier "kept as printed"
  calls, which predate the rule.
**Errors logged:** new entries for footnotes 470 (missing "Job",
inherited from 1879), 595 (missing "I", 1920-only) and 1090 ("II Nefi
2:37", a verse that doesn't exist, inherited from 1879). 597
"Zcarías", 1450 "Vernículos" and 2269 "III Nefi 30:6" were already
logged; the blocks now match them.
**Checked and left as is:** 1244 and 3061 (Block 2 adds the book name
after a resolved cross-reference so a bare "12:2" / "58:29-30" stays
unambiguous; this is deliberate); 2511 and 2518 (logged misprints,
Block 2 resolved to the intended note, per precedent); 4013 (logged
nonexistent "2j, III Nefi 15", left unresolved on purpose on
2026-09-23); 2520/2527 print "g, Alma 27" for "país de Jershon", but
Alma 27g is "Versículos 2-3", which isn't about Jershon (a
content-level question about the 1920/1879 apparatus, not a
transcription error; noted only).
**Flagged/open (needs editor's eyes):**
1. **RESOLVED (editor, 2026-09-30): the letter is "c"** (matches 1879 "See c,
   Mos. 23"). Block 1 → "véase c, Mosíah 23."; Block 2 → "véase 1449."
   (Mosíah 23c, "Ocho jornadas de Mormón"). No log entry.
   Original note: **Footnote Mosíah 24t (1493), file 242, 3rd line of the upper
   footnote block:** "Desde Helam al valle de Alma fué una jornada,
   véase ᵉ/ᶜMosíah 23." The superscript is tiny. At 400dpi its upper
   bowl looks closed like an "e" (compared pixel by pixel with the
   page's own "c" label, which shows a notch at the top right).
   Block 1 has "e". But 1879 reads "See c, Mos. 23", and Mosíah 23c
   ("Ocho jornadas de Mormón") is the note that fits; 23e is "Mosíah
   11:1-15". If it's "c": Block 1 → "véase c", Block 2 → "véase
   1449". If it's "e": a 1920 misprint to log, Block 2 → "véase 1451".
   Block 2 is left unresolved until you decide.

# Helamán 4 (2026-09-30)

Pages: file 0463-0466 (book 441-444; "CAPÍTULO 4." mid-page 463,
chapter ends mid-page 466 where "CAPÍTULO 5." begins). Footnotes
4a-4l (3201-3212).

- Helamán 4:1-26, PDF pages 463-466. Checked word for word against
  the image. 1886 (file 456-457) was checked for v.1-9.
- Already logged: 4:5 "en al año", 4:11 "siendolos", 4:14 "los hijo
  de", 4:26 "aún" ("aún" FAMILIA). Footnotes 4c/4d "Véase c, Alma 48"
  were already resolved in page_442's Corrections.
- **REVERSAL, 4:6 "Moronihah" → "Moroníhah":** the image prints the
  accent. Side by side, v.6's "í" has the same acute stroke as v.9's
  "Moroníhah", and both differ from the round dot of "iglesia" on page
  463. Google OCR reads "Moroníhah", and 1886 (file 457) prints
  "Moroníhah" too. The 2026-09-12 OCR-diff entry ("unaccented in both
  editions, confirmed via zoom") was wrong. I removed it from errors in
  1920.txt and fixed librodm.txt silently, since this was a
  transcription slip. I annotated diff1920ocr-trans.md and CLAUDE.md.
  page_442.txt also still had v.9 "Moronihah", because the 2026-09-12
  fix only reached librodm.txt; it is now synced.
- **SILENT FIX, 4:12 "ó hiriendo" → "é hiriendo":** the image clearly
  prints "é", and Google OCR agrees. Fixed in librodm.txt and
  page_443.txt.
- 4:12 "deseıtando" (broken "r") and "Espíritu" (weak accent) are
  print defects, transcribed correctly as "desertando" and
  "Espíritu".
- All 12 footnotes match the image in Block 1. Block 2 resolves
  correctly: 3201→1003 (Omni 1h, Zarahemla), 3202→2237 (Alma 22-2k,
  Abundancia), 3203/3204→2823 (Alma 48c, fortifications), 3206→1125
  (Mosíah 4l, feeding the hungry), 3207→292 (II Nefi 5b, Nefi),
  3212→1784 (Alma 7r, unclean temples).

Errors logged this unit: none new. One entry was removed (4:6, see
above).
Silent fixes: 4:6 accent, 4:12 "é". page_442 v.9 synced.
Flagged/open (needs editor's eyes): none (1 resolved).
1. **RESOLVED (editor, 2026-09-30): it reads "dió".** No accent on
   the "i"; the text stands, no log entry.
   Original note: **4:1 "lo que dió lugar", file 463, last line of the chapter's
   opening text (about x 320-345, y 2150-2195 at 400dpi).** The "i"
   of "dió" has no round dot. Its top is a slanted acute stroke
   shaped like the "í" of "Moroníhah" (v.9) and unlike the round dot
   of "iglesia" two lines up, so the print may read "díó". Google OCR
   reads "dió", and 1886 (file 456) has "dió". I left it as "dió" and
   logged nothing. If it is a real accent, it would join the
   "FAMILIA acento agudo espurio" entry (line 79) as a 1920-only
   instance.

# Helamán 5 (2026-09-30)

Pages: file 0466-0470 (book 444-448; "CAPÍTULO 5." mid-page 466,
chapter ends at the foot of page 470). Footnotes 5a-5z, 5-2a-5-2c
(3213-3241).

- Helamán 5:1-52, PDF pages 466-470. Checked word for word against
  the image. 1886 (file 459-462) was checked where needed.
- Already logged: 5:2 "destrucción. porque", 5:10 "en su pecados",
  5:12 "lanze", 5:35 "seperado", and footnote 5s "Véase n, Jacob 7".
  Family entries already cover 5:9, 5:19, 5:38, 5:41 and 5:48
  (relative "quién"/"dónde"), 5:26 "Él que" ("él" FAMILIA), and 5:49
  "habían allí" (existential "haber").
- **SILENT-CORRECTION REVERSALS (misprints restored):**
  - 5:17 "arrepentimiento" → "arrepentiniento". The image (file 468)
    has a clean, full-width "n" for the "m", not a broken "m", and
    Google agrees. 1886 has "arrepentimiento".
  - 5:30 "oído" → "oídio". The type is clean (file 469) and Google
    agrees. 1886 has "oido". v.48 of this chapter correctly prints
    "oído".
  Both are restored in librodm.txt and page_446/447.txt and **logged
  as new 1920-only errors.**
- **NEW ERROR LOGGED:** 5:30 "ruido tumultoso" for "tumultuoso". It
  was already transcribed as printed, and Google agrees. 1886 has
  "tumultuoso", as does 1920's own 2 Nefi 23:4. The DLE and
  Autoridades list only "tumultuoso". A web search found no
  attestation of "tumultoso"; CORDE/NTLLE were not queried.
- Print defects transcribed correctly: 5:4 "predicaı", 5:12
  "Redentoı", 5:25 a faint comma after "acercarse" (Google reads ",";
  it stays).
- All footnotes match the image. Under rule 23, 5i "13:24, 25" →
  "24-25" and 5-2c "4:5, 9, 10, 18, 19" → "5,9-10,18-19". Block 2
  resolves correctly: 3218→265 (II Nefi 2f), 3219→1796 (Alma 8i,
  Ammoníhah), 3222→2315 (Alma 26e, storm), 3223→2237, 3224/3225→
  2919/2920 (Alma 51-2c/2d, Gid/Mulek), 3227/3233→1003, 3230/3232→
  378 (II Nefi 9u, baptism), 3231/3240→967 (Jacob 7n), 3234→292,
  3239→1117 (Mosíah 4d).

Errors logged this unit: 5:17 "arrepentiniento", 5:30 "oídio", 5:30
"tumultoso" (all 1920-only).
Silent fixes: none (two misprints were restored to the printed form).
Flagged/open (needs editor's eyes): none. Optional: a CORDE check of
"tumultoso" if you want corpus confirmation beyond the dictionaries.

# Helamán 6 (2026-09-30)

Pages: file 0471-0475 (book 449-453; "CAPÍTULO 6." at the top of
page 471, chapter ends at the top of page 475 where "CAPÍTULO 7."
begins). Footnotes 6a-6z, 6-2a-6-2b (3242-3269).

- Helamán 6:1-41, PDF pages 471-475. Checked word for word against
  the image. 1886 (file 464) was checked for v.1-11.
- Already logged: 6:1 "excedia", 6:3 "ilgesia", 6:4 "converción",
  6:21 "he aquí." and "protergerse", 6:22 "la banda.", 6:38 "su
  planes". Family entries already cover 6:8, 6:9, 6:10 (x2), 6:28
  and 6:29 ("él" FAMILIA), 6:11 "habían también hábiles operarios"
  (existential "haber"), 6:18 "aún" and 6:30 "es quién" (x2).
- **NEW FAMILY ENTRY: participle agreeing with "haber".** 6:1 "la
  mayor parte de los Lamanitas se había convertida" (1886:
  "convertido"). A grep sweep found 10 instances in the book. Four
  were already logged one by one: Alma 51:1, Helamán 13:14, III Nefi
  15:1 and 15:4. Alma 51:1's entry wrongly said it was the "only"
  occurrence; that note is corrected. Six more had no entry: Alma
  19:16, Alma 20:1, Helamán 6:1, III Nefi 1:25, Mormón 8:28 and 8:32.
  Each was confirmed in Google's 1920 OCR and against 1886, which has
  "-o" every time (in Mormón 8:32, 1886 uses a different, grammatical
  existential construction). All six are 1920-only. The family entry
  sits in the master block, after "mas".
- v.14 "en el": the 400dpi crop shows a narrow but visible gap, so it
  stays two words. Google's "enel" is OCR word fusion.
- v.19 "judicial, pero": the mark is identical in size and shape to
  the "hijo," comma on the same line, and Google reads ",". The comma
  stays.
- All footnotes match the image. Under rule 23, 6o "2:12, 13" →
  "12-13". Block 2 resolves correctly: 3242→1003 (Omni 1h), 3244/
  3252→168 (I Nefi 18n), 3249→1004 (Omni 1i), 3253→1212 (Mosíah 10c,
  spinning), 3255/3259/3269→398 (II Nefi 10i, secret combinations),
  3267→134 (I Nefi 15k).

Errors logged this unit: the new FAMILIA participio concordado con
"haber" (6 new instances, 4 existing ones cross-referenced); 6:12
"así. y" (after the editor's ruling).
Silent fixes: none.
Flagged/open (needs editor's eyes): none (1 resolved).
1. **RESOLVED (editor, 2026-09-30): a real period.** Restored as
   "así. y" in librodm.txt and page_450.txt, and logged as a
   1920-only "punto por coma".
   Original note: **6:12 "Multiplicándose así, y" (file 472, 4th body line, x ~1509,
   y ~580).** The mark after "así" is a small, round dot with no
   visible tail: h 6px, area 32px at 400dpi. That is smaller than
   the "Sud." period on the same line (h 8, area 38) and a real comma
   on the page ("Superior,", h 10, area 51, with a tail 3px below the
   baseline). Google reads "así. y". The transcription keeps "así,".
   If you see a real period, it would be a new "punto por coma"
   entry, and 1920-only, since 1886 (file 465, book 447) prints
   "Multiplicándose así, y" with a comma.

# Helamán 7 (2026-09-30)

Pages: file 0475-0477 (book 453-455; "CAPÍTULO 7." mid-page 475,
followed by the section heading "PROFECÍA DE NEFI, HIJO DE HELAMÁN."
and its italic summary; the chapter ends at the foot of page 477).
Footnotes 7a-7k (3270-3280).

- Helamán 7 heading and 7:1-29, PDF pages 475-477. Checked word for
  word against the image. 1886 (file 469) was checked for v.7-18.
- Already logged: the heading order (printed after "CAPÍTULO 7.";
  editorial decision still pending), heading "arrepiéntese" (see the
  flag below), 7:6 "doler", 7:7 "pos", 7:11 "vierion", 7:14
  "vuestros iniquidas", 7:21 "veustros", 7:22 "arripintáis". Family
  entries cover 7:5 "dirijir" ("j" spellings) and 7:10 "la cuál"
  (relative pronouns).
- **NEW ERRORS LOGGED:**
  - 7:16 "sumir á vuestros almas" (masculine determiner, feminine
    noun). 1886 has "vuestras almas", so it's 1920-only. Same page
    as 7:14 "vuestros iniquidas".
  - 7:14 "mi corazon" without the accent. 1920 has "corazón" 190
    times and "corazon" only 4 times. Mosíah 7:33 was already
    logged; III Nefi 12:24 and 12:28 are still unchecked (noted in
    the entry). 1886 also has "corazon", but 1886 drops these
    accents throughout, so it is no evidence of a period form.
- The heading is printed in italics. The transcription keeps it in
  plain text, as with other headings (no change).
- All footnotes match the image. 7j prints "Véase i II Nefi 10" with
  no comma; Block 1 already has the comma (separator normalized
  silently). Block 2 resolves correctly: 3271/3274→1003, 3272/3279→
  398, 3273→8 (I Nefi 2a, tierra de promisión), 3275→951 (Jacob 6m,
  "sin fin"), 3276→1733 (Alma 5-2e, Buen Pastor, which cites Helamán
  7:18), 3277→1824 (Alma 9j), 3278/3280→1827 (Alma 9m, "todo su").

Errors logged this unit: 7:14 "corazon", 7:16 "vuestros almas".
Silent fixes: none.
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-10-03): not an error.** "arrepiéntese y vuelve"
   is a valid singular present ("se arrepiente"). The entry was removed
   from errors in 1920.txt.
   Original note: **The existing entry "Helamán 7 (encabezado) arrepiéntese
   (arrepiéntase)" may be mistaken.** The heading reads "Dios hiere
   con la peste al pueblo de Nefi: arrepiéntese y vuelve á Él". Here
   "arrepiéntese" works as a present indicative with the pronoun
   attached (= "se arrepiente"), parallel to the indicative "vuelve"
   and to "hiere" just before it. Attaching the pronoun to a finite
   verb at the start of a clause ("hállase", "dícese") is normal in
   older and Bible-register Spanish, and the indicative fits the
   narrative summary. The entry treats it as a botched subjunctive
   ("arrepiéntase") and says it "matches no conjugation form". I
   haven't changed or removed it; your call.

# Helamán 8 (2026-10-01)

Pages: file 0478-0480 (book 456-458; "CAPÍTULO 8." near the top of
page 478, chapter ends at the foot of page 480). Footnotes 8a-8m
(3281-3293).

- Helamán 8:1-28, PDF pages 478-480. Checked word for word against
  the image. 1886 (file 472-473) was checked for v.10-24.
- Already logged (OCR-diff pilot and page notes): 8:12 "acera",
  8:20 "he quí" and "Zenoch.", 8:23 "he aqui, El", 8:27 period for
  comma x4, footnote 8l "9:6,26-28". Family entries cover 8:5 and
  8:11 "aún", 8:7 "habían algunos", 8:13 and 8:25 "quién"/"dónde",
  8:14, 8:16 and 8:18 "Él/él que", and 8:19 "intrepidamente" (the
  -mente family). Page 458 is very worn; the v.21 "ha sido" hyphen
  was already ruled a speck (editor, 2026-09-05).
- **SILENT-CORRECTION REVERSALS (misprints restored and logged):**
  - 8:11 "se vió impelido á habarles más". The type is clean (file
    479) and Google agrees. 1886 has "hablarles", so it's 1920-only.
  - Footnote 8i "quién vivió contemporaniamente con Abraham".
    Google agrees. Both blocks had "contemporáneamente"; both are
    restored, and page_458 is synced.
- **AMPLIACIÓN to the existential-"haber" family:** 8:19 "aun
  después de la época de Abraham hubieron muchos profetas" (1886:
  "hubo"), 1920-only. The family total is now 44.
- 8:13 "á quién se le había sido dado tanto poder" mixes a reflexive
  passive with a "ser" passive. 1886 has the identical wording, so
  it isn't a 1920 change. Not logged; mentioned only.
- 8:11 "aguasse" was already handled by Session A's page note (a
  tight space, 1886 "aguas se").
- Footnotes: 8d "7:28, 29" → "28-29" and 8j "17:22, 23" → "22-23"
  under rule 23. 8e prints "33:19:22"; Session A already normalized
  it to "19-22". Block 2 resolves correctly: 3281/3282/3293→398,
  3286→1520 (Mosíah 26g, high priest, which fits "orden"), 3287→
  176 (I Nefi 19h, Zenos), 3288→175 (I Nefi 19g, Zenoch), 3290→
  1003/1004 (Omni 1h/1i), 3291→3215 (Helamán 5c, tesoro).

Errors logged this unit: 8:11 "habarles", footnote 8i
"contemporaniamente", 8:19 added to the "haber" family.
Silent fixes: none (two misprints were restored).
Flagged/open (needs editor's eyes):
1. **RESOLVED (editor, 2026-10-03): comma, benefit of the doubt.** The
   line has heavy ink loss (the "g" of "negar" and several other letters
   are broken), so the dot is read as an under-inked comma. The
   transcription keeps "negar,"; no log entry.
   Original note: **8:24 "sin que las podáis negar, á menos de que no mintáis"
   (file 480, 2nd line of v.24, x ~314, y ~1200).** The image shows
   "negar. á". The mark is a round dot, h 8px and area 43px at
   400dpi. The comma after "ahora," on the line above measures h 11,
   area 66, with a tail. Google reads "negar.", while 1886 (file 473)
   has "negar, á ménos". The transcription keeps ",". If it's a real
   period, it would be a 1920-only "punto por coma". The type on
   this page is badly worn: the marks after v.21 "asesinados" and
   v.22 "Cristo" are also ambiguous, but Google reads commas there,
   so they stay.

# Helamán 9 (2026-10-01)

Pages: file 0481-0484 (book 459-462; "CAPÍTULO 9." at the top of
page 481, chapter ends near the top of page 484 where "CAPÍTULO 10."
begins). Footnotes 9a-9n (3294-3307).

- Helamán 9:1-41, PDF pages 481-484. Checked word for word against
  the image. 1886 (file 474-475) was checked for v.1-20.
- Already logged: 9:4 "he aquí." and "caundo", 9:6 "levantanado",
  9:11 "reunírse", 9:14 "sito", 9:30 "abstante", 9:38 "esesino".
  Family entries cover 9:13 "cuánto", 9:15, 9:35 and 9:41 "quién",
  9:23 "aún", and 9:39-40 "hubieron/habían algunos". The 9:6 "al
  pueblo, levantanado" mark was already ruled a damaged comma
  (editor, 2026-09-05).
- Earlier decisions upheld: 9:26 "decídle" is house style for an
  imperative with an attached pronoun ("Enseñádles", "acordáos"; the
  permitted-words audit of 2026-09-08, A2). 9:22 "ahullar" is shared
  with 1886 (decided at Mormón 8:22). "Seezóram" (v.23, 26, 27) is
  the judge's name, distinct from "Cezóram" (5:1, 6:15).
- **SILENT-CORRECTION REVERSALS (misprints restored and logged):**
  - 9:2 "tantas cosas marvillosas" (clean type, Google agrees; 1886
    has "maravillosas").
  - 9:19 "en alguna con-/contradicción", with "con" repeated across
    the line break. It rejoins as "concontradicción". Google agrees;
    1886 has "alguna contradiccion".
- **NEW ERRORS LOGGED:**
  - 9:8 "escapar de nostros" (1886: "nosotros"). The page note
    called it an "established" error, but it had no entry; only
    Mosíah 20:19 was logged.
  - 9:13 "los jueces desearon, que les fueron presentados" uses the
    indicative where "desear que" needs the subjunctive. 1886 has
    "fueren". Probably a one-letter change.
- All footnotes match the image. 9e "7:10, 11, 14," and 9f "Véase
  a," end with a comma; the separator was normalized silently. Block
  2 resolves correctly: 3296/3306→3292 (Helamán 8l), 3300→1559
  (Mosíah 27t, ayunar), and the internal "Véase a" notes→3294.

Errors logged this unit: 9:2 "marvillosas", 9:8 "nostros", 9:13 "que
les fueron presentados", 9:19 "con-/contradicción" (all 1920-only).
Silent fixes: none (two misprints were restored).
Flagged/open (needs editor's eyes): none new. (8:24 "negar." from
Helamán 8 is still open.)

# Helamán 10 (2026-10-01)

Pages: file 0484-0486 (book 462-464; "CAPÍTULO 10." mid-page 484,
chapter ends at the top of page 486 where "CAPÍTULO 11." begins).
Footnotes 10a-10h (3308-3315).

- Helamán 10:1-19, PDF pages 484-486. Checked word for word against
  the image. For 1886 I relied on the Session A notes (file 478).
- Already logged: 10:3 "aceció", 10:14 "arrepintieiereis", 10:15
  "corazones. y" and "prisón". The 10:4 "temido. ni" mark was already
  confirmed as a comma by the OCR-diff pilot. 10:5 "hastaque" is a
  tight space, transcribed as two words.
- **TRANSCRIPTION FIX: 10:14 "diciendoles" → "dicíendoles".** The print
  puts the acute on the "i" ("dicíen-/doles"). A zoom shows an acute
  stroke, not a dot; Google reads "dicíen-". Session A had read a
  missing accent. A search found 4 "dicíendo-" in the book: Mosíah
  22:3, Alma 14:14 (1886 has "diciéndoles", so 1920-only), Helamán
  10:14, and III Nefi 3:15 (already logged). All four are added as an
  AMPLIACIÓN to FAMILIA acento agudo espurio (same type as "Quíen").
  Mosíah 22:3 was not checked against 1886.
- **NEW ERROR LOGGED: 10:9 "dices a esta montaña"**, an unaccented
  preposition right after the superscript "c" of note 10c. 1886 has
  "á". Session A had skipped it under its old convention of not
  logging missing accents; the proofread logs these (precedent: Alma
  44:3 and 52:2, the same pattern next to a superscript).
- All footnotes match the image. Under rule 23, 10d "12-14" and 10g
  "8:39, 40" → "39-40". Block 2 resolves correctly: 3308→398, and
  3310→842 (Jacob 4c; its citations, I Nefi 7:17-18 and 17:48-55, are miracles of power, which fits "dices á esta montaña").

Errors logged this unit: 10:9 "a esta"; "dicíendole(s)" AMPLIACIÓN to
the spurious-accent family (4 instances; 3 new).
Silent fixes: 10:14 transcription corrected to the printed misplaced
accent.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# Helamán 11 (2026-10-02)

Pages: file 0486-0489 (book 464-467; "CAPÍTULO 11." near the top of
page 486, chapter ends mid-page 489 where "CAPÍTULO 12." begins).
Footnotes 11a-11j (3316-3325).

- Helamán 11:1-38, PDF pages 486-489. Checked word for word against
  the image. 1886 (file 479-481) was checked for v.1-32.
- Already logged: 11:2 "detrucción", 11:3 "septusgésimo", 11:8
  "hombres de Dios", 11:17 "tierre", 11:21 "septuagésimo--sexto",
  11:25 "montaños", 11:30 "de elos", 11:33 "extragos", 11:36 "en año"
  and "olividarse". Family entries cover 11:6 "aún", 11:18, 11:24 and
  11:31 "Quién/cuáles/quiénes", 11:21 "en él que", 11:25 "pillage"
  (the -age family), and 11:37 "rapidamente" (-mente).
- **TRANSCRIPTION FIX: 11:31 dropped words restored.** The image (and
  Google) read "y de las montañas, á sus propias tierras, á causa del
  gran aumento"; the transcription had lost "á sus propias tierras,".
  1886 has the same words. Fixed silently in librodm.txt and
  page_466.txt.
- **NEW ERRORS LOGGED:**
  - 11:12 "¿no harás Tú que desparezca tu cólera" (1886:
    "desaparezca"). 1920-only, Google agrees.
  - 11:4 "y volverían a Ti" with no accent on the preposition. 1886
    has the same "a tí", so it is logged as SHARED.
  - Footnote 11a is printed with no "a," label ("Véase i, II Nefi
    10." after a blank margin). Session A had called it a print
    defect and not logged it; logged now on the precedent of 2 Nefi
    23g (missing "g") and Helamán 3d (missing "d,").
- Not an error: 11:24 "un cierto número de veros descendientes". 1886
  has the same, and "vero" (= verdadero) is a real word, marked
  obsolete in the DLE; a legitimate archaism.
- Footnote 11g "NorteAmérica" (no space) was deliberately preserved
  by Session A as printed. Under rule 23, 11f "10:5-11" is already
  normalized. Block 2 resolves correctly: 3316/3319/3324→398,
  3317/3320→3309 (Helamán 10b, hambre).

Errors logged this unit: 11:4 "a Ti" (shared), 11:12 "desparezca",
footnote 11a missing label.
Silent fixes: 11:31 restored "á sus propias tierras,".
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# Helamán 12 (2026-10-02)

Pages: file 0489-0491 (book 467-469; "CAPÍTULO 12." mid-page 489,
chapter ends near the top of page 491 where "CAPÍTULO 13." begins).
Footnotes 12a-12j (3326-3335).

- Helamán 12:1-26, PDF pages 489-491. Checked word for word against
  the image. 1886 (file 483) was checked for v.4-21.
- Already logged: 12:11 "todo la tierra", 12:22 "Poi lo tanto", 12:25
  "dsesaría". Family entries cover 12:6, 12:18, 12:22 and 12:25
  "Quién/quién/quiénes", 12:12 "aún", and 12:25 "habrán algunos".
- **SILENT-CORRECTION REVERSAL: 12:11 "Sí, por" → "Si, por".** The
  "i" has a round dot, unlike the "Sí," of v.12 just below. Google
  reads "Si,"; 1886 has "Sí". Restored in librodm.txt and
  page_468.txt and logged as 1920-only.
- **NEW ERROR LOGGED: 12:11 has no final punctuation** ("...tiembla
  todo la tierra" and then v.12). 1886 ends with "tierra.". The
  transcription already had no mark.
- Not logged: 12:6 "su guia". 1886 also has "guia", and 1920 itself
  is mixed (4 "guía" to 2 "guia", the other being Jacob 4:5); it is
  on the permitted list.
- Footnotes match the image. The print has "Isaías 38:7, 8", "Éther
  14:1, 2" and "9:5, 6, 8"; Block 1 has them normalized under rule
  23. 12g "Versículos 25, 26" → "25-26" (editor, 2026-10-03:
  apply rule 23). At the same time, the remaining verse-number lists
  still printed with ", " were normalized under rules 23/24 in both
  blocks and the page files: 2g/266 "15-16", 19h/522 "17,21", 14i/1979
  "1,14", 3f/3164 "9,11", 3r/3176 "5,9", 18p/3769 "22-23", 18t/3773
  "29-30", 4j/4125 "15,21", 18q/3770 "III Nefi 11:14,16". Block 2 resolves
  correctly: 3326→168, 3327→2415 (Alma 30-2a), 3331→949 (Jacob 6k),
  3332→9 (I Nefi 2b), 3333→3332, 3334/3335→951 (Jacob 6m).

Errors logged this unit: 12:11 "Si," and 12:11 missing final period
(both 1920-only).
Silent fixes: footnote 3t letter (both blocks). One misprint restored.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# Helamán 13 (2026-10-02)

Pages: file 0491-0495 (book 469-473; "CAPÍTULO 13." and its italic
subheading mid-page 491, chapter ends mid-page 495 where "CAPÍTULO
14." begins). Footnotes 13a-13r (3336-3353).

- Helamán 13 subheading and 13:1-39, PDF pages 491-495. Checked word
  for word against the image. 1886 (file 485-487) was checked for
  v.5-33.
- Already logged: the subheading (order and accents), 13:7
  "aninciado", 13:14 "se ha conservada", 13:21 "también. porque" and
  "aunuciado", 13:22 "requezas", 13:39 "esuchad". Family entries
  cover 13:6, 13:14 and 13:15 "Quién/quién", 13:18 "él que", 13:27
  "ésto/aquéllo" and 13:29 "aún". 13:22 "envidia, de" was already
  ruled a comma (editor, 2026-09-05). 13:33 "acordadodel" is
  preserved as printed, per Session A's note.
- **SILENT-CORRECTION REVERSALS (misprints restored and logged):**
  - 13:28 "y de vuestro plata" (Google agrees; 1886 "vuestra").
  - 13:32 "tenéis encíma", with a clean acute on the "i" (Google
    agrees; 1886 "encima"). Added as an AMPLIACIÓN to FAMILIA acento
    agudo espurio.
- **NEW ERRORS LOGGED (all 1920-only against 1886):**
  - 13:12 "sí, ¡ay esta gran ciudad!" is missing the "de" that the
    same formula has earlier in the verse and in v.14-16.
  - 13:17 "sí, a causa", a preposition with no accent (1886 "á").
  - 13:28 "vuestros bienes le daréis" has no mark between the two
    clauses (1886 has ";").
- Not logged (shared with 1886): 13:24 "Sí, ay de este pueblo"
  without "¡" (Session A had asked for a 1886 check; 1886 also has
  none). 13:24 "desecháis, á" stays a comma (Google reads ",").
- All footnotes match the image. Block 2 resolves correctly:
  3336→653 (II Nefi 25o, ley de Moisés), 3337→1003, 3338/3340→79
  (I Nefi 12d, which cites Helamán 13:5-6,9-10), 3342→1654 (Alma 2m,
  Gideón), 3343/3344/3346→3330 (Helamán 12e, maldición), 3347→3330,
  3349→3347.

Errors logged this unit: 13:12, 13:17, 13:28 (x2), and 13:32 via the
spurious-accent family.
Silent fixes: none (two misprints restored).
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# Helamán 14 (2026-10-02)

Pages: file 0495-0498 (book 473-476; "CAPÍTULO 14." mid-page 495,
chapter ends mid-page 498 where "CAPÍTULO 15." begins). Footnotes
14a-14z, 14-2a-14-2e (3354-3384).

- Helamán 14:1-31, PDF pages 495-498. Checked word for word against
  the image.
- Already logged: 14:5 "aparacerá" (shared with 1886) and footnote 14v
  "I Nefi 9:11". Family entries cover 14:4 and 14:8 "él que", 14:30
  "él que" (x2), 14:17 and 14:20 "aún", and 14:23 "habrán" (x2).
  14:21 "masa completa, se despedazarán" was already ruled a
  scan/ink artifact by the editor (page_475 note).
- **TRANSCRIPTION FIX: 14:4 "asegurareis" → "aseguraréis".** The print
  is accented, and Google agrees. Fixed in librodm.txt and
  page_474.txt.
- **NEW ERRORS LOGGED (footnotes):**
  - 14o is printed TWICE ("o, Véase q, Alma 12." two times) in the
    page-475 footnote block, though the body has only three markers
    (n, o, p). Google reads both. 1879 has no duplicate, so it's
    1920-only. The transcription keeps a single 14o.
  - 14-2a "IV Nefi 23:7-13" cites a chapter that doesn't exist (IV
    Nefi has one chapter). The intended passage is III Nefi 23:7-13,
    where Jesus recalls Samuel's prophecy that "muchos santos se
    levantarían... y aparecerían á muchos", exactly the annotated
    text of 14:25. 1879 has the same "IV. Nep. 23:7-13", so this is
    INHERITED from 1879. Preserved in both blocks.
- Footnotes otherwise match the image. The print's "Versículos 26, 27",
  "1:16, 17" and "13:3, 7" are normalized under rule 23. Block 2
  resolves correctly: 3363→263 (II Nefi 2d), 3364/3366→367 (II Nefi
  9j), 3365→261/262, 3367/3369→1898 and 3368→1899 (Alma 12p/q),
  3371/3382→177 (I Nefi 19i), 3379→846 (Jacob 4g), 3381→3372,
  3383→271 (II Nefi 2l). 3380 carries the inherited "IV Nefi 23:7-13".
- Noted for Helamán 15: footnote 15a (printed on page 476) reads
  "Véase v/y, Helamán 14"; Block 1 has "y" (desolate cities, which
  fits "casas quedarán desoladas"). To check in the next unit.

Errors logged this unit: footnote 14o duplicated (1920-only); footnote
14-2a "IV Nefi 23" (inherited from 1879).
Silent fixes: 14:4 "aseguraréis" accent.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# Helamán 15 (2026-10-02)

Pages: file 0498-0500 (book 476-478; "CAPÍTULO 15." mid-page 498,
chapter ends mid-page 500 where "CAPÍTULO 16." begins). Footnotes
15a-15m (3385-3397).

- Helamán 15:1-17, PDF pages 498-500. Checked word for word against
  the image and against 1886 (file 491-493).
- No earlier entries for this chapter, apart from 15:3 "quién" (x2) in
  the relative-pronoun family.
- **NEW ERRORS LOGGED (both 1920-only):**
  - 15:12 "y a pesar de que serán echados", an unaccented preposition
    right after the superscript "j". The same phrase has "á pesar" on
    the line before, and 1886 has "á pesar".
  - 15:8 "Por lo tanto, cuántos hayan llegado á este grado", an
    accented relative (1886: "cuantos"). Added as an AMPLIACIÓN to the
    relative-pronoun family.
- **Revised after the editor's instruction (2026-10-02): a grammar
  error of the period is logged even when 1886 shares it.**
  - 15:8 "en lo que han sido hecho libres" (agreement; 1886 has the
    same) is logged as SHARED.
  - 15:15 "que se os han sido mostradas, se les hubieran sido
    mostradas" (mixed passive, "se" + "ser" passive) led to a new
    FAMILIA pasiva mixta "se + haber + sido". A search found 37
    instances in 13 books (2 Nefi through Moroni), including 8:13 "á
    quién se le había sido dado", which I had left unlogged in
    Helamán 8. 1886 shares 8:13 and 15:15; the rest were not checked
    one by one. CORDE confirmation is pending: the editor runs the
    query strings given in the entry. 15:13 "vero
  conocimiento" is a legitimate archaism (as at 11:24) and 1886 has it
  too.
- Footnote 15a (printed at the foot of page 476): the target letter's
  glyph matches the label of note 14y on the same page, so it is "y",
  as in Block 1 (Google could not read it). That settles the question
  carried over from Helamán 14. 15l prints "también c, II Nefi 27"
  without "véase" (unlike 15g/15i); transcribed as printed, a
  stylistic variant only.
- Block 2 resolves correctly: 3385→3378 (Helamán 14y, desolate cities),
  3386/3388→967 (Jacob 7n), 3387→653, 3391/3393/3396→975/682 (Enos 1c,
  II Nefi 27c), 3392→176 (Zenos), 3395→1733 (Buen Pastor), 3397→1827.

Errors logged this unit: 15:12 "a pesar"; 15:8 "cuántos" (family); 15:8
"hecho libres" (shared); FAMILIA pasiva mixta (37 instances, incl.
15:15 x2 and 8:13).
Silent fixes: none.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# Helamán 16 (2026-10-02)

Pages: file 0500-0503 (book 478-481; "CAPÍTULO 16." mid-page 500,
chapter and book end at the top of page 503, followed by the III Nefi
heading). Footnotes 16a-16g (3398-3404).

- Helamán 16:1-25, PDF pages 500-503. Checked word for word against
  the image and against 1886 (file 493-495).
- Already logged: 16:5 "aunuciadas", "buatizase" and
  "arrepentiéndose"; 16:12 "de os"; 16:20 "podermos"; 16:21
  "sugetarán"; 16:23 "piodigios" and "ápesar". Family entries cover
  16:10 "circumspectamente" (circum-), 16:10 and 16:21 "él que", and
  16:22 "quién".
- **FOOTNOTE FIX (transcription slip): 16f "Véase e, Mosíah 3" →
  "Véase a".** The print has "a" (Google reads "a"), and 1879 has "f,
  see a, Mos. III". Mosíah 3a [1096] cites Mosíah 15:1-5 and Alma
  11:38-39 (Christ as the Eternal Father), which fits "el Padre del
  cielo y de la tierra"; 3e [1100] is "dolor del cuerpo". Block 1 and
  page_480 were corrected, and Block 2 3403 changed from 1100 to 1096.
- **NEW ERRORS LOGGED:**
  - 16:3 "habían muchos más" (1886: "había"), 1920-only. Added to the
    existential-"haber" family (total 45).
  - 16:4 "conocieran de que" (an extra "de"), SHARED with 1886.
  - 16:7 "se iban á echarse" (doubled "se"), SHARED with 1886.
  - 16:15 "depender sólo en" (1920 itself uses "depender de"
    elsewhere), SHARED with 1886.
  The three shared ones are logged under the editor's rule of
  2026-10-02 that grammar errors are logged even when 1886 shares
  them.
- Not an error: 16:1 "y no se negaron, deseando ser bautizados al
  Señor". 1886 has "y no los negáron... para el Señor"; 1920 revised
  the wording, and the result is grammatical. Noted only.
- Block 2 otherwise resolves correctly: 3399→378 (II Nefi 9u, bautismo).

Errors logged this unit: 16:3 (family), 16:4, 16:7, 16:15 (shared).
Silent fixes: footnote 16f letter (both blocks).
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.) **End of the book of Helamán.**

# III Nefi heading + III Nefi 1 (2026-10-02)

Pages: file 0503-0506 (book 481-484; book heading "III NEFI. / LIBRO
DE NEFI. / HIJO DE NEFI, Y NIETO DE HELAMÁN." and its italic summary
mid-page 503; chapter 1 ends near the top of page 506). Footnotes
1a-1z, 1-2a (3405-3431).

- Book heading, italic summary and III Nefi 1:1-30, PDF pages 503-506.
  Checked word for word against the image. 1886 (file 496) was checked
  for the heading and v.1-7.
- Already logged: 1:3 "análes", 1:5 "aunuciadas", 1:11 "c amó" and
  "Dos", 1:16 "frustado", 1:18 "lo profetas", 1:19 "se curso", 1:29
  "porque;". Family entries cover 1:3 "dónde", 1:9 "en el cuál", 1:5
  and 1:24 "hubieron", 1:17 "en él del Sud", 1:19 "se les había sido
  dada" (mixed passive), 1:25 "se había cumplida" (participle), and
  1:30 "aflijidos" (the j family's sweep).
- **SILENT-CORRECTION REVERSAL: 1:7 "empezó" → "empezo".** The print
  has no accent (clean type, Google agrees); 1886 has "empezó". Restored
  in librodm.txt and page_482.txt and logged as 1920-only.
- **AMPLIACIÓN to the relative-pronoun family:** the book heading's
  summary has "quién era hijo de Alma, el cuál era hijo de Alma... quién
  era hijo de Lehi" (3 accented relatives; 1886 has "quien" and "el
  cual"). 1920-only.
- Not logged: 1:22 "é impedirles que no creyeran", an expletive "no"
  after a verb of prevention (common in classical and period Spanish).
- All footnotes match the image. Block 2 resolves correctly:
  3406→1003, 3407→12 (I Nefi 3a, planchas), 3417→1117, 3418→1292
  (Mosíah 15o), 3419→1097 (Mosíah 3b), 3429→378, 3430→653.

Errors logged this unit: 1:7 "empezo"; heading relatives (family).
Silent fixes: footnote 3t letter (both blocks). One misprint restored.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# III Nefi 2 (2026-10-02)

Pages: file 0506-0508 (book 484-486; "CAPÍTULO 2." mid-page 506,
chapter ends near the top of page 508). Footnotes 2a-2k (3432-3442).

- III Nefi 2:1-19, PDF pages 506-508. Checked word for word against
  the image. 1886 (file 499-500) was checked for v.6-11; v.1-5 fall
  on a 1886 page I did not crop.
- Already logged: 2:18 "volveron", 2:19 "etando". The "él" family
  covers 2:15 "como él de los Nefitas".
- **AMPLIACIÓN to FAMILIA pasiva mixta:** 2:3 "ya no creía que se le
  serían dadas más señales" uses the same "se" + "ser" passive, but in
  a simple tense. A sweep found 43 simple-tense matches (2 Nefi through
  Éther). They were added to the family with an explicit caveat: they
  are pattern matches, not yet verified one by one against images or
  1886, and some could be another construction. Each is to be checked
  when the proofread reaches its chapter. The family total is now 80.
- Not logged: 2:1 "cualquiera señal" (the unshortened "cualquiera"
  before a noun is normal in period Spanish).
- All footnotes match the image ("Mosíah 29:46, 47", "III Nefi 1:2, 3"
  are normalized under rule 23). Block 2 resolves correctly.

Errors logged this unit: the mixed-passive family extended (2:3 + 42
other matches flagged for checking).
Silent fixes: none.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# III Nefi 3 (2026-10-02)

Pages: file 0508-0511 (book 486-489; "CAPÍTULO 3." mid-page 508,
chapter ends near the top of page 511). Footnotes 3a-3t (3443-3462).

- III Nefi 3:1-26, PDF pages 508-511. Checked word for word against
  the image and against 1886 (file 501-504).
- Already logged: 3:15 "dicíendoles" (also in the spurious-accent
  family), 3:16 "giandes" and "requiería", 3:19 "de de", 3:21
  "Gidgiddoniles respondió les respondió". Families cover 3:3 "órdenes"
  and 3:11 "quiénes".
- **SILENT-CORRECTION REVERSAL: 3:9 "He aquí" → "He aqui"** (round dot
  on the "i" in clean type, Google agrees; 1886 has "Hé aquí"). Restored
  in librodm.txt and page_487.txt and logged as 1920-only.
- **NEW ERRORS LOGGED:**
  - 3:25 "en la época en que llegarán á atacarles", a future tense
    where the past context requires the subjunctive (1886: "llegaran").
    1920-only.
  - 3:25 "en un solo pais" without the accent, SHARED with 1886 (logged
    as with Palabras de Mormón 1:17 and Alma 47:35).
- Not logged: 3:5 "en lo que creáis ser justo" is the present
  subjunctive of "creer", correct. 3:15 "arrepintiereis... implorareis"
  without accents is consistent house style for these forms (cf.
  Helamán 7:23). 3:7 "entregáos" (1886 has "entregáosnos") is a 1920
  revision and grammatical.
- **FOOTNOTES:**
  - 3t "Véase p, Alma 43" → "Véase 2p" (a transcription slip; the
    print and 1879 both have "2p"). Block 2 3462 changed from 2693
    (Alma 43p, "Zoramitas") to 2719 (Alma 43-2p, "corazas, escudos",
    which fits "armaduras, escudos y broqueles").
  - 3r "Véase c, Alma 28" (for "se fortificaron") is a 1920 misprint
    for "Alma 48". 1879 has "see c, Alma 48"; Alma 48c is the
    fortifications note, already cited in 3f. Logged as 1920-only.
    Block 1 is kept as printed; Block 2 3460 changed from 2371 to the
    intended 2823 (precedent: 2511/2518).
  - The rest match the image ("Versículos 20, 21, 26; III Nefi 4:13,
    24, 26" and "13, 23, 24" are normalized under rule 23), and Block 2
    otherwise resolves correctly.

Errors logged this unit: 3:9 "aqui", 3:25 "llegarán", 3:25 "pais"
(shared), footnote 3r "Alma 28".
Silent fixes: footnote 3t letter (both blocks). One misprint restored.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# III Nefi 4 (2026-10-02)

Pages: file 0511-0514 (book 489-492; "CAPÍTULO 4." mid-page 511,
chapter ends at the top of page 514). Footnotes 4a-4m (3463-3475).

- III Nefi 4:1-33, PDF pages 511-514. Checked word for word against
  the image. 1886 (file 505-506) was checked for v.6-28.
- Already logged: 4:2 "nunguna", 4:16 "lleagaron", 4:23 "Zemnaríhan",
  4:27 "prisoneros", 4:28 "arbol" and "nurió". Families cover 4:7
  "vino a suceder" and 4:17 "él que".
- **NEW ERRORS LOGGED (all 1920-only):**
  - 4:15 "sin que los ladrones volvieron á atacarles", indicative after
    "sin que" (1886: "volvieran").
  - 4:24 "y conociendo, su debilidad", a comma between the verb and
    its object (1886 has no comma).
  - Footnote 4c "Sur America" without the accent (4b on the same line
    has "Norte América"). Noted in the entry: 2 Nefi 5h [862] "en
    America" is also unaccented in the transcription and not yet
    checked against its image.
- Not logged: 4:14 "cuando se huyó" (pronominal "huirse" is a
  period/archaic use, also in 1886); 4:16 "Porque suponían, si les
  envolvieran..., pudieran" (identical in 1886; a loose but readable
  conditional).
- Footnotes otherwise match the image; Block 2 resolves correctly
  (3466 "III Nefi 3:13-14,22-24"; 3472→3450; 3475→398).

Errors logged this unit: 4:15, 4:24, footnote 4c.
Silent fixes: none.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# III Nefi 5 (2026-10-02)

Pages: file 0514-0516 (book 492-494; "CAPÍTULO 5." at the foot of page
514, chapter ends near the bottom of page 516). Footnotes 5a-5o
(3476-3490).

- III Nefi 5:1-26, PDF pages 514-516. Checked word for word against the
  image and against 1886 (file 507-509).
- Already logged: 5:2 "toda las cosas", 5:4 "prisoneros", 5:5
  "amenzaas", 5:7-8 "vientidós...vienticinco", 5:18 "18" (no period)
  and "podermos", 5:22 "benedecidos"; footnotes 5g "5:9,12,1" and 5j
  "Dicípulos". The relative-pronoun family covers 5:12 "dónde", 5:14
  "quiénes" and 5:26 "dónde".
- **NEW ERRORS LOGGED:**
  - 5:4 "encerraban en prisones" (1886: "prisiones"), 1920-only.
  - 5:20 "dado á mi y á mi pueblo", the pronoun "mí" without its
    accent (1886: "á mí"), 1920-only. The entry notes that other
    unaccented "por mi"/"para mi"/"á mi," in 1920 could be the same
    case; a sweep is pending.
  - 5:3 "renunciaron de" (for "renunciaron á"), SHARED with 1886 and
    logged as a grammar error (like Alma 53:17).
  - Footnote 5g "Mormon" without the accent, 1920-only.
- Not logged: 5:5 "todos los que se les encontraron profiriendo",
  identical in 1886 and readable.
- All footnotes otherwise match the image; Block 2 was spot-checked.

Errors logged this unit: 5:3 (shared), 5:4 "prisones", 5:20 "á mi",
footnote 5g "Mormon".
Silent fixes: none.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# III Nefi 6 (2026-10-02)

Pages: file 0516-0519 (book 494-497; "CAPÍTULO 6." at the foot of page
516, chapter ends mid-page 519). Footnotes 6a-6v (3491-3512).

- III Nefi 6:1-30, PDF pages 516-519. Checked word for word against the
  image and against 1886 (file 510-511).
- Already logged: 6:2 "specie", 6:4 "posperar", 6:9 "9" (no period),
  "ásí" and "vientiocho", 6:10 "vientinueve", 6:12 "oportuñidades" and
  "cause", 6:13 "retaliar" (logged as NOT an error), 6:19
  "hallánbanse", 6:27 "juntamente, y, se". Families cover 6:10
  "hubieron" and "aún", and 6:18 "se les había sido enseñada".
- **AMPLIACIÓN to the existential-"haber" family:** 6:11 "habían
  muchos mercaderes", 6:12 "habían muchos que eran ignorantes" and
  6:23 "hubieron muchos". 1886 has "había", "había" and "hubo", so all
  three are 1920-only. The family total is now 48.
- Not logged (confirmed by the editor's CORDE queries, 2026-10-03): 6:5
  "que les impidiera de prosperar" (1886 has the same). "impedir de" +
  infinitive is a legitimate older construction. "impedir de" gives 2
  hits (Hugo de Celso 1540-53 "impedir de casarse"; Juan de Pineda 1589
  "impedir de gozar"). "impide de" gives 7: 1437, 1513, 1541, 1584 (San
  Juan de la Cruz, "la impide de vivir"), 1587, 1748 (Antonio de Ulloa,
  "le impide de hacerse") and 1842 (a translation from French, so
  possibly a gallicism). Every other hit is the unrelated "de modo /
  de manera / de día" phrase. The construction runs from the 15th into
  the 18th century, which fits the Bible-register rule.
- Footnotes match the image (6f lacks its final period; separator,
  silent; 6o is printed in roman type). Block 2 was spot-checked.

Errors logged this unit: 6:11, 6:12, 6:23 (haber family).
Silent fixes: none.
Flagged/open (needs editor's eyes): none new. (8:24 "negar." is still
open.)

# III Nefi 7 (2026-10-02)

Pages: file 0519-0522 (book 497-500; "CAPÍTULO 7." mid-page 519,
chapter ends near the top of page 522). Footnotes 7a-7j (3513-3522).

- III Nefi 7:1-26, PDF pages 519-522. Checked word for word against the
  image and against 1886 (file 512-513).
- Already logged: 7:12 "alagados" (shared), 7:15 "abdominaciones", 7:16
  "coracones". The relative-pronoun family covers 7:9, 7:10, 7:21 and
  7:22 (x2).
- No new errors. The text matches the image throughout; 7:16
  "Asípues" is a tight space, transcribed "Así pues".
- **RESOLVED (editor CORDE check, 2026-10-03): logged.** "se había
  transcurrido" has zero CORDE hits. A new FAMILIA "transcurrir" pronominal
  covers 4 instances (2 Nefi 5:28, III Nefi 7:8, IV Nefi 1:40 and 1:48).
  Original note: 7:8 "á penas se habían transcurrido seis
  años" uses "transcurrir" as a pronominal verb. 1886 has the same ("se
  habían trascurrido"). The DLE lists "transcurrir" as intransitive
  only. If the editor wants a ruling, a CORDE query for "se había
  transcurrido" / "se han transcurrido" (1700-1920) would show whether
  it was a period usage.
- Footnotes match the image; Block 2 resolves correctly (3513/3515→398,
  3521/3522→378).

Errors logged this unit: none.
Flagged/open (needs editor's eyes): 7:8 "se habían transcurrido"
(optional CORDE check). (8:24 "negar." is still open.)

# III Nefi 8 (2026-10-02)

Pages: file 0522-0524 (book 500-502; "CAPÍTULO 8." mid-page 522,
chapter ends mid-page 524). Footnotes 8a-8z, 8-2a-8-2l (3523-3560).

- III Nefi 8:1-25, PDF pages 522-524. Checked word for word against the
  image; 1886 (file 515) was checked for v.1-8.
- No individual errors-log entries for this chapter before now. Families
  cover 8:1 "quién", 8:18 "dónde" and 8:23 "habían grandes
  lamentaciones".
- **AMPLIACIÓN to FAMILIA pasiva mixta:** 8:4 "á pesar de habérseles
  sido dadas tantas señales" (SHARED with 1886), plus Mosíah 18:29
  "habiéndosele sido mandado", found by a sweep for the enclitic form
  that the earlier patterns missed. The family total is now 82.
- The text matches the image throughout (8:23 "vistaninguna" is a tight
  space).
- **RESOLVED (editor, 2026-10-03): "v".** Compared with a real "r" and a
  real "v" on the same page, the glyph matches the "v" shape with some ink
  missing, not the footnote "r". Block 1 keeps "Véase v"; no log entry.
  Original note: **Flagged: footnote 8-2f (3554), file 523, last line of the footnote
  block.** The print reads "2f, Véase ʳ, Helamán 14." The superscript has
  a vertical stem with a right-hand arm, shaped like an "r" and unlike
  the rounded "v" in 8f and 8n on the same page. Block 1 has "Véase v".
  1879 (file 504) prints "2f, see v, Hela. 14", and Helamán 14v
  (tempestades) fits "tempestad", while 14r is the darkening of the sun.
  If the print is "r", it is a 1920 misprint to log (Block 1 → "r",
  Block 2 kept on 3375 per the 2511/2518 precedent). Left as "v"
  pending the editor's look.
- Footnotes otherwise match the image; Block 2 was spot-checked.

Errors logged this unit: mixed-passive family extended (8:4, Mosíah
18:29).
Flagged/open (needs editor's eyes): none (footnote 8-2f resolved as "v").
(8:24 "negar." and III Nefi 7:8 are still open.)

# III Nefi 9 (2026-10-02)

Pages: file 0524-0527 (book 502-505; "CAPÍTULO 9." mid-page 524,
chapter ends at the top of page 527). Footnotes 9a-9z, 9-2a-9-2b
(3561-3588).

- III Nefi 9:1-22, PDF pages 524-527. Checked word for word against the
  image and against 1886 (file 518-519).
- Already logged: 9:9 "presenca" and "país.;", 9:11 "11" (no period),
  9:13 "habeís", 9:18 "la luz la vida".
- No new errors. The text matches the image throughout.
- Not logged: 9:9 "que eran los peores de todos los de toda la tierra"
  (1886 has "las peores de todas", agreeing with "iniquidades"; 1920's
  masculine refers back to "pecados y iniquidades" together, which is
  grammatical). 9:20 "con fuego y el Espíritu Santo" and 9:21 "salvar
  al mundo de pecado" are identical in 1886 and acceptable.
- Footnote 9n (file 525): the print has "Véase ·." with only a faint,
  broken fragment where the target letter should be. It is consistent
  with a damaged "i" (9m just before it reads "Véase i."). Treated as a
  print defect; Block 1 keeps "Véase i". Not logged.
- Footnotes otherwise match the image; Block 2 was spot-checked.

Errors logged this unit: none.
Flagged/open (needs editor's eyes): none new. (8:24, III Nefi 7:8 and
III Nefi 8-2f are still open.)

# III Nefi 10 (2026-10-02)

Pages: file 0527-0529 (book 505-507; "CAPÍTULO 10." at the top of page
527, chapter ends near the top of page 529). Footnotes 10a-10z
(3589-3614).

- III Nefi 10:1-19, PDF pages 527-529. Checked word for word against the
  image and against 1886 (file 520-521).
- Already logged: 10:7 "epoca", 10:18 "reciberon"; footnotes 10f
  "Háciendo" and 10t "Néfi". Families cover 10:14 "quién" and 10:16 "por
  que".
- **NEW ERRORS LOGGED (both 1920-only; Google agrees in both):**
  - 10:13 "ni enterados en la tierra" (1886: "enterrados").
  - 10:19 "la historia de su ministrio" (1886: "ministerio").
- **FOOTNOTE FIXES (transcription slips, target letters):**
  - 10g "Véase i, Helamán 14" → "Véase t". The glyph is a crossbarred
    "t". Helamán 14t [3373] is the "rocas" note, and it cites III Nefi
    10:9, this very verse ("pararon las rocas"). Block 2 3595 changed
    from 3362 to 3373.
  - 10p "Véase i" → "Véase l". The print clearly has "l"; 10l (III Nefi
    8:8,24; 9:3,9-10, the burned cities) fits "por el fuego". Block 2
    3604 changed from 3597 to 3600.
  - Page_506.txt synced for both.
- Not logged: footnote 10f "a las 7:30" with an unaccented preposition
  (precedent: Éther 15d "a la" in a footnote was ruled not an error).
- Block 2 otherwise resolves correctly.

Errors logged this unit: 10:13 "enterados", 10:19 "ministrio".
Silent fixes: footnotes 10g and 10p (both blocks).
Flagged/open (needs editor's eyes): none new. (8:24, III Nefi 7:8 and
III Nefi 8-2f are still open.)

# III Nefi 11 (2026-10-03)

Pages: file 0529-0532 (book 507-510; "CAPÍTULO 11." and its italic
summary mid-page 529, chapter ends mid-page 532, where the
already-verified misprint "CAPTULO 12." begins). Footnotes 11a-11z,
11-2a-11-2u (3615-3661).

- III Nefi 11 summary and 11:1-41, PDF pages 529-532. Checked word for
  word against the image and against 1886 (file 522-523).
- Already logged: 11:8 "en medio. de ellos", 11:31 "decalraré", 11:32
  "triago", 11:38 "no en podréis". Families cover 11:7 and 11:10
  "Quién", 11:15 and 11:29 "quién", 11:8 "aquéllo", 11:28 "mas", and
  11:12 "se les había sido profetizado".
- **SILENT-CORRECTION REVERSAL: 11:15 "los clavos" → "los calvos".**
  Transposed letters (Google agrees; 1886 has "clavos"; v.14 of the
  same page prints "clavos" correctly). Restored in librodm.txt and
  page_508.txt and logged as 1920-only.
- **NEW ERRORS LOGGED:**
  - 11:3 "no comprendiendo de donde provenía", an indirect question that
    needs "dónde". SHARED with 1886. The entry also notes III Nefi 8:16
    "supiera á donde fueron" (1886 not checked).
  - 11:25 "Habiéndoseme sido dada" added to FAMILIA pasiva mixta (SHARED
    with 1886; missed earlier because the sweep was case-sensitive).
    The total is now 83.
- Not logged: 11:28 "ántes" (accented, as in 1886 and in the period's
  spelling; already on the permitted list).
- Footnotes match the image; normalized Block 1 forms follow rules
  23/24.

Errors logged this unit: 11:15 "calvos", 11:3 "de donde" (shared),
11:25 (mixed-passive family).
Flagged/open (needs editor's eyes): none.

# III Nefi 12 (2026-10-03)

Pages: file 0532-0535 (book 510-513; "CAPTULO 12. (Véase Mateo 5.)"
mid-page 532, chapter ends mid-page 535). Footnotes 12a-12y
(3662-3686).

- III Nefi 12:1-48, PDF pages 532-535. Checked word for word against the
  image and against 1886 (file 526-527).
- Already logged: the heading "CAPTULO 12.", 12:3 "podres", 12:25
  "Reconsiliáos", 12:26 "senina". Families cover 12:26 "aún" and 12:42
  "á quién" (x2).
- **CONFIRMED (deferred from Helamán 7):** 12:24 "del corazon" and 12:28
  "su corazon" are both unaccented in the image (1886 also "corazon").
  The Helamán 7:14 entry is updated.
- **NEW ERROR LOGGED:** 12:40 "te quitare tu túnica, déjele llevar tu
  capa" mixes "usted" into a "tú" address; it should be "déjale"
  (Reina-Valera Mt 5:40 has "déjale"). SHARED with 1886.
- Not logged:
  - 12:31 "que la dé escritura de divorcio" is laísmo (dative "la"),
    also in 1886. RAE grammars of the late 18th and early 19th century
    accepted feminine dative "la", so it counts as period/Bible-register
    usage.
  - 12:13 "á vosotros os doy ser la sal" and 12:22 "en peligro de la
    justicia" are 1920 rewordings of 1886 ("vosotros sois la sal", "de
    ser juzgado por él"), and both are grammatical.
  - 12:20 "guardareis" without the accent is house style for this form.
- Footnotes match the image.

Errors logged this unit: 12:40 "déjele" (shared); 12:24/28 "corazon"
confirmed.
Flagged/open (needs editor's eyes): none.

# III Nefi 13 (2026-10-03)

Pages: file 0535-0537 (book 513-515; "CAPÍTULO 13. (Véase Mateo 6.)"
mid-page 535, chapter ends near the bottom of page 537). Footnotes
13a-13c (3687-3689).

- III Nefi 13:1-34, PDF pages 535-537. Checked word for word against the
  image and against 1886 (file 529).
- Already logged: 13:12 "libranos", 13:21 "alli".
- **NEW ERRORS LOGGED (both 1920-only):**
  - 13:23 "Sí, por tanto, la luz que hubiere..." The conditional "si"
    carries the affirmative accent (1886: "Si,"). It is the reverse of
    Helamán 12:11.
  - 13:26 "No sois vosotros mucho mejores que ellas?" lacks the opening
    "¿" (1886: "¿No sóis..."). The page's other questions have both
    marks.
- Not logged: 13:24 "servir á Dios y á las riquezas" (1886: "al Mamon")
  is a 1920 rewording; 13:5, 13:7 "orareis" and 13:17 "ayunareis" are
  house style.
- Footnotes match the image.

Errors logged this unit: 13:23 "Sí", 13:26 missing "¿".
Flagged/open (needs editor's eyes): none.

# III Nefi 14 (2026-10-03)

Pages: file 0537-0539 (book 515-517; "CAPÍTULO 14. (Véase Mateo 7.)" at
the foot of page 537, chapter ends at the top of page 539). Footnotes
14a-14c (3690-3692).

- III Nefi 14:1-27, PDF pages 537-539. Checked word for word against the
  image and against 1886 (file 530-531).
- Already logged: 14:25 "cayo". The relative family covers 14:9 "á quién".
- **NEW ERROR LOGGED:** 14:13 "Entrad por la puerta estrecha porque ancha
  es la puerta" has no mark between the clauses (1886: "derecha:
  porque"). 1920-only; the colon was dropped when 1920 revised
  "derecha" to "estrecha".
- **RESOLVED (editor, 2026-10-03): logged**, with "estrecha" in _cleaned.
  Original note: **Flagged for the editor:** 14:14 "Porque recta es la puerta" (1886
  has the same). Matthew 7:14 means "narrow" (KJV "strait"; Reina-Valera
  "estrecha"), but "recta" means "straight": an apparent
  strait/straight mistranslation inherited from 1886. 1920 fixed the
  same word in v.13 ("derecha" → "estrecha") but not here. It is a
  meaning error, not a spelling or grammar one, so the editor decides
  whether to log it and whether to change it to "estrecha" in _cleaned.
- Not logged: 14:9 "O, ¿Qué hombre" (capital after "¿" mid-sentence, as
  in 1886); 14:12 "deseareis" is house style.
- Footnotes match the image.

Errors logged this unit: 14:13 missing colon.
Flagged/open (needs editor's eyes): none (14:14 resolved).

# III Nefi 15 (2026-10-03)

Pages: file 0539-0541 (book 517-519; "CAPÍTULO 15." mid-page 539,
chapter ends at the top of page 541). Footnotes 15a-15v (3693-3714).

- III Nefi 15:1-24, PDF pages 539-541. Checked word for word against the
  image, 1886 (file 532-533) and 1879 (file 520) for footnote m.
- Already logged: 15:1 "enseñada" and "exhaltado", 15:2 "habían
  algunos", 15:4 "cumplida", 15:19 "no saben de no vosotros". Families
  cover 15:9, 15:11 and 15:21 "quién/quiénes".
- **SILENT-CORRECTION REVERSAL: 15:12 "discípulos" → "discipulos"**
  (unaccented in print and Google; 1886 the same). Restored and logged
  as SHARED.
- **NEW ERRORS LOGGED:**
  - 15:20 "es á causa de su iniquidad, que saben de ellas" is missing
    "no", which reverses the meaning (1886 "que no saben"; 1879 "know
    not"). 1920-only. Note that v.19 has an extra "no" (already logged),
    so the word looks displaced.
  - 15:24 "Más, he aquí" puts an accent on the conjunction "mas" (1886
    "Mas"). 1920-only.
  - 15:2 "admiraban acerca de que quiso decir", an indirect question
    without "qué". SHARED with 1886.
  - Footnote 15m "Véase II Nefi 31." lacks the target letter (missing
    part of a reference). INHERITED from 1879 ("see II. Nep. 31.").
- Footnotes otherwise match the image.

Errors logged this unit: 15:12, 15:20, 15:24, 15:2, footnote 15m.
Flagged/open (needs editor's eyes): none.

# III Nefi 16 (2026-10-03)

Pages: file 0541-0543 (book 519-521; "CAPÍTULO 16." mid-page 541,
chapter ends near the top of page 543). Footnotes 16a-16s, 16u-16z,
16-2a (3715-3740; there is no "t").

- III Nefi 16:1-20, PDF pages 541-543. Checked word for word against the
  image, 1886 (file 534-535) and 1879 (file 522) for the lettering.
- Already logged: 16:2 "quiónes", 16:4 and 16:7 "plentitud", 16:8 "esta
  país" and "pistoteado", 16:10 "sacredotales" and "plentud".
- **LINE FIX (transcription):** 16:6/16:7 had been run together on one
  line ("Padre. 7. He aquí..."). The print starts v.7 on its own line;
  split in librodm.txt and page_519.txt.
- **NEW ERRORS LOGGED (both 1920-only):**
  - 16:4 "serán manifestadas a los Gentiles", an unaccented preposition
    right after the superscript "e" (1886 "á").
  - 16:18 "cuando al Señor vuelve á traer á Sión", "al" for the article
    "el" (1886 "el Señor").
- Footnote lettering skips "t" in both body and notes. 1879's note t
  ("fulfilled, when the Saints left the States and came to Utah") was
  dropped from the 1920 apparatus on purpose, together with its marker.
  This is an editorial omission, not an error; Block 1 keys follow the
  print.
- Not logged:
  - 16:17 "Y cuando se cumplirán las palabras del profeta Isaías" (a
    future after "cuando"; 1886 has the same). RESOLVED (editor's CORDE
    query, 2026-10-03): NOT an error. The Reina-Valera 1909 (Daniel 8:23)
    has the same construction, "cuando se cumplirán los prevaricadores";
    the other hit (Alfonso X) is an interrogative. Bible register.
  - Footnote 16w "Siéndose cumplido ya": LOGGED after the editor's
    clarification (2026-10-03) as part of FAMILIA pasiva mixta (total
    84).
- Footnotes match the image.

Errors logged this unit: 16:4 "a", 16:18 "al Señor".
Flagged/open (needs editor's eyes): none (see the two "not logged" notes
if wanted).

# Footnote accent check (2026-10-03, between III Nefi 16 and 17)

The editor asked whether footnotes follow the body's accent conventions.
They do: preposition "á" 11 vs "a" 3, conjunction "ó" 10 vs "o" 1,
"fué" 12 vs "fue" 0 (the body has "á" 2,353 vs "a" 14). The four
exceptions were checked against the image and logged (editor,
2026-10-03): III Nefi 10f "a las 7:30", Éther 5d "siguen a la", Éther
12p "carácteres o jeroglíficos", and Éther 15d "les llevó a la región"
(added to the existing 15:10 nota-d entry).

# III Nefi 17 (2026-10-03)

Pages: file 0543-0545 (book 521-523; "CAPÍTULO 17." mid-page 543,
chapter ends mid-page 545 where "CAPÍTULO 18." begins). Footnotes
17a-17m (3741-3753).

- III Nefi 17:1-25, PDF pages 543-545. Checked word for word against the
  image, and against 1886 (file 536-537) for the points below.
- Already logged: 17:1 "concludio", 17:4 "perididas", 17:17
  "marvillosas" and "concibir", 17:24 "descedían".
- Already resolved in page_521.txt: v.7 "Traédmeles" and "vosotros"
  (under-inked "o"s, not misprints); v.7 "óque" set as "ó que".
- **NEW ERROR LOGGED (shared with 1886):** 17:3 "para que entendáis, y
  que preparáis vuestro entendimiento", an indicative coordinated with
  the purpose subjunctive (should be "preparéis"). 1886 has "preparais".
  The English is the imperative "and prepare your minds"; the modern
  Spanish edition has "y preparad vuestras mentes".
- Not logged:
  - 17:22 ends with a comma ("Él lloró de nuevo,") and v.23 starts "Y
    hablando". 1886 has the same; the sentence runs on into v.23.
  - 17:15 "dan testimonio la multitud que le oyeron", plural verb with
    a collective subject (ad sensum). Normal in this text.
- Footnotes 17a-17m (Block 1 and Block 2) match the image, including
  17l/17m "Véase g." (the small superscript "g" that looks like "o",
  settled in page_522/523.txt). Footnote 17d "Ether 12:12" has no accent,
  as printed.

Errors logged this unit: 17:3 "que preparáis".
Flagged/open (needs editor's eyes): none.

# III Nefi 18 (2026-10-03)

Pages: file 0545-0548 (book 523-526; "CAPÍTULO 18." mid-page 545,
chapter ends mid-page 548 where "CAPÍTULO 19." begins). Footnotes
18a-18z, 18-2a-2c (3754-3782).

- III Nefi 18:1-39, PDF pages 545-548. Checked word for word against the
  image, and against 1886 (file 538) for v.3/v.7.
- Already logged: 18:13 "hayan", 18:19 "necessario", 18:24 "mundo He"
  and "levantada--lo", 18:26 "de, nuevo" and "discipulos", 18:39
  "partio"; 18:7 "él que" (FAMILIA "él" por "el"); 18:33 "á quién"
  (FAMILIA relativos con tilde).
- **TRANSCRIPTION FIXES (v.3, both restored to the print):**
  - "dio" -> "dío". Session E had changed Session A's "dío" to "dio".
    At 5x the accent over the "i" is clear, the same weight and shape as
    the one on the next "á"; Google's OCR also reads "dío". The existing
    errors-log entry "dio (dió)" was rewritten as "dío (dió)" (same
    misprint as Alma 49:28 / 2 Nefi 15:2). 1886 has "dió".
  - "bendiciéndolo" -> "bendicíendolo". The accent sits on the "i" of
    "-ci-", not on the "e"; Google's OCR reads it the same way. 1886 has
    "bendiciéndolo". **NEW ERROR LOGGED** (1920-only); added to
    permitted words.txt.
  - Both fixed in librodm.txt and pages/page_523.txt (with a reversal
    note there).
  - CONFIRMED by the editor (2026-10-04): the image clearly reads
    "bendicíendolo" and "dío" (correct forms "bendiciéndolo", "dió").
- Specks, not changed:
  - v.28 "cuando": a small upright dot over the "o", unlike the slanted
    accent on "administréis" in the same line; Google reads "cuando".
  - v.32 "los medios, por donde": a comma with a very faint dot above,
    much lighter than a real semicolon's dot; Google reads a comma, and
    a semicolon would break the clause.
- Footnotes 18a-18-2c (Block 1) match the image. All Block 2 "Véase"
  targets resolve to the right book and letter (3664 III Nefi 12c, 1342
  Mosíah 18g, 378 II Nefi 9u, 2315 Alma 26e, 783 II Nefi 32e, 1323
  Mosíah 16m, 2046 Alma 16u, 3585 III Nefi 9y; 3761->3758, 3762->3759).

Errors logged this unit: 18:3 "bendicíendolo" (new); 18:3 "dío"
(existing entry corrected from "dio").
Flagged/open (needs editor's eyes): none.

# III Nefi 19 (2026-10-03)

Pages: file 0548-0551 (book 526-529; "CAPÍTULO 19." mid-page 548,
chapter ends near the top of page 551 where "CAPÍTULO 20." begins).
Footnotes 19a-19x (3783-3806).

- III Nefi 19:1-36, PDF pages 548-551. Body checked word for word against
  the image; it matches. 1886 (file 541) checked for v.3.
- Already logged: 19:3 "seguiente", 19:10 "seguió", 19:28 "excogido",
  19:31 "oró. de nuevo"; 19:4 and 19:20 "á quiénes" (FAMILIA relativos
  con tilde); 19:22 "por que creen" (FAMILIA "por que").
- **FOOTNOTE TARGET FIXES (Block 1 + Block 2), same v/y problem as
  page 510 and 20c:**
  - 19g, 19i, 19n, 19p: "Véase v, III Nefi 9" -> "Véase y, III Nefi 9"
    (Block 2 3582 -> 3585). 1879 (file 529) reads "see y" for all four,
    and 9y itself cites III Nefi 19:9,13-14,20-22, exactly these verses.
    9v (3582) is "III Nefi 15:2-8", which has nothing to do with them.
  - 19m: "Véase c, II Nefi 32" -> "Véase e" (Block 2 781 -> 783). 1879
    reads "see e"; 32e (the prayer chain) cites III Nefi 19:6-10,17-36
    (v.17 "orasen"), while 32c is "I Nefi 12:6". The 1920 glyph is a blob.
  - Fixed in librodm_foot.txt, librodm.txt (Block 2) and page_527.txt.
- **FOR LATER UNITS:** six more Block 1 notes read "Véase v, III Nefi
  9": III Nefi 27n (3966), 28k (3990), 28q (3996), 30g (4027), IV Nefi
  1d (4032), 1f (4034). All six annotate Holy Ghost passages, which fits
  9y, not 9v. Check each against the image and 1879 when that chapter
  comes up.
- **NEW FAMILIA LOGGED:** "para que" + future subjunctive, from 19:3
  "para que estuvieren en la mañana" (1886 has the same). 35 places,
  1 Nefi to Éther, all purpose clauses, ALL shared with 1886 (each one
  found in the 1886 PDF text layer). CORDE (editor's queries):
  "estuviesen" ~150 purpose clauses 1525-1886, "estuvieran" 11,
  "estuviere(n)" only 2 (Sigüenza notarial pre-1713; Rubio's 1862
  translation of Prescott from English). Quijote 0/158, RV1909 NT
  0/110; librodm itself has 192 "para que" + -ra/-se. The editor first
  judged it not an error under Project Gutenberg rules, then asked to log
  it anyway and decide the _cleaned criteria later (2026-10-03).
- Footnote citation text (Block 1) matches the image, with consecutive
  verse pairs written as ranges, per the convention used throughout
  ("23, 24" -> "23-24").

Errors logged this unit: FAMILIA "para que" + futuro de subjuntivo
(35 places, all shared with 1886).
Flagged/open (needs editor's eyes): none.

# III Nefi 20 (2026-10-04)

Pages: file 0551-0554 (book 529-532; "CAPÍTULO 20." near the top of
page 551, chapter ends near the bottom of page 554 where "CAPÍTULO 21."
begins). Footnotes 20a-20h, 20m-20z, 20-2a-2q (3807-3845; no i-l, as
in 1879).

- III Nefi 20:1-46, PDF pages 551-554. Body text checked word for word;
  it matches the image. 1886 (file 544-546) and 1879 (file 532) checked
  for the points below.
- Already logged: 20:16 "leon" x2, 20:19 "qulén" and "cuermo", 20:23
  "peofeta", 20:28 "plentitud", 20:29 "ofredico"; 20:8/9/13/19/23
  "Quién/quién" (FAMILIA relativos), 20:39 "Él que" (FAMILIA "él"),
  20:20 "aún", 20:24 "hubieron" (FAMILIA haber).
- **FOOTNOTE MARKER FIX (v.13-22):** markers f-t were one place off.
  The transcription had f on "sido" (the print has only a speck after
  "ha") and was missing t on "nueva Jerusalem". Correct positions, per
  the image and 1879: f recogido, g os dé, h no se arrepienten, m
  bendición, n mi pueblo, o vosotros, p reuniré, q todas las naciones,
  r en este mismo país, s alianza, t nueva Jerusalem. Content agrees
  (t = Éther 13, New Jerusalem; s = Génesis 49, "vuestro padre
  Jacob"). Fixed in librodm.txt and page_530.txt; entries unchanged.
  CONFIRMED by the editor (2026-10-04): the mark after "ha" in v.13 is
  a speck, not a footnote reference; e = "alianza" (v.12), f =
  "recogido" (v.13). Numbering verified unchanged (no gaps except the
  known 812).
- **NEW ERRORS LOGGED:**
  - Footnote 20g "Véase o, Nefi 15" (no "III"; 1879 "III. Nep. 15";
    1920-only). The transcription had silently filled in "III";
    restored to the print.
  - 20:12 "entonces será cuándo" (relative "cuando" with an accent;
    1886 "cuando"; 1920-only). Added as AMPLIACIÓN "cuándo" to the
    FAMILIA of relatives with accents, together with Alma 12:17
    "entonces es cuándo" (found by grep; image and 1886 checked;
    1920-only). These are the only two; the other 7 "cuándo" are
    questions.
  - 20:33 "y los dará Jerusalem" (loísmo for "les"; shared with 1886;
    the only such case in the book).
  - 20:40 "¡Cuán hermosos ... ¡Tu Dios reina!" (two opening marks, one
    closing; shared with 1886; minor).

Errors logged this unit: footnote 20g; 20:12 + Alma 12:17 "cuándo"
(FAMILIA ampliación); 20:33 "los dará"; 20:40 exclamation.
Flagged/open (needs editor's eyes): none.

# III Nefi 21 (2026-10-04)

Pages: file 0554-0557 (book 532-535; "CAPÍTULO 21." at the bottom of
page 554, chapter ends mid-page 557 where "CAPÍTULO 22." begins).
Footnotes 21a-21z, 21-2a-2s (3846-3890).

- III Nefi 21:1-29, PDF pages 554-557. Body text checked word for word
  against the image; it matches. Every footnote marker position was
  checked against the image (after the III Nefi 20 drift); all are
  correct. Block 1 matches the image; Block 2 targets were checked for
  book and content.
- Already logged: 21:3 "se les sean dadas", 21:7 "empieze", 21:10 "en
  más grande", 21:12 "leon" x2, 21:24 "reuna", footnote 21-2k
  "Géntiles"; 21:9/11/22 "quién" (FAMILIA relativos); 21:21/26 "aún"
  (FAMILIA aún).
- **BLOCK 2 FIX + NEW ERROR:** footnote 21-2q prints "Véase p, III
  Nefi 20:22." 1879 reads "see p, III. Nep. 15"; 15p (3708) is "Las
  Diez Tribus", which fits v.26 "aún entre las tribus perdidas". The
  1920 reference was apparently copied from 2n/2o just above. Block 1
  kept as printed; Block 2 changed from 3818 to 3708 (III Nefi 3r
  precedent); logged as 1920-only.
- **NEW ERROR LOGGED:** 21:12 "manadas de ovejas, que, si pasa por en
  medio de ellos, las pisotea" (masculine "ellos" for the feminine
  flocks; 20:16 has "ellas"; shared with 1886).

Errors logged this unit: footnote 21-2q; 21:12 "ellos".
Flagged/open (needs editor's eyes): none.

# III Nefi 22 (2026-10-04)

Pages: file 0557-0558 (book 535-536; "CAPÍTULO 22. (Véase Isaías 54.)"
mid-page 557, chapter ends mid-page 558 where "CAPÍTULO 23." begins).
Footnotes 22a-22l (3891-3902). Isaiah 54.

- III Nefi 22:1-17, PDF pages 557-558. Body text checked word for word
  against the image; it matches. Markers and Block 1 match the image.
- Already logged: 22:1 "sucererá", 22:11 "acimentaré" (logged as a
  legitimate archaism), 22:17 "prosperará. y", 22:10 "Él Señor, Él
  que" (FAMILIA "él"), 22:16 "áscuas" (FAMILIA acento espurio).
  22:6 "fuíste": decided in Session E as a documented period form
  (permitted words, shared with 1886). Note for _cleaned: it is the only
  "fuíste" against 18 "fuiste" in librodm.txt.
- **FOOTNOTE TARGET FIX:** 22f "Véase c, I Nefi 15" -> "Véase e"
  (Block 2 126 -> 128). The 1920 letter is a blob; 1879 reads "see e";
  15e is the gathering note, which fits v.7 "te recogeré". Same kind of
  misread as 19m.
- **NEW ERROR LOGGED:** 22:7 "más te recogeré" (accented adversative
  "mas"; v.8 has "mas" correctly; shared with 1886).
- **RESOLVED (editor, 2026-10-04): a comma with a truncated tail, a
  print defect.** Transcription changed to "momento," in librodm.txt
  and page_535.txt; nothing logged. Original note: 22:8 ends page 557 with
  "por un momento." and page 558 continues "mas con misericordia
  eterna". At 10x the mark is a round dot with at most a faint bump
  below, much shorter than this font's comma tail; 1886 has a comma
  ("por un momento, más con"); Isaiah 54:8 runs on. Transcription left
  as printed (period). Compare 22:17 "prosperará. y", already logged as
  a period error.
- **REVERSED BY THE EDITOR (2026-10-04): "reunir" without accent is NOT
  an error.** All 10 forms of "reunir" in librodm.txt are unaccented
  ("reunan" x5, "reune" x3, "reunen", "reuna"; zero "reún-"), including
  22:15 "se reunan" and 20:18 "reune". CORDE "reuna" (editor's query,
  first screen of 4): 25 hits, all the unaccented subjunctive, 1741-1933,
  in official texts (Constitución de 1812, Código civil 1889, Ley
  Hipotecaria 1909, Reales Decretos 1883-1913, Mexico 1933), in editions
  that keep "á/ó/ú" (so not modernized). The written accent ("reúne")
  is a later rule, the RAE's Nuevas normas of 1952. Removed two entries
  from errors in 1920.txt that applied the modern rule: III Nefi 21:24
  "reuna (reúna)" and 1 Nefi 11:35 "se reune (se reúne)" (backup:
  workspace/_errors_backup_20261004.txt). "reuna/reunan/reune" stay in
  permitted words.txt.

Errors logged this unit: 22:7 "más".
Flagged/open (needs editor's eyes): none (22:8 resolved as a comma and
"reunir" resolved by the editor, see above).

# III Nefi 23 (2026-10-04)

Pages: file 0558-0559 (book 536-537; "CAPÍTULO 23." mid-page 558,
chapter ends mid-page 559 where "CAPÍTULO 24." begins). Footnotes
23a-23f (3903-3908).

- III Nefi 23:1-14, PDF pages 558-559. Body text, markers and Block 1
  checked against the image; they match. Block 2 targets resolve
  correctly (3904 -> 682, II Nefi 27c; 3905 -> 378; 3908 -> 846, Jacob
  4g, which itself cites III Nefi 23:9-13).
- Already logged: 23:1 "debeis" (shared with 1886); 23:12 "ésto"
  (FAMILIA demostrativos).
- **NEW ERRORS LOGGED (both 1920-only):**
  - 23:6 "quisiera que escribieras otras escrituras, que vosotros no
    tenéis" (singular for "vosotros"; 1886 "escribiérais").
  - 23:9 "habrían muchos santos" (existential "haber" in the plural;
    1886 "habría"). Added to the FAMILIA "haber" existencial as an
    AMPLIACIÓN (total 49); the conditional wasn't in the original
    scan, and this is the only existential "habrían" in the book.

Errors logged this unit: 23:6 "escribieras"; 23:9 "habrían" (FAMILIA).
Flagged/open (needs editor's eyes): none.

# III Nefi 24 (2026-10-04)

Pages: file 0559-0561 (book 537-539; "CAPÍTULO 24. (Véase Malaquías
3.)" mid-page 559, chapter ends near the top of page 561). Footnotes
24a-24j (3909-3918). Malachi 3.

- III Nefi 24:1-18, PDF pages 559-561. Body text, markers and Block 1
  checked against the image; they match. 1886 (file 552-553) and 1879
  (file 540) checked for the points below.
- Already logged: 24:1 "vendra", 24:1 "cuál" and "á Quién" (FAMILIA
  relativos), 24:1/24:9 "aún", 24:11 "rependeré", 24:18 "dicerniréis".
- **SILENT FOOTNOTE FIX:** 24g "Doctrinas y Convenios 64:23; 119:120"
  -> "64:23; 119; 120" (D&C 119 has 7 verses; sections 119 and 120 are
  the tithing revelations, fitting v.10; colon set as the separator;
  1879 has the same "119:120"). Both blocks and page_538.txt.
- **NEW ERRORS LOGGED:**
  - 24:18 "os tomaréis" for "os tornaréis" (Malachi 3:18 "ye shall
    return"; RV1909 "os tornaréis"; shared with 1886).
    CONFIRMED by the editor (2026-10-04): logged as in both 1886 and 1920.
  - (CORRECTED 2026-10-04: 24:18 "entre él que sirve á Dios, y él que
    no le sirva" (x2) was ALREADY in the FAMILIA "él" por "el" list
    ("24:18 (x2)"); the duplicate AMPLIACIÓN added here was removed and
    the total stays at 188. 1886 "el que", 1920-only, as already
    recorded.)
- Not logged:
  - 24:3 "sentarse há" (the only "há" in the book; 1886 the same;
    19th-century spelling of the analytic future).
  - 24:17 "recoja á parte" (two words; 1886 the same).
  - 24:18 "no le sirva" (generic relative with the subjunctive;
    1886 the same).
  - 24:16 "quc pensaban" is an under-inked "e" (print defect;
    transcription "que" stands).

Errors logged this unit: 24:18 "tomaréis".
Flagged/open (needs editor's eyes): none.

# III Nefi 25 (2026-10-04)

Pages: file 0561 (book 539; "CAPÍTULO 25. (Véase Malaquías 4.)" and
the whole chapter on page 561). Footnotes 25a-25g (3919-3925). Malachi 4.

- III Nefi 25:1-6, PDF page 561. Checked, matches the image: body,
  markers a-g, Block 1 and Block 2 (no cross-references to resolve).
- Already logged: 25:4 "á quién" (FAMILIA relativos), 25:6 "Él que"
  (FAMILIA "él").
- Not an error: 25:2 "el Hijo de la justicia" follows the Book of
  Mormon's English "Son of Righteousness" (the Bible's Malachi 4:2 has
  "Sun"; RV "Sol").

Errors logged this unit: none.
Flagged/open (needs editor's eyes): none.

# III Nefi 26 (2026-10-04)

Pages: file 0561-0563 (book 539-541; "CAPÍTULO 26." at the bottom of
page 561, chapter ends mid-page 563 where "CAPÍTULO 27." begins).
Footnotes 26a-26z, 26-2a (3926-3952).

- III Nefi 26:1-21, PDF pages 561-563. Body text, markers and Block 1
  checked against the image; they match. Block 2 targets resolve
  correctly (263, 1117, 6, 755, 3755, 3747, 3805, 3664, 378, 3585,
  1517; 19w/3805 itself cites III Nefi 26:14).
- Already logged: footnote 26a "III Nefi 24:25" (editor-confirmed),
  26:5 "esixtía", 26:8 "proninciadas", 26:12 "continuo", 26:16 "se le
  ha sido permitido" (FAMILIA pasiva mixta), 26:5 "En él que" (FAMILIA
  "él").
- Not logged: 26:13 "y lo bendijo, y se les dió" (passive "se", "it was
  given to them"; 1886 the same).
- **QUESTION (editor), same kind as "reunir":** the existing entries
  for unaccented forms of the verb "continuar" (2 Nefi 15:11
  "continuan", Alma 50:34 "continua", III Nefi 26:12 "continuo", Éther
  6:1 "continuo"). These four are ALL the verb forms in librodm.txt;
  there are no accented ones. Unlike "reunir", 1886 does mark an
  accent here (26:12 "contínuo", on the wrong vowel), so the case is
  weaker. Suggested CORDE test, 1870-1925: "continuan" vs "continúan"
  (unambiguous verb forms; there is no adjective "continuan"). If
  "continuan" is common in that period, the four entries should go,
  like "reuna"; if "continúan" dominates, they stay.
  RESOLVED (editor's CORDE queries, 2026-10-04): the entries STAY.
  "continúan" 38 screens (~950 hits) vs "continuan" 5 screens (~125).
  The "continuan" hits are almost all 1432-1695 (no fixed accent rules;
  those texts carry no accents at all), plus one 1819/1829 edition that
  also drops other accents ("ejercian"). "continúan" appears in period
  texts printed with "á": El Noticiero Universal 1899 x2 ("obligar á
  los patronos"), El Imparcial 1922, 1923, 1929. Unlike "reuna", the
  accented verb form was the norm by 1900. The four entries (2 Nefi
  15:11, Alma 50:34, III Nefi 26:12, Éther 6:1) remain; note for
  _cleaned that the unaccented form is consistent throughout the book
  (all 4 verb forms) and 1886 marks an accent (misplaced, "contínuo").
- CORRECTION to III Nefi 24 (made during this unit): 24:18 "él que" x2
  was already in the FAMILIA "él" list; the duplicate AMPLIACIÓN was
  removed and the total stays 188.

Errors logged this unit: none new.
Flagged/open (needs editor's eyes): "continuar" accent (CORDE test above).

# III Nefi 27 (2026-10-04)

Pages: file 0563-0566 (book 541-544; "CAPÍTULO 27." mid-page 563,
chapter ends mid-page 566 where "CAPÍTULO 28." begins). Footnotes
27a-27z, 27-2a (3953-3979).

- III Nefi 27:1-33, PDF pages 563-566. Body text, markers and Block 1
  checked against the image; they match. Block 2 targets checked for
  book and content (3664, 783, 1559, 1131, 134, 378, 775, 1784, 1462,
  682, 746, 79, 384).
- Already logged: 27:18 "hombres  Por", 27:30 "recocija", 27:32
  "perdicion"; 27:11/27:17/27:29 "él que" (FAMILIA "él"); 27:11/27:17
  "de dónde" (FAMILIA relativos); 27:30 "aún" (FAMILIA aún).
- **FOOTNOTE 27n RESOLVED AS A MISREAD:** "Véase v, III Nefi 9" ->
  "Véase y" (Block 2 3582 -> 3585). This is one of the six "v" notes
  noted in III Nefi 19, and the same v/y swash ambiguity as 19g/i/n/p
  and 20c. 1879 "see y"; 9y = Holy Ghost chain, fits v.20 "recibiendo al
  Espíritu Santo". The existing errors-log entry ("possibly y",
  flagged for further investigation) was removed: a transcription
  misread, not a 1920 error. Remaining "v, III Nefi 9" notes to check
  in their units: 28k (3990), 28q (3996), 30g (4027), IV Nefi 1d
  (4032), 1f (4034).
- **FAMILIA "para que" + futuro de subjuntivo EXTENDED (35 -> 44):**
  27:14 "para que los hombres fueren elevados" was missing because the
  first scan only allowed short pronouns/adverbs between "para que" and
  the verb. A wider rescan (up to 7 words, reviewed by hand) found 9
  more: Enós 1:13, Mosíah 2:27, 16:7, 23:15, 27:2, Alma 8:31, 23:3,
  24:15, III Nefi 27:14. All 9 are also in 1886. Noted for Éther 4:7:
  "entonces les manifestare" (probably "manifestaré" without accent).
- Not logged: 27:11 "tiempo, pero" (a faint comma with a tail; Google
  reads a comma); 27:31 "quisiera que lo supierais que ninguno"
  (cataphoric "lo"; 1886 the same); 27:8/10/11 "si fuere ...
  estuvieren/estuviere" (conditional clauses, normal use of the future
  subjunctive).

Errors logged this unit: 9 places added to FAMILIA "para que".
Removed: Footnote III Nefi 27n entry (misread, corrected).
Flagged/open (needs editor's eyes): "continuar" accent (from III Nefi
26, CORDE test).

# III Nefi 28 (2026-10-04)

Pages: file 0566-0569 (book 544-547; "CAPÍTULO 28." mid-page 566,
chapter ends at the bottom of page 569). Footnotes 28a-28z, 28-2a-2f
(3980-4011).

- III Nefi 28:1-40, PDF pages 566-569. Body text and markers checked
  word for word; they match except v.1 (below). Block 1 matches the
  image. 1886 (file 559-561) and 1879 (file 547-548) checked.
- Already logged: 28:25 "hombres" (nombres), 28:28 "concerán", 28:30
  "cualqiuer", 28:31 "aparacer", 28:32 "juico", 28:40 "jucio", footnote
  28e; 28:14 "se les fué prohibido" (FAMILIA pasiva mixta); 28:38
  "sufrieren" (FAMILIA "para que"); 28:6 "quién", 28:40 "de dónde"
  (FAMILIA relativos); 28:7 "aún".
- **TRANSCRIPTION FIX:** 28:1 "discípulos" -> "discipulos" (printed
  without accent; zoom 5x + Google OCR). 1886 has the accent, so it is
  LOGGED as 1920-only (cf. the shared 18:26).
  CONFIRMED by the editor (2026-10-04): the image has no accent.
- **FOOTNOTES:**
  - 28k and 28q: "Véase v" -> "Véase y, III Nefi 9" (v/y misread; 1879
    "see y"; Block 2 -> 3585). The 28q "probably y" errors-log entry was
    removed. Remaining: 30g, IV Nefi 1d, 1f.
  - 28c prints "Véase f, III Nefi 25:27," (III Nefi 25 has 6 verses;
    1879 "see f, III. Nep. 27"; 27f/3958 cites III Nefi 28:6). Block 1
    kept, Block 2 3924 -> 3958, LOGGED as 1920-only.
- **NEW ERRORS LOGGED:**
  - 28:28 second "Judios" without accent (1886 "Judíos"; 1920-only).
  - 28:32 "los mismo Gentiles" (1886 "mismos"; 1920-only).
  - 28:14 "no se les permitió que revelaren" (future subjunctive after
    a past main verb; 1886 the same; shared).
  - 28:35 "mejor le hubiera sido él no haber nacido" (1886 "el no
    haber"; 1920-only). Added to FAMILIA "él" (checked: not already
    listed), total 189.
- Not changed: 28:31 "maıavillosas" is a broken "r" (print defect).

Errors logged this unit: 28:1 "discipulos"; footnote 28c; 28:28
"Judios"; 28:32 "mismo"; 28:14 "revelaren"; 28:35 "él" (FAMILIA).
Removed: footnote 28q entry (misread, corrected).
Flagged/open (needs editor's eyes): "continuar" accent (from III Nefi
26, CORDE test).

# III Nefi 29 (2026-10-04)

Pages: file 0570 (book 548; the whole chapter). Footnotes 29a-29i
(4012-4020).

- III Nefi 29:1-9, PDF page 570. Body text, markers and Block 1 match
  the image. Block 2 targets checked (682, 3702, 3873; 21-2b/3873
  itself cites III Nefi 29:4,9).
- Already logged: footnote 29b "Véase 2j" (inherited from 1879), 29:2
  "Senor", 29:3 "debeís"; 29:7 "él que" (FAMILIA "él") and "para
  quién" (FAMILIA relativos).
- **BLOCK 2 FIX:** 4013 (29b) had been left unresolved as "Véase 2j, III
  Nefi 15."; resolved to 3702 (15j), the intended note (III Nefi 3r
  precedent). Annotated on the existing entry.
- **NEW ERRORS LOGGED (both shared with 1886):** 29:4 "Él hará que ella
  pronto os vencerá" (indicative after "hacer que"); 29:5 "¡Ay ... y
  sus obras." (exclamation closed with a period; minor, like 20:40).

Errors logged this unit: 29:4 "vencerá"; 29:5 exclamation.
Flagged/open (needs editor's eyes): "continuar" accent (from III Nefi
26, CORDE test).

# III Nefi 30 (2026-10-04)

Pages: file 0571 (book 549; the whole chapter, followed by the IV Nefi
heading). Footnotes 30a-30h (4021-4028).

- III Nefi 30:1-2, PDF page 571. Body text and markers match the image.
- Already logged: 30:2 "abomínaciones", 30:2 "remisióm"; 30:1 "Quién"
  (FAMILIA relativos).
- **FOOTNOTE TARGET FIXES (four, Block 1 + Block 2):** 1879 (file 551)
  reads c "see y, II. Nep. 9", e "see x, II. Nep. 26", g "see y, III.
  Nep. 9", h "see x, III. Nep. 16"; the transcription had v, z, v, z.
  Content confirms each: II Nefi 9y (382, Jacob 2:28 / Alma 39, sexual
  sin) for "fornicaciones"; II Nefi 26x (677) and III Nefi 16x (3737)
  both cite III Nefi 30 itself; 9y (3585) the Holy Ghost chain.
  Block 2: 4023 379->382, 4025 679->677, 4027 3582->3585, 4028
  3739->3737. These are transcription misreads of the swash superscript
  font, not 1920 errors. 30g was one of the six "v, III Nefi 9" notes;
  remaining: IV Nefi 1d, 1f.
- **NOTE FOR LATER:** this unit shows the swash confusion also affects
  x/z, not only v/y. Any "Véase v/y/x/z" target in the rest of the book
  (and possibly earlier chapters) is worth checking against 1879 and
  content.
- **NEW ERROR LOGGED (shared with 1886):** 30:2 "¡Tornáos ... casa de
  Israel." (exclamation closed with a period; minor, like 20:40 and
  29:5).
- Not logged: 30:1 "¡Oid" (the book has "Oid" x4 and "Oíd" x4; period
  spelling).

Errors logged this unit: 30:2 exclamation.
Flagged/open (needs editor's eyes): "continuar" accent (from III Nefi
26, CORDE test).

# IV Nefi 1 (2026-10-04)

Pages: file 0571-0576 (book 549-554; the IV Nefi heading and chapter 1
start at the bottom of page 571; the book ends near the top of page
576). Footnotes 1a-1z, 1-2a-2g (4029-4061).

- IV Nefi 1:1-49, PDF pages 571-576. Body text and markers checked word
  for word; they match except as below. 1886 (file 564-568) and 1879
  (file 551-555) checked.
- Already logged: "trienta" x3, "ocurrio", "escavos", "éntre",
  "ordenzas", "Sénor", "benijo", "por to tanto", "obrener",
  "descientos", "Zoramítas", "princiopio", "occurrió", "adonándolas",
  "viente"; FAMILIA entries (haber 1:3/15/16/17, él 1:19, relativos
  heading + 1:36, transcurrir 1:40/48, pasiva mixta 1:48,
  -mente "unicamente").
- **TRANSCRIPTION FIXES:**
  - 1:30 "discípulos" -> "discipulos" (printed without accent, zoom +
    Google; 1886 accented) -> LOGGED as 1920-only.
    REVERSED (editor, 2026-10-04): the mark over the second i is not a
    round dot but a short lozenge with parallel slanted flats (upper-left
    and lower-right edges, ~20-30 degrees), unlike the round dot on the
    first i: a truncated acute accent (worn type), benefit of the doubt.
    Transcription restored to "discípulos"; the errors-log entry was
    removed. (Row-centroid pixel measurement could not show the slant at
    7 px height; outline shape is the better test.)
    RE-REVERSED (editor, 2026-10-04, final): after comparing every
    accented and unaccented i on the page, some unaccented i-dots are
    round and others slightly angled, so angle is not diagnostic; a real
    accent is OFFSET from the stem (its full width is not directly above
    the stem). This mark is centered on the stem -> a dot. Transcription
    back to "discipulos"; LOGGED as 1920-only.
  - 1:5 "los muertos, hacían" and 1:14 "debían permanecer." (an
    under-inked comma and a damaged raised period are visible; 1886 has
    both; print defects, not logged).
    RESOLVED (editor, 2026-10-04) for 1:5: keep the comma. The speck may
    be the bottom of a comma whose upper part didn't print; benefit of
    the doubt. 1:14: RESOLVED (editor, 2026-10-04) the other way: the
    dot is too high to be a period, so it is a speck. Transcription
    reverted to "debían permanecer" (no period) and LOGGED as a missing
    period (1886 period, 1879 English semicolon; 1920-only).
- **FOOTNOTE TARGETS (v/y misreads, 1879 "see y" for all):** 1d and 1f
  (III Nefi 9y, Block 2 -> 3585), 1e and 1t (III Nefi 26y, Block 2
  3947 -> 3950; 26y/3950 cites IV Nefi 1:2-3,25-26, exactly these
  verses). This closes the six "v, III Nefi 9" notes found in III Nefi
  19.
- **NEW ERRORS LOGGED:**
  - 1:9 "Pero hubieron muchas de las ciudades" (1886 "hubo";
    1920-only), added to FAMILIA "haber" existencial (total 50).
  - 1:22 "pasó todo la segunda generación" (1886 "toda"; 1920-only).
  - 1:37 "eran llamados Nefitas. Jacobitas" (period in a list; 1886 the
    same; shared; minor).
- Not logged: 1:18 "transcurrieron, ciento" (stray comma; minor);
  footnote 1r "uno de los doce" printed without a final period
  (footnote formatting, normalized).

Errors logged this unit: 1:30 "discipulos"; 1:9 "hubieron" (FAMILIA);
1:22 "todo la"; 1:37 "Nefitas.".
Flagged/open (needs editor's eyes): "continuar" accent (from III Nefi
26, CORDE test).

# Mormón 1 (2026-10-04)

Pages: file 0576-0577 (book 554-555; "LIBRO DF MORMON." and chapter 1
start mid-page 576; the chapter ends at the bottom of page 577).
Footnotes 1a-1r (4062-4079).

- Mormón 1:1-19, PDF pages 576-577. Body text, markers and Block 1
  checked against the image; they match. Block 2 targets checked
  (6, 1337, 1003, 3983, 4055, 4073, 249, 4057; II Nefi 1d/249 cites
  Mormón 1:17, Mosíah 18b/1337 cites Mormón 1:5).
- Already logged: heading "LIBRO DF MORMON", 1:5 "recodré", 1:15
  "tante" and "vistó"; 1:6 "aún" (FAMILIA aún).
- **FOOTNOTE TARGET FIX:** 1k "Véase o, Alma 2" -> "Véase g" (1879
  "see g"; Alma 2g/1648 is the Sidón river note, fits v.10 "aguas del
  río Sidón"; Block 2 1656 -> 1648). Same g/o confusion as III Nefi
  17l/m; the swash-target issue is not limited to v/y and x/z.
- Not logged: 1:7 "Toda la superficie del país habiendo sido cubierta
  ..., y sus habitantes eran" (absolute construction; 1886 the same);
  1:11 "reunieron á un ejército" (personal "á"; 1886 the same).

Errors logged this unit: none new.
Flagged/open (needs editor's eyes): "continuar" accent (CORDE test);
v/y/x/z/g/o footnote-target sweep (offer).
  [CLOSED 2026-10-07: both resolved 2026-10-04 -- "continuar" entries
  stay per the CORDE test (see III Nefi 26); the footnote-letter sweep
  is done (see "Footnote-letter sweep" section).]

# Review of shared grammar entries (editor, 2026-10-04)

Confirmed by the editor: III Nefi 17:3 "preparáis" (-> preparéis), 20:33
"los dará" (-> les dará), 21:12 "ellos" (-> ellas), 24:18 "tomaréis"
(-> tornaréis), 28:14 "revelaren" (-> revelaran, editor's preferred
form), 29:4 "vencerá" (-> venza). For 29:4 the editor first asked
whether certainty of outcome could justify the future indicative;
answer: "hacer que" requires the subjunctive even for certain results,
and the book itself has ~110 "hacer que" + subjunctive (including
certain divine promises) against this single future. A CORDE "os
vencerá" query only returned main-clause futures (not relevant).
Noted for later chapters (same scan): "hizo que consiguieron" and
"hicieron que causaron" (indicative) and "hizo que se hiciere" (Alma);
check when those chapters are reviewed or in a later sweep.


# Footnote-letter sweep (2026-10-04, editor-approved)

Scope: every Block 1 cross-reference whose target is a look-alike
letter in the 1920 swash superscript font (v/y, x/z, c/e, o/g): 543
references in librodm_foot.txt.

Method: (1) OCR of all 631 BOM 1879 footnote areas (tesseract, 2x
crops; independent of the 1920 font); (2) automatic match of each
reference to its 1879 note; (3) content test (does the printed letter's
note, or its look-alike partner's, cite the source verse back?); (4)
manual reading of the citing word against both candidate notes; (5)
1879 and 1920 image checks for anything still unsettled.

Result: 346 agree with 1879 OCR; 67 confirmed by back-citation; 3
cannot be misreads (no partner note exists); the rest judged by content
and, where needed, by image. **10 transcription misreads found and fixed
(Block 1 + Block 2), all with 1879 agreeing and the target content
fitting; none is a 1920 error:**
- Alma 38e "Véase e, Mosíah 5" -> c (2596: 1131 -> 1129; "nacido de
  Dios"; Mosíah 5c cites Alma 38:6)
- Alma 42g "Véase e, II Nefi 2" -> c (2649: 264 -> 262; spiritual death;
  II Nefi 2c cites Alma 42:6-11)
- III Nefi 11u, 11x, 11-2a, 12c, 12d "Véase o, Mosíah 18" -> g (3635,
  3638, 3641, 3664, 3665: 1350 -> 1342; authority to baptize; Mosíah
  18g cites III Nefi 11:25)
- Mormón 2l "Véase o, III Nefi 5" -> g (4091: 3490 -> 3482; plates)
- Mosíah 2c "Vease c, II Nefi 25" -> o (1076: 641 -> 653; law of Moses;
  II Nefi 25o cites Mosíah 2:3; the 1920 glyph is a small round "o",
  Google reads "°")
- Moroni 7c "...Véase e, IV Nefi 1" -> q (4563: 4033 -> 4045; the 1920
  print has an italic q; 1879 "See q, IV. Nep. 1")
(Plus the 17 already fixed during III Nefi 19 - Mormón 1.)

Checked and NOT changed:
- III Nefi 1n "Véase o, Mosíah 15": content favours 15g (Mosíah 15:2),
  but 1879 also reads "see o, Mos. 15" -> 1920 follows 1879; left.
  LOGGED (editor, 2026-10-04) as a probable wrong reference inherited
  from 1879 (15g "almost fits", 15o "seems off"); both blocks kept as
  printed; suggested _cleaned correction "Véase g, Mosíah 15".
- Helamán 2a "Véase e, Mosíah 29" (OCR said c): 29e cites Helamán 2:2;
  correct.
- III Nefi 21g "Véase 2c, III Nefi 20" (OCR said 2e): 1879 image reads
  "see 2c"; correct.
- "Véase e, y, g" / "g, y, j" in Alma 12w, 22r, 42s, 42x: the "y" is
  the Spanish "and" (1879 "e and g"); correct.
- Outside the sweep's look-alike pairs: Alma 11r/11s "Véase g y j, II
  Nefi 9" where 1879 appears to read "g and i"; 9j fits the content and
  1920 has "g y j" consistently (11 times). RESOLVED (editor,
  2026-10-04): the 1920 image reads "g, y, j" for both r and s; letters
  confirmed as g and j. Block 1 punctuation aligned to the print ("Véase
  g, y, j, II Nefi 9.").
Limitation: "agree" relies on OCR matching within a few pages of the
chapter, so a rare coincidental match is possible; content checks were
applied to everything else.

# Mormón 2 (2026-10-04)

Pages: file 0578-0580 (book 556-558; "CAPÍTULO 2." at the top of 578,
chapter ends mid-page 580 where "CAPÍTULO 3." begins). Footnotes 2a-2r
(4080-4097).

- Mormón 2:1-29, PDF pages 578-580. Body text, markers and Block 1
  checked word for word against the image; they match. Block 2 targets
  checked (2823 Alma 48c, 4057 IV Nefi 1-2c, 4079 Mormón 1r, 3482
  III Nefi 5g, 1462 Mosíah 23p, 2248 Alma 22-2v). 1886 compared via
  its PDF text layer (files 571-573).
- Already logged: 2:6 spurious footnote call before "fuímos"; 2:9
  "trienta"; 2:9 "él que" and 2:13 "él del" (FAMILIA él); 2:1 "para que
  fuere" (FAMILIA para que + fut. subj.); 2:15 "aflijí" (FAMILIA j/g);
  2:18 "reflección"; 2:23 "energicamente" (FAMILIA -mente); 2:17
  "órdenes" (accented, listed in FAMILIA órdenes); 2l target (fixed in
  the footnote-letter sweep). Mormón 3:1 "tierras armas" is logged too
  (Mormón 3 unit).
- **NEW ERROR LOGGED:** 2:17 "según la palabras de Ammarón" (1886 "las
  palabras"; 1920-only; image zoom and Google OCR both read "la").
- **NEW ERROR LOGGED (consistency):** 2:16 "perseguieron" (1886
  "perseguiéron", shared). Session E of page 557 accepted it as a
  historical variant (permitted words), but its only other instance,
  Alma 2:36, was already logged as an error; logged so the two are
  treated alike in _cleaned. Editor may prefer to drop both.
- Not logged: 2:12 "delante el Señor" (1886 the same; "delante" +
  article without "de" occurs 10 times in the Quijote, so period usage;
  the only other 1920 instance is Éther 6:17 "delante el Señor"); 2:8 "la gran
  destrucción que le amenazaban" (1886 the same; readable with the
  robbers and Lamanites as implied subject); 2:8 "la carnicería y el
  derrame de sangre cubrió" (compound subject as a unit; 1886 the same);
  2:26 "se hubieron huido" (pronominal "huirse", 1886 the same); 2:1
  and 2:2 "séis" (in permitted words).
- Print/spacing notes already handled in Sessions A/B (merges
  "quellegamos", "ciudadde", "porlo"; "vimbs" ink blob read as "vimos").

Errors logged this unit: Mormón 2:16 "perseguieron", 2:17 "la palabras".
Flagged/open (needs editor's eyes): 2:23 "Y transcurrió, que" -- the
only place 1920 uses "transcurrir" for the "it came to pass" formula
(1886 "Y trascurrió que", shared); odd but not ungrammatical, not
logged. RESOLVED (editor, 2026-10-04): leave as is; not an error.

# Mormón 3 (2026-10-04)

Pages: file 0580-0582 (book 558-560; "CAPÍTULO 3." mid-page 580, chapter
ends at the bottom of 582). Footnotes 3a-3r (4098-4115).

- Mormón 3:1-22, PDF pages 580-582. Body text, markers and Block 1
  checked word for word against the image; body matches. Block 2
  targets checked (378 II Nefi 9u, 2238 Alma 22-2l, 2248 Alma 22-2v,
  2823 Alma 48c, 682 II Nefi 27c, 128 I Nefi 15e, 3929 III Nefi 26d,
  649 II Nefi 25k, 1097 Mosíah 3b). 1886 compared via its PDF text
  layer (files 573-575).
- **SILENT FIX (Block 1):** footnote 3r "Véase b, Mosiah 3" -> "Mosíah"
  (4115). The 1920 glyph is the tall slanted-head í of this footnote
  font (same shape as the í in "Versículos" in the same block, no
  separate dot); Google reads "Mosiah". Block 2 4115 cites only the
  number, unchanged.
- Already logged: 3:1 "tierras armas"; 3:14 "por. sí"; 3:16 "postrar";
  3:20 missing ";" after "Adam"; 3:21 "mimo"; 3:3 and 3:18 "para que"
  + future subjunctive (FAMILIA); 3:20 "él que" (FAMILIA él) and
  "dónde" x2 (FAMILIA relativos).
- **NEW ERROR LOGGED:** 3:6 "con todas nuestra fuerzas" (1886 the same,
  shared).
- **NEW ERROR LOGGED:** 3:22 "persuadir ... á que se arrepintieren, y á
  que se preparasen" (future subjunctive in a complement clause,
  coordinated with an imperfect; 1886 the same, shared; logged apart
  from the "para que" family since it is not a purpose clause).
- Print defect, no change: 3:5 "conduce" prints with its "c" closed
  into an "o"-like oval ("oonduce"); the counter still shows the c's
  ball terminal, Google reads "conduce", 1886 "conduce". Transcription
  already "conduce".
- Not logged: 3:6 "fortificámos" -- the only accented -ámos preterite
  in 1920 (1886 accents them throughout; 1920 has "fortificamos" twice
  in Mormón 2); 19th-century orthography left over from 1886, period
  usage. 3:12 "no tenía fe" (Mormón himself; matches the English "without
  faith"; 1886 the same). 3:5 "Sud." (1886 "Sud:"), 1920 prints a
  period.

Errors logged this unit: Mormón 3:6 "todas nuestra fuerzas", 3:22 "á
que se arrepintieren".
Flagged/open (needs editor's eyes): none. 3:6 "fortificámos" LOGGED
afterwards at the editor's request (2026-10-04) as an orthographic
inconsistency for _cleaned.

# Mormón 4 (2026-10-04)

Pages: file 0583-0584 (book 561-562; "CAPÍTULO 4." at the top of 583,
chapter ends at the bottom of 584). Footnotes 4a-4o (4116-4130).

- Mormón 4:1-23, PDF pages 583-584. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (2238 Alma 22-2l, 4118 = 4c, 4124 = 4i, 4125 = 4j, 4060 IV Nefi
  1-2f). 1886 compared via its PDF text layer (files 575-577).
- **TRANSCRIPTION FIX + NEW ERROR LOGGED:** 4:14 "Y sigueron" -- the
  print has no "i" between "g" and "u" (high zoom; Google OCR also
  shows the gap). Session A had read it as "siguieron" and dismissed
  Google's gap as an OCR drop. 1886 "siguiéron" -> 1920-only.
  Restored to "sigueron" in librodm.txt and pages/page_562.txt (with a
  reversal note there); added to permitted words.txt. Another instance
  of the transcription silently correcting a real misprint.
- **NEW ERROR LOGGED:** 4:20 "no pudieron, batirles" (comma inside the
  verb + infinitive; 1886 the same, shared).
- Already handled: 4:3 "dónde" and 4:5 "quiénes" (FAMILIA relativos);
  4:12 "aún" (FAMILIA aún); 4:11 "corazón.se" (editor ruled the mark a
  speck, 2026-09-05); footnote 4m "Véase j" (descender confirmed,
  2026-08-01); footnote 4i target letter unprinted in 1920 (a blank
  gap; "c" from 1879, print defect); 4n "Mormón 1:3" (verified).
- Footnote 4k "Véase i" (on "sacrificado", v.15) points at the Teáncum
  note, while 4j (vv.15,21) is the sacrifice note; but 1879 also reads
  "k, see i" (page 562 notes), so 1920 follows 1879. Left as printed.
- Not logged: 4:7 "Y ocurrió en el año trescientos sesenta y cuatro,
  vinieron" (no "que"; 1886 the same); footnote 4n "Ether" without
  accent (matches the image).

Errors logged this unit: Mormón 4:14 "sigueron", 4:20 "pudieron,
batirles".
Flagged/open (needs editor's eyes): footnote block layout on page 584.
The print reads "k, Véase i. Véase 2l, Alma 22. l, m, Véase j." --
entry l's label is set AFTER its text (1879: "l, see 2l, Alma 22"),
so k appears to carry two references and l none. Block 1 already has
the 1879-confirmed structure (4k "Véase i.", 4l "Véase 2l, Alma 22.").
RESOLVED (editor, 2026-10-04): use the 1879 structure, as Block 1
already does; not logged.

# Mormón 5 (2026-10-04)

Pages: file 0585-0587 (book 563-565; "CAPÍTULO 5." at the top of 585,
chapter ends mid-page 587 where "CAPÍTULO 6." begins). Footnotes 5a-5u
(4131-4151).

- Mormón 5:1-24, PDF pages 585-587. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (682 II Nefi 27c, 4062 Mormón 1a, 644 II Nefi 25f, 128 I Nefi 15e,
  4134 = 5d, 11 I Nefi 2d, 4125 Mormón 4j, 3928 III Nefi 26c, 3817
  III Nefi 20o -- the last two cite Mormón 5:23 / 5:22-24 back). 1886
  compared via its PDF text layer (files 577-579).
- **TRANSCRIPTION FIX + NEW ERROR LOGGED:** 5:8 "no quero afligir" --
  image (high zoom) and Google OCR both read "quero"; 1886 "quiero" ->
  1920-only. The transcription had "quiero"; restored in librodm.txt
  and pages/page_563.txt (reversal note added); permitted words.txt.
  Second silent correction of a real misprint in two chapters
  (4:14 "sigueron", 5:8 "quero").
- **NEW ERROR LOGGED:** 5:9 "este pueblo se contraría como nada" (1886
  "se contaría"; 1920-only; transcription already matched the print).
- Already logged: 5:15 "idola tría"; 5:16 "rastojo"; 5:4 "habían
  otras ciudades" (FAMILIA haber impersonal); 5:9 "de quiénes" (FAMILIA
  relativos).
- Not logged: 5:18 "satán" lowercase -- LOGGED afterwards at the editor\'s
  request as FAMILIA "satán" (26 of 26; 1886 "Satan", 1879 "satan"); 5:18 "lo mismo como él" (1886 the same); 5:2 "pero se
  esforzaban á salvar" (1886 the same).

Errors logged this unit: Mormón 5:8 "quero", 5:9 "contraría".
Flagged/open (needs editor's eyes): 5:10 "los que realizan y saben de
donde les vienen sus bendiciones" -- "realizar" in the English sense
"to realize" (= darse cuenta), an anglicism the DPD advises against;
1886 the same ("los que realizan"). Not logged: a meaning calque
rather than a misprint, and 1920 uses "realizar" correctly
(= efectuar) elsewhere. Editor to decide whether calques of this kind
go in the log. Modern Spanish edition (churchofjesuschrist.org,
checked 2026-10-04): "los gentiles que se preocupan por la casa de
Israel, que comprenden y saben de dónde vienen sus bendiciones" --
uses "comprenden". Google Translate (editor's query): "comprenden",
alternative "reconocen". LOGGED 2026-10-04 (Mormón 5:10 realizan).

# Mormón 6 (2026-10-04)

Pages: file 0587-0589 (book 565-567; "CAPÍTULO 6." mid-page 587,
chapter ends mid-page 589 where "CAPÍTULO 7." begins). Footnotes 6a-6p
(4152-4167).

- Mormón 6:1-22, PDF pages 587-589. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (4060 IV Nefi 1-2f, 4062 Mormón 1a, 6 I Nefi 1f, 4137 Mormón 5g,
  4152 = 6a, 2719 Alma 43-2p, 2762 Alma 45h, 263 II Nefi 2d). 1886
  compared via its PDF text layer (files 580-582).
- **TRANSCRIPTION FIX + NEW ERROR LOGGED:** 6:14 "Y había caido Lámah"
  -- the first "caido" is printed without its accent (plain dotted i;
  the second "caído" on the line has it; Google OCR "caido"). 1886
  prints "caido" everywhere; 1920 has "caído" in all 78 other places,
  so this is an un-updated 1886 spelling, like 3:6 "fortificámos".
  The transcription had normalized it; restored in librodm.txt and
  pages/page_566.txt (reversal note); permitted words.txt.
- Already logged: 6:7 "ricibirles"; 6:21 "en él que" x2 and 6:22 "Él
  que" (FAMILIA él); 6:10 "aún" (FAMILIA aún); footnote 6p "II Nfie".
- Not logged: 6:7 "mi pueblo ... vieron" (collective, plural by sense);
  6:15 "su carne, sus huesos y su sangre yace" and 6:22 "os habéis
  desaparecido" (1886 the same); 6:18 "si no" printed tight ("sino"),
  transcribed as two words per the narrow-space rule.

Errors logged this unit: Mormón 6:14 "caido".
Flagged/open (needs editor's eyes): 6:10 "tallaron completamente á
mis hombres" and 6:11 "fueron tallados" -- "tallar" (= carve, cut to
shape) used for English "hew down / cut off", where Spanish uses
"talar" (= cut down at the base) or "destruir/cortar". 1886 the same.
1920 uses "tallar" this way 19 times and "talar" only twice
("talados", "talarte", both in Isaiah-style passages). 1886 checked at all 21 places (2026-10-05):
identical word in every one -- "tallar" 19x (incl. Mormón 6:10
"tallaron"), "talar" 2x (1 Nefi 20:9 "talarte", 2 Nefi 21:13
"talados", both Isaiah quotations). So 1920 inherits 1886 exactly. RESOLVED (editor, 2026-10-05): DLE "tallar" sense 10, "tr. desus.
Cortar o tajar." -- a documented older sense, legitimate archaism in
this register; NOT logged (all 19 places).

# Mormón 7 (2026-10-05)

Pages: file 0589-0590 (book 567-568; "CAPÍTULO 7." near the bottom of
589, chapter ends mid-page 590 where "CAPÍTULO 8." begins). Footnotes
7a-7o (4168-4182).

- Mormón 7:1-10, PDF pages 589-590. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (278 II Nefi 3g, 1318/1319 Mosíah 16h/i, 263 II Nefi 2d, 778 II
  Nefi 31k, 378 II Nefi 9u, 4062 Mormón 1a, 4142 Mormón 5l, 3585 III
  Nefi 9y; most cite Mormón 7 back). 1886 via its PDF text layer
  (files 582-583).
- **TRANSCRIPTION FIX + NEW ERROR LOGGED:** 7:8 "de los Judios" -- no
  accent in the print (zoom; Google OCR agrees); 1886 "Judíos" ->
  1920-only, same as III Nefi 28:28 and Éther 1:3. The transcription
  had "Judíos"; restored.
- **TRANSCRIPTION FIX (FAMILIA Véase/Vease extended):** footnotes 7d
  and 7h print "Vease" (Google agrees); restored in Block 1, Block 2
  (4171, 4175) and pages/page_568.txt; family count now 50.
- **NEW FOOTNOTE ENTRY:** 7f "Mosíah 11:28" for "coros celestes" --
  the passage is Mosíah 2:28, whose note 2o (1088) cites Mormón 7:7
  back; 1879 also prints "Mos. 11 : 28" (clear Arabic figures, zoom)
  -> inherited from 1879, logged like III Nefi 1n; both blocks kept
  as printed; suggested _cleaned "Mosíah 2:28".
- Already logged: 7:9 "creereis"; 7:5 "Él que" and 7:7 "él que"
  (FAMILIA él); 7:8 "los cuáles" (FAMILIA relativos); 7:9
  "ésto/aquéllo" (FAMILIA demostrativos).
- Not logged: 7:4 "excepto que Dios os lo mandare"; 7:9 "para que
  creyerais ... si creyeseis" (normal period usage).

Errors logged this unit: Mormón 7:8 "Judios"; footnote 7f "Mosíah
11:28"; 2 more "Vease" (family).
Flagged/open (needs editor's eyes): none.

# Mormón 8 (2026-10-05)

Pages: file 0590-0595 (book 568-573; "CAPÍTULO 8." mid-page 590,
chapter ends at the top of 595 where "CAPÍTULO 9." begins). Footnotes
8a-8-3b (4183-4236).

- Mormón 8:1-41, PDF pages 590-595. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (all cross-book targets resolve to the right note; most cite Mormón
  8 back). 1886 via its PDF text layer (files 584-587).
- **NEW ERROR LOGGED:** 8:23 "He aquí, que no la puedo escribir"
  (antecedent "las profecías"; 1886 "no las"; 1920-only).
- **NEW ERROR LOGGED (orthographic leftover):** 8:21 "destruirémos"
  -- the only -émos future accent left in 1920 (1886 style), logged
  like 3:6 "fortificámos".
- **NEW FAMILY:** "hé aquí" with accent -- 6 places in 1920 (1 Nefi
  13:35, Omni 1:9, Alma 7:9, Alma 28:1, Mormón 8:41, Éther 3:24), all
  confirmed by Google OCR, against 1359 "he aquí"; 1886 style left
  over. Logged as one master entry (FAMILIA "hé aquí").
- **TRANSCRIPTION FIX (FAMILIA Véase/Vease):** footnote 8j prints
  "Vease" (Google agrees); restored in both blocks and
  pages/page_569.txt; family count now 51.
- Already logged: 8:1 "me padre"; 8:7 "los, Nefitas"; 8:15 "realize";
  8:28 and 8:38 "masetros"; 8:33 "ganacias"; 8:40 "¿padres"; footnote
  8-2r "18-7;27"; 8:28 "hayan corrompida" and 8:32 "habrán
  establecidas" (FAMILIA participio); 8:28/30/31 "en él que" (FAMILIA
  él); 8:31 "habrán" x3 (FAMILIA haber); 8:14 "por quién" and 8:25
  "á quién" (FAMILIA relativos).
- Footnote 8-2x prints "Véase [blank] Mosíah 4" (target letter not
  inked); Block 1 has "Véase l, Mosíah 4" (same target as 8-2v); content fits.

Errors logged this unit: Mormón 8:21 "destruirémos", 8:23 "no la";
FAMILIA "hé aquí" (6); 1 more "Vease" (family).
Flagged/open (needs editor's eyes): 8:35 "Jesu Cristo me os ha
mostrado" -- clitic order: modern Spanish puts "os" before "me" ("os
me ha mostrado"); 1886 the same ("me os ha mostrado"). Older Spanish
was freer with clitic order, and the local corpora have too few
examples to decide; not logged. A CORDE search for "me os ha" would
settle whether it is period usage.
RESOLVED (editor's CORDE query, 2026-10-07): "me os ha" = 0 hits in
all of CORDE; "os me ha" = 1 hit (anon. 1535-1622, "os me ha dado mi
padre"), so the pair is rare either way and CORDE alone does not decide;
logged on the clitic-order rule (2nd person before 1st), confirmed by
"os me" ~100 CORDE hits (Lazarillo, Quijote; "no os me mostréis" 1555)
-> LOGGED as Mormón 8:35, shared
RECLASSIFIED (editor, 2026-10-07): "me os" + verb also attested in
CORDE, ~17 genuine hits 1482-1591 (Amadís, Palmerín, Floriseo,
Espinel); a rare native order, not an English calque (1886 translators
were literate native Spaniards). Entry now classed as archaism; _cleaned
optional.
with 1886; _cleaned "os me ha mostrado".

# Mormón 9 (2026-10-05)

Pages: file 0595-0598 (book 573-576; "CAPÍTULO 9." on 595 after 8:41,
chapter ends at the bottom of 598; Éther begins on 599). Footnotes
9a-9-2j (4237-4272).

- Mormón 9:1-37, PDF pages 595-598. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked.
  1886 via its PDF text layer (files 587-590); 1879 footnotes via
  tesseract on pages_1879/page_0576.png.
- **FIVE BLOCK 1 FIXES on page 574 (transcription misreads, not 1920
  errors):**
  - 9i "Véase i, II Nefi 9" -> "Véase j": tall crop shows the j's
    curved descender (same as the "j," label beside it); 1879 "i, see
    j, II. Nep. 9"; II Nefi 9j (deliverance of all from death and hell)
    fits v.13 "redención á todos los hombres". Block 2 4245: 366 -> 367.
    Session A had read "i" (short crop) and called the 1879 difference
    translation divergence.
  - 9k "Véase f, II Nefi 9" -> "Véase g": swash g, same as the "g,"
    label; 1879 "k, see g, II. Nep. 9"; II Nefi 9g (resurrection, first
    judgment) fits v.13 "eterno sueño". Block 2 4247: 363 -> 364.
  - 9f, 9g, 9h "Mosiah" -> "Mosíah" (accented in the print, same glyph
    as 9e "Mosíah 2"); also Block 2 4242.
  Reversal note added to pages/page_574.txt.
- **NEW ERROR LOGGED (orthographic leftover):** 9:28 "los dias" -- the
  only unaccented "dias" in 1920 (187 "días"); 1886 spelling.
- Already logged: 9:5 "santitad"; 9:23 "bautize"; 9:29 "ciudado"; 9:32
  "carácteres"; 9:2/14/16/17/23/26 "él que" (FAMILIA él); 9:11, 9:12,
  9:25 "aún" (FAMILIA aún); 9:12 and 9:20 "Quién" (FAMILIA relativos).

Errors logged this unit: Mormón 9:28 "dias".
Flagged/open (needs editor's eyes):
1. 9:22 "y también a todos sus discípulos" -- preposition "a" printed
   without the accent 1920 otherwise uses ("á"); 1886 "á todos" ->
   1920-only. Not logged yet because it is not isolated: ~30 other
   bare "a" prepositions are in librodm.txt (e.g. "volver a
   Jerusalem", "¿Niegas tú a Cristo", "volverían a Ti", "dió la
   batalla a Lib"), and only "vino a suceder" has a
   family entry. Offer: one FAMILIA entry listing them all (each
   checked against image/Google first).
2. 9:27 "sino oid las palabras" -- "oíd" spelled "oid" (no accent),
   5 of 5 in 1920 and the same in 1886: consistent older spelling, not
   a leftover; not logged unless the editor wants it for _cleaned.
RESOLVED (editor, 2026-10-05: "yes and yes"):
1. FAMILIA preposición "a" sin tilde logged: 35 places (13 already
   logged one by one, 22 new; each checked against Google OCR and,
   for most new ones, against an image crop). Two look-alikes kept
   out because they are a lost "l": Alma 24:6 "a Señor" (already
   logged) and Éther 14:13 "le dió a batalla" (= "la batalla"; NOT
   yet logged -- take it up in the Éther 14 unit).
2. FAMILIA "oid" logged: 5 places, all confirmed by Google OCR.

# Éther 1 (2026-10-05)

Pages: file 0599-0601 (book 577-579; book title "EL LIBRO DE ETHER."
and chapter 1 at the top of 599, chapter ends mid-page 601 where
"CAPÍTULO 2." begins). Footnotes 1a-1p (4273-4288).

- Éther 1:1-43, PDF pages 599-601. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (1187 Mosíah 8k; internal Véase d/h/i resolve to 4276/4280/4281).
  1886 via its PDF text layer.
- **LINE-BREAK FIX:** v.34 starts its own line in the print; the
  transcription had joined it to the end of v.33 ("dispersados. 34.
  Y el hermano..."). Split in librodm.txt and pages/page_578.txt.
- **NEW ERROR LOGGED:** 1:38 "Y quien sabe, si el Señor nos llevará"
  -- "quién" without its accent; 1886 the same (shared). 1920 has
  "quién sabe" 3 times (Alma 37:10, Alma 60:18 x2) and "quien sabe"
  twice (here and Mosíah 29:7, logged in the same entry).
- Already logged: 1:1 "antíguos"; 1:3 "primer parte" and "Judios";
  1:37 "tambíen"; footnote 1p label not printed; 1:4 and 1:6 "él
  que"/"Él que" (FAMILIA él); 1:3 "aún" (FAMILIA aún).
- Not logged: 1:38 "Vé inquiere", 1:41 "reune" (1920 house spelling,
  as elsewhere).
HIATUS ACCENT QUESTION (raised from 1:41 "reune", 2026-10-05/07):
1920 writes reunir forms (reune/reunen/reuna/reunan, 10/10), "oir"
(56/56), "oid" (9/9) and "aulla" without the hiatus accent, while it
does accent "país"/"día". Evidence it is PERIOD SPELLING, not error:
Reina-Valera 1909 NT (Gutenberg; accents "oído", "creído", "oís",
"día") prints "oir" 5/5; CORDE (editor's queries) "reune" ~265 hits
incl. the official 1889 Código civil, Pereda 1881, press 1925-1951,
vs "reúne" 1 hit in 1880-1925 (1884), the rest 1929-1974. The accent
came with the RAE Nuevas normas (1952/1959). DECISION: "reune" forms,
"oir" and "aulla" NOT logged; FAMILIA "oid" stays (editor asked for
it) with a note pointing to this evidence. Also corrected the "oid"
family from 5 to 9 places (capitalized "Oid" had been missed).


Errors logged this unit: Éther 1:38 (+ Mosíah 29:7) "quien sabe".
Flagged/open (needs editor's eyes): none.

# Éther 2 (2026-10-07)

Pages: file 0601-0604 (book 579-582; "CAPÍTULO 2." mid-page 601,
chapter ends at the top of 604 where "CAPÍTULO 3." begins). Footnotes
2a-2r (4289-4306).

- Éther 2:1-25, PDF pages 601-604. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (4287 Éther 1o, 249 II Nefi 1d, internal f/i resolve to 4294/4297).
  1886 via its PDF text layer (files 593-596).
- **TRANSCRIPTION FIX + NEW ERROR LOGGED:** 2:5 "diciendoles" -- no
  accent in the print (zoom; Google agrees); 1886 "diciéndoles" ->
  1920-only. Restored in librodm.txt and pages/page_579.txt (reversal
  note); permitted words.txt.
- **NEW ERRORS LOGGED:** 2:1 "con su amigos" (1886 the same, shared);
  2:24 "de las profundidades de abismo" (1886 "del abismo"; 1920-only).
- Already logged: 2:10 "posea."; 2:14 "a la conclusión" (FAMILIA "a");
  2:24 note q "volteados." and "superficia"; 2:25 "summergidos"; 2:2
  "en él que" (FAMILIA él); 2:12 "Quién" (FAMILIA relativos) and
  "unicamente" (FAMILIA -mente).
- Not logged: 2:24 "Puesque" (108 uses in 1920, in permitted words;
  GRAE 1771 lists "puesque" as a compound -- period form).
- CORRECTION to FAMILIA j por g: it cited Éther 2:19 "dirijir" among
  the 1886 j-spellings; 1920 prints "dirigir" there (it corrected
  1886). Note added to the entry so it is not read as a 1920 instance.

Errors logged this unit: Éther 2:1 "su amigos", 2:5 "diciendoles",
2:24 "de abismo".
Flagged/open (needs editor's eyes): none.

# Éther 3 (2026-10-08)

Pages: file 0604-0606 (book 582-584; "CAPÍTULO 3." mid-page 604,
chapter ends at the bottom of 606). Footnotes 3a-3-2e (4307-4337).

- Éther 3:1-28, PDF pages 604-606. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (4242 Mormón 9f, 1117 Mosíah 4d, 1280 Mosíah 15c, 1097 Mosíah 3b,
  1190 Mosíah 8n, 4277 Éther 1e, 4280 Éther 1h). 1886 via its PDF
  text layer (files 596-598).
- **TRANSCRIPTION FIX + LOGGED (FAMILIA acento agudo espurio):** 3:3
  "estos áños" -- a well-formed acute on the "a" in the print (zoom;
  Google OCR dropped it); 1886 "años". The transcription had "años";
  restored in librodm.txt and pages/page_582.txt; permitted words.
- **LINE-BREAK FIX:** 3:6 "vió el dedo del Señor," ends page 582 in
  the print; "Señor," had been carried to the top of page 583. Moved
  back in librodm.txt and both page files.
- **SILENT FIXES (Block 1):** footnotes 3y, 3-2b, 3-2d, 3-2e "Mosiah"
  -> "Mosíah" (accented in the print); also Block 2 4336.
- **NEW ERROR LOGGED:** 3:15 "¿Ves tú como habéis sido creado" (1886
  "creados"; English "ye are created"; 1920-only).
- **NEW FAMILY:** possessive "mi" printed "mí" -- 6 places (1 Nefi
  19:4, Jacob 5:46, Enós 1:27, Alma 36:18, Éther 3:9, Éther 3:24), all
  confirmed on the image; 2 shared with 1886, 4 1920-only. Found by
  listing every word that follows "mí" in librodm.txt.
- Already logged: 3:1 "subío"; 3:2 "caída."; 3:24 "hé aquí" (FAMILIA);
  3:14 "Él que" (FAMILIA él); 3:25 "habían" x2 (FAMILIA haber) and
  "aún" (FAMILIA aún).
- Not logged: 3:8 "vi" (no accent; Google agrees); 3:26 "cosas--le"
  (em dash, transcribed "--" per house convention).

Errors logged this unit: Éther 3:3 "áños" (family), 3:15 "creado";
FAMILIA posesivo "mí" (6).
Flagged/open (needs editor's eyes): none.

# Éther 4 (2026-10-08)

Pages: file 0607-0609 (book 585-587; "CAPÍTULO 4." at the top of 607,
chapter ends at the top of 609 where "CAPÍTULO 5." begins). Footnotes
4a-4-2b (4338-4365).

- Éther 4:1-19, PDF pages 607-609. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked
  (102, 1190, 1096 Mosíah 3a, 3919 III Nefi 25a, 1280, 1323 Mosíah
  16m, 647, 1117, 3702, 378, 4016, 4214, 1462). 1886 via its PDF text
  layer (files 599-601). The 1920 v.7 is reworded from 1886.
- **SILENT FIXES (Block 1 + Block 2):** footnote 4h "Ether 3" ->
  "Éther 3" and 4i "Mosiah 3; Mosiah 3:8" -> "Mosíah" x2 (both
  accented in the print; Google drops the accents). 4e "Éther 5:1"
  was already right.
- **NEW ERRORS LOGGED:** 4:5 "interpretes" (shared with 1886; 1920
  has "intérpretes" 3x elsewhere); 4:7 "en mi" (pronoun without
  accent; 1920-only wording) and "manifestare" (1886 "manifestaré");
  4:12 "la verdad de mundo" (1886 "del mundo").
- Already logged: 4:7 "ejerzen", "pueden"; 4:18 "ne mi nombre"; 4:8,
  10, 12, 18, 19 "él que"/"Él que" (FAMILIA él); 4:19 "Quién"
  (FAMILIA relativos); 4:7, 4:9 "aún" (FAMILIA aún); 4:12 "mas"
  (FAMILIA mas); 4:14 "se os será manifestado" (FAMILIA pasiva mixta).
- Not logged: 4:14 "cuan grandes cosas" (1886 the same).

Errors logged this unit: Éther 4:5, 4:7 (x2), 4:12.
Flagged/open (needs editor's eyes): "cuando" + future indicative in a
temporal clause (modern Spanish requires the subjunctive): 4:15
"cuando desgarraréis ese velo", "cuando clamaréis al Padre", 4:17
"cuando recibiréis estos anales" -- all three the same in 1886. A
quick scan finds ~14 "cuando ... -ré/-rá" hits book-wide, some false
(subjunctives, or futures in the main clause), so the real set needs
a hand review. Suggest a CORDE check ("cuando recibiréis", "cuando
clamaréis") before deciding whether this is period usage or a family
to log.

RESOLVED (editor's CORDE queries, 2026-10-09): "cuando recibiréis" 0 /
"cuando vendréis" 0 vs "cuando recibáis" 2 / "cuando vengáis" 5 (1582-1902)
-> not period usage. LOGGED as FAMILIA "cuando" + futuro: 11 places
after hand review of 25 hits (exclusions: subjunctives, main-clause
futures, indirect questions, explicative "cuando" with a named time),
all shared with 1886; Helamán 13:32 (cleft "será cuando") marked
borderline.
RECLASSIFIED (2026-10-09, editor's "cuando vendrá" query): 7 hits incl.
Reina-Valera 1909 Mark 8:38 "cuando vendrá en la gloria de su Padre"
(true future time clause), Ribadeneira 1595, and the "será... cuando"
cleft in RV 1909 Ezek. 38:18 and Rodó 1900. A minority but attested
Bible-register construction -> entry kept, classed as archaism (like
"me os"); subjunctive optional for _cleaned.

# Éther 5 (2026-10-08)

Pages: file 0609 (book 587; the whole chapter, between "CAPÍTULO 5."
and "CAPÍTULO 6." on the same page). Footnotes 5a-5i (4366-4374).

- Éther 5:1-6. Body text, markers and Block 1 checked word for word
  against the image. Block 2 targets checked (4342 Éther 4e, 410 II
  Nefi 11d, 409 II Nefi 11c, 103 I Nefi 13t, 4016, 4214, 790 II Nefi
  33g). 1886 via its PDF text layer (file 601).
- **TRANSCRIPTION FIX + LOGGED:** 5:4 "será demonstrado el poder de
  Dios" -- print and Google read "demonstrado"; the transcription had
  "demostrado"; 1886 "demostrado" -> 1920-only. Restored, and added to
  the existing "demonstr-" entry (2 Nefi 27:21, 30:18), now 3 places.
- Checked, not a change: 5:4 "establecerán" has a small mark over the
  second "e" -- measured 17 px, detached with a gap (the real accent
  on "á" is a merged 392 px component): a speck.
- Already logged: footnote 5d "siguen a la página titular" (FAMILIA
  "a").

Errors logged this unit: Éther 5:4 "demonstrado" (added to existing
entry).
Flagged/open (needs editor's eyes): none.

# Éther 6 (2026-10-08)

Pages: file 0609-0612 (book 587-590; "CAPÍTULO 6." on 609 after
chapter 5, chapter ends at the top of 612). Footnotes 6a-6n
(4375-4388).

- Éther 6:1-30. Body text, markers and Block 1 checked word for word
  against the image. Block 2 targets checked (4310 Éther 3d, 4290
  Éther 2b). 1886 via its PDF text layer (file 601ff).
- **TRANSCRIPTION FIX + LOGGED (footnote):** 6n "Versicúlo 19." --
  accent on the "u" in the print (zoom; Google agrees); the
  transcription had "Versículo". Restored in both blocks and
  pages/page_589.txt.
- **NEW ERROR LOGGED:** 6:4 "sus rebaños y granados" (for "ganados";
  1886 "ganados"; 1920-only; same as the already-logged Alma 3:2;
  1920 has "rebaños y ganados" 10x elsewhere).
- Already logged: 6:1 "continuo"; 6:7 "pudía"; 6:12 ". y"; 6:19
  "contrarle"; 6:20 "veintiedós"; 6:25 "mandánoles", "elegieron" (x2,
  with 6:26); 6:25, 6:27 "aún" (FAMILIA aún).
- Not logged: 6:7 "puesque" (period form); 6:17 "delante el Señor"
  (period, as Mormón 2:12); 6:24 "deseareis" (future subjunctive,
  relative clause -- normal).

Errors logged this unit: Éther 6:4 "granados"; footnote 6n
"Versicúlo".
Flagged/open (needs editor's eyes): none.

# Éther 7 (2026-10-08)

Pages: file 0612-0614 (book 590-592; "CAPÍTULO 7." mid-page 612,
chapter ends at the top of 614). Footnotes 7a-7n (4389-4402).

- Éther 7:1-27. Body text, markers and Block 1 checked word for word
  against the image. Block 2 targets checked (2238 Alma 22-2l, 140 I
  Nefi 16e). 1886 via its PDF text layer (files 604-605); 1879
  footnotes via tesseract (pages_1879/page_0592-0593).
- **THREE TRANSCRIPTION FIXES + LOGGED (all on page 590):**
  - 7:2 "treínta" -- well-formed accent on the "í" (Google missed it);
    1886 "tréinta"; 1920 moved the accent instead of dropping it.
  - 7:6 "Desolacion" -- unaccented (Google agrees); 1886 the same;
    1920 has "Desolación" 21x elsewhere (1886 spelling left over).
  - Footnote 7i "Véase i, I Nefi 16" -- dotted "i" in the print, but I
    Nefi 16 has notes a-g only; 1879 "see e"; I Nefi 16e cites Éther
    7:9 back -> 1920 misprint for "e". Block 1 restored to "i"; Block
    2 4397 left resolved to 140 (16e) since "i" does not exist.
- **NEW ERROR LOGGED:** 7:23 "si no se arrepentieren" (for
  "arrepintieren"; 1886 the same; like Mosíah 12:8).
- Already logged: 7:1 "occurió"; 7:16 "tirra"; 7:27 "através";
  footnote 7g citation missing; 7:3 "él que" (FAMILIA él); 7:17 "á
  quién" (FAMILIA relativos).
- Footnotes 7b, 7e "Ether" unaccented in the print -- transcription
  matches.

Errors logged this unit: Éther 7:2, 7:6, 7:23; footnote 7i.
Flagged/open (needs editor's eyes): none.

# Whole-book silent-correction sweep (2026-10-09, editor-approved)

Goal: find places where the transcription quietly "corrected" a real
1920 misprint (14 such cases had turned up by hand in Mormón 4 - Éther
7). Script: workspace/_silent_fix_scan.py -- aligns each page's words in
librodm.txt with the PDF's Google OCR (google_text_1920/), and lists
one-for-one word differences that are accent-only or a single letter.

- Raw: 664 candidates (book pages 1-631). Filtered out known OCR noise:
  footnote superscript glued to a word ("dpaís"), Google dropping the
  accent on capitals ("Él"/"El"), the "fi" ligature ("Nefl", "Nef"),
  obvious OCR misreads ("Dics", "cludad", "sofs"...), and places where
  the transcription already keeps a logged misprint. 57 left, each
  cropped from the 1920 page image and read.
- **12 RESTORED + LOGGED** (print confirmed on the image; Google agrees):
  2 Nefi 29:6 "Biblía"; Omni 1:3 "habian"; Omni 1:9 "éscrito"; Alma
  13:18 "Principe" (shared 1886); Alma 21:23 "exhortába"; Alma 63:4
  "compañia" (shared 1886); Helamán 4:3 "eschuchar"; Helamán 8:26
  "crimenes"; Helamán 9:39 "prisón"; III Nefi 4:33 "humilidad"; III
  Nefi 6:17 "habíendose"; III Nefi 17:10 "venián". Restored in
  librodm.txt (and pages/page_NNN.txt where one exists, with a reversal
  note); added to permitted words.txt.
- Confirmed as transcribed (Google wrong): Saríah, fieles, alégrate,
  sitio/Limhi/preservados (no accent), Regocíjense, aflijiré, fué,
  díjete, éstos, aflijido(s), hízolo, Ammoníhah, Amínadi, ministróles,
  Amalickíah, Amínadab, pecado, habían (2nd), aquéllos, corazas, vino,
  mudo, á la.
- Specks / broken type (no change): 1 Nefi p14 "tratåndo" (round blob
  on the "a"); "té" (Alma p349) and "entré" (Moroni p623) -- tiny
  detached marks; 2 Nefi 10:3 "sú" and 10:21 "qué" (editor's earlier
  rulings).
- NOTE: a technical slip during the edits converted librodm.txt, six
  page files and permitted words.txt to CRLF line endings; caught in
  the git diff and converted back to LF before anything else.

Flagged/open (needs editor's eyes):
1. 2 Nefi 5:8 (page 71) "á aquel sítio" -- an acute-shaped mark floats
   well above the "i" of "sitio", detached, higher than a normal
   accent. Speck or real accent? Transcribed "sitio".
2. Alma 7:3 (page 254) -- logged earlier as "habíaias"; the image shows
   the second "i" accented too ("habíaías"). Keep the existing entry,
   or amend it to "habíaías"?
RESOLVED (editor, 2026-10-09):
1. 2 Nefi 5:8 "sitio": the mark is a stray speck; transcription
   unchanged ("sitio").
2. Alma 7:3 "habíaias": no accent on the second "i" -- it is a dot with
   a speck joining it to the stem; accent marks are much thinner than
   that dot. Existing entry "habíaias" stands. (Editor also pointed to
   the misspelling of "esperanza" in the same verse: the print reads
   "esparanza", already logged as Alma 7:3 esparanza, transcription
   matches.)


# Éther 8 (2026-10-09)

Pages: file 0614-0616 (book 592-594; "CAPÍTULO 8." near the top of
614, chapter ends near the bottom of 616 where "CAPÍTULO 9." begins).
Footnotes 8a-8l (4403-4414).

- Éther 8:1-26. Body text, markers a-l, and Block 1 checked word for
  word against the image. Block 2 targets checked (398 II Nefi 10i,
  717 II Nefi 28f, 118 I Nefi 14k, 767 II Nefi 30n). 1886 via its
  PDF text layer (files 606-608).
- **TWO NEW ERRORS LOGGED (both page 593, confirmed at 4x zoom and in
  Google's OCR):**
  - 8:19 "ni quiera que los hombres viertan sangre" -- 1886 has
    "ni quiere". The subjunctive has nothing governing it. Only in
    1920.
  - 8:20 "la formula de sus juramentos" -- "fórmula" without its
    accent. 1886 has the same. This is the only time the word
    appears in the text.
- Already logged: 8:9 "¿Porque, está", "ledío", "através"; footnote
  8b ending in "10,"; 8:10 "sí me trajeres"; 8:15 "administro"; 8:21
  "Neñtas"; 8:25 "ibertad", "apderearan"; 8:3/8:15 "quién" (FAMILIA
  relativos); 8:15/8:18 "aún" (FAMILIA aún); 8:26 "satán" (FAMILIA
  satán). 8:23 "obra.de": the mark is a speck, as already decided in
  page_594.txt. The transcription has no period there, which is
  correct.
- Footnote 8k: the print has "Versículos 21, 22."; the transcription
  has "21-22" under rule 23 (consecutive verses use a hyphen). This is
  intended, so no change.
- 8:25 "el padre de todas mentiras" (1886 has the same): first left
  unlogged as old style; LOGGED 2026-10-10 after the editor's CORDE
  search (see below). The same phrase WITH the article is in 2 Nefi
  2:18 (an earlier note here wrongly said 2 Nefi 9:9). Not logged:
  "Cain" without an
  accent appears 4 times, always the same way, and 1886 has the same;
  earlier chapters (Helamán 6) passed it unlogged.
- Note for the editor: 8:24 "dispertéis" (1886 has "disperteis").
  The "dispertar" forms appear 21 times in librodm.txt, but only 4
  are logged (2 Nefi 1:13, 1:14; Alma 47:14, 52:1). The others,
  including this one, passed unlogged in earlier proofread units.
  Should they become one FAMILIA entry, or stay as they are? Nothing
  changed for now.

Errors logged this unit: Éther 8:19 "ni quiera", 8:20 "formula".
Flagged/open (needs editor's eyes): the "dispertar" logging question
above (no change to the text).
RESOLVED (editor, 2026-10-10): "dispertar" is a legitimate old
spelling (DLE "desus."; editor's CORDE: 15.7% of uses in 1700-1850,
0.6% in 1850-1920; 24 : 1 in both 1886 and 1920). The 4 scattered
entries were replaced by one FAMILIA "dispertar" entry in errors in
1920.txt that says it is NOT an error and gives the ratio. Text left
as printed; editor expects to keep it in _cleaned. "dispertaren"
(Alma 51:36) added to permitted words.txt (the only form missing).
LOGGED (editor's CORDE, 2026-10-10): 8:25 "todas mentiras". CORDE has
only 2 cases, from 1293 and 1538, against 19 of "todas las mentiras"
from 1528 to 1974 (Feijoo 1728, Galdós 1898/1903, Blasco Ibáñez 1918).
The form without the article had died out about 350 years before the
translation, and 2 Nefi 2:18 uses "todas las mentiras". Logged as a
missing article shared with 1886; _cleaned -> "todas las mentiras"
(editor's call). Text unchanged.
Follow-up (2026-10-10): editor's CORDE "de todas cosas" ~377 cases vs
"todas las cosas" ~3400, peak years 1379-1589. Reina-Valera full
Bible: "todas cosas" 4 vs "todas las cosas" 183, and only in set
phrases ("en/ante todas cosas"); RV 1909 NT 1 vs 18; Quijote 1 vs 25.
So "todas cosas" survived in Bible language only as a set phrase with
"cosas", not as a free pattern. The 8:25 entry stands; this evidence
was added to it.

# Éther 9 (2026-10-10)

Pages: file 0616-0619 (book 594-597; "CAPÍTULO 9." near the bottom
of 616, chapter ends at the bottom of 619; "CAPÍTULO 10." opens 620).
Footnotes 9a-9t (4415-4434).

- Éther 9:1-35. Body text, markers a-t, and Block 1 checked word for
  word against the image. Block 2 targets checked (398 II Nefi 10i,
  4065 Mormón 1d, 4393 Éther 7e, 167 I Nefi 18m, 4297 Éther 2i, 1003
  Omni 1h). 1886 via its PDF text layer (files 608-611).
- **FOUR NEW ERRORS LOGGED:**
  - 9:4 "Y sucedió, y que Jared" -- an extra "y"; 1886 has "Y sucedió
    que Járed". Only in 1920.
  - 9:9 the verse ends "con Omer," with a comma, but 9:10 starts a new
    sentence. 1886 has the same comma.
  - 9:10 "ganaron, los corazones" -- a comma between the verb and its
    object; 1886 has no comma. Only in 1920.
  - 9:32 "muchas de ellos" -- the antecedent is "rebaños" (masculine);
    1886 has "muchos de ellos". Only in 1920.
- **ONE TRANSCRIPTION FIX (silent):** footnote 9k reads "Ether 10:12,
  19, 20, 26." in the print, without the accent (zoom and Google
  agree). The transcription had "Éther". Restored to "Ether" in Block
  1, Block 2 (4425) and page_596.txt, the same as every other
  unaccented "Ether" in the footnotes (41 in librodm_foot.txt; see
  Éther 7, footnotes 7b/7e).
- Already logged: 9:12 "pos espacio"; 9:22 "Dedpués", "glorifició";
  9:25 "engendro"; 9:26 "orta vez"; 9:30 "rapidamente" (FAMILIA
  -mente); 9:28 "a sus habitantes" (FAMILIA a); 9:28 "prepararen"
  (FAMILIA para que + future subjunctive); 9:5/9:14/9:21 "quién(es)"
  (FAMILIA relativos); 9:25 "él que" (FAMILIA él); 9:19 "habían
  elefantes" (FAMILIA haber). 9:3 "saliera.del" and 9:26
  "abrazar.otra": specks (Google reads no period), as already decided
  in page_595.txt for 9:3.
- Checked, no action: 9:7 "zelos" (same old spelling as the "zelo"
  forms already handled); 9:24 "jóven" (period spelling); 9:24
  "hijas; viviendo" (semicolon, already confirmed in page_596.txt);
  9:34 "Sucediendo que" (1886 has the same); footnote 9f "Versículos
  3." (1879 "ver. 3"); footnote 9k "Versículos 31,34" (1879 has "vers.
  31-34", but 1920 prints "31, 34" -- transcribed as printed, not
  logged); 9:12 "entre Akish, y sus hijos" (1886 has no comma; a comma
  before "y" is common period punctuation, not logged).

Errors logged this unit: Éther 9:4, 9:9, 9:10 ("ganaron,"), 9:32.
Flagged/open (needs editor's eyes):
1. 9:10 "Y sucedió. que Akish" (page 595, file 617, line 1 of v.10).
   The mark after "sucedió" is a round, full-weight dot on the
   baseline with no tail; the comma after "ganaron" just below has a
   clear tail. Google reads a comma; 1886 has no mark at all ("Y
   sucedió que Akish"). Transcribed as a comma. Real period (to log,
   like Helamán 6:12 "así. y") or a comma whose tail did not print?
RESOLVED for now (editor, 2026-10-10): 9:10 "sucedió." is NOT a comma.
Editor's read: about 70% a stray period set where none belongs, about
30% a speck exactly the size and place of a period. Left as is for
now (the transcription still shows the comma, from Google's reading);
the editor expects to remove the mark in _cleaned. Not logged.
UPDATED (editor, 2026-10-10, same day): log it as an error -- a period
does not belong here and 1886 has none. Logged as Éther 9:10 "sucedió."
(1920 only). Transcription changed from "," to "." in librodm.txt and
page_595.txt to match the print. _cleaned: remove it (editor's call).

# Éther 10 (2026-10-10)

Pages: file 0620-0622 (book 598-600; "CAPÍTULO 10." at the top of 620,
chapter ends at the bottom of 622; "CAPÍTULO 11." opens 623).
Footnotes 10a-10q (4435-4451).

- Éther 10:1-34. Body text, markers a-q, and Block 1 checked word for
  word against the image. Block 2 targets checked (814/815/820 Jacob
  2k/l/q, 720 II Nefi 28i, 4437 10c, 4424 9j, 4425 9k, 4432 9r, 4446
  10l, 4297 Éther 2i, 398 II Nefi 10i). 1886 via its PDF text layer
  (files 612-614).
- **TWO NEW ERRORS LOGGED:**
  - 10:19 "procurarse alimiento" (for "alimento"). Google reads the
    same; 1886 has the same. Not in the DLE; "alimento" 27 times
    elsewhere in librodm.txt. Added to permitted words.txt.
  - 10:30 "en lugar de su padre, Y cuando" -- a comma (clear tail)
    before a capital "Y" that starts a new sentence; 1886 has a period.
    Only in 1920.
- Already logged: 10:11 "misno"; 10:19 "czador"; 10:22 "obrener";
  10:28 "póspero"; 10:32 "espació"; 10:12 "se les habían sido
  restauradas" (FAMILIA pasiva mixta); 10:14/10:16 "quién" (FAMILIA
  relativos); 10:30 "aún hasta" (FAMILIA aún).
- Checked, no action:
  - 10:12 "quese": the narrow space was already defaulted to "que se"
    in page_599.txt (1886 OCR also runs it together).
  - Specks (Google reads nothing): 10:19 "procurarse·alimiento",
    "del·país,.porque" (a small dot after the comma); 10:27
    "clase·de" (already noted in page_600.txt); the margin dot after
    10:12 "restauradas." (already noted in page_599.txt).
  - 10:6 "con pena de la muerte": 1886 has "con pena de la vida";
    1920 reworded it. Not an error.
  - Footnote 10q ends "II Nefi 10," with a comma in the print;
    footnote end punctuation, normalized as usual (no log).
  - Footnote 10i has no visible letter in the print (already noted in
    page_599.txt; 1879 confirms "i").

Errors logged this unit: Éther 10:19 "alimiento", 10:30 "padre, Y".
Flagged/open (needs editor's eyes): none.
Follow-up (editor's CORDE, 2026-10-10): "alimiento" has 5 hits, all in
one book (Damián Carbón, 1541), which also writes "nodrimiento" in the
same passage -- one author's analogy with "-miento" nouns, not a
current variant. The 10:19 entry stands; evidence added to it.
LOGGED (editor, 2026-10-10): 10:6 "con pena de la muerte". All four
forms mean the death penalty, but the editor's CORDE counts are "pena
de la vida" 64, "pena de muerte" 94, "pena de vida" 0, "pena de la
muerte" 1. 1920's form is essentially unattested: the reviser swapped
"vida" for "muerte" and left the article. Logged as a 1920-only error
(1886 "pena de la vida"); _cleaned -> "pena de muerte" (editor's
call). This replaces the "not an error" note above.
Same edit elsewhere: 1886 has "pena de la vida" 3 times and 1920
changed all 3 -- III Nefi 1:9 to "castigados con la muerte" (fine),
Alma 1:18 and Éther 10:6 to "pena de la muerte". Alma 1:18 logged too
(1920 only; Google confirms; page 237). Alma 25:7 "pena de muerte"
is the same in 1886 and 1920.
RESOLVED (editor, 2026-10-10): footnotes 8b and 10q ("II Nefi 10,").
The editor reads both marks as periods (10q's tail angles the
opposite way from a real comma), and footnote end punctuation would be
made uniform anyway. 8b: Block 1 and page_592.txt changed to "10.";
the errors in 1920.txt entry "Footnote Éther 8b, 4404 10," removed
(left over from before the 2026-10-03 footnote rule). 10q was already
"10." in both blocks. Block 2 for both already ended in a period.

# Éther 11 (2026-10-10)

Pages: file 0623-0624 (book 601-602; "CAPÍTULO 11." at the top of 623,
chapter ends partway down 624, where "CAPÍTULO 12." begins).
Footnotes 11a-11j (4452-4461).

- Éther 11:1-23. Body text, markers a-j, and Block 1 checked word for
  word against the image. Block 2 targets checked (4430 Éther 9p, 398
  II Nefi 10i). 1886 via its PDF text layer (files 615-616).
- **ONE TRANSCRIPTION FIX (silent):** footnote 11e reads "Ether 1 :
  11." in the print, without the accent (5x zoom; Google also reads
  "Ether"). The transcription had "Éther". Restored to "Ether" in
  Block 1, Block 2 (4456) and page_601.txt, as with 9k.
- Already logged: 11:14 "sucedio" (1886 has the same); 11:15 "él que
  dió la batalla" (FAMILIA él; 1886 "el que"; already in that entry's
  list, as is 9:25).
- Specks already ruled on in page_601.txt: 11:1 "profetas, ,y" and
  "profetizaron. la"; 11:4 the mark over "vivió".
- Checked, no action: 11:14 "lo malo en los ojos del Señor" (1886 has
  the same "en los ojos"); 11:13/15/18 tight spacing ("endurecíaensus",
  "selevantó", "vencióá") is justification, already noted in
  page_602.txt.

Errors logged this unit: none.
Flagged/open (needs editor's eyes): none.

# Éther 12 (2026-10-10)

Pages: file 0624-0628 (book 602-606; "CAPÍTULO 12." near the bottom
of 624, chapter ends partway down 628, where "CAPÍTULO 13." begins).
Footnotes 12a-12z, 12-2a (4462-4488).

- Éther 12:1-41. Body text, markers a-z/2a, and Block 1 checked word
  for word against the image. Block 2 targets checked (1520 Mosíah
  26g, 3744 III Nefi 17d, 3983 III Nefi 28d, 4312/4311 Éther 3f/3e, 975
  Enos 1c, 4205 Mormón 8w, 842 Jacob 4c, 985 Enos 1m, 4463 12b, 4482
  12u, 4277 Éther 1e). 1886 via its PDF text layer (files 617-620).
- **NEW ERROR LOGGED:** footnote 12r (4479) "Un idioma hablado pueda
  ser poderoso ... su representación escrita, pueda ser muy
  imperfecta" -- subjunctive in two main clauses (1879 "may be");
  should be "puede". Google reads the same. Footnote text, so logged.
- **ADDED TO GENERAL ENTRIES (all 1920 only):**
  - 12:19 "Y han habido también muchos" -> FAMILIA haber (1886 "ha
    habido"). New total 51.
  - 12:32 "sí, aún entre las mansiones" (= "even") -> FAMILIA aún
    (1886 "aun entre"). New total 196.
  - footnote 12q (4478) "el idioma en él que escribió" -> FAMILIA él,
    the first case in a footnote (the entry said there were none).
- Already logged: 12:6 "no, disputéis"; 12:21 "harmano"; 12:25 note r
  "símbalos"; note 12p "carácteres o"; 12:26 "en sufficiente"; 12:38
  "en él que"; 12:38 "á quiénes" and 12:41 "de Quién" (FAMILIA
  relativos).
- Checked, no action: v.32 specks between "el.hombre" and
  "excelente.esperanza" (already noted in page_605.txt); v.10 "por
  medio" and v.14 "que la" spacing (editor confirmed 2026-08-27);
  v.28 "mí--fuente" (1886 the same); v.27 "dí" (period spelling).

Errors logged this unit: footnote 12r "pueda ... pueda"; plus 3
additions to general entries (12:19, 12:32, footnote 12q).
Flagged/open (needs editor's eyes):
1. "cualesquiera" used as a SINGULAR (it is the plural of "cualquiera").
   Only 2 cases: footnote 12q "más perfecto que cualesquiera de los
   idiomas" (= "any one of the languages") and Mosíah (librodm.txt
   l.8383) "todos los granos de cualesquiera clase que fueren". The
   other 4 "cualesquiera" in the book are correct plurals (1 Nefi
   "mayores que cualesquiera otras" [penas]; Alma 6:2-3 "si cualesquiera
   de los que ... se arrepentían"; Moroni "á cualesquiera que se les
   encontraban"). Neither singular case is logged. The RAE today calls
   singular "cualesquiera" incorrect, but it may have been period
   usage. Log both, or leave them? A CORDE check of "de cualesquiera
   clase" / "cualquiera clase" (1700-1920) would show how normal it was.

# Éther 13 (2026-10-10)

Pages: file 0628-0631 (book 606-609; "CAPÍTULO 13." partway down 628,
chapter ends partway down 631, where "CAPÍTULO 14." begins).
Footnotes 13a-13x (4489-4512).

- Éther 13:1-31. Body text, markers a-x, and Block 1 checked word for
  word against the image. Block 2 targets checked (3822 III Nefi 20t,
  3707 III Nefi 15o, 3737 III Nefi 16x, 1014 Omni 1s, 398 II Nefi 10i,
  4490/4493/4504 = 13b/13e/13p). 1886 via its PDF text layer (files
  620-623).
- **NEW ERROR LOGGED:** 13:29 "batió él á Coriantumr" -- no accent,
  while the next line and the rest of the body have "Coriántumr" (68
  times). Google reads the same; 1886 (file 623) has the same. Like
  Éther 7:6 "Desolacion".
- **ADDED TO GENERAL ENTRY:** 13:15 "porque hubieron muchos que se
  levantaron" -> FAMILIA haber (1886 "hubo muchos"; 1920 only). New
  total 52.
- Already logged: 13:21 "profecias"; 13:20 "para que se fuere y
  profetizare" and 13:21 "para que pudiere" (FAMILIA para que + future
  subjunctive); 13:30 "en él que" (FAMILIA él).
- Specks already ruled on in the page files: 13:8 "de·José"; 13:15
  "sucedió,que" (editor ruled debris) and the dot by "15."; 13:17 the
  fleck after "no"; 13:18 "en.el"; 13:29 "en.las".
- Footnote 13w "Ether 15:29-32" is unaccented in the print; the
  transcription already matches.
- Checked, no action:
  - 13:22 "é intentaron á matar á Éther": 1886 has the same; "intentar
    á + infinitive" also in Alma 55:29-30 (unlogged). Old usage.
  - 13:31 "toda la gente de todo el país derramaron" (plural verb with
    a collective noun; 1886 the same).
  - 13:17 "no hubo ninguno ... que se arrepintieran" (1886 the same).

Errors logged this unit: Éther 13:29 "Coriantumr"; 13:15 added to
FAMILIA haber.
Flagged/open (needs editor's eyes): none new. (Still open from Éther
12: singular "cualesquiera"; whether to add a calque note to the
footnote 12r entry.)

# Éther 14 (2026-10-10)

Pages: file 0631-0634 (book 609-612; "CAPÍTULO 14." partway down 631,
chapter ends at the top of 634, where "CAPÍTULO 15." begins).
Footnotes 14a-14f (4513-4518).

- Éther 14:1-31. Body text, markers a-f, and Block 1 checked word for
  word against the image. Block 2 targets checked (3347 Helamán 13l,
  4393 Éther 7e, 398 II Nefi 10i). 1886 via its PDF text layer (files
  623-626).
- **NEW ERROR LOGGED:** 14:4 ends "por la espada," with a comma, but
  14:5 starts a new sentence. 1886 has the same. Like 9:9 and 14:31.
- Already logged: 14:11 "acondeció", "a Lib" (FAMILIA a); 14:13 "dió
  a batalla"; 14:15 "ilevó"; 14:16 "Y cuando, llegó"; 14:17
  "perseguió"; 14:21 "large"; 14:24 "persiguir"; 14:26 "Coríantumr",
  "aún hasta" (FAMILIA aún); 14:31 "á su campo,"; 14:3 "quién"
  (FAMILIA relativos); footnote 14e "Versiculo" (but see flag 1).
- 14:19 "suceder. que": already ruled a speck by the editor
  (2026-08-29); transcription "suceder que" stands.
- Checked, no action: 14:3 "le batió á Coriántumr" (repeated object,
  1886 the same); 14:24 "que había sido matado" (period participle).

Errors logged this unit: Éther 14:4 "espada,".
Flagged/open (needs editor's eyes):
1. Footnote 14e "Versiculo 16." (page 611, file 633) is logged as
   missing its accent, but at 6x zoom the mark over the "i" is a
   slanted wedge rising to the right (an acute), not a round dot; the
   "s" and "í" are heavily inked and run together. Google reads
   "Versículo". If it is accented, the entry should come out and
   Block 1/Block 2 should read "Versículo". Transcription unchanged
   for now.
2. 14:22 "para que fueran presos de los gusanos de la carne": the
   idiom is "ser presa de" (= be prey to); "presos" means
   "prisoners/captured". 1886 has the same "presos". Log it as a word
   error, or treat it as acceptable period usage?
RESOLVED (editor, 2026-10-10): singular "cualesquiera" (Éther 12 flag).
Editor's CORDE: "cualesquiera clase" 3 hits (Quirós 1812, Galdós 1900,
1932), all plural-by-attraction like Mosíah 7:22; "cualquier clase"
255. Mosíah 7:22 logged as a NOTE (attested, not a typo; shared with
1886; _cleaned probably keep). Footnote 12q not logged. The 12r entry
now records the editor's decision: "pueda" -> "puede" (twice).
RESOLVED (editor, 2026-10-10): footnote 14e is clearly accented
("Versículo"), even at 1x. Entry "Footnote Éther 14e, 4517 Versiculo"
removed; Block 1, Block 2 (4517) and page_611.txt changed to
"Versículo 16.".
LOGGED (editor, 2026-10-10): 14:22 "presos de los gusanos" -- the
wrong word: "presos" = prisoners; the expression for prey is "ser
presa de" (also "presas de"). Shared with 1886. Evidence: editor's
CORDE (no "presos de los gusanos"; "presos de" always = prisoners),
Reina-Valera (22 "presos", all prisoners; "presa" even with plural
subjects), 93 Gutenberg books (only "presa de", e.g. Antígona "presa
de las aves y de los perros"). _cleaned: "presa" or "presas" (editor's
call).

# Éther 15 (2026-10-10)

Pages: file 0634-0636 (book 612-614; "CAPÍTULO 15." partway down 634,
chapter and book end at the bottom of 636; "EL LIBRO DE MORONI." opens
637). Footnotes 15a-15o (4519-4533).

- Éther 15:1-34. Body text, markers a-o, and Block 1 checked word for
  word against the image. Block 2 targets checked (4277 Éther 1e, 1187
  Mosíah 8k). 1886 via its PDF text layer (files 626-628): 15:8 "el
  que sobrepuja" (unaccented), 15:15 "mugeres é hijos", 15:16
  "ahullar", 15:34 "son estas:" -- all consistent with the entries
  and calls below.
- Already logged: note b "quience"; note d "Yendose" and "a la región"
  (same entry); 15:15 "mujeres ó hijos" (but see flag 1); 15:32
  "Coríantumr"; 15:8 "es él que sobrepuja" (FAMILIA él); 15:19
  "satán" (FAMILIA satán).
- 15:16 "ahullar": shared with 1886, already ruled on at Mormón 8:22;
  in permitted words.txt.
- 15:34 "sù voluntad": the mark over the "u" is a speck (editor's
  ruling in page_614.txt); transcription "su" stands.
- Checked, no action: 15:34 "son estas:" (demonstrative pronoun
  without an accent; 3 such in the book, 1 Nefi and Alma included,
  none logged); 15:9/15:30 "Sucediendo que" (as elsewhere).

Errors logged this unit: none.
Flagged/open (needs editor's eyes):
1. 15:15 "con sus mujeres ó hijos" (page 613, file 635). The entry
   (logged earlier after a 12x zoom) says the print has "ó"; Google
   reads "é". At 5x-9x the glyph is heavily inked: solid at the top
   with an enclosed white space at the bottom, while a clean "é"
   ("fué", v.17) has its white eye at the top and is open at the lower
   right. That fits an "ó" with its top filled better than an "é", but
   it is not conclusive. Please look: if it is "é", the entry comes out
   and the transcription changes to "é hijos".

ÉTHER COMPLETE.
RESOLVED (editor, 2026-10-10): 15:15 is clearly "é hijos" at 1x.
Entry "Éther 15:15 mujeres ó hijos" removed; librodm.txt and
page_613.txt changed to "é hijos". (Second heavy-ink misread reversed
this session, after footnote 14e.)

# Moroni 1-5 (2026-10-10, one session at the editor's request)

Pages: file 0637-0639 (book 615-617). Moroni 1-2 on 615 (the book
title "EL LIBRO DE MORONI." opens the page), 3-4 on 616, 5 at the top
of 617 (Moroni 6 begins on the same page). Footnotes 1a-1c, 2a-2d,
3a-3c, 4a-4e, 5a (4534-4549).

- Body text, markers and Block 1 checked word for word against the
  image for all five chapters. Block 2 targets checked (682 II Nefi
  27c, 3664 III Nefi 12c, 1141 Mosíah 6c, 3773 III Nefi 18t, 1131
  Mosíah 5e; 4538 = 2b). 1886 via its PDF text layer (files 629-630).

Moroni 1 -- checked. Already logged: 1:1 "no hé perecido" (1886 the
  same). Nothing new.
Moroni 2 -- checked. Already logged: 2:1 "escojido" (FAMILIA j/g);
  2:2 "sobre los cuáles" and 2:3 "en quién" (FAMILIA relativos; 1886
  "cuales", "quien"). 2:3 "discípulos" prints with a broken "l"
  ("discípuios"); weak type, Google reads "discípulos", transcription
  correct. Nothing new.
Moroni 3 -- checked. Already logged: 3:1 "dicípulos"; 3:3
  "perserverancia"; 3:4 "Masetros". 1920 rewords this chapter
  throughout (1886 "Manera como han de ser ordenados ...", "impondrán
  ... y dirán"). 3:2 "les imponían las manos y dijeron" (imperfect
  then preterite for two steps of the same repeated rite) -- LOGGED
  as an error at the editor's request (2026-10-10); _cleaned: "les
  imponían las manos y decían:".
Moroni 4 -- checked. Already logged: 4:3 the stray superscript "d"
  before "Él". Nothing new.
Moroni 5 -- checked. Nothing new (1886 "Hé aquí", 1920 "He aquí").

Errors logged this unit: Moroni 3:2 (added after the editor's review).
Flagged/open (needs editor's eyes): none.

# Moroni 6 (2026-10-10)

Pages: file 0639-0640 (book 617-618; "CAPÍTULO 6." partway down 639,
chapter ends near the top of 640, where "CAPÍTULO 7." begins).
Footnotes 6a-6k (4550-4560).

- Moroni 6:1-9. Body text, markers a-k, and Block 1 checked word for
  word against the image. Block 2 targets checked (1141 Mosíah 6c, 378
  II Nefi 9u, 1131 Mosíah 5e, 3585 III Nefi 9y, 783 II Nefi 32e, 1559
  Mosíah 27t, 3755 III Nefi 18b, 4543 Moroni 3c). 1886 via its PDF
  text layer (files 630-631).
- Already logged: 6:4 "entre les del pueblo"; footnote 6i's missing
  label; 6:7 "condemaban"; 6:8 "arrepintían"; 6:9 "obrabran". 6:7 "á
  cualesquiera que se les encontraban" is a correct plural (see the
  Mosíah 7:22 note).
- Checked, no action: 6:2 "se había arrepentido" (1886 "se habían";
  1920's singular agrees with "nadie ... viniese", so 1920 is the
  better reading).

Errors logged this unit: none.
Flagged/open (needs editor's eyes):
1. 6:4 "tomando sus nombres, para que fuesen acordados" (= "that they
   might be remembered"; page 617, file 639). "Acordar" for "recordar"
   (to remember) with a passive is old usage: today "acordados" reads
   as "agreed upon". 1886 has the same. The Quijote has transitive
   "acordar" = remind ("no habérmelo tú acordado en tiempo"), but none
   of the local texts has the passive "ser acordado" = "be
   remembered". Accept as period usage, or log (as a note or an
   error)? A CORDE check of "fuesen acordados" / "ser acordado de"
   would help.
LOGGED (2026-10-10): 6:4 "para que fuesen acordados" (= remembered).
Reina-Valera: remember = "acordarse de", be remembered = "ser
recordado"; "acordar" alone = decide. Editor's CORDE "fue acordado"
1800-1920, 22 hits, classified: 18 decided, 2 agreed, 2 granted, 0
remembered. Error shared with 1886; _cleaned "fuesen recordados".

# Moroni 7 (2026-10-10)

Pages: file 0640-0644 (book 618-622; "CAPÍTULO. 7." partway down
640, chapter ends at the bottom of 644; "CAPÍTULO 8." opens 645).
Footnotes 7a-7z, 7-2a to 7-2k (4561-4597).

- Moroni 7:1-48. Body text, markers and Block 1 checked word for word
  against the image. 1886 via its PDF text layer (files 631-635).
- **THREE NEW ERRORS LOGGED:**
  - 7:4 "la pacífica conducta que observéis" -- subjunctive for a real,
    known conduct after "á causa de"; should be "observáis". 1886 has
    the same.
  - 7:12 ends "lo que sea malo," with a comma before 7:13 "Pero, he
    aquí" starts a new sentence. 1886 has the same.
  - 7:43 "como, no sea manso" -- a comma splitting "como no"
    ("unless"); 7:44 and 8 other places print "como no sea". 1886 has
    no comma. Only in 1920.
- Already logged: 7:13 "sirvirle"; 7:18 "equivocamente"; 7:24
  "habían"; 7:27 "mios"; 7:45 "recocija", "facilmente" (FAMILIA
  -mente); the heading "CAPÍTULO. 7." (but see flag 2).
- Checked, no action: 7:19 "y si os aceptáis todo lo que es bueno"
  (1886 the same); 7:36 "á quién salvar" (accent correct before an
  infinitive); 7:29 "cesado de.ministrar" (speck).

Errors logged this unit: Moroni 7:4, 7:12, 7:43.
Flagged/open (needs editor's eyes):
1. 7:22 "que Dios conoce todas las cosas" (page 620, file 642, first
   line of v.22). The last letter of "conoce" looks like an "a"
   ("conoca") in the image, but the type is heavily inked and Google
   and 1886 both read "conoce". Transcribed "conoce". A 1x look would
   settle it (see the Éther 14e / 15:15 lesson).
2. Heading "CAPÍTULO. 7." (page 618): the print has a stray period
   after "CAPÍTULO". The transcription normalized it to "CAPÍTULO 7."
   and the entry says so. But book page 510's misprinted heading
   "CAPTULO 12." was restored to match the print (OCR-diff pilot,
   2026-09-12). Which rule should headings follow -- keep misprints
   (then change this one to "CAPÍTULO. 7.") or normalize (then 510
   should be "CAPÍTULO 12.")?
RESOLVED (editor, 2026-10-10):
1. 7:22 "conoce": clearly an "e" with a big speck on top. Transcription
   "conoce" stands; nothing logged.
2. Heading "CAPÍTULO. 7.": the mark after "CAPÍTULO" is a small stray
   dot, much smaller than the period after the "7" -- a speck, not a
   period. Entry "Moroni 7 (encabezado)" removed (its 26x "same size"
   reading was wrong). Transcription "CAPÍTULO 7." already correct.
   The heading-policy question is moot here (page 510's "CAPTULO 12."
   stays as restored).

# Moroni 8 (2026-10-10)

Pages: file 0645-0647 (book 623-625; "CAPÍTULO 8." at the top of 645,
chapter ends partway down 647; "CAPÍTULO 9." opens 648). Footnotes
8a-8z, 8-2a (4598-4624).

- Moroni 8:1-30. Body text, markers and Block 1 checked word for word
  against the image. Block 2 targets checked (775 II Nefi 31h, 4543
  Moroni 3c, 1108 Mosíah 3m, 1117 Mosíah 4d, 4561 Moroni 7a, 134 I
  Nefi 15k, 4240 Mormón 9d, 1096 Mosíah 3a, 265 II Nefi 2f, 1105
  Mosíah 3j, 3585 III Nefi 9y, 783 II Nefi 32e, 79 I Nefi 12d). 1886
  was compared word for word in the page files' Session E notes
  (files 636-639); nothing there is reopened.
- Already logged: 8:5 "han habido"; 8:8 "se les ha sido quitada"
  (FAMILIA pasiva mixta), "ha concluida"; 8:9 "bautizeis"; 8:12 "aún
  desde" (FAMILIA aún); 8:14, 8:22 "él que" (FAMILIA él); 8:22 "á
  quiénes" (FAMILIA relativos), "no es ningún efecto".
- Specks already ruled on in the page files (v.4 "entré", v.8
  "los·sanos", v.14 "pereciere", v.25 ".re-", and heavy debris on
  pages 624-625).
- Checked, no action (already decided in the page files): 8:13 "estos
  hubieran ido", 8:16 "Ay del que" without "¡", 8:21 "haz atención",
  8:28 "solo tratan" -- all the same in 1886.

Errors logged this unit: none.
Flagged/open (needs editor's eyes): none.

# Moroni 9 (2026-10-10)

Pages: file 0648-0650 (book 626-628; "CAPÍTULO 9." at the top of 648,
chapter ends near the top of 650, where "CAPÍTULO 10." begins).
Footnotes 9a-9j (4625-4634).

- Moroni 9:1-26 and the subtitle. Body text, markers and Block 1
  checked word for word against the image. Block 2 targets checked (79
  I Nefi 12d, 136 I Nefi 16a). 1886 via its PDF text layer (files
  639-641).
- **TRANSCRIPTION FIX:** subtitle "Segunda Epístola de Mormón á su
  Hijo Moroni." -- the transcription had "Epistola". A side-by-side
  crop of the italic line shows a slanted acute over the "i" (same
  shape as the accent on "Mormón"), unlike the round dot on the "i" of
  "Moroni" at the end of the line. Google drops italic accents and
  1886 really has "Epistola", which made the earlier "no accent"
  reading look confirmed. Fixed in librodm.txt and page_626.txt;
  nothing to log.
- **NEW ERROR LOGGED:** 9:19 "Y los sufrimientos ... sobrepuja" --
  plural subject, singular verb (English "the suffering ...
  exceedeth"); 9:20 has "sobrepujan" correctly. 1886 has the same.
- Already logged: 9:4 "se enojen"; 9:9 "he las hijas"; 9:17
  "ejírcitos"; 9:3 "satán" (FAMILIA satán).

Errors logged this unit: Moroni 9:19.
Flagged/open (needs editor's eyes): none.

# Moroni 10 (2026-10-10)

Pages: file 0650-0653 (book 628-631; "CAPÍTULO 10." partway down 650,
the book ends on 653). Footnotes 10a-10z, 10-2a to 10-2c (4635-4663).

- Moroni 10:1-34. Body text, markers and Block 1 checked word for word
  against the image. Block 2 targets checked (1086 Mosíah 2m, 4543
  Moroni 3c, 671 II Nefi 26r, 3744 III Nefi 17d, 4240 Mormón 9d, 4016
  III Nefi 29e, 4352 Éther 4o, 4590 Moroni 7-2d, 4561 Moroni 7a, 790
  II Nefi 33g, 4149 Mormón 5s, 741 II Nefi 29d, 3702 III Nefi 15j,
  265 II Nefi 2f, 369 II Nefi 9l, 263 II Nefi 2d). 1886 via its PDF
  text layer (files 642-644).
- **TWO NEW ERRORS LOGGED:**
  - 10:7 "conocerás que Él existe" -- singular "tú" in a passage to
    "vosotros" (same sentence "os exhorto ... no neguéis"; English "ye
    may know"). 1886 has the same.
  - 10:27 "Sí, ¡cómo si sus palabras salieran del polvo!" -- "como si"
    never takes an accent; the line above has "como si" unaccented.
    1886 has "¡como si". Only in 1920.
- Checked, no action: 10:34 "reunan" (unaccented, like "reune": the
  editor's CORDE showed it normal before 1952); footnote 10-2a
  "II [N]efi 9" broken type (transcription correct); footnote 10-2c
  "Jacob 6:13" with no final period (normalized).

Errors logged this unit: Moroni 10:7, 10:27.
Flagged/open (needs editor's eyes):
1. Exclamative "cuan" without its accent: 10:3 "que recordéis cuan
   misericordioso el Señor ha sido" (1886 the same). The book has
   "cuán" 51 times and "cuan" 10 times, all exclamative/indirect
   exclamative uses that need the accent (e.g. 1 Nefi "cuan grandes
   cosas", Alma "no sabemos cuan cercano está", Helamán "cuan
   facilmente"). None is logged; Éther 4:14 was left unlogged.
   Open a FAMILIA "cuan" entry (like "oid"), or leave them?

========================================================================
MANUAL PROOFREAD PASS COMPLETE (2026-10-10): front matter and 1 Nefi 1
through Moroni 10, every page read against the 1920 image.
========================================================================

RESOLVED (editor, 2026-10-11): exclamative "cuan" -- FAMILIA "cuan"
entry opened in errors in 1920.txt with all 10 instances (title page;
2 Nefi 1:1, 1:3, 2:8; Mosíah 27:16; Alma 13:25, 46:8 x2; Éther 4:14;
Moroni 10:3), each confirmed in Google's text. 1920 has "cuán" 51
times; 1886 writes "cuan" nearly everywhere, including 8 of these 10,
so these are 1886 spellings 1920 did not update.

# Three-way OCR check (started 2026-10-11)

Method: workspace/three_way_ocr.py compares, word by word, the
transcription (body + that page's Block 1 footnotes) with Google's OCR
(google_text_1920/) and a fresh, independent Tesseract 5.4 OCR
(workspace/tess_1920/, Spanish model, dictionaries off, --psm 4). Flags
(1) Google == Tesseract != transcription, and (2) Tesseract-only
disagreements, which matter because the transcription was originally
cross-checked against Google and could share its mistakes. Known OCR
habits and deliberate footnote formatting are filtered out. Every
remaining candidate is checked on the image with a comparison crop
(workspace/crop_word.py, workspace/accent_cmp.py).

## 1 Nefi (book pages 1-57)

- Flags (1): 2. 1 Nefi 5:9 "Israel." -- both OCRs read a colon; the
  upper dot is far smaller than a semicolon's upper dot on the same
  page: a speck. Transcription correct. Book page 54 "ó" read as "6":
  OCR habit (now filtered).
- **SIX TRANSCRIPTION FIXES** (from the Tesseract-only list; Google
  drops accents on capitals, and earlier passes treated "Él"/"El" as
  Google noise, so these were invisible until now):
  - 1 Nefi 17:31 (p.42) "según su palabra Él les destruyó" (was "El")
  - 1 Nefi 21:14 (p.53) "y Él se olvidó de mí" (was "El")
  - 1 Nefi 22:5 (p.55) "sus corazones contra Él" (was "El")
  - 1 Nefi 22:25 (p.57) "Él alimentará á sus ovejas" and "en Él
    se apacentarán" (both were "El")
  - 1 Nefi 13:2 (p.25) "¿Qué ves? Á lo que le contesté" (was
    "A"; the print clearly has "Á")
  All six confirmed on the image (clear acute over the capital).
- Checked on the image, transcription correct: 1 Nefi 15:22 "A lo que
  les contesté" (print has no accent: the compositor was inconsistent
  with the capital "Á"); "levantaré mi bandera" (plain "i"; a
  superscript letter confused Tesseract); "porque ellos han rechazado"
  (speck); five "si" that Tesseract read as "sí" (compared with "mi"
  and with real "í" on the same pages: Tesseract reads this face's
  plain i-dot as an accent).
- **Flag for the editor:** 1 Nefi 18:21 (book p.46, file 68) "después
  que me soltaron, tome yo el compás" -- transcription "tome"; grammar
  wants "tomé". Over the "e" there is a blobby mark touching the letter
  with extra ink fragments, unlike the clean, separate accent on
  "después" in the same line. Damaged accent or debris? Google reads
  "tome"; 1886 words the verse differently ("cogiendo yo el compas").
RESOLVED (editor, 2026-10-11): 1 Nefi 18:21 "tomé yo el compás" -- the
accent is there (a slanted stroke on the "e"); the extra ink is a
separate speck. Transcription changed "tome" -> "tomé" (seventh 1 Nefi
fix from the three-way check). Nothing logged (print correct).

## 2 Nefi - Helamán (book pages 58-490)

Flags (Google == Tesseract != transcription): 67 after filtering. Most
were OCR noise or spots already ruled on (sítio, té, sú, vino, mudo,
pecado, corazas, hízolo; giandes, Poi, afijidos, Nefíhah, "esto es.",
"escribo." already in errors in 1920.txt; four comma/period spots
already ruled on in the proofread). The rest checked on the image:

- Five "Él" that both OCRs read as "El" (pp. 60, 109, 165, 323, 477):
  all print "Él" -- transcription correct.
- **SEVEN FOOTNOTE TRANSCRIPTION FIXES** (both blocks where the word
  appears in Block 2):
  - p66, note 276 (II Nefi 3e): "Mosiah 8:13-18" -> "Mosíah" (print
    accented).
  - p81, note 2 Nefi 9 (Block 1 l.451): "Mosiah 18:8-17" -> "Mosíah".
  - p184, Mosíah 9n (1207): "Véase k." -> "Vease k." (print
    unaccented; the f and g notes beside it are also "Vease", already
    right).
  - p207, Mosíah 19j (1368): "Mosiah 7" -> "Mosíah 7".
  - p207, Mosíah 19s (1377): "Mosíah 11" -> "Mosiah 11".
  - p296, Alma 19m (2135): "Véase 2b" -> "Vease 2b"; the print also
    has NO "m," label before this note -- logged as "Footnote Alma
    19m, 2135" (missing part of a footnote).
  - p475, Helamán 14s (3372): "Versículos 26-27" -> "Versiculos"
    (print "Ver-/siculos", unaccented).
- Checked, transcription correct: p76 "Éxodo"; p79 "Versículos"; p181
  "Véase"; p201 "Mosiah" (plain dot); p207 o "Mosíah 11"; p227 "Vease
  g"; p486 "Mosíah 29"; p157 "profecías".

Flagged for the editor (punctuation calls):
1. p241 "asombrados y consternados_ diciendo:" -- transcription has a
   comma; the print mark is short and low with no tail (period-like).
   Both OCRs read a period.
2. p366 "27. Y ocurrió_ que Moroni hizo" -- transcription has a comma;
   the print shows a tail below and a faint dot above (semicolon-like).
   Both OCRs read ";".
3. p469 "arrojado de mi presencia_ Él hará que así suceda" --
   transcription has a period; the print mark has a small tail
   (comma-like). Both OCRs read ",".
4. Alma 19l (2134): the print's two cross-references look identical
   ("Véase ²ᵇ, Alma 17.  Vease ²ᵇ, Alma 17"), but the transcription
   has l = "Véase 2d" (set earlier from the Block 2 cross-check). Is
   the first superscript "2b" (a misprint) or "2d"?

Observation: footnote words whose accent varies in the print
(Mosíah/Mosiah, Véase/Vease, Versículos/Versiculos, Éther/Ether,
Éxodo/Exodo) are the weakest spot -- seven slips in this range, in
both directions, and the general entries' counts were never checked
against the images. Both OCRs read these small words unreliably, so the
three-way check catches only some of them.

## Helamán - Moroni (book pages 491-631)

Flags (Google == Tesseract != transcription): 19 after filtering; most
OCR noise or already logged/ruled on (oportuñidades, quiónes, "él no
haber nacido", sufficiente; p538 "orgullosos, sí" ruled a comma in
page_538.txt; p596 "hijas; viviendo"; p623 "entre" speck).
- **TWO FOOTNOTE TRANSCRIPTION FIXES:**
  - p508, III Nefi 11n (3628): "Véase 2b, Mosíah 7." -> "Mosiah"
    (print unaccented; 11r on the next line is accented, unchanged).
  - p585, Éther 4e (4342): "...21-22; Éther 5:1." -> "Ether 5:1."
    (print unaccented; 4h "Éther 3." is accented, unchanged).
- Checked, correct: p586 "Véase c, Mosíah 15" (accented, OCRs wrong);
  p567 and p622 "Él".
- Flag for the editor: p523 (III Nefi 18:5) "bauticen en mi nombre_
  6. Y esto siempre observaréis" -- transcription has a period; the
  print mark has a small tail (comma-like). Both OCRs read a comma.

## Three-way check: running totals (2026-10-11)

Book pages 1-631 done (front matter not yet: different page offsets).
- Transcription fixes: 16 (1 Nefi 7 -- six capital accents "Él"/"Á"
  plus "tomé"; 2 Nefi-Helamán 7 footnote words; Helamán-Moroni 2
  footnote words).
- New errors-log entry: 1 (Alma 19m missing label).
- Open for the editor: 5 (pages 241, 366, 469, 523 punctuation; Alma
  19l "2b" vs "2d").
RESOLVED (editor, 2026-10-11): p366 "27. Y ocurrió, que Moroni hizo" --
a comma; the mark above it is a stray dot (smaller than the comma's
head and set too high for a semicolon's upper dot), which fooled both
OCRs. Transcription correct; nothing logged.
RESOLVED (editor, 2026-10-11): p241 Alma 2:23 -- the mark after
"consternados" is a stray dot, so the print has NO punctuation there.
The transcription's comma (not in the print) was removed; logged as a
missing comma (1886 has "consternados,"). Same verse: "dé los Nefitas"
(accent on the preposition; 1886 "de") added to FAMILIA acento agudo
espurio; transcription already "dé".
RESOLVED (editor, 2026-10-11): p469 Helamán 12:21 "arrojado de mi
presencia, Él hará que así suceda" -- a comma (short stem visible).
1886 also has the comma. Transcription period -> comma in librodm.txt
and page_469.txt. Nothing logged.
RESOLVED (editor, 2026-10-11): p523 III Nefi 18:5 "bauticen en mi
nombre." -- a period; the apparent tail is a speck, not a typeset stem
(thin and irregular, unlike the comma tail at Helamán 12:21). Both OCRs
were fooled. Transcription correct; nothing logged.
RESOLVED (editor, 2026-10-11): Alma 19 footnotes l and m (p296). The
print has "l, Véase 2b, Alma 17.  Vease 2b, Alma 17" -- two errors:
(1) l should be 2d (1879 "l, see 2d"; l is on "matado á sus siervos",
matching 17-2d "nos matará como lo hizo con nuestros hermanos");
(2) m's label is missing. Both logged. Block 1 duplicates the print (l
restored to "Véase 2b"); Block 2 points to the right notes (l -> 2083,
m -> 2081).

## Front matter (2026-10-11)

Title page (iii), witnesses (iv-v) and contents (vii-xiv). Google text
extracted for the contents pages (files 15-22) and Tesseract run on
file 22. The two-column contents pages align poorly by reading order
(each OCR orders the columns differently), so they were also compared
by word lists.
- **ONE TRANSCRIPTION FIX + LOGGED:** contents page viii "Señales del
  Cristo, nacimiento y muerté 112" -- the print has an acute on the
  final "e" (same shape as "José" on that page); both OCRs read
  "muerté". The transcription had silently corrected it to "muerte";
  restored and added to FAMILIA acento agudo espurio; "muerté" added to
  permitted words.txt.
- Checked, correct: title page "Lamanitas;" and "JESÚS"; witnesses
  "estas cosas,"; contents "Lamaitas" (already logged); other contents
  differences were OCR word-fusion or line-break hyphens.

## Footnote accent-variant sweep (item 2, started 2026-10-11)

workspace/fn_accent_sweep2.py: Tesseract character boxes on the footnote
blocks (workspace/tess_fn_hocr/) locate the vowel; pixels above the
lowercase letters decide accent/no accent. Reliable enough as a first
filter for Véase/Éther/Éxodo; NOT reliable for i-words (Mosíah,
Versículo) or heavy ink. Whole-book run: 2,646 agree, 367 flagged, 766
unaligned/unclear (workspace/fn_accent_1-631.txt).
- Test on book pages 1-80: 20 flags, 17 false alarms.
- FIX (editor confirmed, 2026-10-11): 2 Nefi 2e (264, book p.62)
  "Mosiah 14:12" -> "Mosíah 14:12" in both blocks.
- FIX (editor confirmed, 2026-10-11): 2 Nefi 9g (364, book p.79) "Mosiah 3:26-27" -> "Mosíah" in both blocks (heavily inked;
  the editor saw the accent clearly).
- FIX (editor confirmed, 2026-10-11): 1 Nefi 11d (70, book p.21)
  "Mosiah 15:2-5" -> "Mosíah" in both blocks. This reverses the
  2026-09-13 ruling that opened FAMILIA Mosíah/Mosiah; that entry now
  carries a correction note.
- Véase/Éther/Éxodo: all 213 detector flags checked on contact sheets
  (14 sheets). Almost all false alarms. TWO FIXES: Alma 22-2m (2239)
  and 22-2n (2240), book p.306, "Libro de Ether." -> "Libro de Éther."
  in both blocks (print accented; 2240 was not flagged -- found only
  because it sat in the same crop).
- FIX (editor, 2026-10-11): Alma 63n (3135, book p.432) -> "Vease f." (the
  "e" is damaged but has no accent) in both blocks.
- Still to do: the 766 words the detector could not align/measure, and
  all Mosíah/Versículo words (detector unreliable on i-dots).
- Step a DONE (2026-10-11): the 766 unaligned/unclear words. Loosened
  matching (glued superscripts, line-break hyphens) and found the
  footnote rule on 40 more pages; re-run left 100 words + 20 new é-word
  flags. All checked (100 by reading each page's whole footnote block,
  21 sheets). FIXES:
  - Alma 12-2m (1921, book p.274) "Mosiah 15:27" -> "Mosíah".
  - Alma 22-2n (2240, book p.306) "Mosiah 8:7-12" -> "Mosíah".
  - Mosíah 23l (1458, book p.216) "Mosíah 18:18-29" -> "Nosíah" (the
    print's misprint, already logged as "Footnote Mosiah 23l Nosíah"
    but silently corrected in the transcription; restored, entry
    annotated, added to permitted words.txt).
  Also seen in passing: Jacob 5-2h (888, book p.143) prints "Véasc w."
  (c for e); transcription "Véase" -- NOT yet decided (see flags).
- Open for the editor:
  1. Alma 14h (1978, book p.279) "Versiculos 9-15; Alma 15:2" -- the
     line is double-struck/smeared; cannot tell if "í" is accented.
     Transcription "Versiculos".
  2. Jacob 5-2h (888, book p.143) "Véasc w." -- restore the misprint
     and log it, or treat as broken type?
RESOLVED (editor, 2026-10-11): Alma 14h (1978) -- accent on the "i"
under the specks; "Versiculos" -> "Versículos" in both blocks.
RESOLVED (editor, 2026-10-11): Jacob 5-2h (888, book p.143) "Véasc w." --
an "e" whose crossbar did not print (the stroke turns the corner like an
"e", not a "c"): broken type, not a wrong letter. Transcription "Véase"
stands; nothing logged.
- Step b (2026-10-11), workspace/fn_iword_sheets.py: contact sheets of
  every aligned footnote Mosíah/Mosiah (620) and Versículo(s) (733),
  grouped by the transcription's reading.
  * Transcription "Mosiah" (97): checked at 4x on 7 sheets. 82 print
    "Mosíah" (clear acute) -> FIXED in Block 1, and in Block 2 where
    the word survives (40 notes; the rest are "Véase x, Mosiah N" that
    Block 2 resolves to a number). Notes: 376 806 949 1022 1024 1120
    1130 1131 1138 1150 1160 1174 1179 1183 1190 1223 1228 1235 1239
    1279 1281 1287 1289 1294 1300 1318 1329 1331 1332 1381 1386 1401
    1407 1409 1410 1411 1422 1423 1427 1428 1477 1478 1500 1501 1509
    1512 1513 1558 1564 1567 1586 1698 1700 1705 1706 1724 1746 1766
    1773 1777 1808 1873 1874 1915 1947 2016 2048 2060 2177 2215 2216
    2220 2221 2287 2299 2311 2577 2580 2785 2813 2861 2897.
    14 really print "Mosiah" (round dot): 1251 1311 1327 1328 1343 1347
    1358 1367 1377 1481 1563 2537 2667 2890. Backups of both files
    before this edit: scratchpad foot_before_b.txt / librodm_before_b.txt.
    Open: 3628 (III Nefi 11n, p508) -- changed to "Mosiah" earlier today
    from a block crop, but the step-b crop shows a slanted mark; editor
    to decide.
  * Transcription "Mosíah" (605): all checked on 14 sheets -- every one
    prints the accent. Book p.221 note 1504 prints "Mlsíah" (already
    logged and transcribed).
  * Transcription "Versiculo(s)" (12): all really unaccented in the
    print, or already logged misprints ("Vérsiculo" 570, "Versicúlo"
    4388). Correct.
  * Transcription "Versículo(s)" (721): all checked on 17 sheets. One
    find: Alma 30y (2413, book p.328) prints "Versícúlos" (a second
    accent on the "u"); transcription had silently corrected it.
    Restored in both blocks, logged, added to permitted words.txt.
  STEP b DONE. Item 2 totals: 93 transcription fixes -- before step a
  6 (Mosíah x3, Éther x2, Vease x1); step a 3 (Mosíah x2, Nosíah);
  Alma 14h Versículos 1; step b 83 (Mosíah x82, Versícúlos x1).
  Remaining open: note 3628 (III Nefi 11n) -- see above.
RESOLVED (editor, 2026-10-12): III Nefi 11n (3628, book p.508) -- the
accent is clear; restored to "Mosíah 7" in Block 1 (Block 2 is "Véase
1172", no word). This reverses the 2026-10-11 three-way change, which
had been made from a whole-block crop.
- Spot check of the remaining unaccented "Mosiah" (editor's request,
  2026-10-12): 14 in Block 1 + 3 in the body, all cropped. The 14
  footnote ones and body p158 ("idioma de Mosiah, Zarahemla") and p235
  ("Mosiah, quién pugnó") show a plain round dot -- correct. FIX: the
  italic chapter summary on book p.286 (Alma 17 heading) "Relación de
  los hijos de Mosiah" prints "Mosíah" -> corrected. Remaining plain
  "Mosiah": 14 footnotes, 2 body.

## Item 3: re-check of zoom-only log entries (started 2026-10-16)

Tool: workspace/log_ocr_evidence.py parses every non-FAMILIA log entry
whose misprint and correction differ only by accents or punctuation (329
entries), finds the misprint in the transcription at that verse/footnote,
and reports what Google and Tesseract read at the same tokens (alignment
from three_way_ocr.py). Output: workspace/log_ocr_evidence.txt.
Result: 279 SUPPORT (both OCRs read the logged misprint), 16 CONFLICT
(an OCR reads the corrected form), 26 OTHER (mostly unaligned/OCR junk
that still supports the misprint), 8 NOTFOUND (5 parser misses, e.g.
capitalised "Festejaos"/"Adios", and normalized footnote punctuation; 1
real: Mormón 3:14, below).
Already ruled by the editor, skipped: 2 Nefi 25:3, 25:14 (2026-09-30);
Alma 30y Versícúlos (2026-10-11); Éther 9:10 (2026-10-10).
Crops: workspace/item3_crop.py BOOK_PAGE TARGET NEXT OUT.png [REF ...]
[--nth N] (target in its line + same-page comparison words, 3x).

Checked on the image, log CONFIRMED (no change): 2 Nefi 8:12 "¿Quíen";
2 Nefi 29:6 "Biblía"; Omni 1:9 "éscrito"; Mosíah 8:17 "conócer"; Alma
36:18 "mí mente"; III Nefi 1:29 "porque;"; III Nefi 6:9 "ásí"; III Nefi
30:2 "abomínaciones"; IV Nefi 1:36 "Zoramítas"; Éther 1:1 "antíguos";
Éther 1:37 "tambíen"; Éther 2:10 "posea." (round dot, no tail, same as
the verse-number periods); Éther 7:2 "treínta"; Moroni 7:27 "mios"
(plain round dot like "milagros"; Google's "míos" is wrong).

Open for the editor:
1. Mormón 3:14 (book p.560, file 582) "vengar por. sí mismos". The dot
   after "por" measures 6x4 px, 19 dark px (measure_accent_mark.py);
   three sentence periods on the same page measure 7x8 / 7x8 / 7x7 px,
   ~40 px. Half a period's size: weak period or speck? Google "por sí",
   Tesseract "por. sí", 1886 "por sí". ALSO a drift: page_560.txt and
   the log have "por. sí", librodm.txt has "por sí" (never had the
   period in git history). Whichever way it is ruled, the three must be
   made to agree.
2. III Nefi 6:12 (p.495, file 517) "oportuñidades". A dark mark above
   the "n", fused with the tops of "u" and "n" (each ~60-100 px heavier
   than other x-height letters); the line is heavily specked. The
   genuine tilde of "año" on the same page is a separate 18x9 px,
   87 px stroke. Both OCRs read plain "n". Real "ñ" or debris on "n"?
3. Mosíah 2:9 (p.165, file 187) logged "reuniendoos" (missing accent),
   transcription "reuniendoos". The print, "reunién-" at a line end,
   shows a mark over the "e" reaching the same height (y=11 in the
   crop) as the accent of "habéis" on the same line; it is peaked and
   heavier than that accent. Tesseract reads "reunién-"; 1886
   "reuniéndoos". If the editor agrees it is an accent: transcription
   -> "reunién-/doos", and the log entry is removed.

Not yet decided (scope): the 279 SUPPORT entries were not re-cropped.
OCR agreement is independent evidence, but both OCRs are weak on
heavy-ink accents (see item 2), so missing-accent entries where 1886 has
the accent may deserve a quick contact-sheet pass.
RESOLVED (editor, 2026-10-17): Mormón 3:14 -- the dot between "por" and
"sí" is a stray mark, much too small for a typeset period. Print reads
"por sí": errors-log entry "Mormón 3:14 por. sí" removed; page_560.txt
changed to "por sí" with a reversal note; librodm.txt already correct.
Nothing logged (print defect). Still open: items 2 (oportuñidades) and
3 (reuniendoos), and the scope question.
RESOLVED (editor, 2026-10-17): III Nefi 6:12 -- no tilde; the mark over
the "n" is debris (the page is specked over many words). Transcription
"oportuñidades" -> "oportunidades" (librodm.txt l.22189, page_495.txt);
errors-log entry removed; nothing logged. Still open: item 3
(reuniendoos) and the scope question.
RESOLVED (editor, 2026-10-17): Mosíah 2:9 -- "reunién-" has an accent
on the "e" with a large ink splotch over the top of the "e" and the
accent (peaked like an acute; reaches the height of the "habéis" accent
on the same line; Tesseract and 1886 agree). Transcription
"reuniendoos" -> "reuniéndoos" (librodm.txt l.7731); errors-log entry
and the permitted-words entry "reuniendoos" removed. All three item-3
calls are now resolved; only the scope question remains.

### Item 3 full pass (editor approved 2026-10-17): every accent/punct entry
Tool: workspace/item3_sheets.py OUTDIR -> 40 contact sheets (8 cells
each: logged word +-1 word, 2x, beside the nearest same-page word with
the mark at issue) + index.txt. Missing Tesseract TSVs for 44 pages
(file 23-30 etc.) were generated so every entry could be placed.
Result: 318 entries placed and viewed; 17 needed a closer crop (wrapped
lines, wrong match) -> workspace/item3_crops/close/; the rest viewed
directly (Adios, en parte., Festejaos). Already ruled entries
(2 Nefi 9:2, 25:3, 25:14, Alma 30y, Éther 9:10, etc.) skipped.
- CONFIRMED: all except one. Notable close looks: Omni 1:15 and Alma
  7:5 "aqui" (plain dot; the mark above Omni's "i" is the descender of
  "planchas"); Alma 34:39 "aqui"; Helamán 12:11 no period after
  "tierra"; III Nefi 5g "Mormon"; Éther 6:12 lowercase "y".
- OVERTURNED (no editor call needed -- unambiguous): 2 Nefi 32:3 the
  print reads "Festejáos" (clear acute, same as "festejándoos" on the
  same page; Tesseract agrees). librodm.txt l.6148 "Festejaos" ->
  "Festejáos"; log entry "2 Nefi 32:3 festejaos (festejáos)" removed.
- Item 3 totals: 4 overturns of 335 entries (Mormón 3:14, III Nefi
  6:12, Mosíah 2:9 by the editor; 2 Nefi 32:3).
ITEM 3 DONE 2026-10-17. Next: item 4 (consistency and single-occurrence
scans).

## Item 4a: accent-variant consistency scan (started 2026-10-17)
Tools: workspace/item4_variants.py (all groups), workspace/item4_candidates.py
(minority form not a known word: pyspellchecker 'es' + reference_corpora;
-> item4_candidates.txt), workspace/item4_sheets.py OUTDIR forms...
(contact sheets of every occurrence; crops in workspace/item4_sheets/).
517 accent-variant groups; 128 minority forms not in the word lists, all
read in context (almost all real verb tenses: -ó/-o, -ará/-ara, etc.);
159 minority forms already in the log/permitted words, re-checked
whether each is really an ENTRY (not only a mention).
Image-checked: rogandó, vivian, linea x5, Sebus x3, fé x3, piés x3,
sóla, saliéra, Hubieráis, ingertó, fuíste, fuímos, Revelaciónes,
Cumorah x2, Séñor x2, debeis, Heárthom, Moriánton, Nímrod, Coriánton,
ántes, Ultimos, Elderes, jovenes.
- TRANSCRIPTION MISREAD (proposed, editor to confirm): Mosíah 24:11
  (p.219, l.10093) "rogandó" -> the print is "rogando"; the mark over
  the "o" is a 4x2 px, 8 px speck detached from the letter (the á
  accent on the same line is merged into its letter).
- CONFIRMED IN PRINT, NOT LOGGED (editor to decide whether to log):
  * misprints: vivian (p.284 l.12885); Revelaciónes (fn 570, 2 Nefi
    21a); saliéra (p.113); Hubieráis (p.122); sóla (p.13); debeis
    (III Nefi 23:1, p.536; shared with 1886 -- the 2026-09-09 audit and
    the III Nefi 23 proofread note say "logged", but no entry exists;
    page_536 put it in permitted words only); front matter: Ultimos
    (title page iii), Elderes (contents ix), jovenes (contents x).
    Also from the audit's open B1 list: atras, Isaias, Moises, Espiritu
    (contents) -- never logged.
  * period orthography (accented monosyllables / old usage, 1886 often
    the same): fé x3 (pp.169, 173, 341), piés x3 (pp.44, 48, 75),
    séis, ántes (p.509), fuíste (p.535), fuímos (p.556); linea x5
    (pp.83, 121 x2, 306, 307; "línea" 6x elsewhere).
- Correct as transcribed, no action: ingertó (verb, "é ingertó las
  ramas"), Séñor x2 (in the Alma 13:16 FAMILIA), Cumorah, proper-name
  variants (Sebus/Sébus, Moriánton/Morianton, Nímrod/Nimrod,
  Heárthom/Hearthom, Coriánton, Riplakish, Zéniff, Jesse, Antiparah).
Not covered: the 167 groups where every form is a real word
(como/cómo, aun/aún, el/él, concluyo/concluyó...) -- frequency cannot
judge them; the proofread and the FAMILIA entries covered them by
grammar.
RESOLVED (editor, 2026-10-17): Mosíah 24:11 "rogando" -- no accent; the
mark over the "o" is a tiny speck, not type. librodm.txt l.10093
"rogandó" -> "rogando". Nothing logged. Still open: the logging
decisions for the unlogged forms above.
LOGGED (editor approved, 2026-10-17): 14 single entries + 1 FAMILIA, all
"confirmado en la imagen 2026-10-17 (item 4a)", transcription unchanged:
Página del título iii Ultimos; Indice vii atras, viii Isaias, viii
Moises, ix Elderes, x jovenes, xi Espiritu (the four 2026-09-08 audit
B1 leftovers, image-checked today); 1 Nefi 7:1 sóla; 2 Nefi 26:16
saliéra (shared); 2 Nefi 29:6 Hubieráis; Mosiah 24:5 Moises (NEW find,
body); Alma 16:3 vivian; III Nefi 23:1 debeis (shared; had never
actually been logged); Footnote 2 Nefi 21a, 570 Revelaciónes; FAMILIA
"grafía de época" (fé x3, piés x3, séis, ántes, fuíste, fuímos [1920
only], linea x5). 1886 readings from the 1886 PDF text layer.
ITEM 4a DONE. Next: 4b (words that occur only once in the book).

## Item 4b: words that occur once in the book (2026-10-17)
Method: body + Block 1, line-break hyphens rejoined; 6,929 single-
occurrence words; minus pyspellchecker 'es' + reference_corpora
(-> 3,275, workspace/item4b_hapax.txt); minus Hunspell es_ES (LibreOffice
dictionary-es 3.2.0 in workspace/hunspell_es/, read with the spylls
package) -> 184 (workspace/item4b_hapax_unknown.txt): ~150 are verb+le/les
enclitics Hunspell lacks, 32 capitalized (names). All read; suspects
image-checked (workspace/item4b_sheets/).
- TRANSCRIPTION FIX (silent, unambiguous): Alma 31:33 "33. Les
  concederás" -> "33. ¿Les concederás" (print has "¿", identical to the
  "¿nos" of v.34; Tesseract reads it, Google drops it). librodm.txt
  l.15018.
- LOGGED (confirmed in print, transcription unchanged): 2 Nefi 24:3
  cautivario; Alma 4:8 vandidades; Alma 31:32 consolorás (print
  "con-/solorás"; the logged "conolarás" is the next word); Alma 34:39
  vijilando (shared); j/g FAMILIA extended with Alma 19:27 aflijirles;
  new FAMILIA "zelo" (zelosamente Mosiah 27:35, zelosos Alma 21:23,
  zelos Éther 9:7, + the two existing zelo entries).
- No action: reunen (contents vii) and sujetarselo (Alma 12:6) follow
  pre-1952 accent rules; Lehías (Anti-Nefi-Lehías), Jordón (city name,
  1886 Jórdon) and the other names; "meapareció" was a tool artefact
  (me[2421]apareció).
- OPEN for the editor (narrow space vs merge -- memory note says defer
  to the editor): Helamán 13:33 "acordadodel" (transcription merged;
  1886 "acordado del"), crop workspace/item4b_sheets/acordadodel.png;
  Footnote Helamán 11g (3322) "NorteAmérica" (transcription merged;
  "Norte América" elsewhere), crop workspace/item4b_sheets/norteamerica.png.
Limit: a misprint that happens to be another real word (e.g. "casa" for
"cosa") is invisible to this scan.
RESOLVED (editor, 2026-10-17): Helamán 13:33 "acordado del" -- two words;
the o|d gap is wider than every letter-spacing inside both words.
librodm.txt l.21201 and page_472.txt l.45 changed; nothing logged.
Still open: Footnote Helamán 11g (3322) "NorteAmérica".
RESOLVED (editor, 2026-10-17): Footnote Helamán 11g (3322) "NorteAmérica"
-- no space in the print (e|A gap no wider than the letter-spacing).
Transcription kept; LOGGED as a merge ("Norte América" 33x elsewhere in
the notes, always two words). ITEM 4 DONE 2026-10-17. Next: item 5
(footnote audit: cross-references + 1879).

## Item 5a: footnote cross-references (2026-10-17)
Tools: workspace/item5_xref.py (pairs every Block 1 "Véase <letters>
[, Book Ch]" with the numbers Block 2 put in its place, segment by
segment, and checks each number is that letter in that chapter);
workspace/item5_fit.py (does the target note fit: cites the verse back,
shares a citation, or the words after both superscripts share a content
word); grouped reading list workspace/item5_fit_grouped.txt.
- Mechanics: 2,194 letter->number pairs; all correct except 14 that
  differ from the literal print, every one deliberate and documented
  (logged misprint with Block 2 pointed at the intended note: 598, 1880,
  2134, 2511, 2518, 3460, 3813, 3888, 3982, 4013, 4167, 4397; and
  18/22 "Véase 3a" = chapter 3 note a, correct). 5 "count" flags were
  the "e, y, g" comma style; 1 unparsed (1493) checked by hand.
- Fit: 1,657 automatic; 543 read by hand, grouped by target. All fit
  except 7: two already logged (2854 Alma 49t, 3025 Alma 57j), two
  inherited from 1879 unchanged (2782 Alma 46o "2b, Alma 22"; 2786
  Alma 46s "c") -- no action -- and three checked against 1879:
  * TRANSCRIPTION FIX: III Nefi 14b (3691): print "Véase 2a, II Nefi 9"
    (superscript 2a); the "2" had been dropped. Block 1, page_516.txt
    and Block 2 (358 -> 384) fixed. Not logged.
  * LOGGED: Mosíah 7e (1149) "Véase d, II Nefi 5" -- 1879 "see b";
    Block 2 294 -> 292 (precedent III Nefi 3r / Alma 11w).
  * OPEN for the editor: Mormón 4k (4126) "Véase i." on "sacrificado
    los Lamanitas" (v.15). Content wants j (4j = "Versículos 15, 21",
    the sacrifices). The printed glyph is the same short-tailed shape
    as note m's, which the editor ruled a "j" on 2026-08-01 (truncated
    descender). page_562.txt (2026-08-01) read 1879 as "k, see i";
    today's small 1879 crop looked like "j". Crop:
    workspace/item5_4block.png.
RESOLVED (editor, 2026-10-17): Mormón 4k (4126) is "Véase j." -- italic i
has a right-turning tail, j a left-turning one; k's matches m's "j".
Transcription misread fixed in librodm_foot.txt, page_562.txt and
Block 2 (4124 -> 4125). Not logged. ITEM 5a DONE.

## Item 5b: comparison with 1879 Pratt (2026-10-17) -- PARTIAL
Tools: workspace/item5b_ocr1879.py (finds the footnote rule on each 1879
page -- highest thin rule in the lower 40%, unbroken or worn -- and OCRs
the block, Tesseract eng, 2x; OCR in workspace/fn1879/);
workspace/item5b_compare.py (reduces both editions to citation numbers +
"see x" targets, aligns per book; 3=8 and 5=6 treated as equal, OCR
letter classes h/k, i/j/l/z, c/e/o, g/q/y, n/m/u, f/t tolerated, b/d kept
distinct); output workspace/item5b_diffs.txt.
Result: the 1879 OCR is too poor for a full automatic comparison
(about 42% of notes flagged, nearly all OCR noise: italic letters, 3/8,
5/6, run-together lines). Narrowed to the cross-reference letters:
103 notes where both sides have a "see" target and the letters differ.
Checked on the 1879 images: all 5 b/d pairs (651, 909, 1963, 2177,
3028) and 10 odd-letter cases (1683, 2032, 2034, 2473, 1530, 3878, 4211,
2693, 3789, 3790) -- every one agrees with 1920; OCR misreads.
The other ~88 are the systematic confusions (1879 italic h read "a",
f/i, t/c, n/a) and were NOT image-checked. 1879's known catches (Alma
19l, Alma 11w, Éther 7i, Mosíah 7e) are all already in the log.
Not covered: citation chapter/verse numbers vs 1879 (OCR digits
unreliable). Pages 437-631 had a per-page 1879 check in Session A;
1-436 did not.

### Item 5b, second round (2026-10-17, after the editor questioned the OCR)
Measured OCR preprocessing on hand-transcribed 1879 blocks (pages 116,
247, 289; workspace/item5b_ocrtest.py): numbers ~90-97% right in any
setting; italic note letters are the weak spot. Best: 2x upscale +
threshold 170 (numbers 0.90, letters 0.62 vs 0.46 before). Re-OCRed all
pages with it (txt + tsv in workspace/fn1879/).
Numbers: workspace/item5b_numcheck.py -- each note's citation digits
(separators dropped, 3=8, 5=6) searched approximately in its chapter's
1879 pages. 3,231 notes with digits; 88 flagged
(workspace/item5b_numshow.txt); all 88 read on the 1879 images
(workspace/item5b_check/s1-s21.png; stacker workspace/item5b_stack.py).
Most OCR noise or Pearl of Great Price page numbers. LOGGED (1920 print
confirmed, transcription correct):
- Footnote Mosiah 3a (1096) "II Nefi 19:16; 26:72" -- 1879 "19:6. 26:12".
- Footnote 2 Nefi 23e (602) "Zacarías 12:9" -- 1879 "12:4, 8, 9".
- Footnote Alma 28f (2374) "27:16-19" -- 1879 "27:13-19" (both exist;
  editor decides).
- Footnote Éther 12g (4468) "Alma 17:29-39" -- 1879 "Alma 17-29"
  (chapters).
- Footnote 1 Nefi 8f (45) "I Nefi 9:31,33" -- impossible verses,
  inherited from 1879.
Letters: re-run gave 98 "see x" mismatches; all b/d pairs plus odd
letters image-checked (2N 25m, 32d, Jacob 4i, 5-3c, Alma 21r, 57m,
Enos 1l, and the 10 of round one):
- LOGGED: Footnote 2 Nefi 32d (782) "Véase d, II Nefi 25" -- 1879 "see
  b"; 25b is the plainness note. Block 2 642 -> 640.
- TRANSCRIPTION FIX: Jacob 4i/4j (848/849): the print (and 1879) has
  i "Véase d, II Nefi 2", j "Véase b, II Nefi 25"; the transcription had
  swapped the chapter numbers. Block 1 fixed; Block 2 848 642->263,
  849 261->640 (anchors "resurrección" / "claramente" confirm). Not
  logged.
Not image-checked: ~85 letter mismatches that are the OCR's systematic
italic confusions (h read "a", i read "f", t read "c", n/a).
RESOLVED (editor, 2026-10-17): Footnote Alma 28f (2374) "Alma 26;
27:16-19" vs 1879 "27:13-19" -- NOT an error. The note marks
"incomprensible gozo" (28:8); 27:16-19 is exactly the joy passage
(meeting Alma, Ammon overcome with joy, the penitent's joy, the
brothers' joy), while 1879's extra 27:13-15 is the journey to the
borders. 1920's narrower range fits better. Log entry removed.

## Item 6: blind random sample (2026-10-17)
Tools: workspace/item6_sample.py 200 1920 (seed 1920; 200 random body
lines of book pages 1-631, located on the image via Tesseract line boxes;
blind contact sheets workspace/item6/sheet_01-20.png; answer key
workspace/item6/key.tsv not opened while reading); readings typed from the
images only into workspace/item6/my_readings.txt; workspace/item6_score.py
compares them (spacing normalized) -> workspace/item6/diffs.txt.
Result: 11,386 characters, 200 lines. 26 lines differed; 24 of them are
line-wrapping only (librodm.txt joins words hyphenated at a line end and
rewraps lines to <= 72 chars, so whole words move between lines) and one
is a known logged item (III Nefi 18:24 "mundo He", missing period).
Remaining two, both image-checked:
- #35 Isaías in 2 Nefi 24:7 (p.106) "descansa": my blind reading
  "descansá" was wrong -- a heavy ink blob sits on the final "a", unlike
  the clean separate accent of "está" beside it; "descansá" is not a
  word here. Transcription correct.
- #114 Alma 36:20 (p.353, l.15919) "he aquí,que clamé": the print shows
  a normal word space after the comma ("aquí, que"), comparable to the
  other word spaces on the line; transcription lacks it. Editor to
  confirm (narrow-space rule); if confirmed, a one-space fix.
Error rate: 0 wrong letters, accents or punctuation marks in 11,386
characters; at most 1 spacing slip. Statistically (rule of three), the
95% upper bound for the letter-level error rate is about 3/11,386 =
0.026%, i.e. at most ~1 error per 3,800 characters, or about 1 in 70
lines.
RESOLVED (editor, 2026-10-17): #114 Alma 36:20 -- a clear word space
after the comma. librodm.txt l.15919 "aquí,que" -> "aquí, que". A scan of
the whole body found no other missing space after , ; : or . (before a
letter). ITEM 6 DONE: 0 letter/accent/punctuation errors and 1 spacing
slip in 11,386 sampled characters. ALL SIX FINAL CHECKS DONE 2026-10-17;
librodm.txt is ready to freeze as librodm_transcribed.txt.

## Item 7: blind random sample of FOOTNOTES and FRONT MATTER (2026-12-30)
Why: item 6 sampled body lines only; footnotes (~170,000 chars, smaller
type) and front matter had no measured error rate of their own.
Tools: workspace/item7_sample.py 30 40 1920 (seed 1920): 30 random book
pages that carry footnotes, the whole footnote block of each cropped below
the rule (workspace/item7/fn_PPP.png, 1.5x); 40 random front-matter lines
(pages i-xiv) located via Tesseract boxes (workspace/item7/fm_sheet_01-04).
Answer keys key_fn.tsv / key_fm.tsv not opened while reading. Readings
typed from the images only (workspace/item7/my_fn.txt, my_fm.txt);
workspace/item7_score.py applies the transcription's own footnote-format
rules 22-25 to both sides, normalizes spacing, and lists every remaining
difference (workspace/item7/diffs.txt).
Footnotes: 252 notes, 5,848 characters. 21 notes differed, all resolved
in favour of the transcription:
- 7 separator marks (comma/period/colon where a semicolon or final period
  belongs: p.47 l, n, b; p.121 w "28, 10"; p.177 f; p.178 h) -- printed
  as I read them, normalized silently by the standing rule.
- 13 superscript target letters and 1 label that I misread at 1.5x and
  that zoom plus the target's content confirm as transcribed: e (not c)
  p.224 l/p/s, p.376 w/x; j (not i; tail turns left) p.248 l/n/p/w and
  label p.47 j; o (not c/e) p.518 k, p.619 e/g; y (not v) p.545 k, p.617 e
  (III Nefi 9y is the Holy Ghost hub note cited ~25 times; 9v is
  "III Nefi 15:2-8"; Éther 4o is "Moroni 7:5-22", the right target from
  Moroni 7). The item-5 cross-reference audit had already verified each.
- Misprints confirmed preserved: "Verículos" (p.177), "Vernículos"
  (p.407), "II Cronicas" (p.101), "Ether 12:17" (p.545), "nueva York"
  (p.565), note e of III Nefi 28 printed without its letter (p.545).
Front matter: 40 lines, 1,287 characters compared. 5 lines differed, all
crop/line-division artifacts (the transcription joins "por" to the next
line, rewraps the testimony lines, joins "con-struir"), plus "SEGUNDO
LIBRO DE NEFI. 58": the "." is the first dot of the table-of-contents
leader (spaced like the leader dots; every book heading in the table is
transcribed without leaders), not a period.
Result: 0 letter/accent/punctuation errors in 7,135 characters
(footnotes 5,848 + front matter 1,287). Rule of three: footnote 95% upper
bound ~0.05%; combined with item 6 (11,386 body chars): 0 errors in
18,521 sampled characters, 95% upper bound ~0.016% (about 1 error per
6,000 characters at most).

## Freeze (2026-12-30)
With items 1-7 done, the editor ordered the freeze: `librodm.txt` ->
`librodm_transcribed.txt` and `librodm_foot.txt` ->
`librodm_foot_transcribed.txt`, byte-for-byte (hashes in CLAUDE.md).


## Addendum 2026-12-30: missing-word blind spot in the three-way OCR check

workspace/three_way_ocr.py aligned only one-for-one words, so a word
missing from (or added to) the transcription was never flagged. Found
during the language read (1 Nefi 10:2 "tenido, y también": "y" in the
print and in Tesseract, absent from Google and the transcription).
workspace/word_gap_check.py scans the whole body for 1-3-word gaps
against Tesseract (with Google as a second opinion): 10 dropped words,
all image-confirmed and restored in librodm.txt (list in
workspace/language_read.md, batch 1). Nothing extra was found in the
transcription. The freeze statistics (0 errors in 18,521 sampled
characters) did not include these; librodm_transcribed.txt will be
re-copied when the review ends.

Further (same day): the language read found dropped COLONS and ACCENTS
too (1 Nefi 20:20, 21:2, 21:10, 22:1; Jacob 5:4; Alma 18:28), restored.
Google drops colons and accents; the earlier three-way check dismissed
Tesseract-only accent readings as noise and never reported punctuation
gaps. Tesseract-only punctuation gaps (131 ":", 80 ",", 10 ";", plus
"?"/"." mostly superscript noise) still to be reviewed on the image.

Review done 2026-12-30 (workspace/punct_gap_review.py,
workspace/accent_gap_check.py; details in workspace/language_read.md):
5 punctuation slips (1 Nefi 1:4, 2 Nefi 9:53, 2 Nefi 27:23, Mosíah 7:21,
Éther 13:15) and 17 accent slips (16 "El" -> "Él", 2 Nefi 1:11 to Alma
11:40; Alma 21:5 "¿Á qué") restored. í-accents (mí, sí) not scanned
(Tesseract noise). In all, 40 lines of librodm.txt now differ from
librodm_transcribed.txt, every change image-confirmed.

