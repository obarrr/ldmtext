# Full manual language read of librodm.txt

Skill: `.claude/skills/language-read/SKILL.md`. Prep script:
`workspace/language_read_prep.py`. Started 2026-12-30 at the editor's
request, after the automated screening (`workspace/screen_report.md`).
Body text only, ~65,000 characters per batch (whole text ~1,357,000
characters, about 21 batches).

**Next batch starts at: see the last batch below**

## Batches

### Batch 1: 1 Nefi 1-13 (2026-12-30, 61,219 characters)

Read in full. Family instances without their own row (él por el: 1 Nefi
3:2, 4:7, 8:26, 10:19, 13:32; j por g: dirijió 2:4, dirijían 8:31) are
covered by the FAMILIA entries' global counts: not raised.

Candidates for the editor (both images checked):
- 1 Nefi 2:24 "si sucediere que tu posteridad se rebelaren contra mí,
  ellos serán un azote" -- 1886 "que ellos se rebelaren"; 1920 changed
  the subject and kept the plural verb. Proposed: "se rebelare".
- 1 Nefi 3:31 "entregue á Labán en nuestros manos" -- 1886 "nuestras
  manos". Proposed: "nuestras".
- For the editor's judgement: 1 Nefi 2:11 "murmuraban contra de su
  padre" (1886 the same; 2:12 has "murmuraban en contra de su padre").
- For the editor's judgement, recommended not to log: future
  subjunctive in a past frame, 1 Nefi 4:15 "á menos que tuvieren la ley"
  and 10:11 "después que hubieren matado al Mesías" (1886 the same).

TRANSCRIPTION SLIP found: 1 Nefi 10:2 "tenido, y también" -- the "y" is
in the print (and in Tesseract) but was missing from librodm.txt (Google
dropped it too). This exposed a blind spot in the October three-way OCR
check, which aligned only one-for-one words, so a missing or added word
was never flagged. New whole-book scan `workspace/word_gap_check.py`
(`workspace/word_gap/hits.tsv`): 51 hits, 41 of them footnote
superscript letters; 10 real words, all confirmed on the image and
restored in librodm.txt (backup workspace/librodm_backup_20261230b.txt;
viewer rebuilt): 1 Nefi 1:11 "tierra; y llegándose", 1 Nefi 10:2
"tenido, y también", 2 Nefi 1:31 "con la suya, y prosperarán", 2 Nefi
2:4 "hombre, / y la salvación", 2 Nefi 4:26 "dolor, y mi carne", Jacob
5:75 "sirvientes y díjoles", Mosíah 23:21 "el castigar / á su pueblo",
Mosíah 24:9 "conocia á Alma", Alma 1:12 "espada; y si tuviera", Alma
12:26 "frustrado, y la palabra". No word was found in the transcription
that is absent from both OCRs. librodm.txt now differs from
librodm_transcribed.txt in 12 lines (these 10 + the two "tambíen").

Rulings (editor, 2026-12-30): 2:11 "contra de" -> log, _cleaned "en
contra de" (CORDE: no hits for "murmuraban contra de" nor "murmuraban en
contra de", nor with infinitives); 2:24 and 3:31 -> log; future
subjunctive in 4:15 and 10:11 is fine (the past tense is of thinking
about future events) -- not logged. Logged with
`workspace/add_log_entries.py` (`workspace/lr/log_batch1.tsv`): log
lines 33, 35, 36; Errores rows 30, 32, 35; log 1,319 lines, Errores
2,281 rows (ranges to 2282); backups ..._20261230y.xlsx, errors in
1920_backup_20261230f.txt. Column P empty for the 3 rows.

**Next batch starts at: 1 Nefi 14**

### Batch 2: 1 Nefi 14-22 (2026-12-30, 61,736 characters)

1946 for batch 1 (editor): 1 Nefi 2:24 "se rebelare" -> P "corregido"
(row 32; backup ..._20261230z.xlsx).

Read in full. "Puesque" (108x, in permitted words) is house style; "vero"
(6x) a legitimate archaism; future subjunctives not raised (ruling).

Candidates for the editor (1920 and 1886 images checked):
- 1 Nefi 15:32 "tanto temporales como espirituales porque llegaría un día"
  -- no mark; 1886 "espirituales; porque". 1920 only.
- 1 Nefi 16:26 "la voz del Señor le dijo; Mira la esfera" -- semicolon
  before direct speech; 1886 the same.
- 1 Nefi 17:21 "He,aquí pues, que hemos sufrido" -- 1886 "Hé aquí pues,".
  1920 only.
- 1 Nefi 17:22 "se quejaban contra de nosotros" -- as 2:11 (logged);
  1886 the same.
- 1 Nefi 17:51 "¿porqué pues, no podrá enseñarme construir un barco?" --
  "enseñarme á construir"; 1886 the same.
- 1 Nefi 19:6 "Sinembargo no escribo nada" -- 1 time vs 62 "sin embargo";
  1886 words it differently. 1920 only.
- 1 Nefi 19:6 "á no ser que lo considero sagrado" and "no es que me
  quiero excusar" -- indicative where the subjunctive is needed
  ("considere", "quiera"); 1886 "nada que no considere sagrado", "No por
  esto quiero excusar". 1920 only (1920 rewrote the verse).
- 1 Nefi 22:2 "Y yo, Nefi, les conteste" -- 1886 "contesté". 1920 only.
- 1 Nefi 21:8 "en el día de salud os ayude" -- "ayudé" (Isaías 49:8);
  1886 the same.
- 1 Nefi 21:20 "Aun angosto es para mi este lugar" -- "mí"; 1886 the same.
- For judgement: 1 Nefi 18:24 "plantamos todas las semillas que habíamos
  traído de Jerusalem, sucedió que crecieron" (run-on; 1886 the same);
  1 Nefi 19:9 "Y el mundo acausa de su iniquidad, le juzgarán" (plural
  verb after "el mundo", agreement by sense; 1886 "no le estimará").

