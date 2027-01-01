# Automated language screening of librodm_transcribed.txt (2026-12-30)

Scripts: `workspace/screen_language.py` (hits -> `workspace/screen/hits.tsv`,
`summary.txt`), `workspace/screen_filter.py` (-> `workspace/screen/review.tsv`).
246,947 tokens of body text.

## Checks and raw hits (not already logged)

| Check | What it looks for | New hits |
|---|---|---|
| ortografia | not in hunspell es + `permitted words.txt` | 3,436 |
| gemela | rare word with a far more frequent one-edit twin that fits the context better | 581 |
| concordancia | determiner + noun pairing rare for that noun in the book | 56 |
| repetida | doubled word | 38 |

After `screen_filter.py` (verb+enclitic forms, consistently used names
removed) and a manual read of every remaining hit, a shortlist of ~30
went to log, 1920 image and 1886 checks.

## Result

### New 1920 errors, not in the log (image-confirmed in 1920)

| Ref | 1920 | Correct | 1886 | Note |
|---|---|---|---|---|
| 1 Nefi 9:1 | sobre esta planchas | estas | same error | shared with 1886 |
| 2 Nefi 18:6 | desecha los aguas de Siloé | las aguas | same error | shared with 1886 |
| Jarom 1:3 | la sordera de su oídos | sus oídos | same error ("su oidos") | shared with 1886 |
| Mosíah 2:8 | recibirlas tambíen | también | tambien | **transcribed as "tambien"**: the image has the accent on the i |
| Alma 5:47 | que es tambíen por | también | tambien | **transcribed as "tambien"**: same as Mosíah 2:8 |
| Alma 11:46 | Zeezrom empezó tambíen á temblar | también | reworded (no "también") | transcription correct; same family as Mosíah 25:4 / Éther 1:37 (logged) |
| Alma 11:3 | sueldo segun su tiempo | según | "segun el tiempo" (pre-reform) | 1920 rewords and leaves the accent off |
| Alma 12:8 | juzgados segun fueren | según | segun (pre-reform) | accent missing |
| Alma 23:10 | del pais de Middoni | país | pais (pre-reform) | accent missing |
| Alma 12:23 | he aquí, digoos | dígoos | dígoos | same form already logged at Mosíah 29:13 |
| Alma 37:47, 38:15 | sé sobrío (x2) | sobrio | sobrio | 1920 uses this form both times; not attested with an accent |

### For the editor to judge (research needed)

- Helamán 13:38 "habéis deferido el día de vuestra salvación" (1886 the
  same; English "procrastinated"). The modern DLE gives "deferir" =
  adherirse al dictamen de otro, so "diferir" (postpone) is the expected
  verb. Check whether old usage had "deferir" = "diferir" (CORDE /
  NTLLE) before ruling.
- Alma 63:10 "Coriánton" (1 time) vs "Corianton" (4 times); 1886 also
  prints "Coriánton" here. A name variant, not a misprint.

### Already in the log, but only inside another entry (no entry or workbook row of their own)

A _cleaned build driven by workbook rows would miss these:
- Alma 4:1 "sucedío": mentioned in the Alma 48:7 entry (log line 634)
  as **"Alma 6:1"**, which is the wrong reference (it is Alma 4:1, page 245).
- III Nefi 12:24 and 12:28 "corazon": in the Helamán 7:14 entry (line 786).
- 2 Nefi 9:40 "mios": in the Moroni 7:27 entry (line 1283).
- Mosíah 28:15 and Alma 31:11 "Séñor": in the Sénor entry (line 439).

### Dismissed after checking

- Alma 30:53 "meapareció": a screening artifact; the text is "me[2421]apareció"
  (a footnote marker).
- Mosíah 26:23 "soy yo Quién tomo": present tense "tomo" agrees with
  "yo" (English "taketh"); correct ("Quién" belongs to the relative family).
