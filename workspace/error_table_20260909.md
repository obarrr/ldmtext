# 1920 error table — transcribed vs. cleaned

Companion to `errors in 1920.txt`. Purpose: a structured, sortable record of every
1920 deviation, to drive the eventual **`librodm_cleaned.txt`** pass.
`errors in 1920.txt` stays the authoritative per-error narrative; this table is the
planning/tracking layer.

## Two-version plan
- **`librodm_transcribed.txt`** = faithful to the 1920 image, nothing regularized. FROZEN 2026-12-30 as a byte-for-byte copy of `librodm.txt` (with `librodm_foot_transcribed.txt` for the Block 1 notes); never edited, see CLAUDE.md Current Progress.
- **`librodm_cleaned.txt`** = later — apply the `_cleaned action` column below, decided line-by-line.

## Editor philosophy (2026-09-09)
- Goal: give the modern reader **the 1920 reader's experience** as much as possible.
- **Fix** what a reader of the 1880s–1920s would themselves have taken issue with.
- If a form was **normal for the period AND still understandable today** → *inclined to keep*;
  final call is made line-by-line when building `_cleaned`.
- **Biblical/scriptural register runs a century or more behind standard usage.** A form
  documented in a period dictionary — even one ~100+ years *before* the 1886/1920 editions
  (e.g. Terreros 1786) — is appropriate in a Bible-style translation and is **not** an error,
  even if the modern DLE has since dropped it. Weigh dictionary date generously here.
- Research bar before deciding: **RAE DLE + RAE historical dictionaries (Tesoro/Autoridades/
  Terreros) + Reina-Valera + Quijote + general web/Bello-orthography**.
  - Found as a **listed RAE form** (current DLE, even `desus.`, OR a historical dictionary in
    the relevant sense) → not an error; keep it in the log only as a "documented archaism,
    editor's line-by-line call" note (not framed as a defect), or remove it if it's a current
    DLE lemma like `dispertar`.
  - **Zero attestation anywhere** (no dictionary, no corpus) → log it; strong case to normalize in `_cleaned`.
  - Attested historically but not RAE-listed and not in the corpora, AND the edition
    contradicts its own dominant usage → log as "period spelling, non-standard", `_cleaned` =
    normalize to the edition's majority / modern form.

## Where to look when building `_cleaned` (added 2026-10-03)
Every place a decision about a 1920 deviation has been recorded. Check all of them, since
no single file holds everything:

1. **`errors in 1920.txt`** — the authoritative list of logged errors (one entry per error, or
   per pattern for the `FAMILIA` entries near the top). Many entries already state the
   `_cleaned` action ("-> _cleaned: …"), several marked as editor decisions.
2. **`workspace/proofread-1920.md`** — the chapter-by-chapter manual proofread log. Besides
   the errors it logged, it records items checked and deliberately NOT logged (with reasons;
   e.g. legitimate archaisms, shared constructions judged grammatical) and the editor's
   rulings (marked "RESOLVED (editor, date)"). Some of those "not logged" calls are exactly the
   borderline cases worth a second look for `_cleaned`.
3. **`workspace/diff1920ocr-trans.md`** — OCR-diff pilot findings and decisions (pages 1-631).
4. **`workspace/permitted_words_audit_20260908.md`** and **`permitted words.txt`** — words
   accepted as legitimate (enclitic forms, period spellings). These are kept in `_cleaned`
   unless a later decision says otherwise.
5. **`pages/page_NNN.txt` "Corrections" sections** (pages 437-631 only) — per-page decisions
   from Sessions A-E and later notes.
6. **`sessions-log.md`** — the full Session A-E history; consult only for a specific
   ambiguous case.
7. **This file** — the editor's philosophy above and the draft table below.
8. **`errores_1920_revision.xlsx`** (project root, built 2026-10-18 by `workspace/build_review_sheet.py`) --
   every logged error, one row per instance in book order, with the editor's 1946-edition readings and the
   Gutenberg (`_cleaned`) and modern-version decisions. Once filled in, this is where the decisions live.
   Do not rebuild it with the script after input has been entered (the script starts from scratch).