TRANSCRIPTION SLIPS (print has it, librodm.txt did not), restored
(backup workspace/librodm_backup_20261230c.txt; viewer rebuilt):
1 Nefi 20:20 "Decid: Redimió", 21:2 "espada aguda: cubrióme", 21:10
"les afligirá: porque", 22:1 "vinieron á mí"; found via the colon
pattern: Jacob 5:4 "dijo él: lo podaré", Alma 18:28 "le dijo Ammón:
¿Crees". Google's OCR drops colons and accents, and the transcription
followed it. `word_gap_check.py --punct` (marks both OCRs have, 28 hits,
mostly specks) does not catch these; Tesseract-only punctuation gaps
are 131 colons, 80 commas, 10 semicolons and others (many are footnote
superscripts misread as marks) -- NOT YET REVIEWED: proposed as a
separate pass. librodm.txt now differs from _transcribed in 18 lines.

Rulings (editor, 2026-12-30): log all except 18:24 (run-on) and 19:9
(el mundo). Logged 11 entries (19:6 as three: Sinembargo, lo considero,
me quiero excusar) with `workspace/lr/log_batch2.tsv`: log lines 63,
66-68, 73, 77-79, 85, 87, 88; Errores rows 87, 90, 96, 97, 103, 111-113,
125, 128, 129; log 1,330 lines, Errores 2,292 rows (ranges to 2293);
backups ..._20261230aa.xlsx, errors in 1920_backup_20261230g.txt.
Column P empty for these 11.

### Punctuation and accent review (2026-12-30, before batch 3)

Editor asked to review the Tesseract-only gaps first. New scripts:
`workspace/punct_gap_review.py` (footnote markers kept as placeholders,
so superscripts misread as marks drop out; 572 gaps ->
`workspace/word_gap/punct_tess.tsv`) and `workspace/accent_gap_check.py`
(accents on á/é/ó/ú that Tesseract reads and the transcription lacks;
í skipped, Tesseract misreads the plain i-dot; 100 hits ->
`workspace/word_gap/accent_tess.tsv`).
- Periods (368): none before a capital is a real sentence break (12 were
  checked: specks before names); the rest fall mid-phrase -- specks.
- Colons/semicolons/¿/¡ after a word (48 cropped + 6): 3 slips -- 2 Nefi 9:53
  (p.84) "les libraría de perecer; y en las futuras", 2 Nefi 27:23
  "un Dios de milagros: y manifestaré", Mosíah 7:21 "Porque ¿no se han
  cumplido"; the rest specks, end-of-line marks or superscripts.
- Commas (37 cropped): 2 slips -- 1 Nefi 1:4 "Pues, sucedió" (Google
  also reads it), Éther 13:15 "Y sucedió, que en el mismo año"; the rest
  specks. FOR THE EDITOR: Mosíah 11:12 (p.189) "tan elevada que,desde su
  cima" -- a thin slanted hairline, much lighter than the comma after
  "alta" in the same line: weak comma or speck? Editor ruled 2026-12-30: stray mark, not a comma -- text stays without it.
- Accents: 16 "El" -> "Él" (God, pronoun) slips, every one image-confirmed
  (pages 59-270: 2 Nefi 1:11, 2 Nefi 2:2, 2 Nefi 2:9, 2 Nefi 2:21, 2 Nefi 2:24, 2 Nefi 5:19, 2 Nefi 13:7, 2 Nefi 23:9, 2 Nefi 33:3, Jacob 1:7, Mosíah 4:20, Mosíah 14:10, Mosíah 15:10, Mosíah 27:21, Mosíah 27:30, Alma 11:40), and Alma 21:5 "¿Á qué
  has tú testificado?". The other accent hits are specks (grammar rules
  out the accented form). Not covered: í (mí, sí) -- left to the read.
All fixed in librodm.txt (backups workspace/librodm_backup_20261230d.txt
and _20261230e.txt; viewer rebuilt). librodm.txt now differs from
_transcribed in 40 lines.

## Batch 3 -- 2 Nefi 1-11 (read 2026-12-30)

