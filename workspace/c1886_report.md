# 1886 vs 1920 collation (2026-12-30)

Purpose: step (3) groundwork. Find every place where 1920 departs from
1886, so that "if 1886 is right and 1920 is wrong, revert to 1886" can be
applied systematically; and measure how much the two editions differ.

## Method
- 1886 text: the OCR text layer embedded in `Libro_de_Mormon 1886.pdf`,
  extracted by `workspace/c1886_extract.py` into `workspace/text_1886/`
  (PDF page = pages_1886 PNG number). Spaces are often dropped in that
  OCR; letters and accents are mostly good.
- `workspace/c1886_compare.py`: whole-book alignment of the body text
  (no footnotes) of `librodm_transcribed.txt` against the 1886 OCR, with
  all whitespace removed, verse numbers, headings and running heads
  stripped. Unique 24-character anchors chained in order, difflib in
  between. Every difference is widened to whole 1920 words and classed
  (tilde / puntuacion / mayuscula / letra / palabra / bloque).
  Output: `workspace/c1886/diffs.tsv`, `summary.txt`.
- `workspace/c1886_triage.py`: marks each letter/word difference as
  logged (a row of errores_1920_revision.xlsx at that verse +-1 shares a
  word), ortografia (1886's older spelling: g>j, tras>trans, ph>f,
  administrar>ministrar, veintey->veinti-, Joseph>José ...), ocr (known
  OCR confusions: 6/ó, v/y ...), ruido (stray verse numbers, running
  heads) or candidato. Output: `triage.tsv`, `candidatos.tsv`.
- Every candidate (932) read by Claude; the 1920 readings that looked
  wrong were checked against the log and then on the 1920 page image.

## How much the text varies
1,116,930 characters of 1920 body text (no spaces); 99.4% aligned
directly with 1886. 19,619 difference units:
- 15,204 accent only. Almost all are the spelling reform between the
  editions: 1886 follows the older Academy rules ("tambien", "segun",
  "pais", "dia", "fuéron", "cáusa", "Hé aquí"); 1920 the post-1880 ones.
