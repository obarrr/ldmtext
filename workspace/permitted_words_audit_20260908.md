# `permitted words.txt` audit — 2026-09-08

Scope: the **660** entries in `permitted words.txt` that are **not mentioned anywhere in
`errors in 1920.txt`** (built by `grep -qF` of each permitted word against the errors file).
Goal: split into **A** (legit — aspell just doesn't know it; no errors-log entry ever needed)
vs **B** (a 1920 misprint that *should* have an `errors in 1920.txt` entry and doesn't).

The other 630 permitted words *do* already appear in the errors file and are not re-audited here.

---

## A — legitimate, no `errors in 1920.txt` entry needed  (~590 of the 660)

Categorised by why aspell flags them. Nothing to do for any of these.

### A1. Proper nouns — Book-of-Mormon / biblical / place / person names
Abel, Abinadom, Ablom, Abraham, Aggeo, Aha, Amalekita, Amalekí, Amarón, Amelekita, Amgid,
Amlicitas, Amlicí, Ammah, Ammonitas, Ammorón, Ammón, Amnigáddah, Amnihu, Amnor, Amulek,
Amulonita, Amulonitas, Amínadi, Anatot, Angola, Ani-Anti, Anti-Nefi-Lehías, Antiomno, Antum,
Archeantus, Arfad, Bashan, Bóaz, COWDERY, Cain, Caldeos, Calno, Cameníhah, Carcamís, Caribeo,
Cezóram, Chemish, Chili, Company, Corianton, Cumeni, Cush, Daniel, Deseret, Deuteronomio,
Edom, Egipto, Elam, Elías, Emmanuel, Emrón, Enoch, Esdras, Esrom, Gabaa, Gad, Gallim, Gazelem,
Geba, Gebim, Giddianhi, Giddónah, Gideón, Gilead, Gilgal, Gimgimno, Gomorra, Gílgah, HARRIS,
HIRAM, HYRUM, Habacuc, Hagoth, Helem, Helorum, Hem, Hermounts, Heshlón, Heth, Heárthom, Himni,
Horeb, Independence, Irreántum, Ismaelitas, JACOBO, Jackson, Jacobúgath, Jacom, Jashón,
Jershon, Jesse, Joel, Jonás, Jonéam, Jotham, Judá, JÁIME, Kib, Kim, Kish, Kishcumen, Kumen,
Kumenonhi, Lachoneus, Laisa, Lemuelitas, Leví, Liahona, Limher, Lucas, Luram, Líbano, Límhah,
MELITON, Madmenase, Manasés, María, Matoni, Matoníah, Melquisedek, Micmas, Migrón, Minón,
Missouri, Moab, Mocum, Morianton, Moriáncumer, Moriánton, Moroníhah, Mulek, Muloki, Máhah,
Nahom, Nazaret, Neftalí, Nefíhah, Nehemías, Nehor, Neum, Nimrod, Noah, Nob, Nímrah, Nímrod,
Ofir, Ogath, Omer, Omner, Onídah, Oníhah, Orihah, Oséas, Ozías, PAGE, PRATT, Paanchi, Pachus,
Pacumeni, Pagag, Pahoran, Pathros, Printing, Publishing, Rabbánah, Raca, Rahab, Rameumptom,
Rameúmptom, Riplakish, Ripliáncum, Riplákish, Rámah, Ríplah, SAMUEL, STEWART, Salem, Samaria,
Sara, Saúl, Searjasub, Seth, Seántum, Shelem, Shem, Shemlon, Shemlón, Shemnon, Sherem, Shez,
Shiblom, Shiblón, Shim, Shinar, Shule, Shurr, Sházer, Sidón, Siloé, Sinaí, Sinim, Sirón, Sión,
Sodoma, Sofonías, Sébus, THATCHER, TREJO, Tabeal, Tarsis, Teáncum, Timoteo, Tubaloth, Urías,
Zabulón, Zacarías, Zarahemla, Zarahemnah, Zedekíah, Zenefi, Zenos, Zeram, Zerín, ZÉNIFF,
Ábish, Émer, Esdrás, Jessé, Jeremíah

**Name-consistency notes (not misprints — 1920's own inconsistent accenting of coined names;
editor call whether to note in errors-log):** `Rameumptom` vs `Rameúmptom`; `Riplakish` vs
`Riplákish`; `Moriánton` vs `Moriánton` vs `Morianton`; `Nímrod` vs `Nimrod`; `Jesse` vs `Jessé`;
`Esdras` vs `Esdrás`.

### A2. Enclitic verb forms (verb + clitic pronoun[s]) — valid Spanish morphology aspell can't parse
Abandonóme, Allegáos, Arrepiéntese, Arráncanse, Asociáos, Cásanse, Cógense, Conclúyense,
Cúmplese, Dejáos, Deberánse, Desmáyanse, Despidiéronse, Distinguíanse, Encuéntranse,
Enseñádles, Entréganse, Escogéos, Exhortóles, Habiéndoseme, Háblase, Juntáos, Lamentaránse,
Levántanse, Manifestáos, Nótase, Preguntóle, Pregúntoos, Prohíbese, Pusiéronse, Píntanse,
Rebélanse, Recomiéndase, Refugiáronse, Reuníanse, Ruégote, Siéndose, Suéltanse, Tomáronle,
Traédmeles, Vuélvense, acordáos, acuérdase, adelantáos, adelantóse, admiráronse, amontonáos,
animáos, apartáos, apoderáos, apoderóse, asiéntate, asombráos, aumentóse, bautizáos,
bautizáronse, bautizóle, cavarélo, cayóles, cayóse, clamadle, compararéle, concederéte,
consiguióse, consoláos, contestóle, cubrióme, daréles, daréte, decídle, deleitábanse,
deléitase, despojáos, despídome, detenéos, diréos, dijéronle, echáronlas, entregáos,
entrególes, envióla, envióle, envióles, escondéos, estáte, estímolo, exclamándose, guardarélo,
habiéndosele, habiéndoseles, hablóles, hablóme, habíanse, habíase, hallábase, haréle,
harémoslo, herirále, heriráles, hiciéronlo, hirióles, hubiéranse, huyéronse, huírseles,
háblanles, hábloos, hágolo, hállanse, hánse, háse, hízoles, hízolo, hízolos, hízome, hízose,
húboles, inclinóse, instruyóle, iréme, jactábanse, juzgaréisle, laváos, levantáos,
levantáronse, levantóse, libertaráse, libráos, llamábase, lleváronles, llámanse, maldecirá,
maldecirán, maldeciré, maldiciendo, mandóme, manifestóles, marchóse, meteránse, metéos,
ministrádoles, ministrándoles, ministróles, multiplicóse, mándoos, mándote, oígas, oístelo,
parábase, paráronse, paróse, perdonaréle, perseguídole, plantélo, predicarnos, predicóles,
preguntaréos, presentóse, profetizaros, profetizarte, prohibiréis, pudiéralas, pusiéronle,
pónlas, púsole, púsome, quedóse, reanimóse, recibióles, regocijaránse, regocijáos, regocijóse,
rehusarme, relatáronles, respondiéronle, retornáronse, ruégoos, saliéronse, salváos,
salváronse, sellaros, sentídose, separóse, serles, seámosle, sintióse, siéndolo, sobrepujarle,
suplicóles, talarte, terminóse, testificárselo, testifícoos, tomáronles, traérteles, traídoles,
tuviéronle, ungíos, uniéronse, verificóse, viólo, vióse, volteándose, volveráse, volvióse,
échanle, podríanse, podéislas, huirse, henchirse, hendirse, podrirse, desmenuzarse,
entremezclarse, ensalzarse, ensalzarte, ensalzábanse, ensalzándose, endurecídose,
apesadumbrarse, acamparse, sembrarse, bendeciros, caerles, oirla, oirle, réuniéndose

### A3. Genuine archaic / period-Spanish forms — house style (rule 32), already the norm document-wide
`Puesque` / `puesque` (archaic solid "pues que"), `Sinembargo` (solid "sin embargo"),
`disfavor` (archaic = desfavor), `fierro` (RAE: rural/archaic for hierro), `plugo` (standard
archaic pret. of placer — actually correct), `plazca` / `pazca` (subj. of placer/pacer),
`dispertado` / `dispertaros` / `dispertáis` / `dispertáronse` / `disperté` / `dispertéis` /
`dispertó` / `dispertóles` (RAE "desus." variant of despertar-), `demonstradas` / `demonstraré`
(archaic Latinate for demostrar-), `pasage` (archaic "-age" spelling), `preveyendo` (nonstd.
gerund of prever, but old), `séis` (archaic accented "seis" — house style, documented),
`dés` (archaic accented 2sg subj. of dar), `váis` (archaic accented "vais"), `oid` / `Oid`
(1920 routinely sets "oíd" imperative without the accent — house-style-ish, see §B if you'd
rather treat it as an error), `circumvecinos` / `circumferencia` (archaic "circum-"; note
`circumvecina` **is** logged at Alma 16:15 as "circumvecina en 1886" — shared archaic form,
not a defect).

### A4. Real but rare / technical / biblical / diminutive words
alfolíes (granaries), breñas (brambles), cerneros? (see §B — likely misprint of "corderos"),
comarcanas / comarcanos (neighbouring), homer (Hebrew dry measure — Isaiah quotes),
siclos (shekels), quiciales (hinge-posts), mantoncillos, joyeles, arbolitos, hijitos,
leoncillo / leoncillos / leoncito (dimin. of león), pomitos, avaluada (LatAm "appraised"),
adolorido / adolorida (LatAm "sore"), determinadamente, derechamente, expeditamente,
perspicazmente, salvos, ardimiento (archaic = ardor/valor), inmoble / inmovible (archaic
variants of inmóvil), numerosísimo, finísimo, sutilísimo, tristísimo, cuerdo (sane),
canalizos, balustrada (variant of balaustrada), emaciado (rare, ≈ demacrado),
examinaciones (nonstd. ≈ exámenes), mutualmente (nonstd. ≈ mutuamente),
orgullecían (archaic/poetic "se enorgullecían"), contrista / contriste (of "contristar",
to sadden — correct), terrificados (nonstd. ≈ aterrorizados; "terrífico" exists).

### A5. Book-of-Mormon coined terms (Alma 11 measures/money, etc.)
antión, cumomes, curelomes, limnah, léah, ontíes, senina, senumes, shiblum, shublones, shum,
ziff.

---

## B — 1920 misprints with NO `errors in 1920.txt` entry — candidates to log

**None of these has been researched/logged on its page** (they were added to `permitted words.txt`
to silence pptext, and the errors file was never updated). Each still needs the standard check
before logging: **1920 image** (is it faithful, or our transcription slip?) → **1886 image**
(shared error, or 1920-only?) → RAE/corpora. Verdict column = my preliminary read.

### B1. ÍNDICE / front-matter — accent dropped from a heading
(The 1920 índice routinely drops accents in headings; `errors in 1920.txt` already has an
"Indice página …" cluster, e.g. `Lamaitas`, `granancia`. These extend it. One índice image
spot-check should confirm the pattern, then batch-add.)

| Word | Location | Should be | Prelim verdict |
|---|---|---|---|
| `Ultimos` | line 53, title page "Santos de los Ultimos Días." | Últimos | faithful índice/front-matter accent drop → log |
| `atras` | line 157, índice "arrojado hacia atras 45" | atrás | " |
| `Isaias` | line 182, índice "Palabras de Isaias (por Jacob) 75" | Isaías | " |
| `jovenes` | line 394, índice "Los 2000 jovenes hijos de los Ammonitas" | jóvenes | " |
| `Moises` | line 190, índice "Guardan la ley de Moises 111" | Moisés | " |
| `Espiritu` | line 456, índice "Nefi llevado por el Espiritu 463" | Espíritu | " |

### B2. Footnote citation text — DONE 2026-09-08, all 5 logged
Confirmed against the 1920 footnote-block images as faithful misprints (O. Pratt editorial
notes; no 1886 fn apparatus, 1879 English). Logged in `errors in 1920.txt`:

| Word | Entry | Should be |
|---|---|---|
| `Oceano` | `Footnote 1 Nefi 13e, 88` | Océano (missing accent) |
| `Cristóval` | `Footnote 1 Nefi 13f, 89` | Cristóbal (v→b) |
| `Jeremias` | `Footnote 2 Nefi 20s, 203` | Jeremías (missing accent; `Zacarías`/`Isaías` accented right beside it) |
| `Ferrocariles` | `Footnote 2 Nefi 21j, 215` | Ferrocarriles (dropped r) |
| `Eclesiástes` | `Footnote Alma 40c, 2611` | Eclesiastés (accent on wrong syllable) |

### B3. Body text — missing / spurious / misplaced accent on a common word
| Word | Location (line) | Should be | Prelim verdict |
|---|---|---|---|
| `Séñor` ×2 | 10565 "por mano del Séñor"; 14929 "las vías del Séñor" | Señor | matches logged `Sénor` (Alma 13:16) / `Sénor` IV Nefi 1:12 pattern — acute on "e" for tilde on "ñ". 1920 defect → log (check each spot's 1886) |
| `carcel` | 8305 "echaron á la carcel." | cárcel | 1920 defect (missing accent) → log; check 1886 |
| `principes` | 2948 "levantaránse principes" (Isaiah quote, 2 Nefi) | príncipes | check 1886 (Isaiah quote — could be shared) |
| `podia` | 8769 "y aun podia él ver" | podía | check 1886 |
| `muchisimas` | 3860 "hablado muchisimas cosas" | muchísimas | check 1886 |
| `subío` | 25946 "subío al monte" (Ether) | subió | misplaced accent → check 1886 |
| `ciélo` | 5355 "el Padre del ciélo y de la tierra" (2 Nefi 25) | cielo | spurious accent → check 1886 |
| `íba` | 8803 "é íba por el país profetizando" (Mosiah) | iba | spurious accent → check 1886 |
| `íra` | 6286 "provocarle á la íra" (2 Nefi) | ira | spurious accent → check 1886 |
| `álguien` | 5579 "¿Mandó Él á álguien" (2 Nefi 26) | alguien | spurious accent → check 1886 |
| `áscuas` | 23957 "sopla las áscuas" (3 Nefi 22 / Isaiah 54) | ascuas | spurious accent → check 1886 (Isaiah quote) |
| `sútil` | 3823 "dañino y sútil" (Jarom area) | sutil | spurious accent → check 1886 |
| `habríaís` | 9670 "porqué habríaís vosotros" (Mosiah 12) | habríais | misplaced/extra accent → check 1886 |
| `jóven` | 26587 "á una jóven, y engendró" (Ether) | joven | spurious accent → check 1886 |
| `debeis` | (find) | debéis | missing accent (distinct from logged `debeís` misplaced-accent, III Nefi 29:3) → check |
| `energicamente` / `asperamente` / `intrepidamente` / `placidamente` / `unicamente` | body (find each) | enérgicamente / ásperamente / intrépidamente / plácidamente / únicamente | -mente adverbs keeping the base word's accent; 1920 drops it. Likely a systematic 1920 habit — worth ONE errors-log note covering the set? **Your call.** |

### B4. Body text — wrong letter (substitution / omission / transposition)
| Word | Location (line) | Should be | Prelim verdict |
|---|---|---|---|
| `Lavántate` | 15575 "¡Lavántate! Y me" (2 Nefi, Isaiah 51/52) | Levántate | "a" for "e" → check 1886 (Isaiah quote) |
| `Ferrocariles` | fn 215 "Ferrocariles exaltados en los lugares" | Ferrocarriles | dropped "r" → log (footnote; no 1886 fn apparatus) |
| `Zarahelma` | 14122 "del país de Zarahelma" (Alma) | Zarahemla | l/m transposed in the place name → check 1886 |
| `Cristóval` | fn 89 "Cristóval Colón." | Cristóbal | "v" for "b" → log (footnote) |
| `dicerniréis` | 24073 "os tomaréis y dicerniréis" (3 Nefi 24:18 / Mal. 3:18) | discerniréis | dropped "s" → check 1886 (Malachi quote; cf. `dicernir` at III Nefi 24:18 area) |
| `elegieron` | 26267 "elegieron por rey" (Ether) | eligieron | e→i stem not applied → check 1886 |
| `dirijió` (+`dirijidos`/`dirijirme`/`dirijirá`/`dirijían`) | 761 etc. | dirigió / dirigidos / … | "j" for "g" before i/e. `dirijieron` **is** logged (Alma 14:28); these other forms aren't. Recurring 1920 habit — **your call** whether each gets its own entry or one covering note |
| `protejerá` | 3101 "por su poder protejerá á los justos" (2 Nefi) | protegerá | "j" for "g" → check 1886 |
| `acimentaré` | 23947 "yo acimentaré tus piedras" (3 Nefi 22 / Isaiah 54:11) | cimentaré / asentaré | garbled → check 1886 + 1879 (Isaiah quote) |
| `occurrirán` | 5542 "occurrirán entre ellos" (2 Nefi 26) | ocurrirán | "cc"+"rr" — same family as the logged `occurió`/`occurrió`/`ocurrio` pattern; `occurrirán` (future) has no entry → check 1886 |
| `summergidos` | 25940 "os veáis summergidos" (Ether) | sumergidos | double "m" → check 1886 |
| `empezerán` | (find) | empezarán | "e" for "a" → check (cf. logged `impezaron` Alma 32:1, `empieze` III Nefi 21:7) |
| `regocijense` | 4311 "por la noche. Regocijense" | regocíjense | missing accent → check 1886 |
| `ensénales` | (find) | enséñales | dropped tilde on ñ → check 1886 |
| `orgullercerse` | (find) | enorgullecerse | garbled ("rc") → check 1886 |
| `carácteres` | (find) | caracteres | nonstd. plural (accent kept from sing.) — common historical error; check 1886 |
| `dés`? / `lós`? | (find `lós`) | los | `lós` looks like a spurious accent on the article → check |

### B5. Possible English intrusions (a different kind of note, not a spelling typo) — worked as **B7**, ✅ DONE 2026-09-09
| Word | Location (line) | Verdict |
|---|---|---|
| `pillage` | 20902 = **Helamán 11:25** "entregándose al pillage y al asesinato" | 1920 image ✓ + 1886 shares (page_0481.png, book p.463). Same `-age`/`-aje` archaic spelling as `lenguage`; 1920's own house form is `pillaje` (**13×** vs `pillage` 1×). **Folded into the `FAMILIA -age` master** (errors line 13). `_cleaned`: → `pillaje`. |
| `realize` | 25422 = **Mormón 8:15** "Dios quiere que esto se realize" | 1920 image ✓ (page_0592.png, prints `realize` clearly) + 1886 shares (page_0584.png, book p.566). `realice` (3sg pres. subj. of `realizar`); Spanish rejects `ze`/`zi` — not an archaism. c/z slip, inherited. **New entry** (errors line ~845). `_cleaned`: → `realice`. |
| `retaliar` | 22193 = **III Nefi 6:13** "toda clase de males, sin retaliar una vez" | 1920 image ✓ (via 1886 same page family) + 1886 shares (page_0510.png, book p.492). **NOT a mere anglicism** — < Latin *retaliare*, attested in Golden-Age Spanish (fray Juan de Pineda per RAE); `retaliación` still current MX/VE. Biblical-register-lag → documented Latinism, appropriate here. **New entry** framed *not an error* (errors `III Nefi 6:13 retaliar`). `_cleaned`: editor's call, **leans KEEP**. |

### B6. Compound-word / hyphen (ties into §5A work already done)
| Word | Should be | Note |
|---|---|---|
| `sumosacerdotes` | sumos sacerdotes / sumo-sacerdotes | cf. the Mosíah 11:11 / Alma 13:9-10 "sumo(-)sacerdote" work in §5A — check which spot this is and whether it's already covered |

---

## Progress

- 2026-09-08: file created; A/B split done from the 660-word list.
- 2026-09-08: **B2 DONE** — 5 footnote misprints image-confirmed and logged (`Oceano`,
  `Cristóval`, `Jeremias`, `Ferrocariles`, `Eclesiástes`). Along the way, `principes`
  (§B3, 2 Nefi 21:7) was **confirmed faithful** on `pages_1920/page_0074.png` (still needs a
  1886 check — Isaiah 49:7 quote — to decide shared vs 1920-only).
- 2026-09-09: **Batch 1 of B3/B4 DONE** (6 words / 7+ instances) — all image-checked 1920 + 1886,
  logged, and entered in the new `workspace/error_table_20260909.md`:
  `Zarahelma` (Alma 25:2, 1920-only), `carcel` ×2 (Mosíah 7:7-8, shared), `Séñor` ×2
  (Mosíah 28:15 + Alma 31:11, 1920-only — folded into the Alma 13:16 `Sénor` master entry),
  `dicerniréis` (III Nefi 24:18, shared), `summergidos` (Éther 2:25, shared), `subío`
  (Éther 3:1, shared). None is a legit period variant.
- Incidental finding while checking Éther 2:19 in 1886: **1886 itself uses `dirijir` with a "j"**
  — relevant to the `dirij-` family (B4), which is next.
- 2026-09-09: **`dirij-` and `-mente` families consolidated** into 2 master entries in
  `errors in 1920.txt` (were 6 + 8 scattered entries). Corpus-checked: both are non-standard
  period practice with ZERO clean-corpus attestation → `_cleaned` = normalize.
- 2026-09-09: **sibling re-check done** — the audit's per-exact-word test gave false
  "not logged" for `dispertado`/`occurrirán`/`circumferencia`/`sumosacerdotes` (each covered
  by an existing pattern entry). Full re-classification + remaining-batch grouping now lives in
  `workspace/error_table_20260909.md` (§"Still open — grouped for next batches").
- 2026-09-09: researched the four "sibling" stems individually — `dispert-` **removed** from
  the error log (RAE-listed archaism); `circum-` consolidated into a `FAMILIA circum-` master;
  `occurr-` confirmed a genuine error; `sumosacerdotes` = stale permitted-words line.
- 2026-09-09: **B3b DONE** (`principes`, `muchisimas`, `ensénales`, `debeis` logged;
  `regocijense` was our slip, fixed silently; `grácias` added to the B3a spurious-accent master).
- 2026-09-09: **B4 DONE** — 10 wrong-letter words, all image+corpus+RAE checked, 10 entries
  logged (`acimentaré` flagged borderline). Backup: `workspace/_errors_backup_b4_20260909.txt`.
- 2026-09-09: **B5 DONE** — the `dirij-` master broadened to `FAMILIA j por g ante e/i en
  verbos en -ger/-gir` (dirigir/afligir/proteger/elegir/escoger/coger, ~47 instances);
  absorbed 8 scattered entries. `protejerá`/`cojidos` image-confirmed, both shared w/1886.
  1920 does NOT apply Bello broadly (non-verbs all `g`) → -ger/-gir-verb-only period spelling.
- 2026-09-09: **B6 DONE** — 3 archaic/period spellings logged: `demonstr-` (2 Ne 27:21/30:18,
  1920-only, → `demostr-`), `preveyendo` ×2 (Alma 32:40-41, shared w/1886, → `previendo`),
  and `FAMILIA -age (por -aje)` master (line 13) consolidating the two old `lenguage` entries
  and covering the índice `pasage`. `sumosacerdotes` → housekeeping list.
- 2026-09-09: **B7 DONE — the Category-B audit is now COMPLETE.** 3 "English intrusions"
  image-checked (1920 faithful) and all 3 **shared with 1886**: `pillage` (Helamán 11:25 →
  folded into `FAMILIA -age`, `_cleaned` → `pillaje`, already 1920's 13:1 majority);
  `realize` (Mormón 8:15 → new entry, c/z slip, `_cleaned` → `realice`); `retaliar`
  (III Nefi 6:13 → new entry framed *not an error*, documented Latin/Golden-Age term,
  `_cleaned` leans KEEP).
- 2026-09-10: **Housekeeping DONE.** Removed the 5 exact-duplicate lines from
  `permitted words.txt` (`occurrió` L987, `Mosiah` L131, `Nehor` L132, `enter` L622,
  `encontraton` L973 — kept each word's first occurrence) + the stale `sumosacerdotes`
  line (L565; the body text no longer contains the closed-compound form anywhere — §5A
  corrected Mosíah 11:11 to the hyphenated `sumo-sacerdotes`, so the entry had nothing
  left to allow). 1296 → 1290 lines. Backup: `workspace/_permitted_words_backup_20260910.txt`.
  **Remaining (not urgent):** retarget the `Alma 37:42 afijidos` `_cleaned` note → `afligidos`
  (per the j/g master), minor.

### B6 progress log (started 2026-09-09) — ✅ DONE 2026-09-09
**All 3 words image-checked in 1886 and logged in `errors in 1920.txt`:**
- **`demonstraré` / `demonstradas`** → entry at line 105. 1886 (page_0133.png, book p.115) prints
  `demostraré` at 2 Nefi 27:21 → **1920-only** at these spots. `_cleaned`: normalize to `demostr-`
  (1920's own majority form, ×5; also 1886's and modern). Latinate archaism, minority.
- **`preveyendo` ×2** → entry at line 392. 1886 (page_0351.png, book p.333) prints `preveyendo`
  in **both** verses → **ERROR SHARED WITH 1886** (inherited). `_cleaned`: `previendo`. RAE tajante
  it's incorrect; 0 in all corpora; not a legit variant.
- **`pasage` + `lenguage` family** → `FAMILIA -age (por -aje)` master at line 13, consolidating the
  old `1 Nefi 1:2` and `1 Nefi 5:3` `lenguage` entries. Covers `lenguage` ×11 (body) + `lenguage
  del libro` + `344 días de pasage` (índice p.xiii). `lenguage` is 1920's house form (11:3),
  shared w/1886; `-age` was standard pre-~1815. 1920 finished the `-aje` shift everywhere else.
  `_cleaned`: editor's regularization — normalize remaining `-age` → `-aje`.
- **`sumosacerdotes`** (the other B6 item): stale line in `permitted words.txt`, flagged for
  housekeeping removal (not an error to log).

---
Data gathered — 3 words, all archaic/period spellings:
- `demonstraré` (2 Nefi 27:21, **1920 image ✓ p.139**), `demonstradas` (2 Nefi 30:18, **1920
  image ✓ p.147**) — internal `demostr-` 5×; corpus `demonstr-` Quijote **1** / RV 0,
  `demostr-` Quijote 8 / RVfull 3. `demonstrar` = archaic Latinate form (< L. *demonstrare*),
  modern reduced = `demostrar`. → 1886 check PENDING.
- `preveyendo` ×2 (Alma 32:40, 32:41, **1920 image ✓ p.359**) — no `previendo`/`proveyendo`
  internally; corpus all 0. Gerund of *prever*; correct = `previendo`. **RAE tajante:
  `preveyendo` is INCORRECT** (< crossing with *proveer*→*proveyendo*); but it is an ancient,
  extremely common error (academic paper: "Prever y preveer: historia de dos palabras").
  → 1886 check PENDING.
- `pasage` ×1 — **in the ÍNDICE**, book page **xiii** ("344 días de pasage", Éther 6:11
  crossing entry, → book p.588). Only `-age` holdout: 1920 uses modern `-aje` for
  mensaje/viaje/salvaje/linaje/ultraje everywhere else. corpus `pasage` 0, `pasaje` Quijote 10.
  `-age`→`-aje` standardized ~1815 (RAE). → índice image (~page_0021.png) + 1886 índice PENDING.
Kept-separate note: `Alma 37:42 afijidos` target should ultimately be `afligidos` (per the
new j/g master), not `aflijidos` — minor, the `_cleaned` pass will land there via both entries.
- **Still to do:** B1 (índice ×6), rest of B3 (~13 body accent cases incl. the `-mente`
  adverb cluster — user wants corpus research on whether unaccented adverbs are period-legit),
  rest of B4 (~13 body letter-errors incl. the `dirij-` family — user wants corpus research on
  j/g historical usage), B5 (3 possible English intrusions: `pillage`, `realize`, `retaliar`),
  B6 (`sumosacerdotes`).