Slip fixed: 2 Nefi 11:7 "no habría habido creación." -- the period
(printed on p.88 after "-ción") was lost at the page break (backup
workspace/librodm_backup_20261230f.txt; viewer rebuilt; librodm.txt vs
_transcribed now 41 lines). Not raised: "14.Y" (2:14), "42.Y" (9:42),
"4.Ahora" (Alma) print without the space -- typography, as printed;
4:9 "por lo tanto; no" (semicolon is printed); 4:23 "me ha dado saber"
(saber = knowledge); 5:6 "yo, salí" (stray comma, shared with 1886).
12 candidates presented. 1886 settles 5 (exclusive to 1920: 1:25 habeís,
2:10 "por Él Muy Santo", 2:24 "de Él que", 4:6 "sí fuereis", 8:4 "por
que"); the editor read 1946 for the other 7 (2026-12-31): 2:27 "se les
han dado", 4:5 "que si fuereis", 10:18 "sean como padre; por tanto, los
Gentiles" corrected; 6:9 "y que, después que se haya manifestado" (1946
adds only a comma -- dropped: the present subjunctive is acceptable, the
event is still future for Jacob), 9:7 "es necesario de que", 10:2 "se me
ha sido manifestado" kept; "tallar" -> 1946 "talados" in all five samples.
CORDE "tallar" research (editor's queries): see the new FAMILIA entry.
EDITOR'S PRINCIPLE (2026-12-31): where 1886, 1920 and 1946 agree, lean
towards keeping the reading in _cleaned unless there is a good reason.
Logged 2026-12-31 (backups ..._backup_20261231a/b):
- 6 single entries (workspace/lr/log_batch3.tsv): 1:25, 2:27, 4:5, 4:6,
  9:7, 10:18.
- New FAMILIA "tallar" por "talar" (log line 124, Familias row 30, 21
  Errores rows; 5 sampled rows P = corregido / talado(s)); script
  workspace/lr/add_batch3_families.py.
- Family instances with AMPLIACIÓN on the family line: 2:10 and 2:24 ("él"
  por "el"), 8:4 ("por que"), 10:2 (pasiva mixta, P = igual que 1920).
P: "no informa" (not consulted, 1886 gives the fix) for 1:25, 2:10, 2:24,
4:6, 8:4. Log 1,337 lines; Errores 2,323 rows (ranges to 2324).
2 Nefi 2:24 fix for _cleaned: "del que" (1886) or "de Aquel que" (1879
"him who"; modern "de aquel que") -- editor to choose in step (3).

## Batch 4 -- 2 Nefi 12-27 (read 2026-12-31)

Slip fixed: 2 Nefi 20:14 "ó abriera la boca, ó / piase" -- the print has
a lowercase "ó" at the line end; the transcription had "Ó" (backup
workspace/librodm_backup_20261231a.txt; viewer rebuilt; 42 lines now
differ from _transcribed). Not raised: 24:31 "Aulla" (1920 never marks
the hiatus: "reune" x3, "reunen", "Aullad", "prohibe" -- accent rule only
from 1952); 16:3 "se exclamaba al otro" (shared with 1886; odd but
intelligible); 26:23 "dígoos, Que" (capital opens the quoted statement,
shared). 16 candidates presented (7 settled by 1886, 9 shared).
1946 (editor, 2026-12-31): resplandor, ¿Qué más, mí mismo, para qué fin,
dirá: Traedme, leeré. -> corregido; "como si fuera de los muertos" ->
corregido (verb also changed); "desecho" and "dirás;" -> igual que 1920
(T: lean to keep). Logged all 16 (workspace/lr/log_batch4.tsv; backups
..._backup_20261231c): P "no informa" for the 7 settled by 1886. Log
1,353 lines; Errores 2,339 rows (ranges to 2340).

## Batch 5 -- 2 Nefi 28 - Jacob 6 (read 2026-12-31)

No transcription slips (all candidates confirmed on the image). Not
raised: 2 Nefi 28:12 "A causa" (capital preposition: 1920 has 10 "Á"
and 13 "A", unaccented capitals were common); 28:6 "preceptos, Si"
(capital as in 1886; "mi preceptos" already logged); Jacob 2:7
"lenguage" (FAMILIA -age); Jacob 5:77 "77 Y" (logged). 23 candidates
presented: 8 settled by 1886, 13 shared (1946 asked), 2 for the editor's
judgment ("reinos de los reyes"; "como" without accent in indirect
questions/exclamations).

1946 (editor, 2026-12-31): corregido -- Dios: ¡Oh necios!, ¡oh, cuánta
más, ¿cómo podríais, respecto a las, Y ahora, hermanos, guía (1946 "pues
que guía nuestras almas a Él;"), ¿no os, diciendo:, viña: Tomaré, mí
mismo x2, ¿Qué más, en ellas.; igual que 1920 -- "se les está preparado"
(28:23), "debe seguramente" (Jacob 6:1) (T: lean to keep). Logged 23
entries (workspace/lr/log_batch5.tsv; backups ..._backup_20261231d):
8 exclusive (P "no informa"), 2 Nefi 30:18 "demonstradas" now its own
row (P reescribe, from the 27:21 row), 13 shared items (15 entries).
P/Q/T filled by workspace/lr/fill_batch5_pq.py. Log 1,376 lines;
Errores 2,362 rows (ranges to 2363).
Editor's rulings (2026-12-31):
- Jacob 1:9, 1:11, 1:14 "según los reinos de los reyes" logged as 3 entries,
  lean-keep (1886 "réinos", 1946 "reinos"; modern "reinados"; English
  "reigns"); workspace/lr/log_batch5b.tsv.
- New FAMILIA "como" sin tilde en interrogativa indirecta (log line 125,
  Familias row 31, 33 Errores rows / 34 instances; script
  workspace/lr/add_como_family.py; survey workspace/lr/como_survey*.py).
  1946 mixed: 1 Nefi 15:14 "sepan cómo", Alma 7:12 "saber cómo"
  (corregido); Helamán 6:34 "vemos que", Mormón 3:3 "no comprendieron que
  fué el Señor quien" (reescribe); Éther 15:33 "vió como" (igual).
Backups ..._backup_20261231e (before the family) and f (before reinos).
Log 1,380 lines; Errores 2,398 rows (ranges to 2399); Familias 36 rows.
Seen for later: Mosíah 29:42 "fué nombrado cómo primer Juez" (spurious
accent; 1886 "como") -- not yet logged; raise when the read reaches it.

**Next batch starts at: Jacob 7** (done below)

## Batch 6 -- Jacob 7 - Mosíah 6 (read 2026-12-31)

No transcription slips. 20 candidates presented (7 settled by 1886, 9
shared, 4 for judgment). 1946 (editor): al pueblo, que se idearon,
¿Acaso, diciendo: Hijo mío, "si delinquís, y vais" (reescribe), "así
que, grande será" (comma), para que quienquiera, cuánto más justa, "que
esto te sea una señal" (reescribe), dentro de los muros, y lo guardará
-> corrected; "sobre el mismo Ser", "evitaron de que", "de que él
tomara" -> igual que 1920 (T: lean to keep).
Editor's leanings for _cleaned (not final; rules and guidelines to be
discussed when the review ends): take only simple spelling/grammar
corrections from 1946, never its radical rewordings; with continuity
1886-1920-1946, keep unless glaring (the book is the 1920 edition).
Logged (backups ..._backup_20261231g): Jacob 7:17 "se había reunida" as
an instance of FAMILIA participio concordado (AMPLIACIÓN on log line
112; missed by its grep because of the line break); 20 single entries
(workspace/lr/log_batch6.tsv; P/Q/T by workspace/lr/fill_batch6_pq.py).
Not raised: "mutualmente" (3x vs "mutuamente" 9x), Mosíah 1:13
"vendría", 2:23-24 "en primer lugar; Él", 4:13/5:2 "sino que" + inf.,
2:41 "acordáos", 5:15 "inmobles", rapidamente/dirijió (families).
Seen for later: Alma "esto fue hecho" (unaccented "fue", librodm line
12671); two more "dentro" without "de" ("dentro los muros del templo",
librodm line 8758; "hasta dentro el país", line 13846); "dependían sobre
su" (line 8669). Log 1,400 lines; Errores 2,419 rows (ranges to 2420).

**Next batch starts at: Mosíah 7** (done below)

## Batch 7 -- Mosíah 7-18 (read 2026-12-31)

Slip fixed: Mosíah 7:33 "si hiciereis esto, Él entonces" -- the print has
the accent (Google OCR and the transcription had "El"; zoom and
measure_accent_mark.py: mark merged with the É, same shape as "Él," on
the line above; 1886 "Él"). Backup workspace/librodm_backup_20261231b.txt;
viewer rebuilt; librodm.txt now differs from _transcribed in 43 lines.
Logged (backups ..._backup_20261231h before the family, i before the
singles):
- New FAMILIA "de que" sobrante (dequeísmo), log line 126, Familias row
  32, 24 rows (survey of all 298 "de que": workspace/lr/deque_survey.py;
  script workspace/lr/add_deque_family.py). The single entries 2 Nefi
  9:7, Jarom 1:12, Mosíah 6:1 were removed from the log and became family
  rows (P "igual que 1920" kept). 1946 samples to ask: Mosíah 13:34,
  Alma 30:22, 37:34, 53:15, III Nefi 15:23.
- Mosíah 17:2 "para que no estuviere" added to FAMILIA "para que" +
  futuro de subjuntivo (AMPLIACIÓN; 1946 "estuviera", corregido).
- 16 single entries (workspace/lr/log_batch7.tsv; P/Q by
  workspace/lr/fill_batch7_pq.py): 4 exclusive (7:18 "O vosotros", 8:12
  "¿Sabes tú alguien", 9:19 "yo, mismo", 18:7 "en buen número"; P no
  informa); 12 shared with 1946 readings (9 corrected; 7:24 "ved a
  cuantos", 8:14 "se le es mandado", 10:11 "confiaban en" = reescribe).
Not raised: 7:10-11 "la causa porque", 7:21 anacoluthon, 9:14 "décimo
tercio", véis/déis/Enseñádles (period accents), 12:29 "porqué" (house
form), 18:33 "á que se rebelare", 18:14 "ambos Alma y Helam".
Seen for later: 13:9 "poco importa á donde me vaya" (indirect "adónde",
like III Nefi 11:3); III Nefi 15:2 "acerca de que quiso decir" (indirect
"qué"). Log 1,414 lines; Errores 2,457 rows (ranges to 2458); Familias 37.
Then (backup ..._backup_20261231j; workspace/lr/join_alma10_28.py): the
log entry Alma 10:28 (split over lines 521-523) joined into one line,
column O / Familias A shifted -2 after it -- the U-vs-log check is now
fully clean (log 1,412 lines). 1946 samples for the "de que" family
(editor): Mosíah 13:34 "ellos que el mismo", Alma 30:22 "que no habrá
Cristo" (corregido); Alma 37:34 "Enséñalos a no cansarse nunca", III
Nefi 15:23 "no me comprendieron cuando dije que" (reescribe); Alma 53:15
"temía de que" (igual) -> Familias E "mixto".

**Next batch starts at: Mosíah 19** (done below)

## Batch 8 -- Mosíah 19-29 (read 2026-12-31)

Slip fixed: Mosíah 29:14 "toda clase de iniquidad ." -> "iniquidad." (no
space in the print; Google and Tesseract agree; the only spaced period in
librodm.txt). Backup workspace/librodm_backup_20261231c.txt; viewer
rebuilt; librodm.txt now differs from _transcribed in 44 lines.
Logged (backup ..._backup_20261231k; workspace/lr/log_batch8.tsv built by
workspace/lr/make_log_batch8.py; P/Q/T by workspace/lr/fill_batch8_pq.py),
22 single entries, all at the editor's instruction ("add what you will";
decisions after all the evidence is in):
- 7 exclusive to 1920 (P no informa): 19:29 "dos años, los Lamanitas"
  (missing "y"), 22:15 "se habían ido", 23:30 "diás", 27:18 "grande fué,
  su asombro", 29:12 verse ends in comma, 29:13 "si pudieres tener"
  (1886 "sí, si pudiereis"), 29:42 "nombrado cómo" (mentioned in the
  "como" family entry).