- 1,758 punctuation only (mixed with OCR noise).
- 221 capitalisation only (mostly OCR).
- ~2,430 letter/word differences: about 860 already in the error log,
  about 480 old-spelling forms 1920 modernised (mugeres>mujeres,
  gefe>jefe, mensage>mensaje, trasgresion>transgresión, Joseph>José,
  Hebrew-style Isaiah names > Reina-Valera names), about 250 OCR noise,
  and ~930 left over. Of these, most are OCR garble; a few hundred are
  deliberate 1920 rewordings (e.g. 1 Nefi 5:1 and 19:3-6 largely
  rewritten; "sangriento" > "sanguinario"; "Bendito tú eres" > "Bendito
  eres tú"; "un poco de fe" > "una poca fe"; "Mamon" > "las riquezas").
- 7 longer blocks where 1920 rewrote whole clauses (1 Nefi 5:1, 19:6,
  Alma 32:26 x2, 57:33, Éther 4:7, Moroni 3:1).
Conclusion: 1920 is the 1886 translation with modernised spelling and a
light-to-moderate revision of wording; not a new translation.

## New 1920 errors found (1886 correct, not in the log)
All checked on the 1920 image 2026-12-30: printed exactly as transcribed.
| Ref | 1920 | 1886 |
|---|---|---|
| 2 Nefi 28:6 | escuchad mi preceptos | mi precepto |
| 2 Nefi 31:19 | y poder haber confiado | y por haber confiado |
| Jacob 1:15 | bajo el reinado de segundo rey | del segundo rey |
| Jacob 5:68 | Y la ramas del árbol natural | las ramas |
| Omni 1:13 | al través de desierto | del desierto |
| Mosíah 4:11 | abismo de la humilidad | humildad |
| Mosíah 9:5 | á la cuidad | ciudad |
| Mosíah 20:17 | á esta pueblo | este pueblo |
| Mosíah 28:12 | saber acera de aquella gente | acerca |
| Alma 3:6 | la marca puesta sobra sus padres | sobre |
| Alma 13:18 | habiendo practicado de fe ardientemente | la fé |
| Alma 13:22 | estas alegras nuevas | alegres |
| Alma 13:23 | estas alegras nuevas | alegres |
| Alma 31:38 | á menos que no fueron absortas | fueren |
| Alma 33:18 | hablado acera del Hijo de Dios | acerca |
| Alma 34:7 | y también os has recordado á Moisés | ha |
| Alma 40:26 | sus trabajos ó sus obras, que fueron malos | malas -- WITHDRAWN 2026-12-30: "trabajos ó obras" (masc. + fem.) can take the masculine plural, so 1920 is grammatical; 1886 agrees with the nearer noun. A variant, not an error. |
| Alma 42:23 | y así en como son restaurados | es como |
| Helamán (book headnote) | la justicia de os Lamanitas | de los |
| Éther 5:4 | será demonstrado | demostrado (same family as 2 Nefi 27:21) |

1886 readings of all 20 confirmed on the 1886 page images (pages_1886)
2026-12-30, not just the OCR. The editor ruled the items errors
(2026-12-30), pending the Alma 40:26 withdrawal above.

## Family gap: existential "haber" in the plural (corrected 2026-12-30)
The FAMILIA entry (log line 88) already listed most cases in its text, but
often without the book name ("26:3", "28:9"), which build_review_sheet.py
does not pick up -- so the workbook had rows for only 19 verses. Result of
the collation, every case confirmed on both the 1920 and 1886 images:
- 22 instances in 21 verses were missing from the log entirely: 2 Nefi
  28:7, 28:8, 29:1, 30:3; Enós 1:22; Omni 1:27; Mosíah 18:21 ("debían
  haber"), 25:3 (x2), 25:22, 26:1, 26:9; Alma 1:16, 17:15, 19:25, 19:32,
  19:35, 22:29, 24:24, 45:21 ("habían habido"), 46:39, 46:41. Added to the
  FAMILIA entry as an AMPLIACIÓN (new total 74).
- 30 more verses were in the entry text but had no workbook row.
- Workbook rows added for all 51 verses (70 family rows now).
- Not part of the family: "hayan sido heridas" (2 Nefi 26:15) and "se
  habían reunido" (auxiliary verb); Mosíah 22:15 "el pueblo de Limhi se
  habían ido" (1886 "se había ido") is a separate agreement point, not
  logged.
Caution: a rebuild with build_review_sheet.py would again drop the rows
whose references lack the book name.

## Added to the log and workbook 2026-12-30 (editor's ruling)
18 single entries (the table above minus Alma 40:26, withdrawn, and the
Helamán headnote "de os", already logged at line 722 / row 1411) and the
family additions. Script: workspace/add_c1886_findings.py. Backups:
workspace/errores_1920_revision_backup_20261230r.xlsx,
workspace/errors in 1920_backup_20261230b.txt. Workbook now 2,258 rows
(A2:U2259); log 1,295 lines. Column P of the 18 new single rows is empty:
the 1946 reading is still to be checked by the editor.

## 1946, English and current Spanish for four of the 18 (2026-12-30)
Checked because more than one correction was possible. The other 14 are
plain misprints with a single possible fix; 1946 not consulted.
| Ref | 1886 | 1946 (editor) | English | Current Spanish |
|---|---|---|---|---|
| 2 Nefi 28:6 | mi precepto | mis preceptos | my precept | mi precepto |
| Alma 13:18 | practicado la fé | habiendo ejercitado y recibido (no "fe") | having exercised mighty faith | habiendo ejercido una fe poderosa |
| Alma 31:38 | á ménos que no fueren absortas | que no fuesen absortas | save it were swallowed up | que no fuesen consumidas |
| Alma 34:7 | os ha recordado | os ha recordado | he has appealed unto Moses | se ha referido a Moisés |
Recorded in the workbook (rows 291, 900, 1079, 1115: P, Q, and T for the
English and current Spanish). Backup: ..._20261230s.xlsx.

