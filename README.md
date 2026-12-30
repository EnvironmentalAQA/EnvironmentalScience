# AQA A-level Environmental Science (7447) — past-paper website

A self-contained, data-driven revision site: questions by topic (with AQA-format PDFs and
separate mark-scheme PDFs), generated full mock papers in exact AQA format, an essay bank,
and a page listing real AQA past papers.

**Open the site:** `site/index.html` (double-click; no server needed).

Every question cites the printed page numbers of the source textbook —
*R. Genn, Environmental Science A level AQA (Insight & Perspective, 2018)* — and the AQA
specification reference. Printed page = PDF page − 2 in the compressed PDF.

## Layout

```
build.py            rebuilds everything (site/ is output — never edit it by hand)
bank/official_index.py  which subtopic each question in the real AQA papers covers (edit when a new series is added)
bank/notes_*.py     revision notes per subtopic (sections under the book's headings with page refs, diagram specs, key numbers, exam pointers)
gen/diagrams.py     SVG diagram generators (flow / cycle / layers / chart) used by the notes
bank/exemplars.py   model answers (Level 3 vs weaker) for the 9-mark questions and two essays
bank/terms.py       key terms and definitions per subtopic for the definitions drill
bank/topics.py      the topic tree: Paper 1 / Paper 2 → topic → subtopic (slug, spec ref, book pages)
bank/p1_*.py        Paper 1 question bank (physical environment, energy, pollution)
bank/p2_*.py        Paper 2 question bank (living environment, biological resources, sustainability)
bank/x1_*.py, x2_*.py, x_research.py  extra questions: a new 9-mark question for every subtopic plus a mix of recall,
                    multiple-choice, calculation and data questions (December 2026)
bank/rm_methods.py  research methods (examined in both papers)
gen/model.py        Q / P / Table / Chart / Essay data classes
gen/pdf.py          AQA-style PDF renderer (reportlab; uses Arial from C:\Windows\Fonts)
gen/papers.py       assembles 10-question / 95-mark mock papers + essay pair (120 marks)
gen/site.py         static HTML generator (PMT-style layout)
official-papers/    drop real AQA PDFs here (keep AQA names e.g. AQA-74471-QP-JUN23.PDF)
site/               OUTPUT: index.html, notes.html + notes/<slug>.html, topic/<topic>.html (hub per spec topic), subtopic/<slug>.html, paper/*.html,
                    quickfire.html, search.html, qdata.js (question data for those two), pdf/topic/*, pdf/papers/*
```

## Auto-mark mode (opt-in, AI)

Tick **Auto-mark (AI)** on any question page (subtopic pages, quick-fire, mock papers, the paper builder).
It is off by default. The first time, it asks for the student's own Anthropic API key, which is kept only in
that browser's localStorage. Each question then gets a **Mark my answer** button: the question (charts are sent
as images; real AQA questions as the cropped question and mark-scheme images), the mark scheme and the typed
answer go to Claude (`claude-opus-5-5`), which returns the marks per part, the level for levels-of-response
questions, what earned credit, what was missed and how to improve. The marks are copied into the page's own
"marks awarded" boxes. Code: `gen/automark.js` (copied to `site/automark.js` by `build.py`) and the bundled
SDK in `gen/vendor/` (see its README). It needs the online site: browsers block the module load from `file://`.

## Rebuild

```bash
python build.py               # 30 mock papers per paper (default) + all topic PDFs
python tools/context.py                   # after build.py: re-cut the questions in data/context.json so each shows its own scenario / insert page
python build.py --papers 60   # more mock papers
python build.py --no-pdf      # HTML only (fast, for checking new questions)
```

Requirements: Python 3.12 with `reportlab` (already installed with `python -m pip install reportlab`).

## Adding questions

Add a `Q(...)` to the `QUESTIONS` list in the relevant `bank/*.py` file (or create a new
file — any `bank/*.py` exporting `QUESTIONS` / `ESSAYS` is picked up automatically).

```python
Q("PEST-09", "pesticides", "3.4.3.2.8", "263-265",
  intro="Table 1 shows ...",                       # optional context
  figures=[Table([...header...], [[...rows...]]),  # or Chart("line"/"bar", x_label, y_label, {"series": [(x, y), ...]})
  parts=[
      P("Explain ...", 3, ms=["point 1", "point 2", "point 3", "extra point"]),   # >marks points = "Any 3 from"
      P("Calculate ...", 2, calc=True, unit="%", ms=["working", "answer"]),
      P("Give two ...", 2, items=2, ms=[...]),        # numbered answer slots
      P("Compare ...", 4, labels=["Advantage", "Disadvantage"], ms=[...]),
      P("Which ...? Tick one box.", 1, mcq=["A", "B", "C", "D"], ms=["B"]),
      P("Evaluate ...", 9, level=True, ms=[...indicative content...]),   # levels-of-response
  ])
```