- 15 shared with 1886, 1946 read by the editor: corregido 20:3 "atrevían
  a volver", 19:22 "les habían concedido poseer", 21:19 "ciudad", 25:8
  "qué pensar", 26:13 "qué era", 26:23 "al que crea hasta el fin", 27:13
  "y nada la tumbará", 27:14 "dijo: He aquí", 29:7 "las vías";
  reescribe 19:15 "bajo las condiciones de entregar", 29:5 "la causa que
  sois llamados a considerar: porque deseáis"; igual que 1920 (T =
  lean-keep comment) 22:4 "hallado ser", 23:13 "hecho libres", 26:31 "el
  mismo", 29:29 "juzguen los jueces superiores".
Not raised: 22:1 "liberatar" and 22:11 "dirijeron" (already covered),
24:8 "sus hijos de ellos", 24:14 "podéis sentirlas", 29:46 "trigésimo
tercio", 20:26, 21:6, 21:21, 22:16 (acceptable), 21:31 "á donde se habían
huido" (indirect "á donde", for later), 29:24/29:32 future subjunctive.
Log 1,434 lines; Errores 2,479 rows (ranges to 2480); Familias 37.

**Next batch starts at: Alma 1** (done below)

## Batch 9 -- Alma 1-9 (read 2026-12-31)

No transcription slips (all candidates confirmed on the image; Alma 1:26
"todos eran y como" is in the print -- 1886 "eran iguales, y").
Logged (backup ..._backup_20261231l):
- FAMILIA "como" sin tilde, AMPLIACIÓN (workspace/lr/add_batch9_family.py):
  Mosíah 22:1 (missed in batch 8; 1946 "como podría libertarse", igual),
  Alma 8:17 "estudian ahora como destruir" and 9:8 "como habéis
  olvidado" (1946 "cómo", corregido) -- 37 cases in 36 verses.
- 18 single entries (workspace/lr/log_batch9.tsv, built by
  make_log_batch9.py; P/Q/T by fill_batch9_pq.py): exclusive 1:26
  "iguales" dropped, 8:29 verse ends in comma (P no informa); shared,
  1946 read by the editor: corregido 2:5, 4:10 ("palo de tropiezo"),
  4:16 "ponerlas en vigor", 5:10, 5:17 (1946 "O ¿imagináis" -- the error
  is "Os" for the conjunction "O", Englished "Or do ye imagine"), 5:27,
  5:59, 9:23-24 "transgrediere(is)"; reescribe 1:17 "si se supiera", 3:11
  "quisieron creer"; igual que 1920 (T lean-keep) 1:32 "se puso en
  fuerza", 5:18 "recordando de haber", 6:6 "se les había mandado", 7:6
  "pero que adoréis". 9:8 "que pronto" (exclamative "qué"): 1946 "sí,
  qué pronto habéis olvidado", corregido (backup ..._backup_20261231m).
