# How to work on the course

Read `docs/STYLE.md` first and `docs/COURSE_MAP.md` (which lecture covers what, new lectures, expected Go deeper items). This page is the technical part.

## Folders

| Folder | Content |
| --- | --- |
| `source/` | Programs that make decks, figures and animations. One folder per lecture (`A0` ... `E8`), helpers in `lib/`, checks in `tools/` |
| `source/<L>/<L>_partN_deck.js` | Builds one deck. **The deck script is the source.** Never edit a .pptx |
| `source/pictures`, `animations`, `equations`, `decks` | Results. Not in git |
| `source/webots_exercises/<name>/` | One exercise each |
| `book/` | LaTeX: `chapters/<deck>.tex`, `matter/`, `fig/<deck>/`, `robobook.sty`, `matter.sty` |
| `work/` | Scratch, renders, audit reports. Not in git |

`A2_1` = deck, part 1 of lecture A2. `A2.1` = topic 1. `A2.G1` = Go deeper item 1 of lecture A2 (numbers run through both parts).

## Decks

```
cd source
node A2/A2_part1_deck.js                              # builds decks/A2_1_Where_Is_the_Hand.pptx in a few seconds
.venv/bin/python tools/check_deck.py --all decks/A2_1_Where_Is_the_Hand.pptx
tools/render.sh decks/A2_1_Where_Is_the_Hand.pptx     # about 40 s -> work/render/<deck>/sheet-NN.jpg (6 slides each) and s-NN.png
```

`lib/deck.js` (D) and `lib/head.js` (H) have the building blocks. New ones:

| Call | Makes |
| --- | --- |
| `D.deeper(s, 'A2.G3', 'Screw axes')` | Link at the bottom of a main slide (label up to 27 characters) |
| `D.deepOpener([['A2.G1', 'title', 'one line'], ...], notes)` | Dark slide that opens the Go deeper part, with links |
| `D.deep('A2.G1', layout, title, body, notes)` | A Go deeper slide, used like `D.slide` |
| `D.courseMap('A2', notes)` | The slide "Where today sits in the course", from `lib/course_map.json` |
| `D.terms([['Frame', 'explanation', 'A2.1'], ...], notes)` | "Words of this lecture", 10 on a slide, explanation up to about 170 characters |
| `D.sources([{ head, ids: ['zhou2019', ['lynch2017', 'Chapters 3 to 6']], lines: [] }], notes)` | Slides "Sources" from the reference database |
| `await H.fig(s, file, alt, { cap, key, src })` | Picture over the right column, caption, key sentence in a card, source (layout "Text left") |
| `H.formula(s, eq, text, x, y, w, h)` | Formula in a card with a short explanation |
| `H.quiz([{ name, ask: [...] }, ...], [answers], notes)` | "Check yourself": question slides with at most 5 questions, then one slide with all answers |
| `H.cites('a', 'b')` | Several short citations for a source line |
| `D.cite('zhou2019')` | "Zhou et al. (2019)" for source lines and sentences |

Authors, school, emails and footers come from `lib/course.json` and are added to every slide.

Text markup: `**bold**`, `//italic//`, `[[s|teal]]` (s sensing, t thinking, a acting, p power, g grey, k green; x, y, z = colours of the axes). No `**` inside `[[...]]`.
The slide is 13.333 x 7.5 in. Content area: x 0.6 to 12.73, y 1.25 to 6.9. Below y 6.95 is the footer.

## Pictures and animations

- Comments in the scripts name the slide, the command and the output of every picture. `source/FIGURE_INDEX.csv` lists all.
- Python: `source/.venv/bin/python` (3.13, all packages installed). Figure programs that use Cairo need `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib` in front of the command on this Mac. Robot models are in `source/models`.
- 2D: `lib/cv.py`, `lib/canvas2d.py`. 3D robots with MuJoCo: `lib/mjr.py`, `lib/scene3d.py`, `lib/room.py`. GIF: `lib/gif.py`. Equations: `lib/eq.py` (needs LaTeX, see below). Read an existing script of the same lecture before you write a new one, and keep its look.
- Equations need the TeX of this Mac: `export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"`.
- New pictures: `<L>_part<N>_topic<T>_<name>.png|gif` or `<L>_part<N>_G<n>_<name>.*`, without a slide number, because slides move.
- An animation loops, is at most 12 s and 4 MB, and its first frame makes sense as a still picture (print and PDF).

## References

`lib/references.json` and `lib/references.d/*.json`. New entries of one deck go to `lib/references.d/<deck>.json`. Id: family name of the first author + year, plus a word if needed (`zhou2019`, `iso10218-1-2025`).