Rules enforced by `build.py`:
- every question must total **5, 10 or 15 marks** (so mock papers always sum to 95 + 25 essay);
- ids must be unique; `topic` must be a slug from `bank/topics.py`; every part needs `ms`;
- a `level=True` part must be 9 marks.

Text supports `<b>`, `<i>`, `<sub>`, `<sup>`, HTML entities (`&deg;`, `&pound;`), and
shortcuts `CO_2` → CO₂ and `m^-3` → m⁻³.

Topic sets are split into PDFs of 8 questions each (`SET_SIZE` in build.py).
Mock papers rotate through the bank so each set is different; questions are reused
across sets deliberately and the assembler spreads reuse as evenly as possible.
Each set carries **exactly one** 9-mark levels-of-response question, as the real papers do,
and it is always the last question; every other slot is filled from questions with no 9-mark
part (`bank/long_15.py` holds the fourteen 15-markers written so that this is possible).
Sets alternate between the only two shapes AQA has used - (2 x 15, 5 x 10, 3 x 5) and
(1 x 15, 7 x 10, 2 x 5), six of each across the twelve published papers.

## Adding official past papers

Copy AQA PDFs into `official-papers/` using AQA's file names
(`AQA-74471-QP-JUN23.PDF`, `AQA-74471-W-MS-JUN23.PDF`, `AQA-74472-QP-JUN22.PDF` …) and rebuild.
They are grouped by series and paper on `site/official.html`.

## Old-specification papers (ENVS1–ENVS4, 2010–2015)

Questions from the old AQA AS/A level papers that still sit on the 7447 specification are mixed in
as "old spec" rows on the subtopic pages, `pastq.html`, `official.html` ("Older specification papers")
and the builder ("Include old-spec papers"). The PDFs are AQA's own, served from the Internet Archive's
copies of `filestore.aqa.org.uk`; the site links to those copies at the right page.

- `bank/legacy_spec.py`: the archive URLs (`SOURCES`), units, off-spec filter, hand filings (`FORCE`).
- `bank/legacy_kw.py`: keywords for every 7447 subtopic, used to file each old question.
- `tools/fetch_legacy.py` downloads the PDFs into `official-papers/legacy/`;
  `tools/legacy.py --crops --pdfdata` splits them into `data/legacy_raw.json`;
  `tools/old_index.py` files the questions and writes `bank/old_index.py` (`--report` lists every filing).
- To move a question to another subtopic, add its id to `FORCE` and rerun `tools/old_index.py` and `build.py`.

## Site features (all state is kept in the browser's localStorage - no server needed)

- **Progress tracking** - every question has *Needs work* / *Secure* buttons; progress bars appear on the
  home page, topic hubs and subtopic pages, and the home page has an overall percentage and a reset button.
- **Filter bar** on subtopic pages: keyword, mark size (5/10/15), question type (calculation, data/figure,
  9-mark extended, multiple choice, complete-a-table) and your progress status; plus *Show all mark
  schemes*, *Print* and *Print + MS* (questions with mark schemes) buttons.
- **Search** (`search.html`) - full-text search of every question, figure and mark scheme; results link to
  the question on its subtopic page.
- **Quick-fire** (`quickfire.html`) - one random question at a time filtered by paper / topic / marks, skipping
  questions already marked secure. Keyboard: N or space = next, M = mark scheme, 1 = needs work, 2 = secure.
  Topic hub pages link straight into quick-fire for that topic (`quickfire.html?topic=pollution`).
- **Build your own paper** (`builder.html`) - pick any combination of specification topics or individual subtopics,
  set a mark total and a mix, and the page assembles a paper in the browser in two sections: **Section A** of real
  questions from the published AQA papers, each linking to the official PDF at the right page and to its mark scheme,
  and **Section B** of practice questions rendered in full with their mark schemes. A randomised search hits the mark
  target exactly where the chosen topics allow and says so when they do not, spreading questions across subtopics
  before repeating one. Comes with a timer at exam pace (1.5 min/mark), a self-marking total across both sections, and
  Choices are saved in the browser; "Build the paper" again reshuffles. Data comes from `window.QTREE`
  and `window.QOFFICIAL` in `qdata.js` (see `spec_tree()` and `official_data()` in `gen/site.py`).
  Questions are numbered **01, 02, 03 ...** straight through both sections, with parts 04.1, 04.2 and so on, in AQA's
  boxed-digit style. **Question paper (PDF)** and **Mark scheme (PDF)** lay the paper out as a real one - cover page
  with time allowed, maximum mark and instructions, boxed question numbers, marks in brackets and ruled answer lines
  scaled to the marks - and open the browser's print dialog, where "Save as PDF" writes the file. (The site is static,
  so this is done in the browser rather than by reportlab; Section A lists the official paper and page to open, since
  AQA's question text is their copyright.)