CORDE (editor): "zoquete de tropiezo" and "palo de tropiezo" 0 hits;
"piedra de tropiezo" is the established form (Reina-Valera 1909 etc.).
Not raised: the "él que / él de" cases (3:17, 5:36, 7:5, 7:21, 8:18,
9:21; covered by the "él" family, 156 instances), 1:20 "orgullecían",
4:10 "minorar", "huirse", 8:14 "le apareció", 9:9 "acordáis que", 7:17
"la razón porque", 2:28 "ambos", 2:37 "consistía de".
Log 1,452 lines; Errores 2,500 rows (ranges to 2501); Familias 37.

**Next batch starts at: Alma 10** (done below)

## Batch 10 -- Alma 10-18 (read 2026-12-31)

Slips fixed (backup workspace/librodm_backup_20261231d.txt; viewer
rebuilt): Alma 14:5 "esto fue hecho" -> "fué" (the print has the accent);
Alma 17:10 "diciéndoles Consoláos" -> "diciéndoles: Consoláos" (dropped
colon). Also 8 verses that ran on at the end of the previous line instead
of starting their own (the print starts each on a new line): Omni 1:14,
Palabras de Mormón 1:6, Mosíah 2:26, Alma 16:7, 17:25, 25:14, 34:6, 37:38
-- split at the verse number, no word changed (a whole-body search found
only these 8). librodm.txt now differs from _transcribed in 54 lines
(counted on the _transcribed side: 44 + 2 + 8).
Logged (backup ..._backup_20261231n):
- Family instances (workspace/lr/add_batch10_family.py): participio
  concordado Alma 14:28 "se había derribada" (exclusive; 12 cases);
  pasiva mixta Alma 11:1 "se les eran traídos" (1946 corrige) and 16:16
  "se les debía ser enseñada" (1946 igual); "de que" sobrante Alma 12:20
  "y de que el alma" (1946 igual; 25 cases).
- 9 single entries (workspace/lr/log_batch10.tsv; P/Q/T by
  fill_batch10_pq.py): exclusive 14:6 "atormentado", 18:35 "more" (P no
  informa); shared: corregido 10:13 (1946 "testimonio contra ellos"),
  12:6 "sujetárselo", 15:3 "así", 18:14 "qué decirle", 18:40 "creyó.";
  reescribe 10:12 ("de las cosas que fueron acusados"); igual que 1920
  14:22 "les privaron la comida" (T lean-keep).
Not raised: "él que / él de" (family), 10:11 "mis mujeres", 11:25 "vero
Dios", 13:18 "bajo de su padre", 14:15 "de tu fe", 16:6 "te entregará",
17:2 "le apareció", 17:16 "la causa porque", 18:5 "Sin embargo de que".
Log 1,461 lines; Errores 2,513 rows (ranges to 2514); Familias 37.

**Next batch starts at: Alma 19** (done below)

## Batch 11 -- Alma 19-28 (read 2026-12-31)

Slip fixed: Alma 27:23 "del horror que ellas tienen" -> "ellos" (the
print has "ellos"). Backup workspace/librodm_backup_20261231e.txt; viewer
rebuilt; librodm.txt now differs from _transcribed in 55 lines.
Logged (backup ..._backup_20261231o):
- Family instances (workspace/lr/add_batch11_family.py): "todas los"
  Alma 24:1 (listed in the family entry but with no workbook row until
  now; image and 1886 "todos" confirmed); participio concordado Alma
  25:15 "se había enteramente cumplida" (exclusive; 13 cases); "como"
  sin tilde Alma 22:12 "como creó" (1946 igual; 38 cases).
- 16 single entries (workspace/lr/log_batch11.tsv; P/Q/T by
  fill_batch11_pq.py): exclusive 22:1 (verse number "1." missing -- the
  only chapter that opens without it; the editor sees no bold, the type
  looks like the running text; 1946 "Ahora, como"), 22:13 "poniéndole,
  por delante" (1946 corrected), 27:5 "y huir" (1886 "huyámonos");
  shared: corregido 19:3, 19:24 "cuál ... qué", 20:12 "porqué", 22:30
  "dentro del país", 25:16 "confiando en", 26:17 "¿Quién hubiera", 27:4
  "como si fuesen", 27:9 "Es contra la ley", 28:13 "urdido"; reescribe
  26:20 "me dejaría", 28:11 "consumiéndose"; igual que 1920 (T lean-keep)
  22:3 "no haya venido él", 26:11 "rebozando".
Not raised: "él que / él de" (family), 20:11 "adonde él iba" (indirect
"á donde", for later), 22:19 "mandó ... de prenderles", 24:6 "ningunas
preparaciones", 26:23 "¿os recordáis", 26:26/28 "sino que" + noun, 26:34
"consentirían de", 27:3 "rehusó de", 27:12 "salte", 25:1 final comma.
Log 1,477 lines; Errores 2,532 rows (ranges to 2533); Familias 37.
Then (backup ..._backup_20261231p): Alma 26:11 "rebozando" -- CORDE
(editor): "rebozando de" 1 hit (González Prada, Peru, 1902, meaning
"overflowing") vs "rebosando de" 60 (1786-1932); the book uses the verb 4
times with this sense, 3 with "s". Note added to the log entry; column T
now records the editor's criterion: make the spelling uniform with the
most common and correct form ("rebosando") in _cleaned, even though 1886
and 1946 agree with 1920.

**Next batch starts at: Alma 29** (done below)

## Batch 12 -- Alma 29-36 (read 2026-12-31)