- Alma 55:25 "hizo que ... empezaran á trabajar": the subjunctive is right
  after "hizo que" (1886 had "empezáron" in a different construction).
- Mosíah 4:22 "peticionáis": "peticionar" is a real verb.
- Doubled words: all legitimate except Alma 32:30 "y y" (already logged).
- Strong-context near-twins (54): legitimate on reading.

## Assessment

About 4,100 raw hits gave 12 new error instances, plus 6 unlisted
instances of already-logged errors. Three of the new errors are shared
with 1886 and are agreement errors, the kind a manual read is most
likely to add. The screening cannot see syntax beyond a determiner and
its noun.

## Logged 2026-12-30 (editor's ruling)

`workspace/add_screen_findings.py --write`: 18 new log entries / Errores
rows (the 12 new instances above plus own entries for the 6 instances
that were only mentioned inside other entries). The Alma 48:7 entry's
wrong reference "Alma 6:1" corrected to Alma 4:1. Log 1,296 -> 1,314
lines; Errores 2,258 -> 2,276 rows (ranges to row 2277); Familias
column A renumbered. Backups: `workspace/errores_1920_revision_backup_20261230u.xlsx`,
`workspace/errors in 1920_backup_20261230c.txt`. Column P (1946) is
empty for the 18 new rows.

Mosíah 2:8 and Alma 5:47 "tambien" -> "tambíen" corrected in
librodm.txt (backup `workspace/librodm_backup_20261230.txt`; viewer
rebuilt). There are no page files for these pages. librodm_transcribed.txt
will be re-copied when this review is finished.

Names (Alma 63:10 "Coriánton"): not logged. The transcription follows the
image; names will be made uniform in _cleaned.

Pending: Helamán 13:38 "deferido" (CORDE search by the editor). 1920
renders "procrastinate" with "demorar" elsewhere (Alma 13:27, 34:33, 34:35).
New candidate found during that check: Alma 13:27 "y no demoráis el día"
(subjunctive "demoréis" needed after "deseo ... que"; 1886 "no pospongais").

Small slip noted, not changed: the Moroni 7:27 entry puts 2 Nefi 9:40 on
page 82 (pages_1920/page_0104.png); it is page 83 (page_0105.png).

## 2026-12-30, follow-up

- Alma 13:27 "no demoráis": confirmed in the 1920 image (page 278) and
  logged (log line 458, Errores row 920). 1886: "no pospongais".
- 14 of the 18 rows marked P "no informa". Still to check in 1946:
  1 Nefi 9:1, 2 Nefi 18:6, Jarom 1:3, Alma 13:27, Alma 37:47.
- CORDE "deferido" (all 22 hits, run by the editor), by meaning:
  - postpone (= diferir): 2, both old. 1523 Cortes de Valladolid
    ("habiendo deferido por entonces su Magestad la visitación") and
    Sandoval, c. 1604-1618 ("lo había deferido, así por causa de las
    cosas de Italia").
  - legal "refer/entrust" (oath, judgement): 11 (1464-1964).
  - legal "devolve" (succession): 4 (Solórzano 1648).
  - confer/grant (command, jurisdiction): 2 (1813, 1898).
  - yield to someone's opinion (the modern DLE sense): 2 (1648, 1780).
  - unclear: 1 (1632 comedia).
  None of the 18th- to 20th-century hits means "postpone".
- CORDE "diferido" page 1 of 6: "postpone" is its normal meaning
  (1599-1614, 1654-58, Cortes 1538 and 1559), and in 16th-17th-century
  notarial documents it is also spelled for the legal "deferir"
  ("diferido a el juramento del cobrador"). The two verbs were confused
  both ways in the 16th and 17th centuries.
- Helamán 13:38 logged as an error with the CORDE note (log line 877,
  Errores row 1636). Editor: _cleaned "diferido".
- 1946 (editor): sobre estas planchas; las aguas; y la sordera de sus
  oídos; y no demoréis el día; y sé sobrio -- all "corregido".