- **Timed mock papers with self-marking** - the mock-papers page lists Paper 1 and Paper 2 **side by side**,
  one line per set with its sticky paper heading, so neither has to be scrolled past to reach the other;
  each row opens its own topic breakdown. *Sit online* gives a 3-hour countdown (pause / resume / reset,
  survives reloads) and a *Marks awarded* box under every mark-scheme part (essay: higher of the two counts).
  The score is saved per paper and shown in the *Score* column.
- **Graph-paper charts** - every bar and line chart, online and in the PDFs, is drawn on squared paper:
  major gridlines on round numbers chosen by `nice_axis()` in `gen/pdf.py` (shared by both renderers, so a
  chart looks the same in either), finer squares between them, and category labels wrapped instead of
  overlapping. Values are never printed on the chart - the grid is there so they can be read off it.
- **Dark mode** toggle in the header (remembered) and a print stylesheet that hides navigation and tools.
- **Real AQA questions by topic** (`pastq.html`) - every question in the published AQA papers indexed by
  subtopic (`bank/official_index.py`), linking to the official PDF at the right page and to its mark scheme;
  each subtopic page also lists the real questions on that topic.
- **Revision planner** (`planner.html`) - exam countdown, subtopics sorted weakest-first with how often each
  has been examined, mock-paper score history and suggested next steps.
- **Explicit mark schemes** - each part opens with a chip saying how its marks are shared out ("1 mark each",
  "Any 3 of 5", "Calculation", "Levels of response") and one line of marking guidance. Every marking point is a
  row carrying the mark it earns; clauses after a semicolon become indented detail or an `OR` alternative instead
  of one long line, so a scheme can be read a point at a time. On the site you can **click a mark to tick off a
  point you made**, and on a mock paper the ticks fill in the marks-awarded box.
- **Answer tolerance** - every scheme ends with **Also accept** (other wordings and routes that earn the same
  mark, including per-term equivalents such as "albedo &rarr; reflectivity") and, where it applies, **Do not credit**
  (the answers that look right and score nothing). The wording equivalents and common misconceptions live in
  `bank/accept.py` and are matched against the words a question actually uses; a part can also carry its own
  `accept=[...]` / `reject=[...]` lists, and `||` inside a marking point marks an alternative route to that mark.
  Levels-of-response questions show the full level descriptor table (`gen/marking.py`, shared by the PDFs and the site).
- **Revision notes** (`notes.html`, `notes/<slug>.html`) - full notes for all 43 subtopics, each organised under the
  textbook's own headings with the printed pages to read alongside, redrawn diagrams, key numbers and a list of how
  the subtopic has been examined (linked to the real papers). Written in `bank/notes_*.py`.
- **Going deeper** - every subtopic also carries 2-4 expandable explanations of the mechanism behind the facts: why
  the atmosphere is transparent to sunlight but not to the Earth's heat, why one chlorine atom destroys so much ozone,
  why texture decides nearly everything else about a soil, what a statistical test is actually doing. The notes above
  stay a quick reference; these are the causal chains that longer answers need. Written as `DEEPER = {slug: [(heading,
  html)]}` in `bank/notes_deep_*.py` and merged onto the matching note at build time.
- **Practice modes** (`practice.html` hub): **Write-first mode** (opt-in tick box on any question page -
  answer boxes appear, the mark scheme stays hidden until revealed, then you self-mark and your status is set);
  **Definitions drill** (`terms.html`, flashcards with spaced repetition and a Question-1-style table test,
  from `bank/terms.py`); **Calculations** (`calc.html`, generated questions with fresh numbers and worked
  solutions); **Model answers** for the original 9-mark questions, the new genetic manipulation question (FS-21) and two essays (`bank/exemplars.py`, shown inside
  mark schemes online and in the MS PDFs); **Spaced repetition** - secure questions return in quick-fire after
  1, 3, 7, 14, 30 days and the planner shows what is due (`quickfire.html?due=1`).
- Quick-fire weights questions marked *needs work* three times more heavily; `quickfire.html?sub=<slug>`
  practises one subtopic. Copy-link button on every question; jump list on mock papers; back-to-top.

## Current contents

402 questions across all 43 spec subtopics (55 five-markers, 315 ten-markers, 32 fifteen-markers,
of which 76 contain the 9-mark levels question - every subtopic has at least one), 31 essay titles, 40 mock papers per paper.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