9. **Standing editor preferences** (kept in Claude's memory, summarized here so they are
   visible): log grammar errors even when 1886 shares them; a form attested in period or
   Bible-register usage (even 100+ years earlier) is not an error; give worn or under-inked type
   the benefit of the doubt toward the correct reading; print defects are fixed silently, not
   logged; in footnotes, log only missing reference parts, misspellings and wrong references,
   and fix all other formatting silently; the `se + haber + sido` family is fixed in `_cleaned`
   by dropping the "se". **Logging vs. cleaning (editor, 2026-10-03):** log every genuine
   deviation, including consistent but non-standard usage; the editor sets the `_cleaned`
   criteria later and may clean more widely than Project Gutenberg requires. For reference,
   Project Gutenberg's test keeps the text unless a reading (a) looks like a typo, (b) goes
   against normal usage elsewhere in the same text, or (c) is an error the original editors
   would agree with. Entries that would likely survive that test say so (example: FAMILIA
   "para que" + futuro de subjuntivo).

## Columns
| col | meaning |
|---|---|
| **Form / correct** | as printed in 1920 → normalized form |
| **Ref** | book:chapter:verse (or footnote id) |
| **Orig?** | `1920` = introduced by the 1920 edition · `shared` = also in 1886 (inherited) · `?` |
| **1886** | what 1886 prints at the same spot |
| **1946** | the editor's printed 1946 edition (no scan in the repo); readings recorded in `errores_1920_revision.xlsx` (Errores P/Q, Familias E/F) |
| **modern** | churchofjesuschrist.org edition, where checked |
| **outside BoM** | attested in RAE / El Quijote / Reina-Valera / general historical usage? (`no` = not a real variant → strong case to fix) |
| **freq** | correct-form count vs. this wrong form, in `librodm.txt` |
| **why wrong** | short reason |
| **_cleaned action** | `fix→X` · `keep` (legit period variant) · `decide` |
| **log** | entry in `errors in 1920.txt`? |

---

## Batch 1 — 2026-09-09  (from the `permitted words.txt` audit; all image-checked 1920 + 1886)

| Form → correct | Ref | Orig? | 1886 | modern | outside BoM | freq | why wrong | _cleaned | log |
|---|---|---|---|---|---|---|---|---|---|
| `Zarahelma` → Zarahemla | Alma 25:2 | **1920** | `Zarahemla` ✓ | — | no | 155 : 1 | l/m transposed in place name | fix→Zarahemla | ✅ |
| `carcel` → cárcel (×2) | Mosíah 7:7, 7:8 | shared | `carcel` (no accent) | — | no (mandatory accent since 18th c.) | 30 : 2 | llana ending in -l needs tilde | fix→cárcel | ✅ |
| `Séñor`/`Sénor` → Señor | Alma 13:16; IV Nefi 1:12; **Mosíah 28:15**; **Alma 31:11** | mixed (1920 at Mos 28:15 / Alma 31:11 & Alma 13:16; **1886 shares it in Éther 3:2-4**) | varies — `Señor` ✓ at Mos 28:15, Alma 31:11 | — | no | ~1558 : 4 | spurious acute on "e" of Señor | fix→Señor (all) | ✅ (master = Alma 13:16 entry) |
| `dicerniréis` → discerniréis | III Nefi 24:18 (Mal 3:18) | shared | `dicerniréis` | `discerniréis` | no (RAE: only *discernir*) | 0 : 1 (`discernir` root standard) | dropped "s" of dis- | fix→discerniréis | ✅ |
| `summergidos` → sumergidos | Éther 2:25 | shared | `summergidos` | — | no (RAE: one "m") | 2 : 1 | doubled "m" | fix→sumergidos | ✅ |
| `subío` → subió | Éther 3:1 | shared | `subío` | — | no (typo, not a variant) | 7 : 1 | accent on "i" not "o" | fix→subió | ✅ |

## Earlier this session — 5E + footnote misprints (already logged)

| Form → correct | Ref | Orig? | 1886 | log |
|---|---|---|---|---|
| `rependeré` → reprenderé | III Nefi 24:11 | shared | `rependeré` | ✅ |
| `creereis` → creeréis | Mormón 7:9 | **1920** | `creéreis` (accented) | ✅ |
| `Oceano` → Océano | fn 1 Nefi 13e (88) | 1920 | — (no fn in 1886) | ✅ |
| `Cristóval` → Cristóbal | fn 1 Nefi 13f (89) | 1920 | — | ✅ |
| `Jeremias` → Jeremías | fn 2 Nefi 20s (203) | 1920 | — | ✅ |
| `Ferrocariles` → Ferrocarriles | fn 2 Nefi 21j (215) | 1920 | — | ✅ |
| `Eclesiástes` → Eclesiastés | fn Alma 40c (2611) | 1920 | — | ✅ |
| `Doctrinos y Convenios` → Doctrinas… | fn 2 Nefi 7f (324) | 1920 | — | ✅ |
| `Doctrinas y Conveniós` → …Convenios | fn 2 Nefi 21k (580) | 1920 | — | ✅ |

