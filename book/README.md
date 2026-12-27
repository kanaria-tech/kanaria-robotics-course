# Introduction to Robotics: a companion to the lectures

The complete LaTeX source of the book. Everything is in this folder, fonts included.

## Compile

You need TeX Live 2022 or newer (or MiKTeX) with XeLaTeX.

    ./build.sh                     the complete book, about 3 minutes  -> ../work/build/book.pdf
    ./build.sh chapter A2_1        one chapter, 5 to 15 seconds        -> ../work/build/A2_1.pdf
    ./build.sh chapter my_copy.tex a test copy of a chapter             -> ../work/build/my_copy.pdf

The script needs bash, awk and sed, and was tested on macOS. It starts clean in a folder of its own, so several builds can run at the same time. At the end it prints errors, undefined references and sources, overfull boxes above 5 pt and the number of pages. A chapter keeps its real page numbers after the complete book was built once.

By hand: run `xelatex book` three times (the index is made on the way).

With Overleaf: upload the zip, choose the compiler XeLaTeX and the main file `book.tex`. The book is long, so the time limit of a free account may be too short. For a single chapter, put a `%` in front of the other `\input{chapters/...}` lines.

## Files

| File | Content |
| --- | --- |
| `book.tex` | Title, edition, copyright and licence lines, order of the chapters, introductions of the five parts, appendices |
| `course.tex` | Name of the author, the school, emails, the short acknowledgement. Made by `source/tools/course_tex.js` from `source/lib/course.json` |
| `refs.tex` | All sources. Made by `source/tools/refs_tex.js` from the reference database |
| `chapters/A0.tex` ... `chapters/E8.tex` | One file for each set of slides, with the same name |
| `fig/<chapter>/` | Pictures of this chapter; `hero.jpg` is the opening picture |
| `matter/` | Title page and imprint, preface, guide to the exercises, glossary, other free courses, credits |
| `robobook.sty` | Colours, headings, boxes, figures, code, Go deeper, sources, head and foot |
| `matter.sty` | Cover, contents, part pages, glossary, index |
| `fonts/` | STIX Two, Fira Sans, Fira Mono (SIL Open Font License) |

`build.sh` runs the two scripts itself if Node.js is installed. Never edit `course.tex` and `refs.tex` by hand.

## Useful commands

- `\see{A2.5}` writes a link with the page number to a section. `\seel{A2_1}` does this for a chapter.
- `\question{...}{...}`: the first part stays in the chapter, the second goes to the answers at the end.
- `\term{...}` prints a new word in bold and puts it into the index. `\idx{...}` only puts it into the index.
- Boxes: `example`, `tryit`, `ailink`, `careful`, `keyidea`.
- The glossary is `matter/glossary.tex`: `\gl{word}{Turkish term}{explanation}{section}`.

## Go deeper and sources

The end of a chapter, after `checkyourself`:

    \godeeper
    \deeptopic{A2.G1}{Why four numbers are better than three}
    You get ...
    \deeptopic{A2.G2}{Screw axes}
    ...
    \begin{sources}
    \source{zhou2019}
    \source[Chapters 3 to 6]{lynch2017}
    \item A line of free text, as in the older chapters.
    \end{sources}

- `\godeeper` starts a new page with the violet head and the list of the items. The list, the page numbers and the mark at the edge of the pages are automatic. `sources` or the next chapter ends the part.
- `\deeptopic{A2.G1}{Title}` is one item. The line "More about A2.7 (page 23)" below the title is automatic: it names the topic that has the first `\deeper{A2.G1}`. Without such a link the build prints a warning.
- `\deeper{A2.G1}` in the main text prints the link "A2.G1 (page 34)".
- `\citeref{zhou2019}` prints "Zhou et al. (2019)" and links to the entry, so the source must also be in `sources` of the same chapter.
- An unknown source prints a red mark and a warning, and the book is still made.