```
"zhou2019": {
  "type": "article-journal | paper-conference | chapter | book | preprint | standard | report | thesis | manual | web | software | dataset | video",
  "authors": ["Zhou, Yi", ...] or "org": "International Organization for Standardization" (and "short": "ISO"),
  "title": "sentence case, as printed", "container": "journal, or conference with short name in brackets",
  "year": 2019, "volume": "", "issue": "", "pages": "5745–5753", "publisher": "", "edition": "", "number": "", "isbn": "",
  "doi": "10....", "arxiv": "1812.07035", "url": "only if there is no doi or arxiv", "accessed": "2026-12-26",
  "checked": "crossref | arxiv | publisher | library | site",
  "supports": "what the course uses it for"
}
```


## Book

```
export PATH="$HOME/.local/texlive-robobook/bin/universal-darwin:$PATH"     # on this Mac: this TeX, not the system one
```

`book/build.sh` builds the whole book (about 45 s) into `work/build/book.pdf`. `book/build.sh chapter A2_1` builds one chapter in a few seconds; it also takes the path of a test copy, and several can run at the same time. Both list errors, undefined references and overfull boxes. LOOK at the pages: `pdftoppm -r 60 -png file.pdf out`.

Macros: `book/README.md`. The new ones:

| Macro | What it does |
| --- | --- |
| `\deeper{A2.G1}` | Link "A2.G1 (page n)" in the text |
| `\godeeper` | Opens the Go deeper part of the chapter, with an automatic list |
| `\deeptopic{A2.G1}{Title}` | One item. "More about A2.7 (page 23)" is added by itself |
| `\begin{sources} \source{id} \source[Chapters 3 to 6]{id} \end{sources}` | Sources from the database |
| `\citeref{id}` | "Zhou et al. (2019)" with a link to the entry |

`node source/tools/refs_tex.js` and `node source/tools/course_tex.js` write `book/refs.tex` and `book/course.tex`.

## Webots and the control panels

Start an exercise only with the tool, never with `open` or the program itself:

```
python3 source/tools/run_exercise.py B1_1_follow_the_path --until "Distance from"
python3 source/tools/run_exercise.py B1_1_follow_the_path --set LOOKAHEAD=0.10 --until "Distance from"
```

It runs a copy of the exercise in a hidden Webots, stops it at the end, and lets only one run at a time; the others wait in a queue. `--world step_5.wbt` takes another world than the first one of the alphabet. An exercise without the folder `worlds` (A0, D0, D5) needs no Webots: the tool starts its `start.py`. Scripts that run a whole series use the same queue: `Run` in Python, `source/lib/wb.py`, or `source/C6/C6_shared_webots_batch.py` for many variants in one Webots. Webots uses the settings of the person at the computer (tested: a separate settings file is ignored on macOS). Usage reports to the makers are switched off there on this Mac; leave them off: `defaults read com.cyberbotics.Webots-R2027a General.telemetry` must print 0. In Python: `from run_exercise import Run`. Webots R2027a crashes at the start if it remembers a maximised window while the mouse is at the very edge of the screen; the script checks both and waits. Never stop Webots processes that you did not start. On macOS `--minimize` stops the controller from starting.

Control panels: `source/webots_exercises/_panel/README.md` (interface, example, checklist). Three tests, the quick one first:

```
python3 source/tools/test_panels.py --quick                      all exercises, no Webots, about 8 minutes
python3 source/tools/test_panels.py --quick B1_1_follow_the_path
python3 source/tools/test_panels.py B1_1_follow_the_path         with Webots; --all for the numbers of the README
```

`--quick` shows the real page with an invented robot. It presses every button and compares the values that arrive in the program, also after the constants in the program were changed. Then look at the pictures in `work/panels/`. The test says if they are older than the exercise. After a change of the kit also run `test_panel_rows.py` and `test_panels.py --situations`.

**Worlds with physics:** bodies that move slowly fall asleep in Webots. They then stop in the middle of a slow movement. Every world in which something creeps, tips slowly or hangs on a weak spring needs `physicsDisableLinearThreshold 0` and `physicsDisableAngularThreshold 0` in `WorldInfo`.

## Rules for parallel work

- Change only the files of your task. For a change in `lib/`, `tools/`, `docs/`, or in a file of another lecture, write the wish into your report.
- Do not commit. The coordinator commits after the check.
- `Lectures/`, `Book/` and `Figures_Animations/` in the parent folder are the untouched originals: read only.
- Never send the author's name, email addresses or this project's name to a web service, not even in a User-Agent.
- PowerPoint is open on this Mac with the author's own files. Do not start, stop or control it. Render with LibreOffice only.