Slip fixed: Alma 30:53 "porque me[2421]apareció" -> "me [2421]apareció"
(the marker was glued to "me"; the print has "me ᶜapare-"; the only
glued marker in the file). Backup workspace/librodm_backup_20261231f.txt;
viewer rebuilt; librodm.txt now differs from _transcribed in 56 lines.
Logged (backup ..._backup_20261231q):
- 26 single entries (workspace/lr/log_batch12.tsv; P/Q/T by
  fill_batch12_pq.py). Exclusive (P "no informa"): verse number without
  a space after the period, found by a whole-file sweep at the editor's
  request -- 2 Nefi 2:14 "14.Y", 2 Nefi 9:42 "42.Y", Alma 32:4
  "4.Ahora"; Alma 30:51 "ahora; ¿aun", 31:16 "los puerilidades", 31:26
  "Y él, levantó", 32:29 "fe. Dígoos", 32:30 "brota y y" (doubled across
  the line break), 33:4 "dijo él. Tú", 33:8 "oígas", 34:15 "justica",
  34:40 "exhortaros que". Shared, 1946 corregido: 29:9 "de mí mismo",
  30:26 "decís que", 30:49 "tú serás", 31:29 "Tú les has dado", 32:3
  "permitido entrar", 32:28 "Señor", 33:14 "dudar del Hijo", 33:23
  "podréis hacer", 34:10 "que haya"; reescribe 31:26 "exclamó
  diciendo:"; igual que 1920 (T lean-keep) 31:12 "llegado en", 31:28
  "perezcan", 34:5 "es, que si"; 34:4 "hasta á tanto que": reescribe,
  1946 "Sí, hasta tener suficiente fe para plantar" (editor's answer
  after the batch; backup ..._backup_20261231r).
- New FAMILIA "quisiera/desearía que" + futuro de subjuntivo
  (workspace/lr/add_quisiera_family.py; survey quisiera_survey.py): 20
  verses, 26 forms vs 28 verses with the imperfect; all shared with 1886
  except Mosíah 1:3 (1886 "recordárais"). Master log line 128; Familias
  row 33, column D samples 1 Nefi 7:1, Mosíah 1:10, Alma 12:5, Alma
  39:9, III Nefi 13:1; 1946 to ask.
Editor's choice not to log: 32:27 "una poca de fe", 32:9 "tu hermano".
Left out of the family (not logged): 29:2 "que se arrepintieren",
30:7 "que hubiere alguna ley", 36:15 "si pudiere verme".
Not raised: "él que / él de" (family), "puesque", 30:12 "no debía de
haber", 30:45 "testificándole de que", 31:17 "á fin que", 31:23 "hasta
que no", 32:23 "sino que" + noun, 30:53 "reclama".
Log 1,504 lines; Errores 2,578 rows (ranges to 2579); Familias 38.

**Next batch starts at: Alma 37** (done below)

## Batch 13 -- Alma 37-45 (read 2026-12-31)

No transcription slips (every candidate confirmed in the print);
librodm.txt still differs from _transcribed in 56 lines.
Zelo family (backups ..._backup_20261231s and t; scripts
workspace/lr/add_zelo_family.py, zelo_corde.py): at the editor's request
one family now lists every use of the word -- 10 in the book, 9 "zelo-"
(90 %) and 1 "celo-" (Mosíah 11:22 "celoso", listed as the reference
form, no row). Four missing instances got rows: Mosíah 13:13, Alma
27:27, 27:30, 37:20; 1946 corrects all four (so "c" in all nine).
CORDE (editor): "zeloso" 410 / "celoso" 2542; "Dios zeloso" 4 hits, all
1508-1625; "Dios celoso" 13, 8 from Reina-Valera 1909. 1886 = 1920 but
1946 differs, so the editor's provisional rule points to "celo-" in
_cleaned; the editor will decide in step (3) ("likely to side with"
uniform "celo-"); modern version "celo-" either way.
Logged (backup ..._backup_20261231u):
- 19 single entries (workspace/lr/log_batch13.tsv; P/Q/T by
  fill_batch13_pq.py). Exclusive: 40:26 "véanse" (1886 "vense").
  Shared, 1946 corregido: 37:16 "te las puede quitar", 37:47 "sí, cuida",
  38:11 "no procures", 39:11 "tras esas", 40:10 "cuántas", 41:2 "sea
  restaurada" 2x, 41:9 "arriesgues con ofender" (another preposition),
  42:29 "que seas llevado", 43:4 "les habían caído encima", 43:28
  "cuándo vendrían", 43:30 "qué rumbo", 44:5 "que nos une", 44:8
  "permítenos"; reescribe 41:7 "serán redimidos ... serán librados",
  42:17 "si no hubiese pecado" (1920 "excepto que no"), 42:21 "¿qué
  podría hacer la justicia, ni siquiera la misericordia?"; igual que 1920
  (T lean-keep) 39:7 "si esto no fuere", 44:21 "ambos los".
- Family instances (workspace/lr/add_batch13_family.py): quién Alma
  42:19 (exclusive; 1886 "quien"); "para que" 40:21 "y fueren llevados";
  "de que" 41:3 (1946 corrects); -mente 44:18 "rapidamente" (counted in
  the family but without a row until now).
Not raised: "no fuere que" (37:27, 39:12, 43:25 -- excluded by the
"para que" family as a fixed phrase), indirect "adonde/á donde" (43:22,
43:23, for later), "huirse", "vero", "á menos que no", 45:10 "veo como"
(= "que").
Log 1,523 lines; Errores 2,605 rows (ranges to 2606); Familias 38.

**Next batch starts at: Alma 46** (done below)

## Batch 14 -- Alma 46-53 (read 2026-12-31, logged 2027-01-01)

No transcription slips (every candidate confirmed in the print);
librodm.txt still differs from _transcribed in 56 lines.
Logged (backup ..._backup_20270101a):
- 20 single entries (workspace/lr/log_batch14.tsv; P/Q/T by
  fill_batch14_pq.py). Exclusive: 46:21 "haciendo tiras, de" (1946
  "haciendo tiras de"), 49:4 verse number "4" without its period, 50:25
  "respeto del país" (1886 words it differently). Shared, 1946 corregido:
  46:18 "no lo merezcamos", 47:13 "se los entregaría", 49:10 "hubiese
  bajado", 49:19 "intentaran ascender", 50:5 "intentara aproximarse",
  51:31 "hizo que consiguieran", 52:10 "que defendiera, y que procurara",
  52:13 "y que tomasen", 52:22 "hizo que Teáncum tomara", 52:31 "antes
  que se hubiesen retirado", 53:7 "no intentó dar"; reescribe 46:1 "se
  reunían en contra de", 49:14 "hasta quedarse fuerte", 52:34 "se
  determinaba a matarlos y abrir brecha"; igual que 1920 (T lean-keep)
  46:12 "una asta" (CORDE, editor: widely attested 1256-1887, e.g. Larra
  1834, Rabasa 1887 -- more a period variant than an error), 52:18
  "llegó ... en el país", 53:16 "se reunieron á todos".
