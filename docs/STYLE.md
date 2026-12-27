# Style guide for the course

Everybody who changes slides, chapters or exercises follows this guide: people, Claude and Codex.

## 1. Who we write for

Two readers at the same time, in layers:

- **Main slides and main sections:** a curious newcomer. First year of any engineering or science degree, English as a second language. School maths is enough.
- **Go deeper (at the end of the deck, at the end of the chapter):** an engineer or graduate student who wants derivations, algorithms, limits, standards and research.

The test for the main part: could a motivated first-year student who missed the lecture understand this slide alone, without the notes? The test for Go deeper: would a specialist find it correct, complete and useful?

## 2. What goes where

Main part: the question, the picture, the idea in words, one worked example with real numbers, what goes wrong, where it is used. At most one formula on a slide, and every symbol of it is explained on that slide.

Go deeper: derivations and proofs, matrix forms, second and third variants of an algorithm, tuning rules, parameter tables, details of standards, benchmark numbers, history details, open research questions.

Rules:

- Nothing is thrown away because it is hard. It moves to Go deeper. Things are deleted only when they are wrong, repeated or empty.
- The main part must be complete without Go deeper. Never "see A2.G3 to understand this", only "A2.G3 shows why".
- Every Go deeper item has a number `<lecture>.G<n>`, for example `A2.G3`. Numbers run through both parts of a lecture. The same number and title are used in the deck and in the book.
- Every Go deeper item is reached from at least one main slide (`D.deeper(s, 'A2.G3', 'Screw axes')`), and it links back.
- A Go deeper item has 1 to 4 slides. It starts with one sentence that says what the reader gets.
- A deck normally has 4 to 10 Go deeper items. Add new ones where a specialist would miss something.

## 3. Slides

- One message per slide. The title says the message in plain words. A title may be a question, if the slide answers it.
- Main slides: 50 to 110 words, labels included. Go deeper slides: up to 130. More than 130 is an error everywhere. Tables: at most 7 rows and 4 columns, few words in a cell.
- The layout that works best: 60 to 80 words on the left, the picture or animation over the full width of the right column, and one key sentence in a card below it (`H.fig`).
- One running example per lecture, with the same numbers in slides, notes, pictures and chapter.
- Experiments: "predict first" and the results stand on two different slides.
- Text at least 14 pt (sources 10.5 pt, labels inside pictures 12 pt).
- A slide with more than that is split. The picture or animation may appear on both slides: first the idea, then what to look at.
- Every slide with a new idea has a picture, animation, chart or drawing that shows the idea. No decoration. At most 3 text-only slides in a row.
- A term is explained in the sentence where it appears first, in bold. All terms of the deck are collected on "Words of this lecture" (`D.terms`) at the end of the main part.
- Order: opening, questions of today, topics, exercise, sentences to take home, check yourself, words of this lecture, sources, Go deeper.
- Colours have a meaning: teal = sensing, violet = thinking, orange = acting, amber = power, red x, green y, blue z. Never explain something by colour alone.
- Every picture has an alternative text that says what it shows.
- Speaker notes stay on every slide: what to say, a question for the class, answers, timing. If slides are split or moved, the notes and the minutes are adapted.

## 4. Language

Write as a good teacher talks to one student. Short sentences, common words, active voice, British spelling. One idea per sentence. Concrete before abstract.

Habits of AI text that we remove:

| Habit | Do this |
| --- | --- |
| "Nobody told it", "nobody asks", "nobody knows" as a dramatic turn | Say who does what |
| "The lesson:", "The trick:", "The price:", "The remedy:", "The cure:" | Say the thing itself |
| "It is not X. It is Y." and "..., not a Z." as decoration | Say what it is. Keep the contrast only where a real mistake is corrected |
| "Three things matter:", "Four ways to ...", when the number carries nothing | Start with the first thing |
| "honest", "simply", "surprisingly", "of course", "just", "actually", "quietly", "beautiful" | Delete |
| A short punch line that ends every paragraph | Delete, or give the fact |
| Machines with feelings: "the robot is sure", "the filter believes" | Say what is computed, or mark it once as a picture |
| Questions that the next sentence answers, again and again | State it |
| Idioms: "a free lunch", "under the hood", "the elephant in the room" | Plain words |
| Vague amounts: "many", "huge", "a lot of work" | A number with a source, or delete |
| Three examples because three sounds good | As many as needed |

Do not flatten the text. Real stories, real numbers, a good question for the class and a joke in the notes are welcome.

One name for one thing in the whole course. The names are in the glossary of the book (`book/matter/glossary.tex`).

## 5. Facts, numbers and sources

- Every number, date, quotation and claim about a product, company, study or standard has a source on the slide (small line at the bottom) and in "Sources".
- Check each one again: read the source, not the memory. If it cannot be confirmed, correct it or take it out.
- Own calculations are repeated with code. Say on the slide which model and which numbers were used.
- Thousands with a comma: 1,440 and 200,000, in text and tables. No comma in years, code, part names and numbers of standards. In LaTeX formulas `1{,}440`.
- Units with a space before them: 5 kg, 20 ms. Per cent as 95%, degrees as 20°.
- The country is written Türkiye.
- Things that will be old soon (prices, market numbers, "the newest model") get the year in the sentence.
- Sources come from the reference database (`source/lib/references.json`), never typed by hand. Each entry was checked at the DOI, the arXiv page or the publisher.
- Quotations are short, exact, in quotation marks, with the source.
- Pictures: only our own drawings, renders and simulations, or material whose licence allows it, with the credit on "Sources". No pictures from papers, companies or the web. A drawing of an idea from a paper is drawn new and names the paper.
- No table, drawing or long text copied from a standard (ISO, IEC). Describe it in our own words and name the standard.
- Product and company names are used only to say what something is.

## 6. The book

The book has the same topics, numbers, terms and pictures as the slides, with more explanation: how to think about it, a longer example, common mistakes, history, connections to other chapters.

A chapter: opening picture and question, topics, exercise, summary, check yourself, **Go deeper** sections (`A2.G1` ...), sources. The main text points to them in the margin or in a short sentence.

## 7. Exercises

- Runs after the installation guide, on macOS, Windows and Linux, without any further download.
- Has a control panel in the browser: what it is about, the numbers to change with sliders and switches, the experiments with "predict first", live values, a plot, and a table that compares the runs.
- The numbers in the program are still the default. A student who prefers code can change them there.
- The README lists what we measured. These numbers are repeated on a real run before release.