---

## Method note (per editor, 2026-09-09)
- Work ~5–6 candidates per batch: image-check 1920 (faithful vs. our slip) → image-check 1886
  (shared vs. 1920-only) → RAE + El Quijote / Reina-Valera for whether it's a real historical
  variant → internal frequency → verdict.
- **If a form is NOT attested anywhere outside the BoM text → log as an error** (strong case to
  fix in `_cleaned`). If it IS an attested period variant (e.g. some `j`/`g` spellings, some
  unaccented adverbs) → note it, `_cleaned action = keep` or `decide`, don't treat as a defect.
- Families: **one master entry** that enumerates every instance + carries the research; brief
  stub entries at scattered locations only if a page-by-page worker would otherwise miss them
  (the `Versiculo` / `Sénor` pattern).
- Anything genuinely unresolved → the **"needs review" list** at the bottom.

## Batch case 1 — `dirij-` family (2026-09-09; **reclassified after RAE research**)
Consolidated 6 scattered entries → **1 master entry** (`FAMILIA dirij-`).

| | value |
|---|---|
| pattern | "j" for "g" before e/i in *dirigir* + derivatives |
| instances | `grep \bdirij[a-z]` = 18 (vs 34 `dirig-`) — 1920 internally split ~65/35 |
| 1886 | shares `dirij-` in most spots, but `dirigieron` (g) at Alma 14:28 — also inconsistent |
| outside BoM | 0 in Quijote / RV1909 / RV-full — BUT **`j` for `g` before e/i was the Bello orthography, OFFICIAL in Chile 1844–1927** and used in Argentina/Colombia/Ecuador/Nicaragua/Venezuela — i.e. **normative in much of Latin America during the 1886/1920 window**. RAE never adopted it; not a DLE variant (it's an orthographic-*system* difference). |
| classification | **legitimate period orthographic variant (Bello system), NOT a typo.** 1920 mixes RAE (`dirig-`, majority) and Bello (`dirij-`). |
| _cleaned | **editor decision**: normalize all to `dirig-` (1920 majority + RAE + corpora), understood as *regularizing a mix of orthographic systems*, not *correcting errors* |
| log | master entry (was 6 entries), reworded to say "variante de época legítima" |

## Batch case 2 — `-mente` unaccented family (2026-09-09)
Consolidated 8 scattered entries → **1 master entry** (`FAMILIA adverbios en -mente sin tilde`).

| | value |
|---|---|
| pattern | -mente adverb printed without the base adjective's tilde (`facilmente`, `rapidamente`, `intrepidamente`, `unicamente`, `asperamente`, `placidamente`, `energicamente`) |
| instances | 22 unaccented vs only 3 accented — the **dominant** 1920 practice |
| 1886 | shares the omission in most cotejo'd spots — inherited |
| outside BoM | unaccented = **0** in clean corpora; accented attested (Quijote `fácilmente` 9; **RV 1909** `fácilmente` 1 → correct practice current in the era) |
| _cleaned | add the base adjective's tilde to **all** |
| log | master entry (was 8 entries) |

## Sibling re-check (2026-09-09) — RESEARCHED individually (do NOT treat "related entry exists" as closure)
| stem | RAE / corpus finding | 1920 internal | verdict | action |
|---|---|---|---|---|
| `dispert-` (for despert-) | **RAE DLE lists `dispertar`** (`desus.`) — a real archaism, not wrong. `despertar`: Quijote 13 / RV1909 1 / RVfull 24; `dispertar` 0/0/0 (expected). | `dispert-` **24** : `despert-` 1 → 1920's consistent house form | **LEGIT RAE-listed archaism — NOT an error** | **DONE 2026-09-09: removed `2 Nefi 1:13 dispertareis; dispertáos` from the error log. **UPDATE 2026-10-10:** the 2 Nefi 1:13 entry had been re-added by the 2026-09-13 proofread, and 3 older one-line entries (2 Nefi 1:14, Alma 47:14, 52:1) remained; all 4 replaced by one `FAMILIA "dispertar"` entry marked NOT an error. Editor's CORDE: 1700-1850 despertar 129 / dispertar 24 (15.7%); 1850-1920 1137 / 7 (0.6%). 1886 also 24 : 1.** `_cleaned` = line-by-line, leaning **keep**. |
| `circum-` (circumvecinos, circumferencia, circumvecina, circumspectamente) | RAE DLE: no `circum-` lemmas (only `circun-`); DPD: `circum-` only before b/p. **0** in all three corpora. Latinizing print spelling, not dictionary-standard. | `circun-` **26** : `circum-` **4** → edition contradicts its own norm | period latinizing spelling, non-standard — **not a "typo"** but a deviation from the edition's own dominant usage | **DONE 2026-09-09: consolidated `Alma 16:15` + `Helamán 16:10` → `FAMILIA circum-` master (4 instances).** `_cleaned` = normalize all 4 to `circun-`. |
| `occurr-` (double c, for ocurrir) | `ocurrir` one-c since pre-literary Spanish. `occurr-` = **0** all corpora. | `ocurr-` 118 : `occurr-` **7** | **genuine error** (Latinism/typo) | existing entries OK; each `occurr-` instance still wants a faithful-transcription check. `occurrirán` = new sibling to add. |
| `sumo(-)sacerdote` | compound, not in corpora | spaced 24 / hyphen 7 / one-word **0** | compound-**formatting**, not spelling | one-word `sumosacerdotes` in `permitted words.txt` is **STALE** (§5A fixed Mosíah 11:11) → drop that permitted-words line. Hyphen-vs-space = §5A question. |

## Batch case B3a — spurious-accent family (2026-09-09) ✅ DONE
**1 master entry** (`FAMILIA acento agudo espurio`). 8 instances, all image-confirmed faithful in 1920, all 1×, all on words that **never** carry a tilde in any era: `sútil` (2 Ne 5:24), `ciélo` (2 Ne 25:12), `álguien` (2 Ne 26:27 — unaccented vv.25/28 same page), `íra` (Jacob 1:8 — `ira` unaccented v.7 above), `íba` (Mos 11:20), `habríaís` (Mos 20:14, extra tilde on `-ís`), `lós` (Alma 56:56), `áscuas` (3 Ne 22:16 = Isa 54:16 — **shared with 1886**). Phenomenon exists in 1886 too (`léjos`, `cáusa`). **0** in all corpora. **Not** a legit period variant. `_cleaned` = remove the spurious tilde on all 8.

## `jóven` — legit period spelling, NOT an error (split out of B3a)
`jóven`/`jóvenes` accented = **18×** in 1920 vs `joven` 4× — the edition's **dominant** form. Accenting `jóven` (and `exámen`/`orígen`/`imágen`/`vírgen`) in the singular was **standard 19th-c. Spanish**, dropped by the RAE ~1911. A 1920s reader would not have blinked. → **Not logged.** `_cleaned` = editor's line-by-line call (lean: modernize to `joven`; a valid period form).

## Still open — grouped for next batches
- ~~**B3b missing-accent singles**~~ **DONE 2026-09-09** (all image-checked 1920 + 1886):
  - `principes` (1 Nefi 21:7 = Isa 49:7) — **shared w/ 1886** — logged, `_cleaned`→`príncipes`
  - `muchisimas` (2 Nefi 6:2) — **1920-only** (1886 = `muchísimas`) — logged, `_cleaned`→`muchísimas`
  - `ensénales` (Alma 37:32, dropped ñ tilde) — **1920-only** (1886 = `enséñales`; 1920 correct 3× same page) — logged, `_cleaned`→`enséñales`
  - `debeis` (3 Nefi 23:1) — **shared w/ 1886** — folded into the `III Nefi 29:3 debeís` entry as a sibling; `_cleaned`→`debéis`
  - `regocijense` (2 Nefi 9:52) — **OUR transcription slip** (1920 prints `Regocíjense`) — fixed silently in `librodm.txt`, not logged
  - `grácias` (2 Nefi 9:52) — spurious accent, **added to the B3a `FAMILIA acento agudo espurio` master** (now 9 instances)
- ~~**B4 wrong-letter singles**~~ **DONE 2026-09-09** — all 10 image-checked (1920 faithful) + 1886 + corpus (all 0 in Quijote/RV1909/RV-full) + RAE. None a legit variant; 10 entries logged, each with `_cleaned` target:
  | word | ref | 1886 | → |
  |---|---|---|---|
  | `extención` | 1 Ne 8:20 | shares (`extencion`) | extensión |
  | `trangresión` | 2 Ne 2:21 | 1920-only (1886 `trasgresión`, valid variant) | transgresión |
  | `empezerán` | 2 Ne 30:7 | 1920-only | empezarán |
  | `espírituales` | Mos 2:41 | 1920-only | espirituales |
  | `Lavántate` | Alma 36:8 | shares | Levántate |
  | `orgullercerse` | Alma 4:6 | 1920-only (1886 `orgullecerse`, RAE `desus.` archaism) | enorgullecerse / orgullecerse |
  | `reflección` | Mormón 2:18 | shares | reflexión |
  | `carácteres` | Mormón 9:32 | 1920 form (1886 `caractéres`, also non-std) — RAE rejects `carácteres` | caracteres |
  | `elegieron` ×2 | Éther 6:25-26 | shares (`eleg-` stem) | eligieron |
  | `acimentaré` | 3 Ne 22:11 | shares | **NOT an error — archaic variant of `cimentar`.** Terreros 1786: *"acimentar. Cimentar, echar los cimientos de un edificio…"* — exactly this transitive sense (DLE keeps only pronominal `acimentarse` `desus.`, a different sense). Parallels `te fundaré` in the same verse. Biblical register runs a century+ behind standard usage → an 1786-documented archaism is appropriate in an 1886/1920 scripture translation. `_cleaned` = **lean KEEP** (line-by-line editor call); if modernized → `cimentaré`. Entry revised 2026-09-09. |
## Batch case B5 — j/g family broadened (2026-09-09) ✅ DONE
The `dirij-` master is **replaced** by a broader **`FAMILIA j por g ante e/i en verbos en -ger/-gir`** covering **dirigir, afligir, proteger, elegir, escoger, coger** (~47 instances). It absorbed 8 scattered entries (old `dirij-` master + `1 Ne 17:19`, `2 Ne 1:5`, `Alma 4:2`, `Alma 46:17`, `Alma 60:1`, `Alma 61:2`, `Moroni 2:1`).

| | value |
|---|---|
| scope | infinitives `-jer/-jir` + `-je-/-ji-` forms only; `proteja`/`escoja`/`dirijo`/`aflija` etc. (j before a/o) are **standard**, excluded |
| internal | 1920 favours `g` everywhere (dirig 34:16, aflig 34:24, escog 75:3, proteg 15:2, eleg 17:1, cog 32:1) — inconsistent, often same paragraph |
| 1886 | shares the `j` in **every** cotejo'd spot (incl. `protejerá` 1 Ne 22:17, `cojidos` Alma 62:9, both image-checked) — inherited, not 1920-introduced |
| outside BoM | `j`-forms = **0** in all 3 corpora. **1920 does NOT use Bello broadly** — `gente`/`general`/`gentiles`/`imagen`/`origen`/`ángel`/`región`/`Egipto` all with `g` (0 `j`). So it's a **-ger/-gir-verb-only** period spelling. |
| classification | period orthographic variant (19th-c. Spanish-American print, incl. Bello system — official in Chile 1844–1927), shared with 1886 — **not a typo** |
| _cleaned | editor decision: normalize all verb forms to `g`; leave `j`-before-a/o alone |

Kept separate (different errors, not j/g): `Alma 37:42 afijidos` (missing `l`), `Helamán 6:21 protergerse` (extra `r`).
## Batch case B6 — archaic / Latinate spellings (2026-09-09) ✅ DONE
All three image-checked in 1920 (faithful) and 1886. Three separate errors-log entries added.

| Form → correct | Ref | Orig? | 1886 | 1946 | modern | attested outside BoM? | freq (1920 internal) | why "wrong" | _cleaned action | log |
|---|---|---|---|---|---|---|---|---|---|---|
| `lenguage` → `lenguaje` (+ `pasage` → `pasaje`) | body ×11 + índice p.xiii (`lenguage del libro`, `344 días de pasage`) | shared (1886 also `lenguage`) | shares | TBD | `-aje` | `-age` in these words = **0** in Quijote / RV1909 NT / RV full Bible; `lenguaje` Quijote 10, `pasaje` Quijote 10 | `lenguage` 11 vs `lenguaje` 3 (house form); `pasaje` 12 vs `pasage` 1 | `-age` was standard Spanish until RAE's `-aje` standardization (~1815); archaic-but-common in 1886/1920 print. 1920 already finished the shift everywhere else (mensaje 22, viaje 29, salvaje 5, linaje 4, ultraje 2 — 0 `-age`); only `lenguage` + one stray índice `pasage` remain. **Period orthography, not a typo.** | **editor's regularization decision**: normalize remaining `-age` → `-aje` | `FAMILIA -age (por -aje)` master, line 13; consolidates old `1 Nefi 1:2` + `1 Nefi 5:3` entries |
| `demonstraré` / `demonstradas` → `demostr-` | 2 Ne 27:21, 2 Ne 30:18 | **1920-only** (1886 has `demostraré` at 27:21) | `demostraré` | TBD | `demostrar` | `demonstrar` Quijote **1** (rare archaism) vs `demostrar` 8; RV 0 | `demostr-` ×5 elsewhere in 1920 | Latinate `demonstr-` (< L. *demonstrare*); the reduced `demostr-` had long been standard. Minority form in 1920 itself; 1886 modern here. | **fix**: normalize to `demostr-` | one entry, line 105 |
| `preveyendo` ×2 → `previendo` | Alma 32:40, 32:41 | **shared with 1886** (identical, inherited) | `preveyendo` ×2 | TBD | `previendo` | `preveyendo` = **0** in all 3 corpora | — (only occurrence of a `prever` gerund) | gerund of `prever` is `previendo` (conjugates like `ver`); RAE **tajante**: `*preveyendo` is incorrect, from crossing with `proveer` → `proveyendo`. Ancient and widespread error, but not a legit variant. | **fix**: `previendo` | one entry, line 392 |

## Batch case B7 — "English intrusions" (2026-09-09) ✅ DONE — audit COMPLETE
All three image-checked in 1920 (faithful) and 1886 (shared). None is a clean 1920-introduced typo; the "anglicism" framing only half-holds.

| Form → target | Ref | Orig? | 1886 | 1946 | modern | attested outside BoM? | freq (1920 internal) | finding | _cleaned action | log |
|---|---|---|---|---|---|---|---|---|---|---|
| `pillage` → `pillaje` | Helamán 11:25 | **shared** (1886 `pillage` at 463/file 481) | shares | TBD | `pillaje` | `-age` = 0 in all 3 corpora; `pillaje` 1× in RV full Bible | `pillaje`/`pillajes` **13×** vs `pillage` **1×** | Same `-age`/`-aje` archaic-spelling phenomenon as `lenguage` — not a separate "anglicism". 1920's own house form is `pillaje` (13:1). Folded into the **`FAMILIA -age`** master (line 13). | **editor's regularization decision**: → `pillaje` (already the 13:1 majority) | in `FAMILIA -age` master, line 13 |
| `retaliar` → *(lean KEEP)* | III Nefi 6:13 | **shared** (1886 `retaliar` at 492/file 510) | shares | TBD | `tomar represalias` | Golden-Age Spanish: fray Juan de Pineda + other classics (per RAE); `retaliación` still current in MX/VE, RAE-listed. 0 in the 3 local corpora (juridical/learned register). | 1× (only occurrence; no `represalia` anywhere) | **NOT a mere anglicism** — < Latin *retaliare* ("apply the law of talion"), attested in Spanish since the 16th c. Biblical-register-lag rule → a documented Latinism belongs in a Bible-style translation. | **editor's line-by-line call, leans KEEP** as documented archaic Latinism; if modernized → "sin tomar represalias" / "sin vengarse una vez" | one entry, `III Nefi 6:13 retaliar` (framed *not an error*) |
| `realize` → `realice` | Mormón 8:15 | **shared** (1886 `realize` at 566/file 584) | shares | TBD | `realice` | `realize` = 0 in all 3 corpora | 1× (only `realizar` subjunctive in the book — no `realice`/`realicen` for cotejo) | 3sg pres. subj. of `realizar` = **`realice`**; Spanish orthography rejects `ze`/`zi` (z→c before e/i). Not an archaism (the ce/ci rule is old & stable; `realizar` is a 19th-c. verb). A c/z slip, maybe reinforced by English "realize". Inherited from 1886. | **fix** → `realice` | one entry, line ~845 |

## Needs editor review
*(none blocking — grouped batches above)*