- Family instances (workspace/lr/add_batch14_family.py): "aún" 46:7
  (exclusive; 1886 "aun"); -mente 49:7 "facilmente"; "hé aquí" 52:1 --
  a seventh case the family had missed (now 7 vs 1359 "he aquí").
Not raised: 46:26 "lenguage" (the -age family counts all 11 without
rows), "huirse", "no fuere que", "vigésimo-primo/-tercio", indirect
"adonde" 48:16.
Log 1,543 lines; Errores 2,628 rows (ranges to 2629); Familias 38.

**Next batch starts at: Alma 54** (done below)

## Batch 15 -- Alma 54-61 (2027-01-01)
Range: Alma 54 .. Alma 61 (8 chapters, 56,969 chars). No transcription slips.
- New FAMILIA "intentar á" + infinitivo (workspace/lr/add_intentar_family.py;
  log line 129): 9 uses in 8 verses -- Alma 49:19, 50:5, 52:34 (the batch-14
  singles, absorbed with their 1946 answers: corregido, corregido,
  reescribe), 54:13 (2x), 55:29, 55:30, Helamán 15:2, Éther 13:22; all
  shared with 1886. Without "á": 2 Nefi 1:24, Alma 49:20, Helamán 5:29,
  Éther 15:28; with "de": Helamán 5:32 (check in its batch). CORDE
  (editor): 1548 "se intentaron á huir", c1550 Santa Cruz "intentaron á
  entrar", 1811 Alvarado "intentar á querer meteros" (1654/1767 "intentar
  á Barcelona/esta Capital" are another construction). Editor: few
  "intentar" + infinitive hits in CORDE overall, so the low count may be
  significant. Step (3): translators' 19th-century usage vs modern. 1946
  corregido for 54:13 "intentado destruirnos ... intentáis destruirnos",
  55:29 "intentaron rodearlos", 55:30 "intentaron hacer beber" (Helamán/Éther later).
- 9 singles (workspace/lr/make_log_batch15.py, fill_batch15_pq.py), all
  shared with 1886: 1946 corregido 56:50 "no hubiera vuelto", 56:55
  "hubieran muerto", 56:56 "se habían batido", 58:8 "cayese", 60:16 "si
  no fuese por estos Realistas"; igual que 1920 (T lean-keep) 56:12 "si es
  que no los hayan muerto" (keeps the subjunctive), 56:43 "si se hayan
  detenido", 61:7 "desafiados" (English "awed"); 56:39 "cayeren":
  corregido "hijitos cayesen en sus manos".
- Family instance: -mente 58:15 "facilmente" (add_batch15_family.py).
Not logged: 61:5 "refugiado al país" (CORDE, editor: "refugiado al
Cuzco" 1784, "al Cuervo" 1849, "al templo" 1734, "al puerto" c1790);
"á menos que no", "no fuere que" 58:9, 58:3 "hasta que recibiéremos",
58:14 doubled "que", tú/vosotros mixing in the letters.
Log 1,550 lines; Errores 2,643 rows (ranges to 2644); Familias 39.

**Next batch starts at: Alma 62** (done below)

## Batch 16 -- Alma 62 - Helamán 7 (2027-01-01)
Range: Alma 62 .. Helamán 7 (9 chapters, 64,313 chars). No transcription slips.
- 13 singles (workspace/lr/make_log_batch16.py, fill_batch16_pq.py):
  exclusive to 1920 (1946, editor: 62:14 "resueltos a arrojar a los" and
  1:0 "de Los Lamanitas" corregido; 5:2 "Siendo que, como sus leyes" and
  7:21 "a todas clases de iniquidades" igual que 1920): Alma 62:14 "resueltos de arrojar"
  (1886 "á"), Helamán 1:0 "de os Lamanitas", 5:2 "Siendo que como" (1886
  "Y como"), 7:21 "á todas clases de iniquidades" (1886 "toda clase").
  Shared, 1946 corregido: Alma 62:25 "cerca de las playas de la mar",
  Helamán 1:7 "empezar a atraerse al pueblo", 2:11 "Gadianton apercibió
  que", 3:7 "no había más que escasa", 4:11 "que profesaban pertenecer
  a la Iglesia de Dios", 5:23 "como si estuviesen". Shared, igual que
  1920 (T lean-keep): 2:3 "asecho", 6:2 "que se les había dado", 7:7
  "¡Oh, que no hubiese vivido yo en los días" (literally wishes he had
  NOT lived then; v. 8 says the opposite).
- Family rows (add_batch16_family.py): "como" Alma 62:50, Helamán 2:13,
  4:24, 7:16; "él" rows for Helamán 3:3, 6:8, 6:9, 6:10 (2x), 6:28, 6:29
  (already in the entry's list; 1886 "el"); "intentar á" + Helamán 5:32
  "no intentéis más de matar" (the "de" variant, editor's ruling; 1946
  "no intentéis más matar a mis siervos").
Not raised: "inmobles" 5:34, "renunciaron su proyecto" 4:19, "sobre
manera" 3:25, "á menos que (no)", "fueren cuales fuesen" 6:21, 6:31
"había obtenido" (1886 "ha").
Log 1,563 lines; Errores 2,667 rows (ranges to 2668); Familias 39.

**Next batch starts at: Helamán 8** (done below)

## Batch 17 -- Helamán 8 - III Nefi 1 (2027-01-01)
Range: Helamán 8 .. III Nefi 1 (10 chapters, 62,619 chars). No transcription
slips. Helamán 8:2 "2." was changed to "2:" from a 4x zoom and reverted
at the editor's ruling: the upper dot is a speck (Google OCR and 1886
"2."). Editor's method: zoom 2-3x and compare with known typeset dots.
- 14 singles (workspace/lr/make_log_batch17.py, fill_batch17_pq.py):
  exclusive to 1920 (P no informa): 13:24 "desecháis, á los profetas",
  14:2 "les dijo. He aquí" (1886 colon), 16:1 "no se negaron, deseando
  ser bautizados al Señor" (1886 "no los negaron ... para el Señor").
  Shared, 1946 corregido: 8:5 (question closed with a period; 1946
  drops the "¿"), 9:30 "no sabrá qué", 10:7 "sea sellado ... sea
  soltado", 13:19 "si no es un hombre", 14:3 "como si fuese de día",
  III Nefi 1:3 "supiera adónde", 1:25 "que se cumpliera ... que se
  cumpliese"; reescribe 11:4 "oh Señor, permite que venga una hambre",
  14:29 "y que quienquiera que no crea, sobre él viene un justo
  castigo"; igual que 1920 (T lean-keep) 11:24 "habiéndose tomado el
  nombre", 13:6 "se le espera".
- Family rows (add_batch17_family.py): "como" 8:2 (1946 "y le oís
  vilipendiar a este pueblo", reescribe), 8:11 (1946 "como", igual);
  "él" 8:16, 8:18, 8:27 (1946 "el que"), 11:21, 13:18, 14:4, 14:8, 14:30
  (2x), 16:10, 16:21; -mente 11:37 (1946 "así rápidamente").
Not raised: "ahullar", "es muerto" 9:2, "respectivamente á" 8:13,
"esforzándose ... á traer" 15:6, "impedirles que no creyeran" III Nefi
1:22, "no fuere que ... pecaren" 15:9, "vero" 15:13.
Log 1,577 lines; Errores 2,694 rows (ranges to 2695); Familias 39.

**Next batch starts at: III Nefi 2** (done below)

Column U refresh (2027-01-01, editor's OK): 211 Errores rows in 11
families held an earlier text of their family line in column U, and 3
Familias J cells likewise; all set to the current log line (backup
..._backup_20270101k; no other cell changed). Still open: 51 rows of
the "haber" family (log line 108) have column U empty (pre-existing).

## Batch 18 -- III Nefi 2 - 12 (2027-01-01)
Range: III Nefi 2 .. III Nefi 12 (11 chapters, 62,875 chars). No
transcription slips. Verse numbers without a period at 5:18, 6:9, 9:11
confirmed at 2.5x (already logged), as were "podermos", "ásí",
"vientiocho".
- 9 singles (workspace/lr/make_log_batch18.py, fill_batch18_pq.py), all
  with the editor's 1946 readings, P corregido: 3:5 "en lo que creáis
  ser justo" (exclusive to 1920: 1886 "lo que vosotros suponeis que es";
  1946 "que creéis ser justo", confirmed), 4:19 "por su sostén, excepto que fuere carne" (1946 "para su
  sostén, excepto que fuese"), 5:5 "todos los que se les encontraron"
  (1946 "a todos los que encontraron"), 6:5 "impidiera de prosperar",
  6:30 "á fin de que ... fuere" (1946 "fuese"), 7:5 "sin que se hubiese"
  (1946 "hubiese"), 11:35 "Él le visitará" (1946 "los"), 12:1 "si creéis
  ... y os bautizaréis" (1946 "si creyeres ... y os bautizareis"), 12:31
  "que la dé" (1946 "le dé"). All but 3:5 shared with 1886.
- Family rows (add_batch18_family.py): "él" III Nefi 2:15, 11:8, 11:40,
  12:22 (already listed; 1886 "el", exclusive; 1946 "el" in all four);
  -mente 6:20 (1946 "intrépidamente") and 6:23 "testificado
  intrepidamente" (missed in the first list; 1946 "intrépidamente").
Follow-up (editor): 5:5 and 12:1 P changed to "reescribe"; the 51 empty
U cells of the "haber" family filled with its log line; column I filled
for 8 footnote/"otro" rows whose correct form the log states (rows 512,
1642, 1742, 1776, 2526, 2527, 2661, 2663); 20 rows about missing or
duplicated notes keep I empty (backup ..._backup_20270101m).
Not raised: "á penas" 7:8, "Lástima me dá" 3:3, "y ni había caza" 4:2,
4:16 "si les envolvieran ... pudieran", 7:12 "hasta tanto que fueren"
(looking ahead), 6:22/6:24 "excepto que ... fuere/tuviere" (law stated
generally), "retaliar".
Log 1,586 lines; Errores 2,709 rows (ranges to 2710); Familias 39.

**Next batch starts at: III Nefi 13** (done below)

## Batch 19 -- III Nefi 13 - 27 (2027-01-01)
Range: III Nefi 13 .. III Nefi 27 (15 chapters, 64,480 chars). No
transcription slips.
- 12 singles (workspace/lr/make_log_batch19.py, fill_batch19_pq.py):
  exclusive to 1920 (P no informa): 20:1 "mandó entonces, á la
  multitud" (comma; Google reads it; 2.5x beside "sucedió,"). Shared,
  with the editor's 1946 readings: corregido 13:22-23 "si vuestro ojo
  fuese ... estará" (1946 "fuere"), 15:18 "fuí mandado de no decirles"
  (1946 "fuí mandado del Padre no decirles más"), 24:18 "y él que no le
  sirva" (1946 "y el que no lo sirve"), 26:16 "permitido de escribirlas"
  (1946 "sido permitido escribirlas"); reescribe 17:15 "dan testimonio la
  multitud que le oyeron" (1946 "y la multitud que le oyó, dió
  testimonio"), 26:13 "y se les dió" (1946 "y lo dió a ellos"), 26:18
  "no es permitido de escribir" (1946 "no es lícito escribir"), 27:23
  "aquéllas que fueran prohibidas" (1946 "las que son prohibidas"),
  27:31 "quisiera que lo supierais que" (1946 "quisiera que entendieses;
  porque quiero decir ..."); igual que 1920 (T lean-keep) 13:18 "sino que
  á vuestro Padre", 18:37 "el poder de dar al Espíritu Santo".
- Family rows (add_batch19_family.py): "él" 14:8, 14:21, 18:7, 24:18
  (2x; 1946 "y el que no lo sirve"), 25:6, 26:5, 27:11, 27:17, 27:29
  (already listed; 1886 "el", exclusive).
Not raised: "puesque" (87x, house style), "á parte" 24:17, "sentarse
há" 24:3, accented demonstratives, 18:10 "testifica al Padre, de que",
15:23 "excepto que fuere" (looking ahead), anacolutha from the English
(19:4, 20:19).
Log 1,598 lines; Errores 2,730 rows (ranges to 2731); Familias 39.

**Next batch starts at: III Nefi 28**
